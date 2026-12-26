# United Kingdom source packet

Countries: England, Scotland, Wales and Northern Ireland (one page, four systems)
Packet compiled: 2026-12-23 (all sources accessed that day)
Compiled by: six source-gathering runs (Part A, England's core formula; Part B, UK-level funding and England's other streams; Part C, Scotland; Part D, Wales; Part E, Northern Ireland; Part F, courts and reform history), with D39 added by the main session. No page text is drafted here.

## How these sources were retrieved

- Plain requests only: no browser headers, proxies, archive copies of blocked pages or fetch services.
- Refused or not requested: gov.wales, senedd.wales, gov.scot, eani.org.uk, cosla.gov.uk, improvementservice.org.uk, most parliament.uk hosts, ifs.org.uk.
- caselaw.nationalarchives.gov.uk (robots.txt disallows Anthropic crawlers) and bailii.org (disallows case paths for all) were not used. Court opinions come from judiciary.uk, judiciaryni.uk, judiciary.scot and supremecourt.uk.
- skillsfunding.service.gov.uk was closed (owner: reopens December 30, 2026).
- D39 was opened and saved as a PDF by the owner.
- `File:` names the text in `research/united-kingdom/source-text/` that each quote was checked against.

## Cautions for drafting

- **Name the nation every time.** Each part covers one nation, except B1 to B5 and F70 to F72 (UK level) and Part F.
- **England:** the high needs national formula is suspended for 2026-27 (B22, B23). SI 2026/37 is the finance regulation in force. No published total for all four grant blocks was found; the schools block figure in A60 to A63 is a sum, not a quote.
- **England, two totals that do not compare:** £76.2 billion (section 251, B36) and £65.9 billion (DfE statistics, B40).
- **Scotland:** the national distribution method rests on a 2018 parliamentary briefing (C13), because gov.scot is blocked. No source says in so many words that there is no national school formula. The Pupil Equity Funding rate is missing.
- **Wales:** 2026-27 runs on SI 2010/824 (D3). WSI 2026/111 (D34) applies only to financial years from April 1, 2027. Cite D39 for spending totals.
- **Northern Ireland:** no agreed 2026-27 budget at this date (E30). Use Final Opening unit values (E13), not the scheme annexes' Interim values (E11). E28 was transcribed by eye.
- **Part F history quotes are mostly the original text** of each law, not current law.
- **KE and DAT** are disapproved on one point by the Court of Appeal (F1). Neither they nor Hollow has been opened in full.
- **Table and spreadsheet figures** in Parts A, D and E that are not in a blockquote are outside the quote check.
- **Conflicts.** Each part ends with what was not found, where sources disagree, and what the owner must open. Read all six lists before drafting.

## Verification

- **Quotes:** `node scripts/sources/check-quotes.mjs research/united-kingdom/sources.md`. Result on 2026-12-23: 974 matched, 0 missing, 0 without a file.
- **England rebuild** (`dl/a/rebuild.py`): Derbyshire's core schools block and its local formula total both match the published figures to the pound; lump sum, sparsity, premises and protections are taken as published.
- **Northern Ireland rebuild** (`dl/e/rebuild.py`): Ballyholme Primary, £2,277,399 calculated against £2,313,989 published; the rest needs unpublished inputs.

---

# United Kingdom, Part A: England core school budget, 2026-27

Nation: England only. Nothing here applies to Scotland, Wales or Northern Ireland. "FY" = financial year, April 2026 to March 2027. "AY" = academic year, September 2026 to August 2027.

## Route of the money (who decides, who pays)

1. DfE sets the national funding formula (NFF) and gives each local authority (LA) a primary and a secondary unit of funding, premises and growth amounts: the DSG schools block (A19-A22).
2. The LA sets its own local formula and, with its schools forum, may move money out of the block or hold some back (A8-A12, A17, A22-A23).
3. The LA sets each maintained school's budget share; the governing body spends it (A1-A5).
4. For academies DfE deducts ("recoups") the money from the LA's DSG and pays the trust a general annual grant (GAG) on the AY, worked from the same local formula (A24-A28).

## Primary legislation

### A1. School Standards and Framework Act 1998, s.45: budget shares
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 1998; section in force in this form from 2012-09-01. Legal extent England and Wales (section metadata, data.xml); Act version valid 2026-09-01, page says up to date with changes in force on or before 2026-12-24. Unapplied effects listed for the Act (ss.86, 96, Sch 22, two Welsh Measure items) do not touch ss.45-51.
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/45 (accessed 2026-12-23)
- Pinpoint: s.45
- File: a-ssfa-s45.txt

**Fact:** Every maintained school has a budget share for each funding period.

> (1)For the purposes of the financing of maintained schools by [F1local authorities], every such school shall have, for each [F2funding period], a budget share which is allocated to it by the authority which maintains it.

**Fact:** "Maintained school" covers community, foundation and voluntary schools, among others; academies are not listed.

> (1A)In this Chapter “maintained school” means— (a)a community, foundation or voluntary school, (b)a community or foundation special school, F4... (c)a maintained nursery school [F5, or (d)a pupil referral unit in England.]]

### A2. School Standards and Framework Act 1998, s.45A: schools budget and individual schools budget
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 1998; section in force in this form from 2010-05-05. Legal extent England and Wales (section metadata, data.xml); Act version valid 2026-09-01, page says up to date with changes in force on or before 2026-12-24. Unapplied effects listed for the Act (ss.86, 96, Sch 22, two Welsh Measure items) do not touch ss.45-51.
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/45A (accessed 2026-12-23)
- Pinpoint: s.45A
- File: a-ssfa-s45A.txt

**Fact:** Statutory definitions of "schools budget" and "individual schools budget"; grant conditions can require the DSG to go into the schools budget.

> (2)For the purposes of this Part, a [F2local authority]’s “schools budget” for a [F8funding period] is the amount appropriated by the authority for meeting all [F9education] expenditure by the authority in [F10that period] of a class or description prescribed for the purposes of this subsection (which may include expenditure incurred otherwise than in respect of schools). [F11(2A)The amount referred to in subsection (2) includes the amount of any grant which is appropriated, for meeting the expenditure mentioned in that subsection, in accordance with a condition which— (a)is imposed under section 16 of the Education Act 2002 (terms on which assistance under section 14 of that Act is given) or any other enactment, and (b)requires that the grant be applied as part of the authority's schools budget for the funding period.] (3)For the purposes of this Part, a [F2local authority]’s “individual schools budget” for a [F12funding period] is the amount remaining after deducting from the authority’s schools budget for [F13that period] such planned [F14education] expenditure by the authority in respect of [F13that period] as they may determine should be so deducted in accordance with regulations.

### A3. School Standards and Framework Act 1998, s.47: determination of budget shares
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 1998; section in force in this form from 2010-05-05. Legal extent England and Wales (section metadata, data.xml); Act version valid 2026-09-01, page says up to date with changes in force on or before 2026-12-24. Unapplied effects listed for the Act (ss.86, 96, Sch 22, two Welsh Measure items) do not touch ss.45-51.
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/47 (accessed 2026-12-23)
- Pinpoint: s.47
- File: a-ssfa-s47.txt

**Fact:** The LA determines each share, out of its individual schools budget, under regulations.

> (1)For the purposes of this Part a maintained school’s budget share for a [F1funding period] is such amount as the [F2local authority] may determine, in accordance with regulations, to allocate to the school out of the authority’s individual schools budget for [F3that period].

### A4. School Standards and Framework Act 1998, s.47A: schools forums
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 1998; section in force in this form from 2010-05-05. Legal extent England and Wales (section metadata, data.xml); Act version valid 2026-09-01, page says up to date with changes in force on or before 2026-12-24. Unapplied effects listed for the Act (ss.86, 96, Sch 22, two Welsh Measure items) do not touch ss.45-51.
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/47A (accessed 2026-12-23)
- Pinpoint: s.47A
- File: a-ssfa-s47A.txt

**Fact:** Each LA must have a schools forum; it advises and exercises functions given by regulations.

> [F2Every [F3local authority] must, in accordance with regulations, establish for their area a body to be known as a schools forum.] (2)Subsection (1) does not apply in relation to the Common Council of the City of London or the Council of the Isles of Scilly. [F4(3)The purpose of a schools forum is— (a)to advise the relevant authority on such matters relating to the authority's schools budget as may be prescribed by regulations under section 45A(3) or by regulations under this subsection, and (b)to exercise any [F5other function that may be imposed on the schools forum by or under this Chapter].]

### A5. School Standards and Framework Act 1998, s.49: delegated budgets
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 1998; section in force in this form from 2025-04-05. Legal extent England and Wales (section metadata, data.xml); Act version valid 2026-09-01, page says up to date with changes in force on or before 2026-12-24. Unapplied effects listed for the Act (ss.86, 96, Sch 22, two Welsh Measure items) do not touch ss.45-51.
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/49 (accessed 2026-12-23)
- Pinpoint: s.49
- File: a-ssfa-s49.txt

**Fact:** Every maintained school has a delegated budget; money delegated stays LA property until spent.

> (1)Every maintained school shall have a delegated budget.

**Fact:** Ownership of delegated money.

> (5)Any amount made available by a [F2local authority] to the governing body of a maintained school (whether under section 50 or otherwise)— (a)shall remain the property of the authority until spent by the governing body or the head teacher; and (b)when spent by the governing body or the head teacher, shall be taken to be spent by them or him as the authority’s agent.

### A6. School Standards and Framework Act 1998, s.50: spending the budget share
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 1998; section in force in this form from 2014-05-22. Legal extent England and Wales (section metadata, data.xml); Act version valid 2026-09-01, page says up to date with changes in force on or before 2026-12-24. Unapplied effects listed for the Act (ss.86, 96, Sch 22, two Welsh Measure items) do not touch ss.45-51.
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/50 (accessed 2026-12-23)
- Pinpoint: s.50
- File: a-ssfa-s50.txt

**Fact:** The governing body may spend the share as it thinks fit for the purposes of the school.

> (3)Subject to any provision made by or under the scheme, the governing body may spend any such amounts as they think fit— (a)for any purposes of the school;

### A7. School Standards and Framework Act 1998, s.48: financing schemes
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 1998; section in force in this form from 2010-05-05. Legal extent England and Wales (section metadata, data.xml); Act version valid 2026-09-01, page says up to date with changes in force on or before 2026-12-24. Unapplied effects listed for the Act (ss.86, 96, Sch 22, two Welsh Measure items) do not touch ss.45-51.
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/48 (accessed 2026-12-23)
- Pinpoint: s.48
- File: a-ssfa-s48.txt

**Fact:** Each LA maintains a scheme for financing its schools.

> (1)Each [F2local authority] shall [F3maintain] a scheme dealing with such matters connected with the financing of the schools maintained by the authority [F4or the exercise by the governing bodies of those schools of the power conferred by section 27 of the Education Act 2002 (power of governing body to provide community facilities etc.)] as are required to be dealt with in the scheme by or by virtue of— (a)regulations made by the Secretary of State; or (b)any provision of this Part.

Also saved, not quoted: s.45AA (initial determination of schools budget; a-ssfa-s45AA.txt), s.47ZA (early years providers), s.51 (modification of ss.49-50).

### A8. Education Act 2002, s.14: power to give financial assistance
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 2002; s.14 in force in this form from 2019-08-01; Act version valid 2026-11-18; none of the unapplied effects reviewed touches s.14 or s.16
- URL: https://www.legislation.gov.uk/ukpga/2002/32/section/14 (accessed 2026-12-23)
- Pinpoint: s.14
- File: a-ea2002-s14.txt

**Fact:** The grant power under which the DSG is paid (see the conditions of grant, A20, which impose terms under s.16).

> may give, or make arrangements for the giving of, financial assistance to any person for or in connection with any of the purposes mentioned in subsection (2).

### A9. Academies Act 2010, s.1: Academy arrangements
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; 2010; s.1 in force in this form from 2014-09-01; Act version valid 2026-09-01; unapplied 2026 c.21 insertions (s.1A(4)-(6), s.2AA, s.13A, Sch 1A) do not amend s.1 text
- URL: https://www.legislation.gov.uk/ukpga/2010/32/section/1 (accessed 2026-12-23)
- Pinpoint: s.1(1)-(4)
- File: a-aa2010-s1.txt

**Fact:** Academies are funded by the Secretary of State under an agreement or grant, not through an LA budget share.

> (1)The Secretary of State may enter into Academy arrangements with any person (“the other party”). (2)“Academy arrangements” are arrangements that take the form of— (a)an Academy agreement, or (b)arrangements for Academy financial assistance. (3)An Academy agreement is an agreement between the Secretary of State and the other party under which— (a)the other party gives the undertakings in subsection (5), and (b)the Secretary of State agrees to make payments to the other party in consideration of those undertakings.

## Regulations in force for 2026-27

Status check: SI 2026/37, made 2026-01-16, in force 2026-02-11, extends to England and Wales, applies to England. legislation.gov.uk states no known outstanding effects; its "changes affecting" feed (174 entries, 4 pages) holds only the instrument's own commencement entries; a title search of uksi/2026 found no amending instrument.

### A10. School and Early Years Finance (England) Regulations 2026 (SI 2026/37): application, budgets and deadlines
- Type: statute (secondary legislation, England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: regs 1, 2, 6, 9
- File: a-seyfr2026.txt

**Fact:** Application.

> (3) These Regulations extend to England and Wales and apply in relation to England.

**Fact:** "Central expenditure" definition.

> “central expenditure” means, in respect of the funding period, the total amount deducted by a local authority from its schools budget in accordance with regulation 9 (determination of individual schools budget)

**Fact:** Initial schools budget and notice to schools by 28 February 2026.

> 28th February 2026— (a)make an initial determination of its schools budget; and (b)give notice of that determination to the governing bodies of the schools which it maintains.

**Fact:** The individual schools budget is the schools budget minus Schedule 2 deductions.

> 9.—(1) Subject to the following provisions of this regulation and not later than 28th February 2026, a local authority must deduct from its schools budget such of the classes or descriptions of planned expenditure set out in Schedule 2 as it proposes to deduct in order to determine its individual schools budget.

### A11. School and Early Years Finance (England) Regulations 2026 (SI 2026/37): formula consultation and decision
- Type: statute (secondary legislation, England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: regs 10-12
- File: a-seyfr2026.txt

**Fact:** The LA consults the schools forum and maintained schools on formula changes.

> (2) Subject to paragraph (4), a local authority must consult its schools forum(54) and the schools it maintains about any proposed changes under paragraph (1) in relation to the factors and criteria taken into account,

**Fact:** The LA decides the formula by 28 February 2026.

> 11.—(1) A local authority must, not later than 28th February 2026 and after carrying out any consultation required by regulation 10(2), decide the formula which it will use to determine the budget shares for schools which it maintains (other than special schools, pupil referral units and nursery schools)

**Fact:** Budget shares set by 28 February 2026.

> 12.—(1) Except as provided for in paragraphs (2), (4) and (9), not later than 28th February 2026, a local authority must determine the budget share for each school which it maintains (other than nursery schools), excluding any amount to be allocated in respect of nursery classes or community early years provision, using its formula decided under regulation 11(1) in accordance with Chapter 1 of Part 3.

**Fact:** £6,000 notional SEN threshold.

> £6,000 per pupil below which the school will be expected to meet the additional costs of pupils with special educational needs from its budget share.

### A12. School and Early Years Finance (England) Regulations 2026 (SI 2026/37): pupil numbers, tightening, minimum per pupil level, MFG
- Type: statute (secondary legislation, England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: regs 14, 27-29
- File: a-seyfr2026.txt

**Fact:** Pupil count date is 2 October 2025.

> 14.—(1) In determining budget shares for primary and secondary schools (other than nursery schools), excluding any amount to be allocated in respect of nursery classes or community early years provision, a local authority must ascertain and take into account in its formula the number of pupils who, on 2nd October 2025

**Fact:** Tightening applies factor by factor against the previous year's local and NFF values (full arithmetic in reg 27).

> 27.—(1) In determining budget shares for primary and secondary schools (other than special schools, pupil referral units and nursery schools), excluding any amount to be allocated in respect of nursery classes or community early years provision in those schools, a local authority must set single per pupil amounts or, as the case may be, single sums or lump sums for the factors referred to in regulations 14 (pupil numbers), 16 (social deprivation - primary and secondary schools), 17 (lump sums for primary and secondary schools), 18 (low prior attainment factor), 19 (English as an additional language), 20 (mobility factor) and 22 (the sparsity factor) as follows— (a)A is the value of the factor in the local authority’s funding formula (the “local factor value”) for the previous funding period;

**Fact:** Minimum per pupil amount is compulsory.

> 28.—(1) Where the per pupil amount for a school (other than a special school, pupil referral unit or nursery school) is less than the minimum per pupil amount, the local authority must determine (including redetermine) that school’s budget share, excluding any amount to be allocated in respect of nursery classes or community early years provision, based on the minimum per pupil amount.

**Fact:** Year group values (FY 2026-27).

> £5,115; E is the key stage 3 year group value of £6,388; F is the key stage 4 year group value of £7,018

**Fact:** Minimum funding guarantee.

> 29.—(1) Except as provided for in this regulation and excluding any amount to be allocated in respect of nursery classes or community early years provision, in determining (including redetermining) budget shares for primary and secondary schools maintained by it (other than special schools, pupil referral units and nursery schools), a local authority must ensure that an amount equal to the guaranteed funding level is included, calculated in accordance with Schedule 3 (minimum funding guarantee).

**Fact:** The LA picks a number from 0.995 to 1.000, so the guarantee is -0.5% to 0% per pupil.

> minimum funding number” means a number determined by the local authority, between and including 0.995 and 1.000;

### A13. School and Early Years Finance (England) Regulations 2026 (SI 2026/37): exclusions and Secretary of State alternative arrangements
- Type: statute (secondary legislation, England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: regs 41, 43
- File: a-seyfr2026.txt

**Fact:** A permanently excluding school loses A x (B/52) + C.

> 41.—(1) Where a pupil is permanently excluded from a school maintained by a local authority (other than a special school, a pupil referral unit, or a place which the local authority has reserved for children with special educational needs) (“the excluding school”) the local authority must redetermine the excluding school’s budget share in accordance with paragraph (2). (2) The excluding school’s budget share must be reduced by A× (B/52) + C where— (a)A is the amount

**Fact:** Disapplications: the Secretary of State may authorise departures on LA application.

> 43.—(1) Subject to paragraph (2), on application by a local authority, the Secretary of State may authorise the local authority to— (a)disregard the limits referred to in paragraph 3 of Schedule 2 when deducting any expenditure referred to in regulation 9(4) (historic commitments);

Also in the saved text: reg 1(5)(c) pupil numbers; reg 9(5) growth and falling rolls; regs 15-26 permitted factors (16 deprivation, 17 lump sum, 18 low prior attainment, 19 EAL, 20 mobility, 21 London fringe, 22 sparsity, 23 rural premium, 25 split sites, 26 optional criteria); regs 31, 42, 44-46; Sch 2 Parts 1-8 (Parts 6-7 de-delegable items); Sch 3 (MFG calculation). Reg 2 revokes the 2024 amending regulations on 1 April 2026.

### A14. Schools Forums (England) Regulations 2012 (SI 2012/2261), as amended
- Type: statute (secondary legislation; extends England and Wales, applies to England)
- Issuer and date: Secretary of State for Education; 2012; latest amendment version 2026-02-11 (by SI 2026/37 reg 4); no known outstanding effects
- URL: https://www.legislation.gov.uk/uksi/2012/2261 (accessed 2026-12-23)
- Pinpoint: regs 4, 8
- File: a-sfr2012.txt

**Fact:** Schools and academy members are at least two thirds of the forum.

> (4) Schools members and Academies members must together comprise at least two thirds of the membership of the forum.

**Fact:** Forums meet at least four times a year, in public.

> must meet at least four times a year. [F14(1A) A meeting of the schools forum is not limited to a meeting of persons all of whom, or any of whom, are physically in the same place and includes meetings held through remote means.] (2) All meetings of the schools forum must be public meetings.

### A15. Schools forum powers and responsibilities
- Type: agency document
- Issuer and date: Department for Education; published March 2020 (older than the 2026 regulations; A20-A22 give current rules)
- URL: https://www.gov.uk/government/publications/schools-forums-operational-and-good-practice-guide-2015 (accessed 2026-12-23)
- Pinpoint: powers table
- File: a-forumpowers.txt

**Fact:** On moving up to 0.5% out of the schools block the LA proposes, the forum decides, DfE adjudicates.

> Movement of up to 0.5% from the schools block to other blocks Proposes Decides Adjudicates where schools forum does not agree LA proposal

## National funding formula, FY 2026-27

### A16. The national funding formulae for schools and high needs 2026 to 2027: totals and "soft" operation
- Type: agency document
- Issuer and date: Department for Education; December 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-for-schools-and-high-needs-from-2025 (accessed 2026-12-23)
- Pinpoint: paras 2, 3, 21, 22, 25, 26
- File: a-nffpolicy.txt

**Fact:** £50.9 billion (FY 2026-27, mainstream schools, England; includes rolled-in SBSG and NICs grants).

> £50.9 billion in 2026 to 2027. This includes funding that was allocated in 2025 to 2026 through the Schools Budget Support Grant (SBSG) and National Insurance Contributions (NICs) Grant, which has been “rolled in” to the schools NFF in 2026 to 2027 to help simplify the funding system.

**Fact:** The NFF does not set school budgets directly; 152 local formulae do. DfE pages read do not use the word "soft".

> responsibility for deciding local funding formulae rests with local authorities for mainstream schools in their area for 2026 to 2027. The funding levels that schools, both maintained schools and academies, receive will be decided by the respective local formulae.

**Fact:** Local factors must move at least 10% closer to NFF unless already mirroring (within 2.5%).

> In 2026 to 2027 local authorities must move their local formulae factor values at least a further 10% closer to the corresponding NFF values, compared to the previous year, except where their local formula is already ‘mirroring’ the NFF.

**Fact:** Local MFG must be between 0% and -0.5%.

> minimum funding guarantee in local formulae, which in 2026 to 2027 must be between 0% and -0.5%.

**Fact:** 0.5% transfer out of the block with forum approval; disapplication otherwise.

> transfer up to 0.5% of their total schools’ block allocations to other blocks of the Dedicated Schools Grant (DSG), with schools forum approval. A disapplication will continue to be required for transfers above 0.5%, or for any amount without schools forum approval.

### A17. The national funding formulae for schools and high needs 2026 to 2027: factors and unit values
- Type: agency document
- Issuer and date: Department for Education; December 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-for-schools-and-high-needs-from-2025 (accessed 2026-12-23)
- Pinpoint: paras 8-37, Table 3
- File: a-nffpolicy.txt

**Fact:** Protections.

> The minimum per pupil level guarantees a minimum amount of funding for every pupil. Any school whose formula allocation is below the minimum per pupil level attracts a top up to the minimum levels. • The funding floor protects schools from sudden drops in their funding, by ensuring that no school attracts less pupil-led per pupil funding compared to the previous year’s baseline.

**Fact:** Basic entitlement: every pupil; by age.

> 74.1% of the schools NFF is allocated through the basic entitlement, which every pupil attracts. The amount varies by age. In the 2026 to 2027 NFF pupils in Reception to Year 6 attract £4,064; pupils in Year 7 to Year 9 attract £5,686 and pupils in Years 10 and 11 attract £6,410.

**Fact:** Deprivation measures.

> The NFF allocates 11.0% of all its funding to deprived pupils. Pupil deprivation is based on three deprivation measures – current Free School Meal (FSM) eligibility, FSM eligibility at any time in the last 6 years (“FSM6”), and the level of deprivation in the postcode where the pupil lives, which is measured using the Income Deprivation Affecting Children Index (IDACI). Free School Meals

**Fact:** FSM.

> Schools attract £505 for all primary and secondary pupils who are recorded as eligible for free school meals (FSM)

**Fact:** FSM6.

> All pupils who are recorded as eligible for free school meals, or who have been at any point in the last six years, attract funding through the “FSM6” factor. Schools attract £1,210 for each primary pupil and £1,725 for each secondary pupil eligible for FSM6 funding.

**Fact:** IDACI bands and values.

> Proportion of LSOAs in each band 2.5% 5% 5% 5% 10% 10% 62.5% Primary unit value £700 £530 £500 £455 £290 £240 £0 Secondary unit value £970 £760 £710 £650 £460 £345 £0

**Fact:** Low prior attainment.

> Primary school pupils who have not achieved the expected level of development in the Early Years Foundation Stage Profile assessment (EYFSP) and secondary pupils who have not achieved the expected standard in Key Stage 2 at reading, writing or maths attract £1,200 and £1,825 respectively.

**Fact:** English as an additional language.

> The pupils eligible to attract funding through the NFF English as an additional language (EAL) factor are those recorded as having entered state education in England during the last three years, and whose first language is not English. 1.1% of the NFF is allocated through the EAL factor. 20. Schools attract £610 for all EAL-eligible primary pupils, and £1,630 for all EAL- eligible secondary pupils.

**Fact:** Mobility: who counts.

> Pupils are considered mobile if they have joined the school in the academic year at a non-standard time within the past three years.

**Fact:** Mobility: primary value.

> Schools attract £985 per eligible

**Fact:** Mobility: values and 6% threshold.

> primary pupil, and £1,415 per eligible secondary pupil above a threshold of 6% of the school’s pupil numbers (i.e., where more than 6% of a school’s pupil are classified as mobile).

**Fact:** Lump sum.

> Every school attracts a lump sum of £152,700 through the NFF irrespective of its size or phase.

**Fact:** Sparsity maxima.

> Primary schools qualifying for sparsity funding attract up to £58,600 and all other eligible schools up to £85,200.

**Fact:** Premises factors.

> four separate factors: rates, split sites, private finance initiative (PFI) and exceptional circumstances.

**Fact:** Split sites.

> The split sites factor targets extra funding to schools which operate across more than one site. Schools attract a £55,100 lump sum payment for each of their additional eligible sites – up to a maximum of three sites. 35. In addition, schools whose sites are separated by more than 100 meters attract split site distance funding. The distance funding varies depending on how far apart the sites are, up to a maximum of £27,600 for sites which are at least 500 meters away from the main site.

**Fact:** Area cost adjustment.

> The area cost adjustment (ACA) in the schools NFF reflects variations in labour market costs across the country by taking into account the general labour market trends and the particular salary variations in the teaching workforce. 38.

**Fact:** Factor spend and totals (FY 2026-27).

> Core total (excl. funding floor) £50,758 m Floor £162 m Primary floor funding £81 m Secondary floor funding £81 m Total £50,919 m

### A18. Schools block NFF 2026 to 2027: technical note
- Type: agency document
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: section 4; Annex B
- File: a-technote.txt

**Fact:** PUF and SUF are the units DfE uses to fund each LA.

> primary unit of funding (PUF) and secondary unit of funding (SUF) for 2026-27. These are final, actual units of funding for 2026-27 and will be used to allocate SB funding to LAs through the DSG

**Fact:** Funding floor baseline excludes premises.

> funding floor baseline is calculated based on its notional 2025-26 NFF funding excluding premises funding.

### A19. Area cost adjustment 2026-27: technical note
- Type: agency document
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 1-5
- File: a-acanote.txt

**Fact:** Two parts: a teacher pay element (four pay bands) and a general labour market element.

> The teacher pay element of the ACA is derived from the autumn 2024 School Workforce Census. 5. The methodology for the teacher pay ratio is designed to bring out the differences in pay ranges between the four regional pay bands (Inner London, Outer London, Fringe and Rest of England)

How the NFF becomes an LA's units (technical note s.4): DfE runs the NFF on every school in the LA, adds primary pupil-led and school-led results and divides by primary pupils (PUF); same for secondary (SUF). Premises are carried separately. Figures 22-23 of the saved text set this out.

### A20. Growth and falling rolls fund guidance 2026 to 2027
- Type: agency document
- Issuer and date: Department for Education; updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: s.2.1
- File: a-growth.txt

**Fact:** Growth allocations use the October 2025 census and appear only in the DSG.

> Growth funding is allocated through the national funding formula (NFF) within each local authority’s school block. Unlike the other factors in the NFF, a provisional growth allocation is not published. This is because growth funding is based on the latest pupil data, recorded in the October 2025 census, which is not available at the publication of the provisional NFF.

## Dedicated schools grant, FY 2026-27

### A21. DSG: technical note 2026 to 2027
- Type: agency document
- Issuer and date: Department for Education; first published 2025-12-17; note updated 2026-07-06 (early years)
- URL: https://www.gov.uk/government/publications/dedicated-schools-grant-dsg-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: ss.2-4
- File: a-dsg-tech.txt

**Fact:** Rounding.

> Each unit of funding is rounded to the nearest penny. Final DSG allocations are rounded up to the nearest £1. Pupil numbers are rounded to 2 decimal points.

**Fact:** Payment.

> We will pay the grant to local authorities in 13 instalments on the dates set out in section 13. Payments are based on the total DSG allocation notified in December 2025 minus recoupment for academies and deductions for high needs places.

**Fact:** Schools block arithmetic.

> The PUFs for each local authority are multiplied by: the number of pupils in reception to year group 6 from the October 2025 school census plus pupils aged 4 to 10 not assigned to a year group from the October 2025 school census The SUFs

### A22. DSG: conditions of grant 2026 to 2027
- Type: agency document
- Issuer and date: Department for Education; updated 2026-03-27
- URL: https://www.gov.uk/government/publications/dedicated-schools-grant-dsg-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: terms 1, 3.5
- File: a-dsg-cog.txt

**Fact:** Ring-fenced; only for the schools budget.

> We will pay the grant as a ring-fenced specific grant, and it must be used in support of the schools budget as defined in the School and Early Years Finance (England) Regulations 2026. It can be used for no other purpose.

**Fact:** 0.5% transfer needs forum consent after consulting schools.

> 0.5% of money designated as schools block to other items with the consent of the schools forum. Local authorities must consult with all local maintained schools and academies if they propose to allocate schools block money to other items. The schools forum must take into account the outcome of that consultation before deciding whether to give their consent.

### A23. DSG 2026 to 2027 publication page: update history
- Type: agency document
- Issuer and date: Department for Education; latest entry 2026-12-09
- URL: https://www.gov.uk/government/publications/dedicated-schools-grant-dsg-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: change history
- File: a-dsg-page.txt

**Fact:** Latest allocation update: 25 November 2026, on the sign-in style funding service, which returned HTTP 503 and was not retrieved.

> 2026-11-25 We have updated the DSG allocations on Manage your education and skills funding (MYESF) to reflect in-year recoupment, high needs deductions and early years block updates.

Four blocks: schools, central school services, high needs, early years. National 2026-27 figures: schools NFF £50.9 billion (A16); high needs £12.2bn, of which £12.0bn to LAs, and ongoing central services £379m (nffpolicy text). Early years block: not gathered (outside this part). Schools block baseline in the 2027-28 LA workbook (tab2728.ods, Schools_Block row 12, England): E12 = £49,554,656,492 excluding growth and premises; F12 = £778,258,973 premises; D12 = 7,426,437 pupils (FY 2026-27, before recoupment).

## Local formula process

### A24. Schools operational guide 2026 to 2027
- Type: agency document
- Issuer and date: Department for Education; 2026-27 edition, page updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: ss.6, 7, 30, 36
- File: a-opguide.txt

**Fact:** The forum does not decide the formula.

> The schools forum does not decide on the formula.

**Fact:** Timetable: disapplications by 17 November 2025, proforma (APT) by 22 January 2026, budgets by end February 2026.

> 17 November 2025. This is necessary to provide timely answers via email to ensure local authorities can submit their APT by 22 January 2026, set their local funding formulae for 2026 to 2027 and issue compliant maintained school budgets by the end of February 2026.

### A25. Schools block funding formulae 2026 to 2027
- Type: agency document
- Issuer and date: Department for Education; 2026-05-11
- URL: https://www.gov.uk/government/publications/schools-block-funding-formulae-2026-to-2027/schools-block-funding-formulae-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: summary
- File: a-formulae.txt

**Fact:** How close local formulae are to the NFF (152 LAs).

> 132 have set all of their factor values in their local formulae within 2.5% of NFF values

**Fact:** 20 do not mirror.

> 20 local authorities are not mirroring the NFF, meaning that not all of their factors are within 2.5% of the NFF factor values.

### A26. The notional SEN budget for mainstream schools 2026 to 2027
- Type: agency document
- Issuer and date: Department for Education; 2026-27
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: introduction
- File: a-sen.txt

**Fact:** Notional SEN budget is part of the ordinary budget share or GAG, not a separate grant.

> notional SEN budget is not a budget that is separate from a school’s overall budget. It is an identified amount within a maintained school’s delegated budget share or an academy’s general annual grant.

## Academies

### A27. Academy general annual grant allocation guide 2026 to 2027 academic year
- Type: agency document
- Issuer and date: Department for Education; 2026-02-06
- URL: https://www.gov.uk/government/publications/academies-general-annual-grant-allocation-guides-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: introduction; school budget share
- File: a-gag.txt

**Fact:** AY 2026-27.

> This operational guide helps you understand how the Department for Education (DfE) has calculated your 2026 to 2027 academic year funding.

**Fact:** The school budget share uses factors applied to academy pupil data (see Conflicts).

> We apply these to your academy pupil numbers and their associated characteristics. An explanation of the SBS tab follows. Factor Factors are now set by the National funding formula tables for schools and high needs: 2026 to 2027.

### A28. Academies and dedicated schools grant 2026 to 2027: calculation of recoupment
- Type: agency document
- Issuer and date: Department for Education; 2026-02-27
- URL: https://www.gov.uk/government/publications/academies-and-dedicated-schools-grant-recoupment (accessed 2026-12-23)
- Pinpoint: introduction
- File: a-recoup.txt

**Fact:** Recoupment is DfE taking academies' shares back out of the LA's schools block (FY).

> This guide explains how we, the Department for Education (DfE), calculate dedicated schools grant (DSG) schools block recoupment for the 2026 to 2027 financial year.

### A29. Model funding agreement (mainstream academy trusts)
- Type: agency document (contract model; a signed agreement may differ)
- Issuer and date: Department for Education; model; undated file
- URL: https://www.gov.uk/government/publications/academy-and-free-school-funding-agreements (accessed 2026-12-23)
- Pinpoint: definitions; General Annual Grant (GAG) headings
- File: a-mfa.txt

**Fact:** Academy financial year.

> Academy Financial Year” means the year from 1 September to 31 August, or a different period notified in writing by the Secretary of State.

**Fact:** GAG includes equivalence with a similar maintained school.

> equivalent to that which would be received by a maintained school with similar characteristics, determined by the Secretary of State and taking account of the number of pupils at the Academy;

### A30. Academy Trust Handbook 2026
- Type: agency document (terms binding on trusts through funding agreements)
- Issuer and date: Department for Education; effective 2026-10-01
- URL: https://www.gov.uk/government/publications/academy-trust-handbook/academy-trust-handbook-2026-effective-from-1-october-2026 (accessed 2026-12-23)
- Pinpoint: section on GAG pooling, paras 5.29-5.31
- File: a-ath.txt

**Fact:** GAG pooling across a trust's academies (see text for conditions; PFI money excluded).

> Pooling by trusts with multiple academies | No limits (except PFI) if trust eligible

### A35. Academies revenue funding allocations
- Type: agency document
- Issuer and date: Department for Education; updated 2026-12-11
- URL: https://www.gov.uk/guidance/academies-revenue-funding-allocations (accessed 2026-12-23)
- Pinpoint: General annual grant
- File: a-acad-alloc.txt

**Fact:** GAG is paid in 12 instalments under the funding agreement.

> 12 equal instalments in accordance with the terms set out in the academy’s funding agreement.

## High needs, early years, post-16, private (boundary)

High needs has its own DSG block; the high needs NFF was suspended for 2026-27 (nffpolicy text). Schools meet SEN costs up to £6,000 per pupil from their share (A11, A26). Early years, post-16 and private school funding were not gathered in this part.

## What to watch (FY 2027-28; not in force for 2026-27)

### A31. The national funding formulae for schools and high needs, 2027 to 2028
- Type: agency document
- Issuer and date: Department for Education; November 2026 (2026-11-19)
- URL: https://www.gov.uk/government/publications/national-funding-formula-for-schools-and-high-needs-2027-to-2028 (accessed 2026-12-23)
- Pinpoint: paras 2-4, 1.3-1.16, 23-28
- File: a-policy2728.txt

**Fact:** Total.

> Provisional funding for mainstream schools through the schools NFF will total £50.6 billion in 2027 to 2028.

**Fact:** 3.89% per pupil.

> uplifts have been applied to all factor values in the schools NFF, and schools funding has increased by 3.89% per pupil.

**Fact:** Still local formulae, not direct.

> The responsibility for deciding local funding formulae rests with local authorities for mainstream schools in their area for 2027 to 2028.

**Fact:** Teachers' pension rate cut taken out.

> From April 2027, employer contribution rates for the TPS will decrease from 28.6% to 17.6%.

**Fact:** Uplifts.

> The lump sum and sparsity factor values have increased by 5%.

**Fact:** New minimum per pupil levels.

> A 1.5% uplift has been applied to the minimum per pupil funding levels. As a result, all primary schools will attract at least £5,050 per pupil, and all secondary schools with year-groups 7-11 at least £6,540 per pupil.

**Fact:** Floor rises to 1%.

> We are increasing the level of the floor in 2027 to 2028 NFF, setting it at 1%.

**Fact:** MFG range 0.5% to 1%.

> which in 2027 to 2028 must be between 0.5% and 1%.

**Fact:** High needs formula dropped.

> we have discontinued use of the high needs NFF, which was previously used to calculate local authorities’ high needs allocations.

### A32. Every child achieving and thriving (schools white paper)
- Type: agency document (policy statement, not law)
- Issuer and date: Department for Education; 2026-02-23, corrected 2026-04-27
- URL: https://www.gov.uk/government/publications/every-child-achieving-and-thriving (accessed 2026-12-23)
- Pinpoint: chapter on funding
- File: a-ecat.txt

**Fact:** Commitment to a direct NFF; no date in the sentence quoted.

> We will move to a direct national funding formula for schools – which will mean that every mainstream school’s funding is determined by the same, national, formula.

### A33. Implementing the direct national funding formula: government consultation response
- Type: agency document
- Issuer and date: Department for Education (previous government); April 2023
- URL: https://www.gov.uk/government/consultations/implementing-the-direct-national-funding-formula (accessed 2026-12-23)
- Pinpoint: Introduction
- File: a-direct2023.txt

**Fact:** A direct NFF would need new primary legislation replacing SSFA 1998.

> It will also ultimately require a new legislative framework, replacing the 1998 School Standards and Framework Act which sets out that education funding is delegated to local authorities. The government will bring the necessary legislation forward in a future parliamentary session.

2027-28 LA unit values and allocations: DSG 2027-28 allocations workbook (https://assets.publishing.service.gov.uk/media/6b2160a7fb80a545f4290e5f/Dedicated_schools_grant_2027_to_2028_financial_year_allocations.xlsx, 2026-12-16), sheet Schools_block_and_CSSB row 5 (England): PUF £5,963.81 (C5), SUF £7,705.62 (D5); sheet Allocations_summary row 5: schools block £50,042,419,911 (C5), total DSG £62,573,800,206 (F5) before recoupment.

## Worked check: Derbyshire (LA 830), schools block FY 2026-27

Script: research/united-kingdom/dl/a/rebuild.py (run `python3 -I rebuild.py`). Files are in dl/a/: nfftab.ods (NFF summary table), pupiltool.xlsx (DSG pupil number tool, Nov 2026), growthvals.xlsx (growth and falling rolls values), tab2728.ods (2027-28 LA workbook, holds the 2026-27 DSG baseline), proforma.xlsx (local formula data), impact.ods (school-level notional NFF). Output:

```
INPUTS
  Primary unit of funding, unrounded           6132.69562079982         NFF summary table 2026-27 (nfftab.ods) | 2026-27_Allocations | D11
  Secondary unit of funding, unrounded         7452.59933820945         NFF summary table 2026-27 (nfftab.ods) | 2026-27_Allocations | E11
  Premises factors 2026-27                     10600682.0966788         NFF summary table 2026-27 (nfftab.ods) | 2026-27_Allocations | H11
  Primary pupils, Oct 2025                     55553.0                  pupiltool.xlsx | Source data | C38
  Secondary pupils, Oct 2025                   40889.0                  pupiltool.xlsx | Source data | D38
  Growth and falling rolls allocation          1306770.0                growthvals.xlsx | Growth_and_Falling_Rolls_Factor | P97

1. CORE 2026-27 schools block (DSG technical note s.4.1; units to the penny, allocations up to the pound)
  6132.7 x 55553 + 7452.6 x 40889 = 645,419,244.50; each phase rounded up to the pound: 340,689,884 + 304,729,362 = 645,419,246
  published core                               645419246.0              tab2728.ods | Schools_Block | E14
  published premises                           10600683.0               tab2728.ods | Schools_Block | F14
  calculated core 645,419,246 published 645,419,246 gap 0
  premises rounded up 10,600,683 published 10,600,683 gap 0
  same rule, all authorities found in all three files: 150 match to the pound, 0 do not

2. FULL schools block before recoupment and NNDR deduction
  core 645,419,246 + premises 10,600,682.10 + growth/falling rolls 1,306,770 = 657,326,699
  no published 2026-27 total was retrieved (DfE service returned HTTP 503), so this line is not checked

3. PROVISIONAL (Nov 2025, 2024 census) figure: PUF x pupils + SUF x pupils + premises
  published provisional schools block          664232399.610748         NFF summary table 2026-27 (nfftab.ods) | 2026-27_Allocations | I11
  calculated 664,232,399.61 published 664,232,399.61 gap -0.00

4. LOCAL formula total (what Derbyshire put in its proforma) against item 2
  local formula total incl. growth and falling rolls 657326525.5474132        proforma.xlsx | Final_data_2026_to_2027 | HO35
  growth fund                                  542100.0                 proforma.xlsx | Final_data_2026_to_2027 | HL35
  falling rolls fund                           283780.0                 proforma.xlsx | Final_data_2026_to_2027 | HM35
  notional NNDR                                6671375.710399997        proforma.xlsx | Final_data_2026_to_2027 | HT35
  minimum funding guarantee                    273505.3554045412        proforma.xlsx | Final_data_2026_to_2027 | GV35
  item 2 minus proforma total: 173.45

5. ONE SCHOOL: Walton Holymoorside Primary, notional NFF 2026-27
  pupils (2025-26 count)                       339.0                    impact.ods | NFF_all_schools | L473
  published notional NFF total                 1733985.0                impact.ods | NFF_all_schools | M473
  minimum per pupil 5,115 x 339 = 1,733,985 published 1,733,985 gap 0

6. DERBYSHIRE LOCAL FORMULA, factor by factor (proforma.xlsx | Final_data_2026_to_2027 | row 35): published unit value x published eligible pupils
  Basic primary                  calculated   224,290,518.75  published   J   224,290,518.75  gap 0.00
  Basic KS3                      calculated   139,117,440.00  published   O   139,117,440.00  gap 0.00
  Basic KS4                      calculated   103,424,885.00  published   T   103,424,885.00  gap 0.00
  FSM                            calculated    14,911,765.90  published  AB    14,911,765.90  gap 0.00
  FSM6                           calculated    43,593,288.46  published  AI    43,593,288.46  gap 0.00
  IDACI band F                   calculated     2,345,944.13  published  AP     2,345,944.13  gap 0.00
  IDACI band E                   calculated     4,013,729.39  published  AW     4,013,729.39  gap 0.00
  IDACI band D                   calculated     2,296,323.74  published  BD     2,296,323.74  gap 0.00
  IDACI band C                   calculated     2,993,195.97  published  BK     2,993,195.97  gap 0.00
  IDACI band B                   calculated     2,989,796.29  published  BR     2,989,796.29  gap 0.00
  IDACI band A                   calculated       999,970.37  published  BY       999,970.37  gap 0.00
  EAL primary                    calculated     1,199,895.65  published  CG     1,199,895.65  gap 0.00
  EAL secondary                  calculated       595,738.83  published  CL       595,738.83  gap 0.00
  Mobility                       calculated       364,027.35  published  CS       364,027.35  gap 0.00
  Low prior attainment primary   calculated    21,840,278.56  published  DA    21,840,278.56  gap 0.00
  Low prior attainment secondary calculated    16,935,866.49  published  DO    16,935,866.49  gap 0.00
  taken as published totals (school-level inputs not in the file):
    lump sum                      DU    60,436,792.25
    sparsity                      EC     3,004,419.50
    split sites                   FB       472,459.91
    rates                         FE     6,616,872.28
    PFI                           FH     3,262,152.05
    exceptional circumstances 3   FU        70,679.52
    minimum per pupil top-up      GP       451,099.82
    minimum funding guarantee     HB       273,505.36
  sum of factors 656,500,645.55  published HE 656,500,645.55  gap 0.00
  + growth fund HL 542,100 + falling rolls fund HM 283,780 = 657,326,525.55  published HO 657,326,525.55
  - notional NNDR HT 6,671,375.71 = 650,655,149.84  published HU 650,655,149.84

7. THE 173.45 POUNDS: DSG block against what the LA allocated
  DSG growth and falling rolls 1,306,770 (growthvals: growth J 1,022,990, falling O 283,780); LA funds HL 542,100, HM 283,780
  block 657,326,699 - allocated HO 657,326,525.55 = 173.45, not allocated in the proforma (0.00002639% of the block)

8. A SCHOOL NOT ON THE MINIMUM OR THE FLOOR: Abercrombie Primary School, notional NFF 2026-27
  pupils (2025-26)                             213.0                    impact.ods | NFF_all_schools | L100
  published notional NFF total                 1301561.87219058         impact.ods | NFF_all_schools | M100
  area cost adjustment (Derbyshire)            1.0                      growthvals.xlsx | Growth_and_Falling_Rolls_Factor | E97
  basic 213 x 4,064 x ACA = 865,632.00; lump sum 152,700 x ACA = 152,700.00
  calculable 1,018,332.00  published 1,301,561.87  gap 283,229.87
  per pupil 6,110.62 vs minimum 5,115; change on baseline per pupil 2.61% vs floor 0%
  missing inputs: pupils eligible for FSM, FSM6, each IDACI band, low prior attainment, EAL, mobility; sparsity distance; premises amounts

all assertions passed
```

Reading it: core and premises reproduce the published figures to the pound. The rule that does it is units rounded to the penny, then each phase rounded up to £1 (my inference from the data; the technical note says only "Final DSG allocations are rounded up"); it matched 150 authorities. The full 2026-27 total (£657,326,699) is calculated only: it is before NNDR deduction and academy recoupment, and no published total was retrieved. The £173.45: Derbyshire's formula total plus its growth and falling rolls funds is £173.45 under the calculated block. Its growth fund (£542,100) is smaller than the DSG growth allocation (£1,022,990), so its formula factors must take up the difference (also my inference). Reading the £173.45 as money left unallocated is my inference; no DfE text read says so. The school line reproduces only the minimum-per-pupil case; other schools cannot be rebuilt: section 8 shows the named missing inputs. DfE points local authorities to its COLLECT system for them. Section 6 instead checks Derbyshire's local formula factor by factor at authority level:

### A34. Schools NFF 2026-27: guidance on notional allocations
- Type: agency document
- Issuer and date: Department for Education; 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: data notes
- File: a-notional-guide.txt

**Fact:** No school-level inputs published.

> We have not published pupil characteristics data and the underlying NFF calculations for individual schools

## Second pass: further quotes (England, 2026-27)

### A36. Schools operational guide 2026 to 2027: allowable factors
- Type: agency document (England)
- Issuer and date: Department for Education; updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: s.8.1
- File: a-opguide.txt

**Fact:** There are 15 allowable factors; which are compulsory.

> There are 15 allowable funding factors in 2026 to 2027; most are compulsory for all local authorities: Compulsory basic entitlement free school meals (FSM) free school meals Ever6 (FSM6) income deprivation affecting children index (IDACI) minimum level of per-pupil funding for primary and secondary schools low prior attainment (LPA) English as an additional language (EAL) pupil mobility sparsity lump sum London fringe – compulsory for the eligible authorities split sites

**Fact:** Optional factors (exceptional circumstances need DfE agreement).

> Optional rates PFI factor for schools with PFI contracts exceptional circumstances (with our agreement)

### A37. Schools operational guide 2026 to 2027: consultation and disapplication
- Type: agency document (England)
- Issuer and date: Department for Education; updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: ss.6-7
- File: a-opguide.txt

**Fact:** Consultation with all maintained schools, academies and the forum; show the effect on individual schools.

> Local authorities must engage in open and transparent consultation with all maintained schools and academies in their area, as well as with their schools forums, about any proposed changes to their local funding formulae, including the principles adopted and any transfer of funds between blocks. Any consultation should include a demonstration of the effect of modelling such changes on individual maintained schools and academies.

**Fact:** The LA decides.

> The local authority is responsible for making the final decisions on their formula; each local authority’s process should ensure that there is sufficient time to gain political approval before the authority proforma tool (APT) deadline in January 2026.

**Fact:** What a disapplication is.

> We recognise situations will arise where local authorities have unusual circumstances where particular provisions of the regulations or conditions of grant are not appropriate. Where this occurs, local authorities can make what are known as disapplication requests to the Secretary of State.

### A38. Schools operational guide 2026 to 2027: capping and scaling gains
- Type: agency document (England)
- Issuer and date: Department for Education; updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: s.21
- File: a-opguide.txt

**Fact:** Gains may be capped or scaled locally (the NFF has no cap).

> Local authorities can continue to choose to cap any gains schools receive through the 2026 to 2027 local formula, unlike the NFF where no gains cap is applied. Capping and scaling must be applied on the same basis to all schools.

**Fact:** Limits on capping.

> Capping and scaling cannot take a school below the MPPLs. Should local authorities elect to apply a gains cap in 2026 to 2027, the cap must be set at least as high as the MFG threshold.

### A39. Schools operational guide 2026 to 2027: transfers out of and into the schools block
- Type: agency document (England)
- Issuer and date: Department for Education; updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: ss.30-31
- File: a-opguide.txt

**Fact:** 0.5% with forum approval; otherwise the Secretary of State.

> Local authorities can transfer up to and including 0.5% of the schools block into another block, with schools forum approval. For a transfer exceeding 0.5%, or without schools forum approval, a disapplication request must be submitted to the Secretary of State.

**Fact:** When a disapplication is required.

> the local authority wishes to transfer more than 0.5% of the schools block in total the schools forum has turned down a proposal from the local authority to transfer any amount of funding out of the schools block, but the local authority wishes to proceed with the transfer

**Fact:** Transfers from CSSB or high needs have no limit.

> Transfers from the CSSB or high needs block to any other block are not subject to any limit and can be made in consultation with the schools forum.

### A40. Schools operational guide 2026 to 2027: de-delegation
- Type: agency document (England)
- Issuer and date: Department for Education; updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: s.36
- File: a-opguide.txt

**Fact:** Maintained schools only; academies keep their share.

> De-delegated services are for maintained schools only. Funding for de-delegated services must be allocated through the local funding formula but can be passed back, or de-delegated, for maintained mainstream primary and secondary schools with schools forum approval.

**Fact:** Not special, nursery or PRUs.

> De-delegation does not apply to special schools, nursery schools, or PRUs.

**Fact:** Who votes: maintained primary and secondary members, separately.

> Schools forum members for primary maintained schools and secondary maintained schools must as set out in The Schools Forums (England) Regulations 2012 decide separately for each phase whether the service should be provided centrally; the decision will apply to all maintained mainstream schools in that phase.

**Fact:** Services that may be de-delegated (start of list).

> The services which may be de-delegated are: contingencies (including schools in financial difficulties and deficits of closing schools) behaviour support services support to underperforming ethnic groups and bilingual learners free school meals eligibility insurance RPA museum and library services

**Fact:** Academies.

> Academies will continue to receive a share of funding for these services in their delegated budget.

### A41. Schools operational guide 2026 to 2027: central school services, education functions, maintained school services
- Type: agency document (England)
- Issuer and date: Department for Education; updated 2026-09-30
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: ss.34-35
- File: a-opguide.txt

**Fact:** What the CSSB funds.

> The CSSB continues to provide funding for local authorities to carry out central functions on behalf of maintained schools and academies, comprising 2 distinct elements: ongoing responsibilities historic commitments

**Fact:** Historic commitments reduced 20% on the 2025-26 baseline.

> In 2026 to 2027, for those local authorities that receive it, historic commitments funding has been reduced by 20% compared to 2025 to 2026.

**Fact:** Forum or Secretary of State approval for historic commitments.

> Local authorities are required to have schools forum or Secretary of State approval for expenditure on historic commitments and they may not spend more on these commitments than they did in the previous year unless this is authorised by the Secretary of State.

**Fact:** Maintained-school services charged to budget shares with maintained members' agreement.

> Local authorities can fund some services relating to maintained schools only from maintained school budget shares, with the agreement of maintained school members of the schools forum.

### A42. SI 2026/37: central expenditure limits and deficits
- Type: statute (secondary legislation, applies to England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: reg 9(2)-(9)
- File: a-seyfr2026.txt

**Fact:** reg 9(2): de-delegable items are not central deductions up front.

> (2) Under paragraph (1), a local authority— (a)must not deduct from its schools budget such of the classes or description of planned expenditure set out in Part 6 of Schedule 2 (items that may be removed from maintained schools’ budget shares – primary and secondary schools); and (b)may only deduct from its schools budget such of the classes or descriptions of planned expenditure set out in Part 7 of Schedule 2 (items that may be removed from maintained schools’ budget shares – primary, secondary and special schools and pupil referral units) if that deduction is to be made under paragraph (15).

**Fact:** reg 9(3)-(4): historic commitments only from pre-April 2013 decisions and capped.

> (3) Expenditure referred to in paragraphs 1 and 2 of Part 1 of Schedule 2 (historic commitments) may only be deducted by the local authority where the expenditure is to be incurred as a result of decisions taken before 1st April 2013 which commit the local authority to incur expenditure in the funding period. (4) In deducting the expenditure referred to in Part 1 of Schedule 2, a local authority must not exceed the limits referred to in paragraph 3 of Schedule 2, unless it is authorised to do so under regulation 43(1)(a) (authorisation by the Secretary of State to disregard limits relating to expenditure in respect of historic commitments).

**Fact:** reg 9(5)-(6): growth and falling rolls criteria need forum or Secretary of State authorisation; £1,570 per extra-class pupil.

> (5) A local authority must not deduct the expenditure referred to in paragraphs 4 to 6 of Schedule 2 (growth fund, falling rolls and new schools) unless the criteria for determining the expenditure have been authorised by its schools forum under regulation 13(1), or by the Secretary of State under regulation 13(3). (6) Where a local authority agrees with a maintained school (other than a special school, pupil referral unit or nursery school) or an Academy school (other than a special Academy) in its area to provide an extra class to meet a need due to significant growth in pupil numbers in its area, the criteria referred to in paragraph (5) must include provision such that the amount allocated to that school is at least £1,570 in respect of each pupil to be accommodated in the extra class, multiplied by the ACA applying in relation to the area in which the school is situated.

**Fact:** reg 9(7): forum or Secretary of State authorisation for Schedule 2 deductions.

> (7) Except as provided for in paragraphs (8), (15) and (16), a local authority must obtain authorisation from its schools forum under regulation 13(1), or from the Secretary of State under regulation 13(3), before deducting the expenditure referred to in Schedule 2.

**Fact:** reg 9(9): schools budget deficit: deduct all, part, or carry it all forward.

> (9) Where a local authority has expenditure falling within Part 8 of Schedule 2, it must— (a)deduct all of that expenditure from its schools budget; (b)deduct such part of that expenditure as it may determine and carry forward the remaining part to the next funding period; or (c)carry forward all of that expenditure to the next funding period.

### A43. SI 2026/37: budget shares, notice, de-delegation and approvals
- Type: statute (secondary legislation, applies to England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: regs 12(5)-(6), 12(10), 13
- File: a-seyfr2026.txt

**Fact:** reg 12(5): removal of Sch 2 Part 6 items (de-delegation), by phase.

> (5) After the local authority has made a determination under paragraph (1) but before giving notice under paragraph (10), it may apply to its schools forum under regulation 13(1), or to the Secretary of State under regulation 13(2), for authorisation to redetermine schools’ budget shares by removing any of the expenditure referred to in Part 6 of Schedule 2 from the budget shares of— (a)all primary schools other than nursery schools; (b)all secondary schools; or (c)all primary schools other than nursery schools and all secondary schools, where the expenditure is instead to be treated as if it were part of central expenditure.

**Fact:** reg 12(10): notice to governing bodies by 31 March 2026.

> (10) Not later than 31st March 2026, a local authority must give notice of— (a)each budget share or amount determined under paragraphs (1), (4) and (9)

**Fact:** reg 13(1)-(3): the forum may authorise; if it does not, the Secretary of State may.

> 13.—(1) On the application of a local authority, its schools forum may authorise— (a)the criteria for determining expenditure referred to in paragraphs 4 to 6 of Schedule 2, in accordance with regulation 9(5); (b)the reduction during the funding period of any amount of expenditure deducted in accordance with regulation 9(5); (c)the making of deductions from the local authority’s schools budget of expenditure in accordance with regulation 9(7); (d)the redetermination of schools’ budget shares by removal of any of the expenditure referred to in Part 6 of Schedule 2 from schools’ budget shares where it is instead to be treated by the local authority as if it were part of central expenditure, in accordance with regulation 12(5); (e)the redetermination of schools’ budget shares by removal of any of the expenditure referred to in Part 7 of Schedule 2 from schools’ budget shares where it is instead to be treated by the local authority as if it were part of central expenditure, in accordance with regulation 12(6); and (f)the use of alternative criteria referred to in regulation 22(13) and (14) for the purpose of calculating funding in respect of sparsity. (2) Where— (a)a schools forum does not authorise any of the matters referred to in paragraph (1); or (b)a local authority is not required to establish a schools forum for its area, the local authority may apply to the Secretary of State for such authorisation. (3) On the application of a local authority under paragraph (2), the Secretary of State may authorise the matters referred to in paragraph (1).

### A44. SI 2026/37: optional criteria, gains limits, the 10% rule
- Type: statute (secondary legislation, applies to England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: regs 26, 27
- File: a-seyfr2026.txt

**Fact:** reg 26(1): MPPL compulsory; rates and PFI optional.

> 26.—(1) In order to determine the budget shares for schools maintained by it (other than special schools, pupil referral units and nursery schools), excluding any amount to be allocated in respect of nursery classes or community early years provision in those schools, a local authority— (a)must comply with the requirements for minimum per pupil funding, set out in regulation 28; and (b)may take into account in its formula either or both of the criteria specified in paragraph (3).

**Fact:** reg 26(3): rates and PFI.

> (3) In determining a formula under this regulation, a local authority may also take into account— (a)non-domestic rates payable in respect of the premises of each school; (b)payments in relation to a private finance initiative, which may be determined on the basis of actual or estimated cost.

**Fact:** reg 26(4): the LA may cap or scale gains.

> (4) Subject to paragraphs (6) and (7), where a school would otherwise receive a greater amount of redetermined adjusted budget share per pupil than it did in the previous funding period, the local authority may do one or both of the following— (a)determine a percentage beyond which the per pupil amount of redetermined adjusted budget may not increase; (b)determine a percentage by which the amount that the per pupil redetermined adjusted budget share would otherwise increase by will be reduced.

**Fact:** reg 27(2)-(4): move 10% closer, or be within 2.5% of NFF.

> (2) The local authority must set D so that— (a)F is equal to or smaller than (C x 0.9); or (b)D is— (i)equal to or greater than (E x 0.975); and (ii)equal to or smaller than (E x 1.025). (3) If A is smaller than B, the local authority must set D to be equal to, or smaller than E x 1.025. (4) If A is greater than B, the local authority must set D to be equal to, or greater than E x 0.975.

### A45. SI 2026/37: exceptions the Secretary of State may permit
- Type: statute (secondary legislation, applies to England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: reg 43(1)
- File: a-seyfr2026.txt

**Fact:** Includes additional premises factors and departures from limits; full list in the saved text.

> (d)include additional factors or criteria in its formula decided under regulation 11(1) (formula for determining budget shares) where the nature of a school’s premises exceptionally gives rise to significant additional cost;

### A46. SI 2026/37: minimum funding guarantee calculation
- Type: statute (secondary legislation, applies to England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: Sch 3 paras 1-2
- File: a-seyfr2026.txt

**Fact:** Pupil dates.

> (b)the “relevant number” of pupils for the previous funding period is the number of pupils at the school on 3rd October 2024; (c)the “relevant number” of pupils for the funding period is the number of pupils at the school on 2nd October 2025;

**Fact:** Schedule 3 para 2: the guarantee.

> Where (A/B) is less than (C/D) then the guaranteed funding level is (C/D) x B where—E+W A is the redetermined adjusted budget share, calculated by the local authority, for the funding period; B is the relevant number of pupils in the funding period; C is the redetermined adjusted budget share for the previous funding period multiplied by the minimum funding number; and D is the relevant number of pupils in the previous funding period.

**Fact:** Excluded from the calculation (first items; further items (dd)-(nn) include lump sums, sparsity, split sites, rates, PFI).

> (i)exclude— (aa)any amount allocated under regulation 14(2) (places reserved for children with special educational needs) of the 2025 Regulations; (bb)any amount included under regulation 29 (sixth form funding) of the 2025 Regulations; (cc)any amount included under regulation 41 (correction of errors and changes in non-domestic rates) of the 2025 Regulations;

### A47. SI 2026/37: what schemes must cover
- Type: statute (secondary legislation, applies to England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: Sch 4 para 1
- File: a-seyfr2026.txt

**Fact:** Schemes must deal with carry-forward of surpluses and deficits.

> 1. The carrying forward from one funding period to another of surpluses and deficits arising in relation to schools’ budget shares.

### A48. SI 2026/37: de-delegable items and deficit
- Type: statute (secondary legislation, applies to England)
- Issuer and date: Secretary of State for Education; made 2026-01-16; in force 2026-02-11
- URL: https://www.legislation.gov.uk/uksi/2026/37 (accessed 2026-12-23)
- Pinpoint: Sch 2 Parts 6 and 8
- File: a-seyfr2026.txt

**Fact:** Part 6 heading.

> Items that may be removed from maintained schools’ budget shares – primary and secondary schools

**Fact:** Contingency and licences.

> Expenditure on licence fees or subscriptions paid on behalf of schools.E+W Commencement Information I113Sch. 2 para. 50 in force at 11.2.2026, see reg. 1(2) 51. Expenditure on the schools specific contingency.

**Fact:** Part 8.

> Expenditure in relation to any deficit in respect of the local authority’s schools budget from a previous funding period.

## National funding formula detail (FY 2026-27)

### A49. Schools block NFF 2026 to 2027 technical note: pupil counts and census dates
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 3.2-3.14
- File: a-technote.txt

**Fact:** LA allocations use 2025-26 APT data (October 2024 census); the DSG later uses October 2025 (A21).

> APT data is based on October 2024 school census data. Any adjustment that an LA made to census data in the APT overrides the relevant school census data item and is used for the LA-level NFF.

**Fact:** Additional needs: eligible proportion applied to pupil count.

> The additional needs factors allocate funding to schools based on the number of pupils who have particular characteristics. For each factor, schools attract a unit of funding per eligible pupil. The number of eligible pupils is worked out by identifying (from APT data) the proportion of pupils in the school who are eligible for each factor, and then applying this proportion to the APT-adjusted pupil count.

### A50. Schools block NFF 2026 to 2027 technical note: sparsity tests and taper
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 3.36-3.48
- File: a-technote.txt

**Fact:** Distance test.

> Remoteness is defined by a school’s sparsity distance. To calculate the sparsity distance, we take all the pupils for whom it is the nearest compatible school9 and find the average road distance from these pupils’ home postcode to their second nearest compatible school.

**Fact:** Both tests.

> A school is eligible for sparsity funding if: a. The sparsity distance is above the tapered distance threshold set out in Figure 14, and

**Fact:** Distance thresholds.

> Primary, middle, and all-through schools 2 miles 1.6 miles Secondary schools 3 miles 2.4 miles

**Fact:** Year group size thresholds (main, tapered).

> Primary 10.70 21.40 Secondary 60.00 120.00 Middle 34.60 69.20 All-through 31.25 62.50

**Fact:** Taper.

> Schools which are both equal to or above the main distance threshold and equal to or below the main year group threshold attract the maximum sparsity unit values for their phase. Where a school is between either or both the main and tapered thresholds, a sparsity weighting applies.

**Fact:** Final amount.

> The final sparsity funding amount allocated is the maximum unit value for the school’s phase (see Figure 13), multiplied by the year group weighting (as set out in Paragraph 3.42) and multiplied by the distance weighting (as set out in Paragraph 3.45).

### A51. National funding formulae 2026 to 2027: sparsity thresholds as the policy document words them
- Type: agency document (England)
- Issuer and date: Department for Education; December 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-for-schools-and-high-needs-from-2025 (accessed 2026-12-23)
- Pinpoint: para 26
- File: a-nffpolicy.txt

**Fact:** See Conflicts: the policy document's year group figures are the technical note's tapered thresholds.

> The average year group size is below the appropriate year group threshold. This threshold is 21.4 for primary schools, 69.2 for middle schools, 120 for secondary schools and 62.5 for all-through schools.

### A52. Schools block NFF 2026 to 2027 technical note: low prior attainment weights
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 3.25, 3.28
- File: a-technote.txt

**Fact:** Secondary LPA is weighted by year group.

> Secondary LPA pupil numbers are weighted to reflect the fact that the proportion of pupils reaching the expected standard in the KS2 assessment has changed over time. The weightings are set out in Figure 8.

### A53. Schools block NFF 2026 to 2027 technical note: minimum per pupil level and floor
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 3.55-3.62
- File: a-technote.txt

**Fact:** Weighted by year groups present.

> For each school, the minimum per pupil is a weighted average of the minimum per pupil for primary, KS3 and KS4, with the weighting determined by the number of year groups in the relevant phase that are present at the school. Only the year groups that contain pupils in 2025-26 are counted in this calculation.

**Fact:** The calculation.

> £5,115 multiplied by the number of primary year groups + £6,388 multiplied by the number of KS3 year groups + £7,018 multiplied by the number of KS4 year groups divided by the total number of year groups in the school. This means that for a primary school the minimum per pupil is £5,115 and for a secondary school with year groups 7 to 11, the minimum per pupil is £6,640.

**Fact:** Floor: 0% on the 2025-26 pupil-led baseline.

> The NFF’s funding floor ensures all schools’ NFF allocations in 2026-27 see at least their 2025-26 baseline pupil-led funding per pupil.

**Fact:** Baseline per pupil.

> Each school’s funding floor baseline (per pupil) is calculated by taking the total of the NFF baselines as described in Chapter 2

### A54. Schools block NFF 2026 to 2027 technical note: from school-level amounts to PUF and SUF
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 3.53-3.54, 3.63-3.66, 4.3
- File: a-technote.txt

**Fact:** School pupil-led unit.

> Adding together the total funding through each pupil-led factor (basic per pupil, FSM, FSM6, IDACI, LPA, EAL and mobility). b. Multiplying that total by the school’s ACA. c. Dividing the result by the school’s total APT-adjusted pupil count.

**Fact:** School-led unit.

> Adding together the total funding through the two school-led factors (lump sum and sparsity). b. Multiplying that total by the school’s ACA.

**Fact:** Basic and needs money split by the pupil's phase.

> all funding through primary factors (for pupils in years reception to 6) is classed as primary funding, and all funding for secondary factors (for pupils in Years 7 to 11) is classed as secondary funding.

**Fact:** School-led money split by pupil numbers.

> Then, we split all funding through the school-led factors (lump sum and sparsity) between primary and secondary in proportion to the number of primary and secondary pupils at the school.

**Fact:** Protection money split the same way.

> Finally, we split any extra funding the school attracted through the minimum per pupil funding and funding floor factors between primary and secondary in proportion to the number of primary and secondary pupils.

**Fact:** Then summed per LA and divided by pupils (Figure 23).

> For each LA we calculate a primary unit of funding (PUF) and secondary unit of funding (SUF) for 2026-27.

### A55. Schools block NFF 2026 to 2027 technical note: premises: rates, PFI, exceptional circumstances
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 4.5, 4.18
- File: a-technote.txt

**Fact:** Glossary: private finance initiative.

> PFI Private Finance Initiative A long-term contract

**Fact:** Basis.

> Premises funding consists of split sites, PFI, business rates and exceptional circumstances funding. Split sites funding is calculated using the formula described below. In contrast, PFI, business rates and exceptional circumstances funding are calculated in reference to the levels of funding given on LAs’ 2025-26 APTs, in respect of schools eligible for funding under the 2026-27 NFF

**Fact:** PFI uplifted by RPIX 4.2%.

> For PFI, we take whichever value is lower, the 2025-26 PFI premises factor as given on the 2025-26 APT or the school’s PFI funding from the 2025-26 NFF, and uplift it in line with RPIX growth from April 2024 to April 2025 (4.2%)

**Fact:** Rates (year printed "2045-25").

> For rates, we take the 2025-26 estimated values from the APT for rates plus any rates adjustments for 2045-25;

**Fact:** Exceptional circumstances rolled from 2025-26.

> For exceptional circumstances, we take the 2025-26 exceptional circumstances spend from the 2025-26 APT, excluding any non-premises items.

### A56. Schools block NFF 2026 to 2027 technical note: growth and falling rolls values
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: Annex B
- File: a-technote.txt

**Fact:** Growth measured by small area (MSOA).

> We will fund growth in pupil numbers in MSOAs 21 between the October 2024 and October 2025 school censuses. The growth allocation for each LA will be based on an amount per new primary pupil and an amount per new secondary pupil, plus a lump sum amount for each brand-new school.

**Fact:** Growth values (times ACA).

> Total primary LA growth count x £1,570 x ACA23 2) Total funding for secondary growth Total secondary LA growth count x £2,350 x ACA

**Fact:** New school.

> New schools count x £77,225 x ACA

**Fact:** Falling rolls eligibility.

> The falling rolls allocation for each LA will be based on an allocation per MSOA where the pupil numbers on roll have decreased by 10% or more.

**Fact:** Falling rolls value.

> Number of MSOAs where reduction in primary pupil count is at least 10% of the October 2024 primary pupil count x £141,890 x ACA

### A57. National funding formulae 2026 to 2027: area cost adjustment, MPPL, floor, falling rolls rules
- Type: agency document (England)
- Issuer and date: Department for Education; December 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-for-schools-and-high-needs-from-2025 (accessed 2026-12-23)
- Pinpoint: paras 39-56
- File: a-nffpolicy.txt

**Fact:** ACA weights.

> Weighting the relevant teacher-specific cost adjustment in line with the national proportion of spend on teaching staff in mainstream schools (51.74%). b) Weighting the relevant GLM labour cost adjustment in line with the national proportion of spend on non-teaching staff in mainstream schools (28.85%).

**Fact:** MPPL compulsory in local formulae.

> The MPPL values are compulsory in local authority funding formulae, which determine actual funding allocations for maintained schools and academies.

**Fact:** Floor and MFG.

> In 2026 to 2027, the floor is set at 0%. This ensures that no school will see a drop in the amount of pupil-led per pupil funding they attract, compared to the 2025 to 2026 baseline.

**Fact:** Local falling rolls fund is optional and limited.

> Local authorities will continue to have discretion over whether or not to operate a falling rolls fund within their local formulae. Where local authorities operate a falling rolls fund, they will only be able to provide funding where the most recent school capacity data (SCAP) shows that school places will be required in 2026 to 2027 and/or the subsequent two years.

**Fact:** Area cost adjustment range.

> Nationally the schools block ACA ranges between 1.00 and 1.18.

### A58. National funding formulae 2026 to 2027: how grants were rolled in
- Type: agency document (England)
- Issuer and date: Department for Education; December 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-for-schools-and-high-needs-from-2025 (accessed 2026-12-23)
- Pinpoint: section 1
- File: a-nffpolicy.txt

**Fact:** SBSG and NICs grants rolled in.

> This includes funding that was allocated in 2025 to 2026 through the Schools Budget Support Grant (SBSG) and National Insurance Contributions (NICs) Grant, which has been “rolled in” to the schools NFF in 2026 to 2027 to help simplify the funding system.

## Central school services block (FY 2026-27)

### A59. Central school services block NFF 2026-27: technical note: calculation
- Type: agency document (England)
- Issuer and date: Department for Education; November 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-tables-for-schools-and-high-needs-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: paras 10-21
- File: a-cssbnote.txt

**Fact:** Two factors.

> The CSSB NFF allocates funding to LAs for ongoing responsibilities using a pupil- led formula. The formula uses two main factors: • a basic per-pupil factor, through which LAs receive the majority of funding; and • a deprivation per-pupil factor.

**Fact:** Total £379m.

> The total budget for ongoing responsibilities in 2026-27 is £379m

**Fact:** Basic factor: 90%, £341m, GLM ACA weighted.

> The total budget for the basic per-pupil factor is £341 million (90% of the total £379m funding for ongoing responsibilities). This £341 million is divided by the national GLM ACA weighted pupil count to give the ‘national basic per-pupil funding rate pre-ACA’.

**Fact:** Deprivation: 10%, FSM6.

> The remaining 10% (£38 million) of the national budget for ongoing responsibilities is allocated to LAs through the deprivation factor.

National values, FY 2026-27, provisional on 2025-26 pupil numbers (nfftab.ods, sheet CSSB row 9, England): ongoing responsibilities G9 = £379,046,919; historic commitments I9 = £58,435,752 (80% of £73,044,690, E9); CSSB J9 = £437,482,671. Year-on-year protections and the gains cap are in A41 and the technical note paras 22 on.

## DSG totals, FY 2026-27 (England)

No single published DSG total or four-block table was retrieved. Best published figures, each on its own basis:

| Block | Figure | Basis |
|---|---|---|
| Schools | £50,487,532,238 (my sum) | Actual units, October 2025 census, before recoupment and NNDR deduction: tab2728.ods E12 £49,554,656,492 + F12 premises £778,258,973 + growthvals.xlsx column P growth and falling rolls £154,616,773 (151 authorities). East and West Surrey are not separate in the 2026-27 columns. |
| Central school services | £437,482,671 | Provisional, November 2025, 2025-26 pupils (nfftab.ods CSSB J9) |
| High needs | £12.0 billion to local authorities (of £12.2 billion) | Policy document, December 2025 (A60) |
| Early years | no block total found | Technical note gives illustrative entitlement totals (A61) |

### A60. National funding formulae 2026 to 2027: high needs total
- Type: agency document (England)
- Issuer and date: Department for Education; December 2025
- URL: https://www.gov.uk/government/publications/national-funding-formula-for-schools-and-high-needs-from-2025 (accessed 2026-12-23)
- Pinpoint: Annex B
- File: a-nffpolicy.txt

**Fact:** High needs, 2026-27.

> high needs funding is £12.2 billion, of which £12.0 billion is allocated to local authorities through the 2026 to 2027 allocations of high needs funding.

### A61. Early years national funding formulae 2026 to 2027: technical note
- Type: agency document (England)
- Issuer and date: Department for Education; published with the 2026-27 early years guidance (page first published 2026-01-13)
- URL: https://www.gov.uk/government/publications/early-years-funding-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: illustrative totals
- File: a-eytech.txt

**Fact:** 3 and 4 year olds (illustrative).

> Therefore, the total illustrative funding for 3 and 4-year-olds in 2026 to 2027 is £4.2 billion

**Fact:** 2 year olds.

> Therefore, the total illustrative funding for 2-year-olds in 2026 to 2027 is £2.7 billion

**Fact:** Under 2s.

> Therefore, the total illustrative funding for under 2s in 2026 to 2027 is £3.0 billion

### A62. DfE Update local authorities: 17 December 2025
- Type: agency document (England)
- Issuer and date: Department for Education; 2025-12-17
- URL: https://www.gov.uk/government/publications/dfe-update-17-december-2025/dfe-update-local-authorities-17-december-2025 (accessed 2026-12-23)
- Pinpoint: item 3
- File: a-updla.txt

**Fact:** Date the 2026-27 DSG allocations were announced.

> Today, we announced the schools, high needs, central schools services and early years funding for 2026 to 2027. We have published: the dedicated schools grant (DSG) funding allocations for the 2026 to 2027 financial year

### A63. School funding statistics, financial year 2025-26
- Type: official statistics (England)
- Issuer and date: Department for Education; published 2026-01-29, updated 2026-07-29
- URL: https://explore-education-statistics.service.gov.uk/find-statistics/school-funding-statistics/2025-26 (accessed 2026-12-23)
- Pinpoint: headline; coverage
- File: a-eesfunding.txt

**Fact:** A wider 5-16 total, not a DSG total.

> In cash terms, the total funding allocated to schools through the grants covered in this report is £65.9 billion in 2026-27

**Fact:** It excludes early years and post-16 high needs.

> but excluding the early years block and post-16 funding in the high needs block)

**Fact:** Maintained schools on the financial year, academies on the academic year.

> For core funding, the data shows financial year 2025-26 allocations for local authority maintained schools, and academic year 2025/26 allocations for academies (including free schools). This is because these are the time periods for which maintained schools and academies receive their budgets.

## Academies (AY 2026-27)

### A64. Academy GAG allocation guide 2026 to 2027: local formula, pupil count, estimates
- Type: agency document (England)
- Issuer and date: Department for Education; 2026-02-06
- URL: https://www.gov.uk/government/publications/academies-general-annual-grant-allocation-guides-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: introduction; school budget share
- File: a-gag.txt

**Fact:** The local formula is applied to academies.

> In 2026 to 2027, local authorities have continued to set a local formula which has determined individual school budgets in their authority. However, they are required to continue bringing their own formulae closer to the schools NFF. As in previous years, local authorities have submitted this local formula to us so that we can produce and issue academies allocation statements. Your GAG statement reflects the local formula.

**Fact:** Pupil numbers: census or agreed estimate.

> Pupil numbers are taken from your school census return or your agreed estimate of pupil numbers for the 2026 to 2027 academic year, depending on the terms of your funding agreement.

**Fact:** Census academies: October 2025.

> For census-funded academies, pupil numbers are taken from the October 2025 validated school census using single and ‘current main-dual’ registration at the school.

**Fact:** Estimate-funded academies.

> For academies funded on estimates pupil numbers are drawn from the final validated estimating pupil numbers (EPN) form.

### A65. Academy GAG allocation guide 2026 to 2027: minimum funding guarantee
- Type: agency document (England)
- Issuer and date: Department for Education; 2026-02-06
- URL: https://www.gov.uk/government/publications/academies-general-annual-grant-allocation-guides-2026-to-2027 (accessed 2026-12-23)
- Pinpoint: MFG
- File: a-gag.txt

**Fact:** Protection, set by the LA.

> The MFG is a protection against changes in per pupil school budget share (SBS) funding between the 2025 to 2026 and 2026 to 2027 academic years.

**Fact:** Range and effect.

> To determine whether to apply the MFG, we calculate and compare the MFG per pupil values for the 2 academic years. If the change in per pupil funding is less than the MFG rate set by the local authority, then an adjustment is applied to ensure per pupil funding increases by the MFG rate.

### A66. Model mainstream supplemental funding agreement
- Type: agency document (contract model)
- Issuer and date: Department for Education; model; undated
- URL: https://www.gov.uk/government/publications/academy-and-free-school-funding-agreements (accessed 2026-12-23)
- Pinpoint: GAG calculation clauses 3.A-3.F (numbering lost in conversion)
- File: a-msfa.txt

**Fact:** Converters: Year 11 and below counted on the census used for maintained schools for the overlapping financial year.

> for pupils in Year 11 and below, the Schools Census which is used to fund maintained schools for the financial year overlapping with the Academy Financial Year in question; and

**Fact:** Free school and new provision option: estimates.

> the basis of the pupil number count for the purposes of determining GAG for an Academy Financial Year will be the Academy Trust’s most recent estimate provided in accordance with clause 3.B.

### A67. Academy Trust Handbook 2026: GAG pooling and appeal
- Type: agency document (England; binding through funding agreements)
- Issuer and date: Department for Education; effective 2026-10-01
- URL: https://www.gov.uk/government/publications/academy-trust-handbook/academy-trust-handbook-2026-effective-from-1-october-2026 (accessed 2026-12-23)
- Pinpoint: paras 5.30-5.31
- File: a-ath.txt

**Fact:** Pooling.

> A trust with multiple academies can amalgamate GAG for its academies to form one central fund.

**Fact:** Appeal to DfE, and the PFI exception.

> If a trust decides to pool GAG, it must consider the funding needs and allocations of each constituent academy. The trust must have an appeals mechanism and an appeal can be escalated to DfE, if not resolved. DfE’s decision will be final and can result in the pooling provisions being disapplied. A trust must not pool private finance initiative (PFI) funding.

GAG timing: 12 monthly instalments (A35), AY September to August (A29).

## Maintained schools: balances and suspension of delegation

### A68. Schemes for financing local authority maintained schools 2026 to 2027
- Type: statutory guidance (England)
- Issuer and date: Department for Education; 2026-03-26
- URL: https://www.gov.uk/government/publications/schemes-for-financing-schools/schemes-for-financing-local-authority-maintained-schools (accessed 2026-12-23)
- Pinpoint: ss.6.2-6.7; 2 (its text cites the 2025 regulations)
- File: a-schemesg.txt

**Fact:** Surpluses may be clawed back.

> The scheme may contain a mechanism to claw back excess surplus balances.

**Fact:** Deficits must carry forward against next year's share.

> The scheme must contain a provision which has the effect of carrying forward deficit balances, by providing for deficits to be deducted from the following year’s budget share.

**Fact:** Recovery plan above 5%.

> Schools must submit a recovery plan to the local authority when their revenue deficit rises above 5% at 31 March of any year.

**Fact:** No write-off.

> the local authority cannot write off the deficit balance of any school.

**Fact:** Schemes are revised with forum approval, or the Secretary of State.

> All proposals to revise the scheme must be approved by the schools forum, though the local authority may apply to the Secretary of State for Education for approval in the event of the forum rejecting a proposal or approving it subject to modifications that are not acceptable to the authority.

### A69. SSFA 1998 s.51 and Schedule 15: suspension of delegation
- Type: statute (England and Wales)
- Issuer and date: UK Parliament; version up to date with changes in force on or before 2026-12-24; unapplied effects listed (ss.86, 96, Sch 22) do not amend Sch 15
- URL: https://www.legislation.gov.uk/ukpga/1998/31/schedule/15 (accessed 2026-12-23)
- Pinpoint: paras 1-2
- File: a-ssfa-sch15.txt

**Fact:** Grounds.

> 1(1)This paragraph applies where it appears to the [F1local authority] that the governing body of a school which has a delegated budget—E+W (a)have been guilty of a substantial or persistent failure to comply with any delegation requirement or restriction, F2

**Fact:** Notice: at least one month, shorter in emergencies.

> (2)The authority may suspend the governing body’s right to a delegated budget by giving the governing body not less than one month’s notice of the suspension,

**Fact:** Review before each funding period.

> (a)shall review before the beginning of every [F6funding period] any suspension under paragraph 1 which is for the time being in force, unless the suspension took effect less than two months before the beginning of [F7that period]; and

The former appeal against suspension (Sch 15 para 3) is shown as repealed, for England from 2007-02-08, in the saved text.

## Direct formula: status on 2026-12-23

My reading, not a quoted statement: no provision read here requires a local formula to equal the NFF. SSFA s.47 has the LA determine shares under regulations (A3), and reg 27 requires only movement 10% closer or a value within 2.5% (A44). DfE says local formulae still decide in 2027-28 (A31).

### A70. Every child achieving and thriving (PDF)
- Type: agency document (policy, not law)
- Issuer and date: Department for Education; 2026-02-23, corrected 2026-04-27
- URL: https://assets.publishing.service.gov.uk/media/69ef4958ed93f72cf816341a/Every_Child_Achieving_with_Correction_-_WEB.pdf (accessed 2026-12-23)
- Pinpoint: PDF page 102 of 119 (file page, not printed folio)
- File: a-ecatpdf.txt

**Fact:** The commitment.

> We will move to a direct National Funding Formula for schools – which will mean that every mainstream school’s funding is determined by the same, national, formula.


## Not found

- A published 2026-27 DSG total across the four blocks, and an early years block total: searched the policy document, NFF summary tables, tab2728.ods, highneeds.xlsx, DfE Update 17 December 2025, early years technical note and guide, school funding statistics, GOV.UK search for written statements.
- School-level NFF inputs (FSM, FSM6, IDACI, low prior attainment, EAL, mobility, sparsity distance) for a factor-by-factor school rebuild.

- Published 2026-27 DSG allocation table (per LA and per block). Tried: DSG 2026-27 publication page and its attachments, GOV.UK search, skillsfunding.service.gov.uk "latest funding" (HTTP 503 twice, including robots.txt; not worked around).
- The words "soft formula": searched the 2026-27 policy document, 2027-28 policy document and operational guides. Use "local formulae" instead.
- A date for the direct NFF: white paper text searched for "funding formula", "direct"; 2027-28 policy document keeps local formulae.
- Numbered GAG clauses in the model funding agreement (numbering lost in text conversion; cite by heading).

## Conflicts

- Sparsity year group thresholds: technical note Figure 15 gives main 10.70/60/34.60/31.25 and tapered 21.4/120/69.2/62.5; policy para 26 calls 21.4/69.2/120/62.5 "the threshold".
- SI 2026/37 is the 2026-27 instrument, but the schemes guidance for 2026-27 (A68) cites the 2025 regulations.

- GAG guide says factors "are now set by the National funding formula tables", while the 2026-27 policy document (A16) says LAs decide local formulae. Read it as naming the factor list; confirm before using.
- Policy document secondary minimum per pupil £6,640 vs regulations' year group values £6,388 (KS3) and £7,018 (KS4): not a conflict, (3 x 6,388 + 2 x 7,018)/5 = 6,640.
- Model agreement and academy allocation page: academies are on the academic year, maintained schools and DSG on the financial year. Label every figure.
- Possible drafting errors in the technical note: Annex B step c subtracts the October 2024 primary count from itself; para 4.18b prints "2045-25".

## Owner to open by hand

- "Dedicated schools grant 2026 to 2027 allocations", DfE Manage your education and skills funding / https://skillsfunding.service.gov.uk/view-latest-funding : Derbyshire (830) schools block total before recoupment (check against £657,326,699), and national totals for the four blocks.

---

# United Kingdom source packet, Part B: UK-level funding; England's other funding streams and who pays

Compiled 2026-12-23. No page text is drafted here. All sources were fetched that day with plain requests (GOV.UK content API, legislation.gov.uk data.xml, direct PDF/XLSX downloads). Unlisted extra text used in Conflicts: `b-craexp.txt`. Raw files are in `dl/b/`, plain text in `source-text/b-*`. Quotes are cut from the saved text by script; line breaks are collapsed. "FY" means financial year 1 April to 31 March; "AY" means academic year (September to August in England).

## Cautions for drafting

- **The high needs national funding formula is suspended for 2026-27** (B22, B23). Do not describe 2025-26 high needs factors as current.
- **SEND reform is proposed, not law** (B28, B29).
- **Spending sector is not funder.** PESA and CRA show which level of government spends, not who raised the money (B41, B42).
- **No official "local / devolved / UK" funder-share table for school funding was found.** See B36 to B43 for the candidates.

## 1. UK level (United Kingdom; block grants to Scotland, Wales, Northern Ireland)


### B1. Statement of Funding Policy: Funding the Scottish Government, Welsh Government and Northern Ireland Executive (11th edition)

- Type: agency document
- Issuer: HM Treasury
- Date: June 2025 (latest edition found)
- URL: https://assets.publishing.service.gov.uk/media/684859e3d0ca5d7801e4e6f6/Statement_of_Funding_Policy.pdf
- Accessed: 2026-12-23
- Pinpoint: paras 3.11-3.23; Chapter 3 funding principles; Annex A; Annex B
- File: b-sfp.txt
- Note: No Scottish needs-based factor appears in the edition; this is an observation from searching the text for "needs-based", not a quoted statement. The quoted 3.23 passage continues in the PDF.

**Fact:** Devolved governments decide how to allocate block grant and own resources

> 7. the devolved governments will determine the allocation of funding (whether from the Barnett- based block grant or the devolved governments’ own resources) across their devolved responsibilities

**Fact:** Education is devolved: Scotland

> devolved responsibilities include health, social care, welfare, education, skills, local government, policing, justice and housing.

**Fact:** Education is devolved: Northern Ireland

> Northern Ireland Assembly has been responsible for the delivery of most key public services. Its devolved responsibilities include health, social care, education, skills, local government, policing, justice and housing.

**Fact:** 3.11 Comparability runs from 0% to 100%

> 3.11 Comparability therefore ranges from 0% (where services are delivered by the UK Government) up to 100% (where services are delivered by the devolved government).

**Fact:** 3.12-3.13 Population proportions: ONS mid-year estimates; mostly England

> 3.12 The population proportions used in the Barnett formula reflect the latest annual mid-year estimates published by the Office for National Statistics. For the Spending Review 2025, the mid-year 2023 estimates, published in October 2024, will be applied15 . Previous and current population proportions are set out in Annex A. 3.13 The population proportions used in the Barnett formula reflect the coverage of the UK Government departmental programme to which they are applied. In most cases, the departmental programmes cover England only and the proportion of England’s population is applied. However, where the UK departmental programme covers England and Wales, for example, then the proportion of the population of England and Wales is applied.

**Fact:** 3.15-3.16 Barnett at spending reviews; baselines are not revisited

> 3.15 At spending reviews, the Barnett formula is applied using changes to each UK Government department’s DEL budget, the population proportion and the departmental comparability percentage. The formula is applied to changes in resource and capital DEL budgets separately. 3.16 The aggregate of these Barnett consequentials is added onto the devolved governments’ underlying resource and capital block grants. The underlying block grants (or “baselines”) essentially reflect the original block grants and all previous Barnett allocations, excluding those that are one-off or time- limited. Baselines are not therefore revisited afresh at each spending review to reflect updated information about comparability or population.

**Fact:** 3.19 Wales needs-based factor: 15% ultimately, 5% transitional while funding is above 115%

> 3.19 In the Welsh Government’s fiscal framework17, it was agreed that the Welsh Government’s block grant would be uplifted by adding a new needs-based factor into the Barnett formula. This needs-based factor will ultimately be set at 15%, as recommended by the Holtham Commission18 . However, while relative Welsh Government funding remains above 115%, changes in the Welsh Government’s funding will use a transitional factor of 5%.

**Fact:** 3.20 A 5% factor applies for Spending Review 2025

> At Phase 2 of the Spending Review 2025, a 5% needs-based factor will apply.

**Fact:** 3.21-3.23 Northern Ireland: 24% factor, 5% transitional above 124% relative funding

> 3.21 As set out in the 2024 Northern Ireland Executive Interim Fiscal Framework, a needs-based factor for the Executive will be set at 24%, based on the assessment of relative need published by the independent Northern Ireland Fiscal Council. 3.22 If the Northern Ireland Executive’s un-ringfenced TDEL block grant funding per head falls below 124% relative to equivalent UK Government funding in England per head, a 24% needs-based factor will apply in the Barnett formula. 3.23 When Northern Ireland Executive relative funding is above its relative need of 124%, a 5% transitional needs-based factor will apply. This mirrors the approach taken in the needs-based

**Fact:** Annex A: population shares of England, and needs factors

> 4. the population proportions are 9.52% for Scotland, 5.49% for Wales and 3.33% for Northern Ireland of England’s population A.5 In addition, there is a 5% needs-based factor for the Welsh Government, a 2.5% VAT abatement (reduction) for the Northern Ireland Executive and a 24% needs-based factor for the Northern Ireland Executive.

**Fact:** Annex B: Education comparability is 100% for all three

> Education 100.0% 100.0% 100.0%

### B2. Block Grant Transparency: October 2025, explanatory note (latest release found)

- Type: agency document
- Issuer: HM Treasury
- Date: 9 October 2025
- URL: https://www.gov.uk/government/publications/block-grant-transparency-october-2025/block-grant-transparency-october-2025-explanatory-note
- Accessed: 2026-12-23
- Pinpoint: Introduction; "Calculation of the block grant via the Barnett formula"
- File: b-bgtnote.txt

**Fact:** Devolved governments spend the block grant as they choose

> Once the block grants have been determined, the devolved governments have freedom to make their own spending decisions in areas of devolved responsibility within the overall totals.

**Fact:** The block grant is not their only funding

> Spending by the devolved governments is not funded exclusively by the block grant. The devolved governments are also funded by local and devolved tax revenues, other revenue-raising powers (including fees and charges, and sales of goods, services and assets), and borrowing.

**Fact:** The formula

> Under the Barnett formula the Scottish Government, Welsh Government and Northern Ireland Executive receive a population-based proportion of changes in planned UK Government spending on comparable services in England, England and Wales or Great Britain as appropriate.

### B3. Scotland Act 1998 s. 64: Scottish Consolidated Fund

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 16 September 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/1998/46/section/64
- Accessed: 2026-12-23
- Pinpoint: ukpga/1998/46/section/64
- File: b-sa64.txt
- Note: Legal extent: England, Wales, Scotland, Northern Ireland. Status check: read ukpga/1998/46/section/64/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Block grant payable: Secretary of State pays in money provided by Parliament, amount he determines

> There shall be a Scottish Consolidated Fund. 2 The Secretary of State shall from time to time make payments into the Fund out of money provided by Parliament of such amounts as he may determine.

### B4. Government of Wales Act 2006 s. 118: grants

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 16 September 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2006/32/section/118
- Accessed: 2026-12-23
- Pinpoint: ukpga/2006/32/section/118
- File: b-gowa118.txt
- Note: Legal extent: England, Wales, Scotland, Northern Ireland. Status check: read ukpga/2006/32/section/118/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Block grant payable into the Welsh Consolidated Fund

> The Secretary of State must from time to time make payments into the Welsh Consolidated Fund out of money provided by Parliament of such amounts as the Secretary of State may determine.

### B5. Northern Ireland Act 1998 s. 58: payments into the Fund

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 12 November 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/1998/47/section/58
- Accessed: 2026-12-23
- Pinpoint: ukpga/1998/47/section/58
- File: b-nia58.txt
- Note: Legal extent: England, Wales, Scotland, Northern Ireland. Status check: read ukpga/1998/47/section/58/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Block grant payable into the Consolidated Fund of Northern Ireland

> The Secretary of State shall from time to time make payments into the Consolidated Fund of Northern Ireland out of money provided by Parliament of such amounts as he may determine.

## 2. England: pupil premium and other mainstream grants, 2026-27


### B6. Education Act 2002 s. 14: power to give financial assistance (basis for DSG, pupil premium and other grants)

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 18 November 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2002/32/section/14
- Accessed: 2026-12-23
- Pinpoint: ukpga/2002/32/section/14
- File: b-ea14.txt
- Note: Legal extent: England and Wales. Status check: read ukpga/2002/32/section/14/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** The power

> The Secretary of State (in relation to England) or the National Assembly for Wales (in relation to Wales) may give, or make arrangements for the giving of, financial assistance to any person for or in connection with any of the purposes mentioned in subsection (2).

**Fact:** Purpose (a)

> the provision, or proposed provision, in the United Kingdom or elsewhere, of education or of educational services;

### B7. Education Act 2002 s. 16: terms on which assistance is given

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 18 November 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2002/32/section/16
- Accessed: 2026-12-23
- Pinpoint: ukpga/2002/32/section/16
- File: b-ea16.txt
- Note: Legal extent: England and Wales. Status check: read ukpga/2002/32/section/16/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Conditions of grant

> Financial assistance under section 14 may be given on such terms as the Secretary of State (or, as the case may be, the National Assembly for Wales) considers appropriate,

**Fact:** Compliance is enforceable

> The person receiving assistance must comply with the terms on which it is given

### B8. Academies Act 2010 s. 1: Academy arrangements (how academies are paid)

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 1 September 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2010/32/section/1
- Accessed: 2026-12-23
- Pinpoint: ukpga/2010/32/section/1
- File: b-aca1.txt
- Note: Legal extent: England and Wales. Status check: read ukpga/2010/32/section/1/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Agreement or grant under EA 2002 s. 14

> “Academy arrangements” are arrangements that take the form of— a an Academy agreement, or b arrangements for Academy financial assistance.

**Fact:** No charge for education

> Academy arrangements must include terms imposed for the purpose of securing that no charge is made in respect of— a admission to, or attendance at, the institution , or b (subject to any exceptions specified in the terms) education provided at the institution.

### B9. Pupil premium: conditions of grant for the 2026 to 2027 financial year

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: First published 27 March 2026; updated 8 December 2026
- URL: https://www.gov.uk/government/publications/pupil-premium-allocations-and-conditions-of-grant-2026-to-2027/pupil-premium-conditions-of-grant-for-the-2026-to-2027-financial-year
- Accessed: 2026-12-23
- Pinpoint: sections 1.1-1.4, 2, 3.4, 4, 5
- File: b-ppcog.txt

**Fact:** 1.1 Legal basis

> The pupil premium (PP) grant will be paid by the Secretary of State for Education as a grant under section 14 of the Education Act 2002. In accordance with section 16 of that Act, the Secretary of State for Education attaches the following terms to the grant payable.

**Fact:** 1.2 Purpose

> PP grant provides funding for the purpose of improving the educational outcomes of disadvantaged pupils.

**Fact:** 2.1 Which schools: maintained mainstream, special, PRUs and hospital schools

> This includes local authority-maintained: mainstream schools special schools pupil referral units (PRUs) and hospital schools This does not include sixth-form provisions in these settings.

**Fact:** 2.1 Academies

> This includes: mainstream academies and free schools alternative provision (AP) academies studio schools university technical colleges city technology colleges

**Fact:** 2.2.1 Eligibility: FSM in past six years, previously looked-after

> PP grant is allocated directly to academies and NMSS, and to local authorities, who must distribute to each school they maintain. Allocations are based on the number of pupils in year groups reception to year 11, who are: recorded as eligible for free school meals (FSM) or have been recorded as eligible in the past 6 years (FSM Ever 6) previously looked-after children (PLAC): pupils who were looked after by a local authority or other state care immediately before being adopted, or who left local authority or other state care on a special guardianship order or child arrangements order (previously known as a residence order). This includes children adopted from state care or equivalent from outside England and Wales.

**Fact:** 2.2.1 Looked-after children: paid to the local authority

> looked-after children (LAC): pupils who are in the care of, or provided with accommodation by, an English authority, including those who attend academies and NMSS.

**Fact:** 2.2.1 Expanded free school meals do not count

> Benefits linked to free school meal eligibility, including pupil premium, will only be available to the Targeted FSM cohort. For the purpose of these conditions of grant, references to “free school meals” does therefore not include pupils which are only eligible for free school meals through the new expanded FSM entitlement.

**Fact:** 3.4 Passed to maintained schools; outside the budget share and minimum funding guarantee

> Local authorities must make the grant available to their schools irrespective of any deficit relating to the expenditure of the school’s budget share. PP grant is not part of schools’ budget shares and is not part of the individual school’s budget. PP grant is not to be counted for the purpose of calculating the minimum funding guarantee.

**Fact:** 4 Permitted use: need not solely benefit eligible pupils

> Settings do not have to spend PP so that it solely benefits

### B10. Pupil premium 2026 to 2027: technical note

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: First published 27 March 2026; updated 8 December 2026
- URL: https://www.gov.uk/government/publications/pupil-premium-allocations-and-conditions-of-grant-2026-to-2027/pupil-premium-2026-to-2027-technical-note
- Accessed: 2026-12-23
- Pinpoint: sections 2, 3
- File: b-pptn.txt

**Fact:** 2.1 Census used (FSM Ever 6), FY 2026-27

> For mainstream and special schools, the PP grant for the 2026 to 2027 financial year will include pupils recorded in the October 2025 school census who have had a recorded period of FSM eligibility since (and including) January 2020, as well as those first recorded as eligible in October 2025.

**Fact:** 3 Rates per pupil, FY 2026-27: £1,550 primary, £1,100 secondary, £2,690 looked-after and previously looked-after, £360 service

> Pupils in year groups reception to year 6 recorded as FSM Ever 6 | £1,550 | Pupils in years 7 to 11 recorded as FSM Ever 6 | £1,100 | Looked-after children (LAC) | £2,690 | Previously looked-after children (PLAC) | £2,690 | Service children | per pupil rate | Eligible service children in year groups reception to year 11 | £360

### B11. Schools budget support grant 2026 (SBSG 26): conditions of grant

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: First published 8 July 2026; updated 15 December 2026
- URL: https://www.gov.uk/government/publications/schools-budget-support-grant-2026-sbsg-26/schools-budget-support-grant-2026-conditions-of-grant
- Accessed: 2026-12-23
- Pinpoint: Legislation; Purpose; Period
- File: b-sbsgcog.txt

**Fact:** Legal basis

> The schools budget support grant 2026 (SBSG 26) will be paid by the Secretary of State for Education as a grant under section 14 of the Education Act 2002. In accordance with section 16 of that Act, the Secretary of State attaches the following terms to the grant payable.

**Fact:** Purpose: 2026 teacher and support staff pay, FY 2026-27

> to support them with overall costs, including the: costs of the schools teacher pay award from September 2026 local government services pay award in respect of support staff in 2026 to 2027

**Fact:** About £635 million FY 2026-27, of which £522 million mainstream, £98 million special/AP/hospital

> We are providing around £635 million in the financial year 2026 to 2027 through the SBSG 26 to support with increased costs for: mainstream schools (for reception to key stage 4 provision) including special units and resourced provision (£522 million) special, alternative provision (AP) and hospital schools (£98 million) local authority centrally employed teachers and support staff (£14 million)

**Fact:** Rolled into the NFF and DSG from 2027-28

> mainstream primary, secondary and all through schools will be incorporated into core budget allocations for 2027 to 2028

### B12. SBSG 26: methodology (rates)

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 15 December 2026
- URL: https://www.gov.uk/government/publications/schools-budget-support-grant-2026-sbsg-26/schools-budget-support-grant-2026-methodology
- Accessed: 2026-12-23
- Pinpoint: mainstream rates (7-month, maintained schools)
- File: b-sbsgm.txt

**Fact:** Mainstream rates: £42 primary, £59 KS3, £67 KS4, £1,600 lump sum

> £42 for primary pupils, including pupils in reception £59 for key stage 3 pupils £67 for key stage 4 pupils lump sum of £1,600

**Fact:** Special, AP rate £371 per place

> SBSG 26 funding rates for the 2026 to 2027 financial year are £371 per place

### B13. Universal infant free school meals (UIFSM): conditions of grant 2026 to 2027

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 24 September 2026
- URL: https://www.gov.uk/government/publications/universal-infant-free-school-meals-uifsm-2026-to-2027/universal-infant-free-school-meals-uifsm-conditions-of-grant-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: legislation; rate
- File: b-uifsmcog.txt

**Fact:** Legal basis, FY from 1 April 2026

> We will pay the universal infant free school meals (UIFSM) grant 2026 to 2027 under Section 14 of the Education Act 2002. Under section 16 of that act, the Secretary of State for Education lays down the following terms and conditions on which we give assistance in relation to the UIFSM grant payable to schools and local authorities for the financial year beginning 1 April 2026.

**Fact:** AY 2026-27 rate £2.66 a meal, £505 a pupil over 190 meals

> A meal rate uplift to £2.66 will be implemented for the 2026 to 2027 academic year. As such, each meal taken by an eligible pupil attracts £2.66. An allocation assumes that pupils will take 190 school meals over an academic year, providing £505 per eligible pupil

### B14. Education Act 1996 s. 512ZB: free school lunches (includes universal infant meals)

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 9 November 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/1996/56/section/512ZB
- Accessed: 2026-12-23
- Pinpoint: ukpga/1996/56/section/512ZB
- File: b-ea512zb.txt
- Note: Legal extent: England and Wales (section-level RestrictExtent E+W). Status check: read ukpga/1996/56/section/512ZB/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Reception, year 1 and year 2

> is in reception, year 1, year 2 or any other prescribed year group at the school.

### B15. Primary PE and sport premium: conditions of grant for academic year 2026 to 2027

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 29 October 2026
- URL: https://www.gov.uk/government/publications/pe-and-sport-premium-conditions-of-grant-2026-to-2027/primary-pe-and-sport-premium-conditions-of-grant-for-the-academic-year-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: legislation; calculation
- File: b-pespgcog.txt

**Fact:** Legal basis

> The PE and sport premium grant will be paid by the Secretary of State for Education (the Secretary of State) as a grant under section 14 of the Education Act 2002 (EA 2002). In accordance with section 16 of the EA 2002, the Secretary of State attaches the following terms to the grant payable for the academic year 2026 to 2027.

**Fact:** AY 2026-27: £6240 plus £10 per pupil (17+ pupils), else £390 per pupil

> schools with 17 or more pupils receive £6240 plus £10 per pupil schools with 16 or fewer pupils receive £390 per pupil

### B16. Inclusive mainstream fund for schools: methodology 2026 to 2027

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 1 July 2026
- URL: https://www.gov.uk/government/publications/inclusive-mainstream-fund-2026-to-2027/inclusive-mainstream-fund-for-schools-methodology-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: introduction; rates
- File: b-imfm.txt

**Fact:** Over £500 million a year, £400 million for schools, three years

> We have announced the inclusive mainstream fund is worth over £500 million per year. Of this, £400 million per year is for schools. The funding is for the duration of the three-year spending period.

**Fact:** Rates: £3,000 lump sum; primary £16 and £79; secondary £14 and £88

> a lump sum of £3,000 per school for primary school pupils, a rate of £16 for all pupils (including pupils in reception) and an LPA per-pupil rate of £79 per eligible pupil for secondary school pupils, a rate of £14 for all pupils up to the age of 16, and an LPA per-pupil rate of £88 per eligible pupil

### B17. Free school meals expansion grant: methodology

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 25 November 2026
- URL: https://www.gov.uk/government/publications/free-school-meals-expansion-grant-2026-to-2027/free-school-meals-expansion-grant-methodology
- Accessed: 2026-12-23
- Pinpoint: funding calculation
- File: b-fsmm.txt

**Fact:** £295 per additional eligible pupil, September 2026 to March 2027

> Measured increase in FSM eligibility × £295. This is calculated as pro-rata of the £505 schools national funding formula FSM factor value for 7 months from September to March.

### B18. Free breakfast clubs grant: methodology, September 2026 to July 2027

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 19 October 2026
- URL: https://www.gov.uk/government/publications/free-breakfast-clubs-grant-2026-to-2027-academic-year/free-breakfast-clubs-grant-methodology-for-september-2026-to-july-2027
- Accessed: 2026-12-23
- Pinpoint: rates (mainstream)
- File: b-bfm.txt

**Fact:** First phase of rollout: not every school receives it

> we are investing a further £80 million into the programme to fund an additional 2,000 schools between April 2026 and March 2027.

**Fact:** Mainstream rate: £25 a day flat plus £1 per pupil per day attended

> a flat rate of £25 per day. This will be multiplied by the number of days in the term (74 days for autumn term, 57 days for spring term, and 63 days for summer term) a per pupil rate of £1 per day of breakfast club attendance, paid in arrears

### B19. Schools operational guide: 2026 to 2027 (grants rolled into the NFF)

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: First published November 2025; updated 30 September 2026
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/schools-operational-guide-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: sections on NFF changes, DSG deficits, business rates, central services
- File: b-schoolsguide.txt

**Fact:** SBSG and NICs grant rolled into the 2026-27 NFF

> The mainstream schools elements of the SBSG and the NICs grant are being rolled into the schools NFF for 2026 to 2027.

**Fact:** Academies receive the old grants April to August 2026

> In recognition of the funding cycle for academies, which follows the academic year, academies will receive further grant payments of the SBSG and NICs grant for the period April 2026 to August 2026.

**Fact:** State schools keep business rates liability (except community and voluntary controlled)

> All state funded schools will retain liability for their own business rates, except for community and voluntary controlled schools for which liability will continue to rest with the local authority.

**Fact:** General funds added to the schools budget need Secretary of State approval where there is a DSG deficit

> With effect from the 2020 to 2021 financial year, if a local authority with a DSG deficit wishes to use general funds to eliminate any part of the deficit, or otherwise to add general funds to its schools budget, it must apply to the Secretary of State as set out in the annually made school finance regulations, to disregard the requirement to carry deficits forward under the regulations, to the extent of the amount of general funds that it wishes to use.

**Fact:** Central functions can instead be paid from the council's general fund

> If a local authority wants to use general funds, it will make a deduction as set out in the school finance regulations without approaching the schools forum. In that case the expenditure ceases to be part of the schools budget and, therefore, cannot be funded out of the 2026 to 2027 DSG. Instead, it is treated as part of the non-schools education budget and falls to be funded out of the local authority’s general funds.

## 3. England: high needs and special educational needs


### B20. High needs funding: 2026 to 2027 operational guide

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Page updated 14 October 2026
- URL: https://www.gov.uk/government/publications/high-needs-funding-arrangements-2026-to-2027/high-needs-funding-2026-to-2027-operational-guide
- Accessed: 2026-12-23
- Pinpoint: sections 3, 4, 7, 9, 10
- File: b-hnguide.txt

**Fact:** What the high needs block is for

> High needs funding is provided to local authorities through the high needs block of the dedicated schools grant (DSG), enabling them to meet their statutory duties under the Children and Families Act 2014 and the Education Act 1996.

**Fact:** The four DSG blocks

> The 4 funding blocks of the DSG are allocated to local authorities for: the educational costs of early years provision (the early years block) the costs of primary and secondary mainstream education for pupils up to age 16 in maintained schools and academies (the schools block) the educational costs of provision for children and young people aged 0 to 25 with complex SEN (excluding those aged over 19 and up to 25 without an EHC plan), and of AP (the high needs block) the costs of some services for schools delivered centrally by local authorities (the central school services block (CSSB))

**Fact:** Schools block is ringfenced; up to 0.5% movable with schools forum agreement

> The schools block is ringfenced which means that this block must be spent for the purposes specified in the conditions of grant. Local authorities can transfer up to and including 0.5% of funding out of the schools block into another block, with schools forum agreement.

**Fact:** Definition: place funding

> This is the annual allocation a school or college receives as high needs place funding, which is equivalent, or in addition, to the core funding received by schools and colleges through their respective funding formulae.

**Fact:** Definition: top-up funding (element 3)

> Top-up funding (sometimes referred to as element 3) is the funding which is required over and above the core funding (sometimes referred to as elements 1 and 2) which a school or college receives to enable a pupil or student with high needs to participate in education and learning. This is paid by the resident local authority (or sometimes schools in the case of AP).

**Fact:** £6,000 per occupied place and £10,000 per other place in mainstream special units/resourced provision

> £6,000 per place for those occupied by pupils on roll (that is, recorded on the school census as sole or dual (main) registered at the school £10,000 per place for places that are or will be occupied by a pupil registered on the roll of another school

**Fact:** Special schools and special academies: £10,000 per place

> Pre-16 and post-16 high needs places at maintained special schools, special academies and special free schools are funded at £10,000 per place.

**Fact:** Special schools also get top-up from the commissioning authority

> In addition, maintained special schools, special academies and special free schools receive per pupil top-up funding paid by the commissioning (resident) local authority.

**Fact:** Special school minimum funding guarantee 0%

> The MFG to be operated by local authorities for 2026 to 2027 must be 0%

**Fact:** Alternative provision is normally funded from the high needs budget

> When local authorities make arrangements for AP (including hospital education), this is normally funded from their high needs budget.

**Fact:** High Needs Stability Grant: 90% of deficits to end of 2025-26, conditional on a plan

> The government is also committed to supporting local authorities with their DSG deficits as we transition to a reformed SEND system. All local authorities with a DSG deficit will be able to receive a High Needs Stability Grant in 2026 to 2027 covering 90% of their eligible high needs related DSG deficit accrued up to the end of 2025 to 2026, provided they secure approval from DfE for their local SEND reform plan.

### B21. Dedicated schools grant: conditions of grant 2026 to 2027

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 9 December 2026
- URL: https://www.gov.uk/government/publications/dedicated-schools-grant-dsg-2026-to-2027/dsg-conditions-of-grant-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: introduction; conditions on schools block, 3.6
- File: b-dsgcog.txt

**Fact:** DSG is paid to local authorities under EA 2002 s. 14

> The Department for Education (DfE) has prepared these conditions of grant to assist local authorities in the operation of the dedicated schools grant (DSG) which is payable to local authorities under section 14 of the Education Act 2002.

**Fact:** Parity of high needs pupils across sectors

> 3.6.4 The local authority must treat children and young people with high needs on a fair and equivalent basis when making arrangements for their funding, regardless of whether they are placed in maintained schools, academies and free schools, providers in the further education (FE) sector, or non-maintained and independent provision

### B22. DSG: technical note 2026 to 2027 (high needs block allocation)

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 9 December 2026
- URL: https://www.gov.uk/government/publications/dedicated-schools-grant-dsg-2026-to-2027/dsg-technical-note-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: section 6
- File: b-dsgtn.txt

**Fact:** 6.1 High needs NFF not used in FY 2026-27

> The high needs NFF, used to calculate allocations of the high needs block of the DSG from the 2018 to 2019 financial year to the 2025 to 2026 financial year, is not being used for the calculations of high needs funding allocations for the 2026 to 2027 financial year.

**Fact:** 6.1 Allocations are built from 2025-26

> Instead of using the NFF, allocations for 2026 to 2027 are based on the 2025 to 2026 DSG allocations. The 2026 to 2027 allocations also include funding equivalent to that received via grants in the 2025 to 2026 financial year:

**Fact:** 6.2 Base: 2025-26 formula elements, not updated

> This comprises 2025 to 2026 NFF elements funded through the funding floor and gains calculation, the basic entitlement factor, the additional funding for special free schools, historic teachers’ pay and pensions funding for AP, pensions supplementary grant funding and funding for hospital education. This element of the allocations will not be subsequently updated.

**Fact:** 6.3 Independent special £2,602, specialist post-16 £496, times area cost adjustment

> independent special school: an area cost adjustment (ACA)- weighted funding weight is calculated as 2025 to 2026 high needs block ACA multiplied by £2,602, multiplied by the number of students from the January 2025 AP census, as used in the May 2025 allocations of the 2025 to 2026 CSBG

**Fact:** 6.4 State special and AP: £3,048 per place times area cost adjustment

> For maintained special and AP schools, and the equivalent academies and free schools, the funding rates are the CSBG rates as previously published including the annualisation of the 2025 pay element of the CSBG and are calculated as: an ACA-weighted funding weight is calculated as 2025 to 2026 high needs block ACA multiplied by £3,048, multiplied by the provisional number of places in 2025 to 2026, as used in the May 2025 allocations of the 2025 to 2026 CSBG

**Fact:** 6.5 Special units in mainstream: £539 per place

> an ACA-weighted funding weight is calculated as 2026 to 2027 schools block ACA multiplied by £539 (£286 for NICs grant

**Fact:** 6.6 Import/export adjustment £6,000 per net pupil

> The required adjustment is calculated by multiplying the net difference by £6,000.

### B23. High needs: operational guide statement that the formula is suspended

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Page updated 14 October 2026
- URL: https://www.gov.uk/government/publications/high-needs-funding-arrangements-2026-to-2027/high-needs-funding-2026-to-2027-operational-guide
- Accessed: 2026-12-23
- Pinpoint: section 3.1
- File: b-hnguide.txt

**Fact:** Suspension and review

> In 2026 to 2027 we are temporarily suspending the high needs national funding formula (NFF), which in previous years we have used to calculate local authorities’ high needs allocations. Instead, local authorities’ allocations will be based on their 2025 to 2026 allocations, with some adjustments. Following wider reforms to the SEND system, which the government will set out in early 2026, we will review the methodology for allocating high needs funding so that it supports the SEND reforms.

### B24. The notional SEN budget for mainstream schools: operational guidance 2026 to 2027

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 30 September 2026
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2026-to-2027/the-notional-sen-budget-for-mainstream-schools-operational-guidance-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: sections 1-3
- File: b-notsen.txt

**Fact:** Definition: not a separate budget

> The notional SEN budget is not a budget that is separate from a school’s overall budget. It is an identified amount within a maintained school’s delegated budget share or an academy’s general annual grant. It is intended as a guide for a school’s spending decisions, and is neither a target nor a constraint on a school’s duty to use its ‘best endeavours’ to secure special provision for its pupils with SEN.

**Fact:** £6,000 threshold, then top-up from the commissioning authority

> This cost threshold applies to the additional costs of provision, above the costs of the basic provision for all pupils in the school. High needs top-up funding is provided above this threshold on a per-pupil basis by the local authority that commissions or agrees the placement

**Fact:** Not £6,000 for every SEN pupil

> It is important to note that the notional SEN budget is not intended to provide £6,000 for every pupil with SEN, as most such pupils’ support will cost less than that.

**Fact:** No national calculation

> There is currently no national approach to the calculation of schools’ notional budget for pupils with SEN through the NFF.

**Fact:** DfE check: at least £1,800 per SEN-support pupil

> ask local authorities to review their calculations if it appears that their total notional SEN budget provides schools with less than £1,800 per pupil identified as on SEN support, having deducted £6,000 per pupil for whom the school receives top-up funding (normally those with an EHC plan).

### B25. School and Early Years Finance (England) Regulations 2026 (SI 2026/37): budgets and the £6,000 threshold

- Type: regulation
- Issuer: UK statutory instrument (England); legislation.gov.uk
- Date: Revised version dated 11 February 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/uksi/2026/37
- Accessed: 2026-12-23
- Pinpoint: uksi/2026/37
- File: b-syf.txt
- Note: Legal extent: England and Wales; applies in relation to England only (reg 1(3)). Status check: read uksi/2026/37/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. In force 11 February 2026; no unapplied effects in the XML. Regulation numbers are as cited by DfE guidance (reg 12(3)) and the text order; Part A covers the formula regulations.

**Fact:** Reg 5: non-schools education budget is everything outside the schools budget

> any expenditure which falls outside the classes or descriptions of expenditure specified in regulation 7 and Schedule 2 (the schools budget),

**Fact:** Reg 7(2): what the schools budget covers

> expenditure on the provision and maintenance of maintained schools and on the education of pupils at maintained schools; b expenditure on the education of children at independent schools, non-maintained special schools, at home or in hospital, and on any other arrangements for the provision of primary and secondary education for children otherwise than at schools maintained by a local authority;

**Fact:** Reg 12(3): notional SEN amount with £6,000 threshold

> When making the determination under paragraph (1), the local authority must identify within each budget share an amount calculated by reference to the requirements, factors and criteria specified in Chapter 1 of Part 3 which are relevant to pupils with special educational needs; such amount must be calculated using a threshold sum of £6,000 per pupil below which the school will be expected to meet the additional costs of pupils with special educational needs from its budget share.

### B26. School Standards and Framework Act 1998 s. 45A: non-schools education budget, schools budget

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 1 September 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/45A
- Accessed: 2026-12-23
- Pinpoint: ukpga/1998/31/section/45A
- File: b-ssfa45a.txt
- Note: Legal extent: England and Wales (section-level RestrictExtent E+W). Status check: read ukpga/1998/31/section/45A/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Schools budget = amount the authority appropriates; includes conditioned grant

> For the purposes of this Part, a local authority’s “schools budget” for a funding period is the amount appropriated by the authority for meeting all education expenditure by the authority in that period of a class or description prescribed for the purposes of this subsection (which may include expenditure incurred otherwise than in respect of schools). 2A The amount referred to in subsection (2) includes the amount of any grant which is appropriated, for meeting the expenditure mentioned in that subsection, in accordance with a condition which— a is imposed under section 16 of the Education Act 2002 (terms on which assistance under section 14 of that Act is given) or any other enactment, and b requires that the grant be applied as part of the authority's schools budget for the funding period.

### B27. Children and Families Act 2014 s. 42: duty to secure provision in an EHC plan

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 29 October 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2014/6/section/42
- Accessed: 2026-12-23
- Pinpoint: ukpga/2014/6/section/42
- File: b-cfa42.txt
- Note: Legal extent: England and Wales (Part-level RestrictExtent E+W); the Part 3 duty applies to England. Status check: read ukpga/2014/6/section/42/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Absolute duty to secure special educational provision

> The local authority must secure the specified special educational provision for the child or young person.

### B27a. Children and Families Act 2014 s. 66: best endeavours duty on schools

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 29 October 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2014/6/section/66
- Accessed: 2026-12-23
- Pinpoint: ukpga/2014/6/section/66
- File: b-cfa66.txt
- Note: Legal extent: England and Wales (Part-level RestrictExtent E+W); applies to England. Status check: read ukpga/2014/6/section/66/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Schools must use best endeavours

> must, in exercising its functions in relation to the school or other institution, use its best endeavours to secure that the special educational provision called for by the pupil's or student's special educational needs is made.

### B28. SEND reform: putting children and young people first (consultation)

- Type: agency document (proposal, not law)
- Issuer: Department for Education (DfE), England
- Date: 23 February 2026; corrected 27 April 2026; consultation closed; no response published when checked
- URL: https://www.gov.uk/government/consultations/send-reform-putting-children-and-young-people-first/send-reform-putting-children-and-young-people-first-html-version
- Accessed: 2026-12-23
- Pinpoint: implementation and funding sections
- File: b-sendhtml.txt

**Fact:** Current law stays until new legislation, not expected in force before September 2029

> This will be a decade long reform programme and new legislation is not expected to come into effect until September 2029. Until then the current system – with its existing duties, rights, and funding routes – will remain in place.

**Fact:** Proposed: EHCPs only for those needing a Specialist Provision Package

> We will introduce primary legislation to establish that only those who require a Specialist Provision Package will need an EHCP.

**Fact:** Proposed: rebalancing high needs funding from 2029-30

> From the 2029/30 financial year, we will begin rebalancing High Needs funding, so a greater share is available upfront to settings.

### B29. The King's Speech 2026: background briefing notes (Education for All Bill)

- Type: agency document
- Issuer: Prime Minister's Office, 10 Downing Street
- Date: 13 May 2026 speech; published 28 May 2026 on GOV.UK
- URL: https://assets.publishing.service.gov.uk/media/6a18713db95db968c8f3bbfd/The_King_s_Speech_2026_-_background_briefing_notes.pdf
- Accessed: 2026-12-23
- Pinpoint: Education for All Bill
- File: b-kingspdf.txt
- Note: No Education for All Bill was found introduced. That rests on search results (a DfE answer of 18 November 2026 on questions-statements.parliament.uk and a minister on 30 November saying the response comes early in 2027), which are snippets, not sources. See "Owner to open by hand".

**Fact:** Bill announced, subject to consultation

> The Government is consulting on SEND proposals and will carefully consider the responses. Subject to this, and ongoing engagement with families, the sector and experts, the Government will meet the reform principles

### B30. Local Authorities (Capital Finance and Accounting) (England) Regulations 2003, reg. 30L: DSG deficit statutory override

- Type: regulation
- Issuer: UK statutory instrument (England); legislation.gov.uk
- Date: Revised version dated 31 March 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/uksi/2003/3146/regulation/30L
- Accessed: 2026-12-23
- Pinpoint: uksi/2003/3146/regulation/30L
- File: b-reg30l.txt
- Note: Legal extent: England and Wales; applies to England. Status check: read uksi/2003/3146/regulation/30L/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Applies to financial years from 1 April 2020 to 31 March 2028

> This regulation applies in relation to accounts prepared for the financial years falling within the period beginning with 1st April 2020 and ending with 31st March 2028.

**Fact:** Deficit must not be charged to revenue account

> must not charge to a revenue account an amount in respect of that deficit;

**Fact:** End date last moved by SI 2026/171

> Words in reg. 30L(1) substituted (31.3.2026) by The Local Authorities (Capital Finance and Accounting) (England) (Amendment) Regulations 2026 (S.I. 2026/171), regs. 1(2), 2

### B31. Explanatory note: Dedicated Schools Grant deficits (High Needs Stability Grant)

- Type: agency document
- Issuer: DfE and MHCLG
- Date: 9 February 2026
- URL: https://www.gov.uk/government/publications/explanatory-note-on-the-governments-approach-to-dedicated-schools-grant-deficits/explanatory-note-on-the-governments-approach-dedicated-schools-grant-deficits
- Accessed: 2026-12-23
- Pinpoint: whole note
- File: b-dsgnote2.txt

**Fact:** Grant only extinguishes deficit at 31 March 2026

> Allocations of the High Needs Stability Grant must be used exclusively to extinguish an amount of the local authority’s Dedicated Schools Grant deficit that is recognised in the unusable reserve as at 31 March 2026.

**Fact:** Paid only after an approved local SEND reform plan

> Allocations of the High Needs Stability Grant will only be paid once a local authority has developed and submitted to the Department for Education a Local SEND reform plan which is then approved as meeting the required criteria.

### B32. Provisional Local Government Finance Settlement 2027 to 2028: consultation

- Type: agency document (consultation; provisional)
- Issuer: Ministry of Housing, Communities and Local Government (MHCLG), England
- Date: 17 December 2026
- URL: https://www.gov.uk/government/consultations/provisional-local-government-finance-settlement-2027-to-2028-consultation/provisional-local-government-finance-settlement-2027-to-2028-consultation
- Accessed: 2026-12-23
- Pinpoint: 4.5 Dedicated Schools Grant deficits
- File: b-lgfs27.txt

**Fact:** 4.5.1 90% of historic deficits resolved, about £6 billion

> 4.5.1 The Government recognises the continued and significant impact that Dedicated Schools Grant (DSG) deficits are having on local authority financial sustainability and we have taken action. Through the first phase of the SEND deficit support programme, the Government has provided substantial support by resolving 90% of local authorities’ historic DSG deficits built up to the end of 2025-26, representing support worth around £6 billion nationally and linked to the delivery of ambitious local SEND reform plans.

**Fact:** 4.5.2 Override runs to end of March 2028

> 4.5.2 The Government also recognises the significant and growing financial pressures on local authorities from deficits arising in 2026-27 and 2027-28.

**Fact:** 4.5.3 95% of 2026-27 deficits in 2027-28; DfE budget covers SEND from 2028-29

> 4.5.3 We can now confirm that all local authorities with a DSG deficit will be eligible to receive a further High Needs Stability Grant in 2027-28 covering 95% of their DSG deficit arising in 2026-27. This is in recognition of the scale of the financial pressures facing local authorities and the urgent need for clarity. Further details of payment arrangements and grant conditions will be set out at the final Settlement. The approach to managing DSG deficits that arise in 2027-28 will be set out in the Local Government Finance Settlement for 2028-29. From 2028-29, SEND spending will be covered within the Government’s DEL budget, so local authorities are not expected to fund future SEND costs from general funds.

## 4. England: short passages (early years, 16 to 19, private schools)


### B33. Early years entitlements: local authority funding operational guide 2026 to 2027

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 13 January 2026
- URL: https://www.gov.uk/government/publications/early-years-funding-2026-to-2027/early-years-entitlements-local-authority-funding-operational-guide-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: entitlements; EYNFF; DSG block
- File: b-eyop.txt

**Fact:** Who is funded

> The early years entitlements are: the 30 hours [footnote 1] entitlement for qualifying children of working parents aged from 9 months until the child turns 2 years old the 30 hours entitlement for qualifying children of working parents aged 2 the 15 hours entitlement for families with 2-year-olds receiving additional forms of support (formerly known as the 2-year-old disadvantaged entitlement) the universal 15 hours [footnote 2] entitlement for all 3 and 4-year-olds and the additional 15 hours entitlement for qualifying children of working parents aged 3 and 4

**Fact:** Formula name: early years national funding formulae (EYNFF)

> The early years national funding formulae (EYNFF) are used to determine the hourly rates for individual local authorities for the early years entitlements.

**Fact:** Paid through the DSG early years block

> Local authorities will be funded for early years provision through the early years block in the DSG.

### B34. 2026 to 2027 early years national funding formulae: technical note

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 13 January 2026
- URL: https://www.gov.uk/government/publications/early-years-funding-2026-to-2027/2026-to-2027-early-years-national-funding-formulae-technical-note
- Accessed: 2026-12-23
- Pinpoint: illustrative totals, FY 2026-27
- File: b-eytn.txt

**Fact:** 3 and 4-year-olds: illustrative £4.2 billion

> Therefore, the total illustrative funding for 3 and 4-year-olds in 2026 to 2027 is £4.2 billion, calculated as £6.61 × 1,101,520.57 × 15 × 38 [multiplying by 15 and then by 38 converts PTEs into the number of hours of childcare received during a year]. This breaks down into a separate universal hours funding of £2.9 billion and an additional hours funding of £1.3 billion.

**Fact:** 2-year-olds: illustrative £2.7 billion

> Therefore, the total illustrative funding for 2-year-olds in 2026 to 2027 is £2.7 billion

### B35. 16 to 19 funding: how it works

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 10 March 2026
- URL: https://www.gov.uk/guidance/16-to-19-funding-how-it-works
- Accessed: 2026-12-23
- Pinpoint: formula
- File: b-post16.txt

**Fact:** Allocated by academic year using the 16 to 19 funding formula

> We use the 16 to 19 funding formula to calculate an allocation of funding to each institution, each academic year.

**Fact:** Special schools by place numbers only

> We fund special schools and special academies using place numbers only.

**Fact:** Rate depends on size of study programme

> We determine the funding rate for each student by the size of their study programme or T Level based on their planned hours.

### B44. Education Act 1996 s. 463: definition of independent school

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 9 November 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/1996/56/section/463
- Accessed: 2026-12-23
- Pinpoint: ukpga/1996/56/section/463
- File: b-ea463.txt
- Note: Legal extent: England and Wales. Status check: read ukpga/1996/56/section/463/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. The closing exclusion is printed by legislation.gov.uk, in both data.xml and data.htm (source-text/b-ea463htm.txt), as "not a school maintained by a local authority non-maintained special school", which reads as if words are missing. It is deliberately not quoted. Check the text of Education Act 2002 s. 172 before describing the exclusions.

**Fact:** Definition (main limbs)

> In this Act “independent school” means any school at which full-time education is provided for— a five or more pupils of compulsory school age, or b at least one pupil of that age for whom an EHC plan is maintained or for whom a statement is maintained under section 324 or an individual development plan is maintained, or who is looked after by a local authority (within the meaning of section 22 of the Children Act 1989

### B45. VOA Rating Manual section 6 part 3: private and independent schools ("public school")

- Type: agency document
- Issuer: Valuation Office Agency (England and Wales)
- Date: Page updated 11 May 2026
- URL: https://www.gov.uk/guidance/rating-manual-section-6-part-3-valuation-of-all-property-classes/private-and-independent-schools
- Accessed: 2026-12-23
- Pinpoint: section b; 1.1
- File: b-voa.txt
- Note: A valuation manual, not a definition. It is the official usage found.

**Fact:** Some independent schools are called "public schools"

> Some independent schools are “public schools”.

**Fact:** Financed by fees

> Public and independent (P and I) schools are financed by means of fees and remain independent of local education authorities.

### B46. Finance Act 2025 s. 47: VAT exemption removed for private school fees

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 2 April 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2025/8/section/47
- Accessed: 2026-12-23
- Pinpoint: ukpga/2025/8/section/47
- File: b-fa47.txt
- Note: Legal extent: United Kingdom. Status check: read ukpga/2025/8/section/47/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. 

**Fact:** Amends VATA 1994 Sch. 9

> Removal of exemption for private school fees 47 1 VATA 1994 is amended as follows.

**Fact:** Definition of private school

> A “private school” means an institution which is either— a school— at which full-time education is provided for pupils of compulsory school age or, in Scotland, school age (whether or not such education is also provided for pupils under or over that age), where fees or other consideration are payable for that provision of full-time education, and

### B47. Charging and reclaiming VAT on goods and services related to private school fees

- Type: agency document
- Issuer: HM Revenue and Customs
- Date: Updated 5 February 2026
- URL: https://www.gov.uk/guidance/charging-and-reclaiming-vat-on-goods-and-services-related-to-private-school-fees
- Accessed: 2026-12-23
- Pinpoint: introduction
- File: b-vatpriv.txt

**Fact:** 20% VAT since 1 January 2025, UK-wide

> Since 1 January 2025, all education services and vocational training provided by private schools in the UK for a charge have been subject to VAT at the standard rate of 20%.

### B48. UK Supreme Court: UKSC/2026/0045 Emmanuel School v Chancellor (linked UKSC/2026/0056)

- Type: court case page (not judgment text)
- Issuer: Supreme Court of the United Kingdom
- Date: Heard 1-2 December 2026; status "Awaiting Judgment"
- URL: https://supremecourt.uk/cases/uksc-2026-0045
- Accessed: 2026-12-23
- Pinpoint: case summary, status
- File: b-uksc.txt
- Note: No court opinion text was taken from caselaw.nationalarchives.gov.uk or bailii.

**Fact:** Status

> Awaiting Judgment

**Fact:** Courts below dismissed the challenge

> The Divisional Court and the Court of Appeal both dismissed the appellants’ claims. They now seek to appeal to the Supreme Court.

**Fact:** Question

> Was the introduction of VAT on private school fees compatible with the appellants’ right to equal treatment under Article 14 of the European Convention on Human Rights, to property under Article 1 of Protocol 1 of the Convention, and to education under Article 2 of Protocol 2 of the Convention?

### B49. Non-Domestic Rating (Multipliers and Private Schools) Act 2025 s. 5: business rates relief removed (England)

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 3 April 2025 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/2025/12/section/5
- Accessed: 2026-12-23
- Pinpoint: ukpga/2025/12/section/5
- File: b-ndr2025.txt
- Note: Legal extent: England and Wales; effect in England. Status check: read ukpga/2025/12/section/5/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. Effective date is set by s. 6(2); 1 April 2025 is confirmed by B50 only, not by a quoted statute passage.

**Fact:** No charitable relief for private schools in England

> But this paragraph does not apply where the hereditament is situated in England and, on the day concerned, the hereditament is wholly or mainly used for the purposes of carrying on a private school.

**Fact:** EHC-plan institutions excluded

> But an institution is not a private school if it is wholly or mainly concerned with providing full-time education to persons for whom an EHC plan is maintained.

### B50. Government response: VAT on private school fees and business rates relief

- Type: agency document
- Issuer: HM Treasury / HMRC
- Date: November 2024
- URL: https://assets.publishing.service.gov.uk/media/6734864af6920bfb5abc7a29/Government_Response_to_the_Technical_Note_on_Applying_VAT_to_Private_School_Fees_and_Removing_the_Business_Rates_Charitable_Rate_Relief.pdf
- Accessed: 2026-12-23
- Pinpoint: para 1.2
- File: b-vatresp.txt
- Note: Pre-enactment statement; the Act is B49.

**Fact:** Relief removed from April 2025

> The government also announced that schools in England with charitable status would lose their eligibility to business rates charitable rate relief from April 2025, subject to Parliamentary passage of the legislation.

## 5. England: local taxes, and who pays


### B36. Section 251 budget data: local authority planned expenditure, FY 2026-27 (England totals)

- Type: agency data (planned, not outturn)
- Issuer: Department for Education (DfE), England
- Date: Published 3 November 2026 page; data file
- URL: https://assets.publishing.service.gov.uk/media/6ac8f3aff1ba855cc196aa15/budget-data-local-authority-planned-expenditure-on-education-and-childrens-services-for-financial-year-2015-to-2016-to-financial-year-2026-to-2027.xlsx
- Accessed: 2026-12-23
- Pinpoint: sheet England_totals_by_year, time_period 202627, lines 1.8.1, 1.9.1-1.9.6, 1.10.1-1.10.2; unit pounds
- File: b-s251data.txt
- Note: Columns: ... | EarlyYears | Primaries | Secondary | SENSpecial | APPRU | PostSchool | Gross | Income | Net. The schools budget includes early years and high needs, not only ages 5-16. On these figures the council top-up is about 0.01% of the schools budget (my arithmetic: 9,269,999 / 76,176,086,024). Lines 1.9.2 (-6,136,339,108) and 1.9.3 (9,253,353,779) are DSG brought and carried forward.

**Fact:** Deficit brought forward from 2025-26 (negative)

> 1.9.2 Dedicated Schools Grant brought forward from 2025-26 (show deficit as a negative) | 1.9.2 | -6136339108.0500002

**Fact:** Carried forward (the sum of lines treats it as funding)

> 1.9.3 Dedicated Schools Grant carry forward to 2026-27 | 1.9.3 | 9253353778.7000008

**Fact:** Sixth-form grant

> 1.9.4  Grant for maintained school sixth forms | 1.9.4 | 422926809.41000003

**Fact:** Total: sum of the lines

> 1.9.6 Total funding supporting the Schools Budget (the sum of lines 1.9.1 to 1.9.5) | 1.9.6 | 76176086024.330002

**Fact:** 1.8.1 Total schools budget before academy recoupment: gross 76,226,962,328; income 50,876,305; net 76,176,086,024

> 202627 | Financial year | National | England | E92000001 | 57 | 1.8.1 TOTAL SCHOOLS BUDGET (before Academy recoupment) | 1.8.1 | 10235819280.15 | 28362655638.099998 | 27027798746.299999 | 8003896586.2399998 | 1368076507.8 | 993717684.38999999 | 76226962328.070007 | 50876305 | 76176086024.330002

**Fact:** 1.9.1 Estimated DSG 72,626,874,545

> 202627 | Financial year | National | England | E92000001 | 63 | 1.9.1 Estimated Dedicated Schools Grant for 2026-27 (before academy recoupment), excluding high needs place funding for 16-19 academies and free schools and FE colleges and independent learning providers | 1.9.1 | 72626874545.270004

**Fact:** 1.9.5 Local authority additional contribution 9,269,999

> 202627 | Financial year | National | England | E92000001 | 67 | 1.9.5 Local Authority additional contribution | 1.9.5 | 9269999

**Fact:** 1.10.1 Academy recoupment of schools block -33,212,352,560

> 202627 | Financial year | National | England | E92000001 | 69 | 1.10.1 Academy recoupment from the Dedicated Schools Grant of schools block funding (show as a negative) | 1.10.1 | -33212352560.59

### B37. Section 251 budget guidance 2026 to 2027: definition of line 1.9.5

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 3 November 2026
- URL: https://www.gov.uk/government/publications/section-251-2026-to-2027/section-251-budget-guidance-2026-to-2027
- Accessed: 2026-12-23
- Pinpoint: line 1.9.5-1.9.6
- File: b-s251g.txt

**Fact:** Definition of the local authority contribution; consent needed if in deficit

> This includes any additional funding provided by the local authority to support the schools budget. If the local authority had an overall DSG deficit as at the end of the financial year 2025 to 2026, a contribution from non-DSG sources requires the consent of the Secretary of State for Education.

### B38. Local Government Finance Act 1992 s. 31A: council tax requirement (England)

- Type: statute
- Issuer: UK Parliament; text from legislation.gov.uk (The National Archives)
- Date: Revised version dated 22 December 2026 (dct:valid in the page XML)
- URL: https://www.legislation.gov.uk/ukpga/1992/14/section/31A
- Accessed: 2026-12-23
- Pinpoint: ukpga/1992/14/section/31A
- File: b-lgfa31a.txt
- Note: Legal extent: England and Wales (section-level E+W); applies to billing authorities in England. Status check: read ukpga/1992/14/section/31A/data.xml and its ukm:UnappliedEffect metadata; no unapplied amendment to the cited provision. Supports only that council tax funds the general fund. No provision found that lets a school levy or receive a precept.

**Fact:** Council budget calculation covers expenditure charged to the revenue account

> the expenditure which the authority estimates it will incur in the year in performing its functions and will charge to a revenue account, other than a BID Revenue Account, for the year in accordance with proper practices,

## 6. England: capital (who pays for buildings)


### B39. School capital funding (guidance page)

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 22 October 2026
- URL: https://www.gov.uk/guidance/school-capital-funding
- Accessed: 2026-12-23
- Pinpoint: condition funding; 2026-27 allocations
- File: b-capital.txt

**Fact:** DfE allocates condition capital each year

> The Department for Education (DfE) allocates capital funding each year to help maintain and improve the condition of school buildings and grounds.

**Fact:** Larger bodies get formula allocations; smaller ones bid

> Local authorities, larger MATs and larger VA school bodies receive SCA to invest in priorities across the schools for which they are responsible. Schools in smaller academy trusts, smaller VA bodies and sixth-form colleges are instead able to bid into the Condition Improvement Fund (CIF).

**Fact:** Capital runs on financial years

> Capital funding is based on financial years.

**Fact:** Legal basis of the local authority grant

> The Secretary of State for Education makes grant determinations under section 31 of the Local Government Act 2003.

### B39a. Condition funding methodology and spend guidance, FY 2026-27

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 2026
- URL: https://assets.publishing.service.gov.uk/media/69c2a9363ed0546101e0dbdd/Condition_funding_methodology_and_spend_guidance_2026_to_2027.pdf
- Accessed: 2026-12-23
- Pinpoint: Introduction
- File: b-condition.txt

**Fact:** Three routes: SCA, CIF, devolved formula capital

> School condition funding is for capital investment in maintaining and improving the condition of the school estate and includes: • Direct allocations to eligible bodies responsible1 for managing capital funding through formulaic School Condition Allocations (SCA); • Access to funding for those academies and voluntary aided (VA) bodies not eligible for School Condition Allocations, and for sixth-form colleges, via the Condition Improvement Fund (CIF), into which they can bid; and • Allocations for individual institutions through Devolved Formula Capital (DFC) to spend on capital projects that meet their own priorities.

**Fact:** Financial years

> All condition funding is calculated and paid in financial years (01 April – 31 March).

### B39b. Basic need allocations (new school places)

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Updated 27 April 2026
- URL: https://www.gov.uk/government/publications/basic-need-allocations
- Accessed: 2026-12-23
- Pinpoint: page text
- File: b-basicneed.txt

**Fact:** What it funds

> Basic need funding is the money we give local authorities each year to help them fulfil their duty to make sure there are enough school places for children in their local area.

## 7. England: revenue and spending totals; candidates to replace a "state/local/federal shares" table

| Candidate | Includes | Year | Coverage | Identifies funder? |
|---|---|---|---|---|
| B40 School funding statistics | DfE revenue funding for ages 5-16 (no capital, early years, post-16) | FY 2010-11 to 2026-27 (latest year partly estimated) | England, state-funded schools incl. academies | DfE allocations only; no other funders |
| B41 CRA 2026 | COFOG "Education" spending, current and capital (all levels of education) | outturn 2021-22 to 2025-26 | UK by country and English region | No. Table A.21 gives spending body for Scotland, Wales, NI only |
| B42 PESA 2026 | Same framework, with sub-functions | to 2025-26 (country tables to 2024-25) | UK | Spending sector (central/local), not funder |
| B43 LA and school expenditure | LA-maintained school income and spending; LA spending | FY 2024-25 (series being ended) | England, excludes academies | School income by source (grants, self-generated) |
| B36 Section 251 budget | LA planned schools budget: DSG vs council contribution | FY 2026-27 | England local authorities | Yes, for DSG against council top-up only |
| B43a DfE annual report | DfE outturn: grants to academies, to LA schools and early years | 2025-26 | England (departmental) | DfE only |


### B40. School funding statistics: financial year 2025-26

- Type: official statistics
- Issuer: Department for Education (DfE), England
- Date: Published 29 January 2026; last updated 29 July 2026; next release January 2027
- URL: https://explore-education-statistics.service.gov.uk/find-statistics/school-funding-statistics/2025-26
- Accessed: 2026-12-23
- Pinpoint: headlines; coverage
- File: b-ees_school-funding-statistics_2025-26.txt

**Fact:** FY 2026-27 total £65.9 billion, ages 5-16, England, cash

> In cash terms, the total funding allocated to schools through the grants covered in this report is £65.9 billion in 2026-27, an increase of 88% compared to the £35.1 billion allocated in 2010-11.

**Fact:** FY 2026-27 per pupil £8,580, cash

> On a per-pupil basis the total funding allocated to schools for 5-16 year old pupils, in cash terms, in 2026-27 was £8,580, a 65% increase compared to £5,190 allocated per pupil in 2010-11.

**Fact:** £8,390 in 2025-26 prices; excludes SEND reform investment

> stands at £8,390 in 2026-27 (in 2025-26 prices). Note that the 2026-27 figure does not include additional investment provided for SEND reform at the 2025 Spending Review, due to be announced alongside the Schools White Paper.

**Fact:** Includes revenue only

> Revenue funding is that which is provided to ensure schools have the money needed to deliver their day-to-day functions over the course of each year, and does not include capital funding provided to enable schools to maintain and improve the condition of their buildings and grounds.

**Fact:** Allocations, not spending

> All this data relates to the funding that is allocated to local authorities and state-funded schools in England by the Department for Education (DfE) in each year.

**Fact:** Spending is reported elsewhere

> This is not the same as the amount of money that is spent in a year by schools and local authorities.

**Fact:** What 2026-27 includes

> Dedicated schools grant (including the schools block, most of the high needs block, safety valve funding, the central school services block (CSSB), recoupment gap funding, and some funding not yet allocated at the time of publication of these statistics; but excluding the early years block and post-16 funding in the high needs block);

### B41. Country and regional analysis 2026: A tables (Table A.13 education; A.21)

- Type: accredited official statistics
- Issuer: HM Treasury
- Date: 18 November 2026
- URL: https://assets.publishing.service.gov.uk/media/6afb14bb9be17c68c69ca90c/CRA_2026_Chapter_A_tables_.xlsx
- Accessed: 2026-12-23
- Pinpoint: sheets A.13, A.21; £ million
- File: b-craA.txt
- Note: The A.21 split is who spends. Local government spending is largely grant-funded, so it is not a local-tax share. No equivalent England row in A.21.

**Fact:** A.13 columns: total, current, capital, each 2021-22 to 2025-26

> Table A.13 Identifiable expenditure on education, 2021-22 to 2025-26 £ million Education | of which: current | of which: capital

**Fact:** England 2025-26 total £107,079m (current £100,093m, capital £6,986m)

> England | 81284 | 88137 | 93851 | 101096 | 107079 | 73797 | 79758 | 83822 | 93556 | 100093 | 7487 | 8379 | 10029 | 7539 | 6986

**Fact:** Scotland 2025-26 total £11,978m

> Scotland | 10295 | 10838 | 11370 | 12189 | 11978 | 9225 | 9773 | 10222 | 10541 | 10633 | 1069 | 1065 | 1148 | 1648 | 1345

**Fact:** Wales 2025-26 total £6,174m

> Wales | 5219 | 5235 | 5559 | 5898 | 6174 | 4793 | 4772 | 4977 | 5356 | 5595 | 426 | 463 | 582 | 542 | 580

**Fact:** Northern Ireland 2025-26 total £4,560m

> Northern Ireland | 3350 | 3426 | 3729 | 4067 | 4560 | 3095 | 3160 | 3406 | 3678 | 4124 | 255 | 266 | 323 | 390 | 436

**Fact:** A.21 Scotland, spending body (education is 9th figure column): Scottish Government 2,896

> Scottish Government (1) | 1280 | 1280 | - | - | 4423 | 3488 | 541 | 3 | - | 738 | 2205 | 472 | 1218 | 20936 | 257 | 2896 | 6431 | 41401

**Fact:** A.21 Scottish local government education 9,059

> Scottish local government | 670 | 670 | - | 5 | - | 1787 | 591 | - | - | 56 | 1140 | 883 | 2010 | - | 888 | 9059 | 6404 | 21704

**Fact:** A.21 Welsh local government education 4,552

> Welsh local government | 375 | 375 | - | 4 | 1400 | 827 | 220 | - | - | 62 | 545 | 534 | 1187 | - | 396 | 4552 | 4349 | 13624

### B41a. Country and regional analysis 2026: B tables (education by level)

- Type: accredited official statistics
- Issuer: HM Treasury
- Date: 18 November 2026
- URL: https://assets.publishing.service.gov.uk/media/6afb14d1ccb3ea58ac8743b2/CRA_2026_Chapter_B_tables_.xlsx
- Accessed: 2026-12-23
- Pinpoint: sheets B.1 to B.4, function 9; £ million; the last figure in each row is 2025-26
- File: b-craB.txt
- Note: The B tables' education totals equal table A.13 (B41). Do not compare nations below the total: see the two footnotes.

**Fact:** Education includes tertiary education (England row, 2025-26 last)

> 9.4 Tertiary education | 2433 | 2502 | 5155 | 2795 | 2556

**Fact:** Footnote 1: levels are not reported the same way in each nation

> Although accurate at the functional level, differences between countries at the lower sub-functional level will reflect the different structures departments and Devolved Authorities use when reporting data to HM Treasury, in addition to any actual policy differences which may exist.

**Fact:** Footnote 3: England's academies are all recorded as secondary

> The Department for Education is currently recording all central government academy expenditure as ‘Secondary Education’, across all years presented.

### B42. Public Expenditure Statistical Analyses 2026

- Type: official statistics
- Issuer: HM Treasury
- Date: July 2026
- URL: https://assets.publishing.service.gov.uk/media/6a608addf869f6a53d0c89ef/PESA_2026_Accessible.pdf
- Accessed: 2026-12-23
- Pinpoint: Annex definitions; para 9.22; Table footnote on academies
- File: b-pesa.txt

**Fact:** Definition: identifiable expenditure

> Identifiable expenditure is expenditure that can be recognised as having been incurred for the benefit of individuals, enterprises or communities within a particular country or region. Examples are most health and education services, and spending on social security and

**Fact:** 9.22 Attributed by who benefits

> 9.22 Identifiable expenditure is attributed to a specific country or region using the ‘for’ basis wherever possible, which records the regions that benefited from the spending or whom the spending was for, rather than simply the location where the spending took place (the ‘in’ basis). Where it is not possible to allocate spending to regions on a ‘for’ basis, the ‘in’ basis is used instead.

**Fact:** All central academy spending recorded as secondary

> The Department for Education is currently recording all central government academy expenditure as ‘Secondary Education’, across all years presented. While secondary schools currently account for the largest population in the academy sector, it is recognised that this will also cover some schools in primary and other functional categories.

### B43. LA and school expenditure: financial year 2024-25

- Type: official statistics
- Issuer: Department for Education (DfE), England
- Date: Published 11 December 2025; updated 30 June 2026
- URL: https://explore-education-statistics.service.gov.uk/find-statistics/la-and-school-expenditure
- Accessed: 2026-12-23
- Pinpoint: background; headlines
- File: b-ees_la-and-school-expenditure.txt

**Fact:** Excludes academies

> This release does not include expenditure by academies. The number of schools that have converted to academies continues to increase, therefore caution should be exercised when drawing comparisons over time.

**Fact:** Series is being ended

> Given low engagement with the release, user feedback, and availability of data through other routes, we are going ahead with our plans to cease the publication of this official statistics series going forward.

**Fact:** LA maintained school income £25.8 billion, FY 2024-25

> In the financial year 2024-25, the total income of LA maintained schools was £25.8 billion, 0.3% higher than in 2023-24, and equates to £8,180 per pupil, 8.1% higher than in 2023-24.

**Fact:** Self-generated income £1.5 billion (5.7%)

> Schools self-generated £1.5 billion of income in 2024-25 (5.7% of all income)

### B43a. DfE consolidated annual report and accounts 2025 to 2026

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: Published 16 December 2026
- URL: https://assets.publishing.service.gov.uk/media/6b21615efb80a545f4290e61/DfE_consolidated_annual_report_and_accounts_2025_to_2026_web_optimised.pdf
- Accessed: 2026-12-23
- Pinpoint: Figure 2, outturn by Estimate line
- File: b-dfeara.txt
- Note: Departmental outturn lines, not ages 5-16 school funding; do not add to B40. The academies sector report and accounts was not located separately.

**Fact:** 2025-26 outturn, £145.2 billion across the group

> Figure 2 presents a breakdown of outturn based on Estimate lines as a proxy to our strategic objectives, and links to SOPS notes S1 and S2.

**Fact:** Grants to LA schools and early years £43.9bn; to academies £40.1bn

> Grants to LA schools and Early Years £43.9bn Grants to academies £40.1bn

## 8. What to watch (2027-28 and later; England unless stated)


### W1. Budget 2026

- Type: agency document
- Issuer: HM Treasury
- Date: 28 October 2026
- URL: https://www.gov.uk/government/publications/budget-2026-document/budget-2026-html
- Accessed: 2026-12-23
- Pinpoint: spending review timing; devolved consequentials; PE and sport
- File: b-budget26html.txt

**Fact:** Next spending review in 2027

> The next spending review will take place in 2027.

**Fact:** No department guaranteed real-terms growth

> it is not necessarily the case that all departments will see real-terms increases at the next spending review; putting the right resources into priorities is what any responsible government does.

**Fact:** UK: Barnett consequentials of Budget 2026, £1.3 billion (Scotland £600m, Wales £450m, NI £270m)

> As a result of decisions at Budget 2026, the devolved governments are receiving an additional £1.3 billion through the operation of the Barnett formula over the Spending Review 2026 period. The Scottish Government is receiving £600 million, the Welsh Government £450 million and the Northern Ireland Executive £270 million.

**Fact:** PE and sport partnerships, England, 2027

> Funding to the Department for Education will increase by £60 million per year to contribute to the cost of new PE & Sport partnerships, due to be rolled out in England in 2027.

### W2. High needs funding: 2027 to 2028 operational guide

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 16 December 2026
- URL: https://www.gov.uk/government/publications/high-needs-funding-arrangements-2027-to-2028/high-needs-funding-2027-to-2028-operational-guide
- Accessed: 2026-12-23
- Pinpoint: section 3
- File: b-hn27.txt
- Note: Part B did not extract the 2027-28 allocation method.

**Fact:** DSG remains ring-fenced

> As the DSG is a ring-fenced grant, there should be a clear and robust audit trail

**Fact:** Allocation method is in a separate technical note

> Further information about the high needs funding allocation methodology is set out in the high needs section of the policy document for 2027 to 2028, and in the high needs allocation methodology technical note that accompanies the provisional allocations publication.

### W3. Schools operational guide: 2027 to 2028

- Type: agency document
- Issuer: Department for Education (DfE), England
- Date: 16 December 2026
- URL: https://www.gov.uk/government/publications/pre-16-schools-funding-local-authority-guidance-for-2027-to-2028/schools-operational-guide-2027-to-2028
- Accessed: 2026-12-23
- Pinpoint: NFF changes
- File: b-la27g.txt

**Fact:** 2027-28 NFF published

> The Department for Education (DfE) has published the mainstream schools national funding formula (NFF) for 2027 to 2028.

**Fact:** SBSG 26 rolled into the 2027-28 NFF

> The school budget support grant 2026 (SBSG 26) is being rolled into the schools NFF.

Also to watch: statutory override ends 31 March 2028 (B30, B32); SEND consultation response and Education for All Bill (B28, B29); Supreme Court judgment on VAT (B48); DfE review of early years funding (B33 says consultation was due by summer 2026; not checked whether it issued).

## Not found

- **Block Grant Transparency later than October 2025:** GOV.UK search API ("block grant transparency", with and without 2026) and web search showed none.
- **A newer Statement of Funding Policy than June 2025:** web search and GOV.UK search; Budget 2026 applies the existing Statement.
- **2026 SEND Act:** none. Searched GOV.UK for the white paper, consultation and bill; web search.
- **Official funder-share table (UK government / devolved / local) for school funding:** checked B36, B40-B43a. None gives one.
- **Academies-sector accounts or spending statistics for 2024-25 or later:** GOV.UK search (three wordings) and two guessed explore-education-statistics addresses (404). The statistics index page was not opened; do that before stating none exists.
- **DSG 2026-27 high needs block national total:** not extracted; the allocation tables were not downloaded.
- **Precept or other direct local tax for schools:** none seen in the finance regulations or section 251 guidance; no source states the negative.
- **s. 6(2) commencement wording for the 2025 rating Act:** section fetched (b-ndr6.txt) but no date quoted.

## Conflicts

- **Schools budget size:** section 251 gives a £76.2 billion schools budget (FY 2026-27, includes early years, high needs, academy share before recoupment) against £65.9 billion in B40 (ages 5-16 DfE grants). Different coverage, not a contradiction; never mix them.
- **DfE school funding 2026-27 totals are provisional:** B40 says it omits SEND reform money announced later (B16, B28).
- **2025-26 total spending on services:** PESA July 2026 has £1,227,648 million and CRA November 2026 £1,231,974 million (CRA explanatory notes, source-text/b-craexp.txt); CRA carries later revisions.
- **Education Act 1996 s. 463(1):** the printed exclusion clause appears defective (see B44).

## Owner to open by hand

- Education Act 2002 s. 172 as enacted, if the s. 463 exclusions matter (legislation.gov.uk is open; not fetched).
- Education for All Bill, status on https://bills.parliament.uk (not requested; parliament hosts partly blocked): has it been introduced, and on what date?
- DfE written answer on the Bill timetable: https://questions-statements.parliament.uk/written-questions/detail/2026-11-10/41871 (seen only as a search excerpt).

---

# United Kingdom source packet, Part C: Scotland

Researcher: source-researcher (Part C). Accessed 2026-12-23. No page text is drafted here. Year in scope: 2026-27. "FY" means financial year, April to March. 2027-28 material is under "What to watch".

## How these were retrieved

Plain curl requests only. gov.scot and cosla.gov.uk were not requested. www.south-ayrshire.gov.uk and www.improvementservice.org.uk answered robots.txt with a bot check and were not requested further. One SPICe 2021 briefing redirected to a bot check on webarchive.nrscotland.gov.uk and was dropped. Scottish Parliament papers often cite gov.scot documents; those citations are second-hand and the originals are listed for the owner.

**How "in force" was checked:** for each Act or instrument, the legislation.gov.uk page's own "Changes to legislation" notice; for the 2026 finance order, title searches for a later amending order and its changes-affecting feed (none found on 2026-12-23).

---

## 1. Law


### C1. Education (Scotland) Act 1980, s. 1


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text displayed 2026-12-23
- URL: https://www.legislation.gov.uk/ukpga/1980/44/section/1
- Accessed: 2026-12-23
- Pinpoint: s. 1(1), (5)(a)
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. 
- File: c-ed1980-s1.txt


**Fact:** Education authorities have the duty to secure school education

> (1)Subject to [F1subsections [F2(1A)] and (2A)] below, it shall be the duty of every education authority to secure that there is made for their area adequate and efficient provision of school education and further education.


**Fact:** "School education" includes early learning and childcare, special educational needs and Gaelic

> (5)In this Act— (a)F13“school education” means progressive education appropriate to the requirements of pupils . . ., regard being had to the age, ability and aptitude of such pupils, and includes— [F14(i)early learning and childcare;] [F15(ii)provision for special educational needs;] [F16(iii)Gaelic learner education and Gaelic medium education,]


### C2. Education (Scotland) Act 1980, s. 135(1), "education authority"


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/ukpga/1980/44/section/135
- Accessed: 2026-12-23
- Pinpoint: s. 135(1)
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. 
- File: c-ed1980-s135.txt


**Fact:** Education authorities are the councils

> “education authority” means a [F7council constituted under section 2 of the Local Government etc. (Scotland) Act 1994], and “area” in relation to an education authority shall be construed accordingly;


### C3. Local Government etc. (Scotland) Act 1994, s. 2


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/ukpga/1994/39/section/2
- Accessed: 2026-12-23
- Pinpoint: s. 2(1)
- Nation and extent: Scotland. Revised text; page says no known outstanding effects for this provision.
- File: c-lge1994-s2.txt


**Fact:** One council per local government area

> (1)For every local government area there shall be a council consisting of a convener and councillors.


### C4. Standards in Scotland's Schools etc. Act 2000, s. 8, delegation schemes


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/asp/2000/6/section/8
- Accessed: 2026-12-23
- Pinpoint: s. 8(1)-(3) and textual amendment F1
- Nation and extent: Scotland. Revised text; page says no known outstanding effects for this provision.
- File: c-sssa2000-s8.txt


**Fact:** Each authority must have a scheme delegating management of a school budget share to the headteacher

> (1)An education authority shall have a scheme for delegating to the headteacher of a school— (a)managed by them; and (b)of a category of school which is stated in the scheme to be covered by the scheme, management of that share of the authority’s budget for a financial year which is available for allocation to individual schools and is appropriated for the school; or management of part of that share.


**Fact:** What the scheme delegates

> (2)The scheme— (a)shall delegate to the headteacher the preparation of the school [F1improvement] plan; and (b)may also so delegate such other management functions in relation to the school as the authority think fit. (3)The scheme shall require that the headteacher exercise the delegated functions in a manner consistent with the education authority’s duties under section 3(2) of this Act.


**Fact:** Amendment history shown on the page: one textual amendment, by the Education (Scotland) Act 2016

> F1Word in s. 8(2)(a) substituted (1.8.2017) by Education (Scotland) Act 2016 (asp 8), ss. 3(6), 33(2); S.S.I. 2017/164, reg. 2, sch.


### C5. Standards in Scotland's Schools etc. Act 2000, s. 7


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/asp/2000/6/section/7
- Accessed: 2026-12-23
- Pinpoint: s. 7(2)
- Nation and extent: Scotland. Revised text; page says no known outstanding effects for this provision.
- File: c-sssa2000-s7.txt


**Fact:** Authorities review each school they manage and must remedy unsatisfactory performance

> (2)An education authority shall, as respects each school managed by them, from time to time review the quality of education which the school provides; and if, having regard to the measures and standards of performance for the time being defined by them under subsection (1) above and relevant to the school, they conclude in any such review that the school is not performing satisfactorily they shall take such steps as appear to them to be requisite to remedy the matter.


### C6. Local Government Finance Act 1992, Schedule 12 (revenue support grant and non-domestic rates)


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/ukpga/1992/14/schedule/12
- Accessed: 2026-12-23
- Pinpoint: Sch. 12 paras 1-3, 9. Text still says "Secretary of State"; the 2026 Order footnote records transfer to Scottish Ministers (C8)
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. Listed unapplied effects are Welsh (2024 asc 6) and s. 6(2)(ea), not Schedule 12.
- File: c-lgfa1992-sch12.txt


**Fact:** Ministers set each council's grant and rate income by order

> (2)The amount of revenue support grant payable in respect of a financial year to a local authority so specified shall be such amount as is determined in relation to that authority by order made by the Secretary of State.


**Fact:** Consultation and parliamentary approval (as printed, unmodified)

> (2)Before making a local government finance order the Secretary of State shall consult such associations of local authorities as appear to him to be appropriate. (3)A local government finance order together with a report of the considerations which led to its provisions shall be laid before the House of Commons but shall have no effect until approved by a resolution of that House.


**Fact:** Distributable amount of non-domestic rate income is fixed in the order

> (4)In any local government finance order in respect of that year the Secretary of State shall specify the amount arrived at under this paragraph (the distributable amount for the year).


### C7. Local Government Finance Act 1992, s. 70 (council tax)


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/ukpga/1992/14/section/70
- Accessed: 2026-12-23
- Pinpoint: s. 70(1)-(2)
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. Listed unapplied effects do not concern s. 70.
- File: c-lgfa1992-s70.txt


**Fact:** Each council imposes council tax

> (1)In respect of the financial year 1993-94 and each subsequent financial year, each local authority in Scotland shall impose a tax which— [F1(a)shall be known as the council tax of the council which set it;] (b)shall be payable in respect of dwellings situated in that authority’s area.


**Fact:** Council tax meets expenses not met otherwise

> (2)The expenses of a local authority in discharging functions under any public general Act, so far as not met otherwise or so far as not otherwise provided for in any such Act, shall be met out of the council tax imposed by the local authority under this Part.


### C8. Local Government Finance (Scotland) Order 2026, SSI 2026/118


- Type: statutory instrument
- Issuer: legislation.gov.uk (Scottish Ministers)
- Date: made 3 March 2026, in force 4 March 2026
- URL: https://www.legislation.gov.uk/ssi/2026/118/made
- Accessed: 2026-12-23
- Pinpoint: arts 2-4, Schs 1-2, footnote 1
- Nation and extent: Scotland. Made version only (page says it is only available in original format). No amending order found by title search; changes-affecting feed empty.
- File: c-lgfo2026.txt


**Fact:** Enabling power

> The Scottish Ministers make the following Order in exercise of the powers conferred by paragraphs 1 and 9(4) of schedule 12 of the Local Government Finance Act 1992(1) and all other powers enabling them to do so.


**Fact:** Approved by the Scottish Parliament

> In accordance with section 2(3) of that schedule(2), a draft of this Order has been laid before, and approved by resolution of, the Scottish Parliament.


**Fact:** Non-domestic rate income distributed, FY 2026-27: £3,474,000,000

> 3.—(1) The distributable amount of non-domestic rate income arrived at under paragraph 9 of schedule 12 of the Local Government Finance Act 1992 in respect of the financial year 2026-2027 is £3,474,000,000.


**Fact:** Revenue support grant and NDR totals, FY 2026-27 (unit £m): 11,214.339 and 3,474.000. Not education-specific

> | Scotland Total | 11,214.339 | 3,474.000


**Fact:** One council row, showing the order gives each council a single unhypothecated figure for each stream (£m)

> | Glasgow City | 1,340.488 | 443.947


**Fact:** The order also redetermines 2025-26 grant

> (c) redetermines the amount of the revenue support grant payable to each local authority in respect of the financial year 2025-2026 (article 4 and schedule 2)


### C9. Education (Scotland) Act 2016, s. 21 and Education (Scotland) Act 1980, s. 2ZA (learning hours)


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/ukpga/1980/44/section/2ZA
- Accessed: 2026-12-23
- Pinpoint: 1980 Act s. 2ZA(1) and F1; inserted by 2016 asp 8 s. 21
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. 
- File: c-ed1980-s2za.txt


**Fact:** Authorities must make at least the "prescribed" learning hours available. No regulations prescribing a number were found (see Not found)

> (1)An education authority and the managers of a grant-aided school must secure that no fewer than the prescribed number of learning hours (the “prescribed hours”) are made available during each school year to each pupil for whose school education the authority is, or the managers are, responsible (but subject to subsection (3)).


**Fact:** Commencement

> F1S. 2ZA inserted (1.8.2016 for specified purposes, 29.3.2023 in so far as not already in force) by Education (Scotland) Act 2016 (asp 8), ss. 21(2), 33(2); S.S.I. 2016/192, reg. 2, sch.; S.S.I. 2023/74, reg. 2


### C10. Schools General (Scotland) Regulations 1975, reg. 5


- Type: statutory instrument
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/uksi/1975/1135
- Accessed: 2026-12-23
- Pinpoint: reg. 5 (substituted 1987)
- Nation and extent: Scotland. Revised text; page says no known outstanding effects for this provision.
- File: c-sgr1975.txt


**Fact:** Minimum of 190 school days a year

> 5. An education authority shall, except where prevented by circumstances outwiththeir control, secure that every school under their management shall be open for at least– (a)198 school days (excluding Saturdays and Sundays) in the school year which ends on 31st July 1987; and (b)190 school days (excluding Saturdays and Sundays) in each subsequent school year.]


### C11. Education (Scotland) Act 2025, contents


- Type: statute
- Issuer: legislation.gov.uk
- Date: asp 2025/11
- URL: https://www.legislation.gov.uk/asp/2025/11/contents
- Accessed: 2026-12-23
- Pinpoint: Contents
- Nation and extent: Scotland. Contents page only; used to show subject matter (qualifications body and inspectorate), not funding.
- File: c-edsa2025-contents.txt


**Fact:** Part 1 creates Qualifications Scotland

> Part 1 Qualifications Scotland Establishment 1.Qualifications Scotland


## 2. The local government settlement, FY 2026-27


### C12. SPICe briefing SB 26-60, Local Government Finance: facts and figures 2026


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 27 August 2026
- URL: https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2026/8/27/sb-2660
- Accessed: 2026-12-23
- Pinpoint: sections on allocation, Green Book, components, spending
- Nation and extent: Scotland
- File: c-sb2660.txt


**Fact:** General Revenue Grant is around 60% of day-to-day spending

> Nevertheless, around 60% of local government's day-to-day spending comes in the form of a General Revenue Grant from the Scottish Government. This is announced in the Scottish Budget and MSPs vote on the final allocation of funding in February each year.


**Fact:** Total funding package £15.7 billion, FY 2026-27 (whole of local government, all services)

> As of February 2026, the Scottish Government is providing local government with an overall funding package of £15.7 billion in 2026-27.


**Fact:** Total revenue funding £17.1 billion, FY 2026-27: GRG, ring-fenced grants, forecast NDR and assumed council tax

> The outcome of Ministerial decisions determined that councils should have a total of £17.1 billion revenue funding in 2026-27, a figure that includes General Revenue Grant, ring-fenced grants, forecasted non-domestic rates revenue and assumed council tax income


**Fact:** Combined settlement allocation of GRG, NDR and ring-fenced grants, about £15 billion, FY 2026-27

> Revenue settlements to individual local authorities, as documented in the Scottish Government's finance circulars, include General Revenue Grants, non-domestic rates income and ring-fenced (specific) grants. Overall, this combined revenue allocation comes to around £15 billion in 2026-27.


**Fact:** General revenue funding components, FY 2026-27 estimate (£m): GRG 11,226 (61%), NDR 3,474 (19%), council tax 3,547 (19%), total 18,305

> | Component | 2026-27 (estimate) (£m) | % of total General Fund | General Revenue Grant (GRG) | 11,226 | 61% | Non-domestic rates (NDR) Distributable Amount | 3,474 | 19% | Council Tax | 3,547 | 19% | General revenue funding | 18,305 | 100%


**Fact:** Green Book: data and weighted formulas apportion each council's share

> The Scottish Government uses various data and weighted formulas to apportion a share of funding to each of Scotland's 32 councils2Scottish Government. (2026, February 26). Green Book: Scottish Local Government Finance Settlement 2026-27: Funding Allocation Formula. Retrieved from https://www.gov.scot/publications/scottish-local-government-finance-green-book-2026-27/. These are contained within a 73 page document known as the Green Book.


**Fact:** About 140 services; indicators include pupil numbers, deprivation, rurality

> The formula considers around 140 local authority services - for example, early learning and childcare, adult support and protection, road maintenance, etc - each having different data sets and formulas applied to assess relative need. Many of these indicators are related to population or school pupil numbers, but other factors such as deprivation levels and rurality, road length and homelessness may be taken into account depending on the service being considered.


**Fact:** Main funding floor

> An important part of the settlement process is the main funding floor calculation, which provides a degree of stability for all local authorities where the alignment of funding with relative need results in a lower-than-average change in the year-to-year funding.


**Fact:** The service-by-service build-up is not a spending instruction: councils decide

> Please note that while the Green Book sets out how the allocations are calculated (by building up from calculations at the level of individual services), this does not determine how local authorities should spend their budgets. This is entirely a matter for individual local authorities and they do not need to reflect the Green Book allocations for individual services in their budget decisions.


**Fact:** Grant is the residual after estimated council tax and NDR are subtracted

> Once the total revenue funding for each local authority is calculated, the Scottish Government subtracts estimated council tax and non-domestic rates income from each of the 32 amounts. What remains is the value of revenue grant each council will receive, mainly in the form of General Revenue Grants.


**Fact:** Budget Bill sets the total; the order distributes it

> The Budget Bill determines the overall funding for local government and the finance order determines the distribution to local authorities.


### C13. SPICe briefing SB 18-60, Local Government finance: the Funding Formula and local taxation income


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 9 November 2018. Older: describes the 2018-19 method. The current Green Book is on gov.scot (owner list)
- URL: https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2018/11/9/sb-1860/pdf
- Accessed: 2026-12-23
- Pinpoint: pages 3-4, 9-15
- Nation and extent: Scotland
- File: c-sb1860.txt


**Fact:** GAE is a needs-based method for allocating total revenue funding

> Grant Aided Expenditure (GAE) is a 'needs-based' methodology used to allocate total revenue funding, pre-determined by the Scottish Government, equitably amongst local authorities on the basis of relative need.


**Fact:** GAE plus Special Islands Needs Allowance form Estimated Service Expenditure

> • Estimated Service Expenditure combines GAE with the Special Islands Needs Allowance, which compensates local authorities which are partly or wholly comprised of islands, for the additional costs of island communities which are not already accommodated for, or only partially accommodated for, in the needs-based


**Fact:** Order of calculation: need formula, main floor, deduct council tax, NDR and specific grants to get GRG, then 85% floor

> The Scottish Government estimates how much local government needs to fund the services it provides. It then applies a needs-based formula to allocate the total available funding. Once these initial allocations are calculated, the Scottish Government adjusts these initial figures using the Main Funding Floor, to ensure that no council is disproportionately disadvantaged in its year-on-year funding allocations. This provides those local authorities with reducing need an opportunity to reduce their spending to match their reducing funding. From this total, Council Tax income, Distributable Non-Domestic Rates income, and specific revenue grants are deducted to obtain the General Resource Grant (GRG), which together with the Distributable Non-Domestic Rates income makes up the guaranteed non-ring-fenced funding the Scottish Government provides to local government. A further funding floor is applied to ensure that no local authority receives less than 85% of the Scottish average of per head Revenue funding, and finally, a figure for Distributable revenue funding is reached.


**Fact:** Total is decided first; GAE only sets shares

> It's important to note that, since 2008-09, the total funding settlement for local authorities has been decided first, which dictates a level of TEE. GAE does not decide the total of TEE, rather the proportions within it.


**Fact:** Main floor is self-financing

> An important part of the Local Government Finance Settlement is the Main floor calculation, which is a self financing mechanism that ensures a local authority's funding allocation will not fall by more than a set amount from the previous year. The floor works by reallocating some of the initial needs-based funding between local authorities. Those authorities with grant changes which fall above an agreed minimum contribute to the floor (in proportion to the quantum of their total grant), and those below the minimum receive this money to raise them to the agreed floor level.


**Fact:** 85% floor: no council below 85% of the Scottish average per head of revenue support

> As part of the 2012-15 Local Government Finance Settlement, the Scottish Government made the commitment that no local authority will receive less than 85% of the Scottish average per head in terms of Revenue support. This has continued to apply for all subsequent settlements.


**Fact:** GAEs are not targets and not ring-fenced

> The Client Group Approach does not determine the level of provision in absolute terms, nor its allocation between different GAE services. GAEs are not targets, and are not ring- fenced. For example, Aberdeen City does not have to spend its ‘Nursery School Teaching Staff’ GAE or even ‘Education’ GAE on that sub-service or service.


**Fact:** Secondary school teaching staff: the only indicator is the number of secondary pupils

> For Secondary School Teaching Staff, there is only only primary indicator (number of secondary school pupils) and no secondary indicator.


**Fact:** Primary school teaching staff: primary pupils, adjusted for share of pupils in small schools

> Primary School Teaching Staff has one primary indicator (primary sector pupils), and a secondary indicator (percentage of pupils in small schools).


**Fact:** Meaning of the small-schools adjustment

> For instance, GAE for primary school teaching staff is adjusted by a secondary indicator which takes account of the higher ratio of staff to pupils in rural areas.


### C14. Audit Scotland, Local government budgets 2026/27 and Scottish Budget supplement


- Type: agency document
- Issuer: Audit Scotland / Accounts Commission
- Date: February 2026 (supplement 2)
- URL: https://audit.scot/uploads/2026-02/nr_260212_lg_financial_bulletin_supp2.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraphs 15-17
- Nation and extent: Scotland
- File: c-as-bulletin2.txt


**Fact:** Baselined money still carries policy expectations

> The Verity House Agreement between the Scottish Government and COSLA included a commitment to baseline ring-fenced grants into the General Revenue Grant (GRG). Although baselined into the GRG, councils are still expected to direct funding towards these policies and statutory duties, reducing their flexibility over the GRG to support local spending priorities.


**Fact:** £244 million of teachers' pay baselined into GRG in 2026/27; Gaelic (£4.5 million), PEF (£130 million) remain ring-fenced

> Significant items baselined have included: £522 million for early learning and childcare expansion (2024/25); £125 million to support the living wage for social care workers (2025/26); and £244 million for teachers’ pay (2026/27) (Exhibit 3, page 7). Specific Revenue Grants for Gaelic (£4.5 million), Pupil Equity Funding (£130 million) and Criminal Justice Social Work (£86.5 million) remain ring-fenced.


## 3. School budgets and Devolved School Management (DSM)

No national school funding formula was found. National GAE shares money among councils (C13); each council's DSM scheme then allocates to its schools (C4). The national DSM guidelines are on gov.scot (owner list). C15 is ONE council, West Lothian, primary and early learning sector, shown as an illustration only.


### C15. West Lothian Council, Devolved School Management Finance Manual, ELC and Primary Sectors (one council only)


- Type: agency document (council)
- Issuer: West Lothian Council
- Date: updated August 2026
- URL: https://www.westlothian.gov.uk/media/53552/Devolved-School-Management-Early-Learning-Childcare-and-Primary/pdf/ELC___Primary_Sectors.pdf
- Accessed: 2026-12-23
- Pinpoint: ss. 1.1, 1.2, 2.1.2, 2.2.1, 2.4, 3
- Nation and extent: West Lothian, Scotland. Primary sector. Do not generalise.
- File: c-wl-dsm.txt


**Fact:** Underspend carried forward: at most 1%

> The maximum under-spend that may be carried forward is set at 1% of all fully devolved budget headings.

**Fact:** Scheme sets the allocation method; the headteacher decides use

> The Scheme of Devolved School Management provides the method of calculating how resources are allocated to schools on the basis of clearly defined allocation criteria. Responsibility for determining how this budget will be allocated within the school however, rests with each Head Teacher, and the Scheme does not provide a prescriptive guide to how resources will be used within each school.


**Fact:** National DSM guidelines, published 2019, help councils develop their own schemes

> The Guidelines have been devised to help Local Authorities develop their own Devolved School Management (DSM) schemes.


**Fact:** Many budgets follow pupil rolls

> A significant number of budgets within all school sectors are based on pupil roll numbers.


**Fact:** Primary teaching staff follow a class-structure staffing model

> On an annual basis Pupil Placement will determine an indicative staffing model based on projected school rolls for the new academic year and budget allocations will be provided to schools on this basis.


**Fact:** Support for learning allocation: roll, SIMD deprivation score, pupils at Level 3

> Schools receive an allocation to support pupils with additional support for learning needs based on: • Roll – revised every two years • SIMD (Scottish Index of Multiple Deprivation) scores – revised every two years • The number of pupils at Level 3 on the Continuum of Support – revised annually


**Fact:** Some spending is not devolved

> Whilst headteachers are given maximum flexibility over their budgets, there are areas of expenditure that are generally not considered suitable for devolution. The reasons for this may include, but are not limited to: areas outside the influence of a headteacher, areas that are too bureaucratic, have unacceptable levels of risk, benefit from economies of scale, require professional expertise, are complex by their nature.


## 4. Pupil Equity Funding and the Scottish Attainment Challenge

The 2026-27 per-pupil rate and the national operational guidance are on gov.scot only (owner list). A search summary gave a rate; it is not a source and is not recorded.


### C16. Education Scotland, The Attainment Scotland Fund


- Type: agency document
- Issuer: Education Scotland
- Date: page undated, read 2026-12-23
- URL: https://education.gov.scot/learning-in-scotland/scottish-attainment-challenge/the-attainment-scotland-fund/
- Accessed: 2026-12-23
- Pinpoint: Strategic Equity Funding; Pupil Equity Funding
- Nation and extent: Scotland. Year not stated on page.
- File: c-edu-asf.txt


**Fact:** PEF goes to schools, for pupils in P1 to S3 known to be eligible for free school meals

> Pupil Equity Funding is allocated directly to schools and targeted at closing the poverty related attainment gap. Every council area is benefitting from Pupil Equity Funding and 97% of schools in Scotland have been allocated funding for pupils in P1 to S3 known to be eligible for free school meals.


**Fact:** Spent at headteacher discretion, with the council, under national guidance

> This funding is to be spent at the discretion of the head-teacher working in partnership with each other and their local authority, with PEF national operational guidance designed to help support those plans.


**Fact:** Strategic Equity Funding: £43 million a year across all 32 councils

> All 32 local authority areas have a clear role to play and will share £43 million annually, to invest in approaches to achieving the mission of the Scottish Attainment Challenge.


### C17. Education, Children and Young People Committee, budget scrutiny paper ECYP/S6/26/3/1


- Type: secondary (SPICe paper for committee)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 21 January 2026
- URL: https://www.parliament.scot/~/media/committ/12243/20260121_Paper-1_Cover-Note
- Accessed: 2026-12-23
- Pinpoint: pp. 18, 21-23
- Nation and extent: Scotland. Budget figures FY, £m, Scottish Government budget lines.
- File: c-ecyp-jan26.txt


**Fact:** PEF about £130m, distributed via councils using past free-meal data

> • Pupil Equity Fund – around £130m and distributed to schools via local authorities using past FSM data.


**Fact:** SEF £43.0m (2025/26); continued into 2026-27

> • Strategic Equity Fund £43.0m in 2025/26 and distributed to local authorities based on DWP/ HMRC Children in Low Income Families (CILIF) data • Care Experienced Children and Young People fund circa £10.5m in 2025/26. • National Programmes up to £5m in 2025/26 The budget includes provision for this funding to continue in 2026-27.


**Fact:** Schools capital and PPP/LEIP revenue payments: £100.9m in 2026-27

> Schools Unitary Charges covers Scottish Government revenue funding commitments to local authorities to cover unitary charge payments for the Public Private Partnership (PPP) funded projects in the Scotland’s Schools for the Future programme (SSF), and outcomes-based funding payments for Learning Estate Investment Programme (LEIP) projects. The total for 2026-27 is planned to be £100.9m.


**Fact:** Jordanhill £10.7m and St Mary's Music School £2.4m, FY 2026-27

> Resource funding for Jordanhill (total £10.7m in 2026-27) and St Mary’s Music school (£2.4m)


### C18. Committee cover note, Scottish Attainment Challenge


- Type: secondary (SPICe paper for committee)
- Issuer: Scottish Parliament (parliament.scot)
- Date: date not printed in quoted part; describes funding set to 2025-26
- URL: https://www.parliament.scot/~/media/committ/10054/Paper-3--SAC-Session-Cover-Note
- Accessed: 2026-12-23
- Pinpoint: PEF, SEF and future-metric sections
- Nation and extent: Scotland
- File: c-sac-note.txt


**Fact:** PEF allocations use estimated free-meal eligibility by school; decisions are school-level

> PEF allocations are based on estimates of statutory eligibility for free school meals at a school level. Decision making on how to spend PEF lies at the school level.


**Fact:** Multi-year SAC allocations ran to 2025-26

> The funding for both SEF and PEF were set out up to 2025-26.


**Fact:** A new school-level metric may be needed as universal free meals expand

> The response noted that the expansion of universal FSM in primary schools will mean that a different approach may be required to allocate school level national funding in the future.


### C19. Scottish Parliament Official Report, 23 September 2026


- Type: official report (ministerial statement)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 23 September 2026
- URL: https://www.parliament.scot/api/sitecore/CustomMedia/OfficialReport?meetingId=20245
- Accessed: 2026-12-23
- Pinpoint: columns 14-16 (S7O-00269)
- Nation and extent: Scotland
- File: c-or-sep26.txt


**Fact:** About £130 million of PEF in 2026-27

> Further investment this year, including £130 million of pupil equity funding, is helping to empower headteachers to best support the needs of their pupils.


**Fact:** Funding beyond 2026-27 not decided at that date

> No decisions have been made on budgets, which are yet to be decided, but I am committed to continuance of the Scottish attainment challenge


## 5. Teacher numbers, class contact time, learning hours


### C20. Education, Children and Young People Committee, Official Report, 21 January 2026


- Type: official report
- Issuer: Scottish Parliament (parliament.scot)
- Date: 21 January 2026
- URL: https://www.parliament.scot/api/sitecore/CustomMedia/OfficialReport?meetingId=20027
- Accessed: 2026-12-23
- Pinpoint: Cabinet Secretary opening and answers
- Nation and extent: Scotland. FY 2026-27 draft budget.
- File: c-or-jan26.txt


**Fact:** Budget protects teacher numbers, funds contact-time pilots, up to £200 million for the Attainment Challenge including PEF

> The budget protects teacher numbers and allocates funding for the development of local pilots that work towards the delivery of reduced class contact time. Up to £200 million will be invested to maintain the Scottish attainment challenge, including pupil equity funding.


### C21. Scottish Parliament Official Report, 24 June 2026


- Type: official report
- Issuer: Scottish Parliament (parliament.scot)
- Date: 24 June 2026
- URL: https://www.parliament.scot/api/sitecore/CustomMedia/OfficialReport?meetingId=20183
- Accessed: 2026-12-23
- Pinpoint: columns 25-26 (S7O-00124)
- Nation and extent: Scotland
- File: c-or-jun26.txt


**Fact:** £186.5 million to protect teacher numbers, 2026-27

> our 2026-27 budget provides local 25 24 JUNE 2026 26 authorities with an additional £186.5 million to protect teacher numbers.


### C22. Cabinet Secretary letter on teacher numbers, pupil support staff and learning hours (2023-24)


- Type: official correspondence
- Issuer: Scottish Government (published by parliament.scot)
- Date: 2023 (concerns 2023-24; historical precedent, NOT 2026-27 terms)
- URL: https://www.parliament.scot/-/media/files/committees/education-children-and-young-people-committee/correspondence/2023/protecting-teacher-numbers--learning-hours.pdf
- Accessed: 2026-12-23
- Pinpoint: pp. 1-3
- Nation and extent: Scotland. FY 2023-24.
- File: c-cs-teachers2023.txt


**Fact:** Funding made conditional (£233.5 million in 2023-24)

> This funding will be maintained in full, but from April 2023 both components (giving a total allocation in 2023-24 of £233.5 million) will now be conditional upon the successful delivery of the following expectations.


**Fact:** Right to recover or withhold

> In the event of these requirements not being met, then the Scottish Government reserves the right to recover or withhold relevant monies allocated to individual authorities for these purposes.


### C23. Petition PE2103 papers, with Cabinet Secretary submission of 10 January 2025


- Type: committee paper
- Issuer: Scottish Parliament (parliament.scot)
- Date: 2025
- URL: https://www.parliament.scot/~/media/committ/10681/Petition-PE2103
- Accessed: 2026-12-23
- Pinpoint: Annexe C
- Nation and extent: Scotland
- File: c-pe2103.txt


**Fact:** December 2024 agreement: restore teacher numbers to 2023 levels, freeze learning hours, progress on class contact

> We have committed to working together to restore teacher numbers to 2023 levels next year, and freeze learning hours which will support the learning experience for pupils across Scotland. In addition, we have also agreed to make meaningful progress towards reducing class contact time for teachers,


**Fact:** Statutory minimum learning hours still to be worked on

> I would also like to make you aware that Scottish Ministers have also agreed with local government to work together on proposals to establish a statutory minimum number of learning hours, to understand the definition of a “learning hour”, and the impact of this ambition on Councils currently providing a lower number of learning hours.


### C24. Education and Gaelic Committee report on reducing class contact time, EGS072026R02


- Type: committee report
- Issuer: Scottish Parliament (parliament.scot)
- Date: 5 November 2026
- URL: https://www.parliament.scot/chamber-and-committees/committees/committee-reports/eg/2026/11/5/egs072026r02
- Accessed: 2026-12-23
- Pinpoint: background and teacher-numbers sections
- Nation and extent: Scotland
- File: c-egs-report.txt


**Fact:** Current week: 35 hours, up to 22.5 of class contact

> Fulltime teachers in Scotland are contracted to work a 35 hour week, of which up to 22.5 hours is currently allocated to class contact.


**Fact:** 2024 funding commitment of £186.5m including £145.5m, plus £28m for ASL staff

> The Scottish Government committed to increase the funding available to local government to £186.5m including £145.5m in full in 2024-25 as well as additional funding of £28 million from 2025-2026 to develop the Additional Support for Learning (ASL) education workforce.


**Fact:** COSLA cost estimate for reduced contact time (as quoted by the committee): £250-310 million a year

> COSLA estimates the annual cost of the policy to be “up to £250-310M per year.”


**Fact:** Committee notes no extra funding for it in the Spending Review

> There is no mention of the additional funding required to implement the commitment to reduce class contact time.


### C25. SNCT Joint Agreement on the Reduction of Class Contact Time


- Type: collective agreement
- Issuer: Scottish Negotiating Committee for Teachers (Scottish Government, COSLA, teachers' side)
- Date: 21 May 2026 (date from C24; not printed in the PDF text)
- URL: https://www.snct.org.uk/library/3607/Joint%20Agreement%20on%20RCCT.pdf
- Accessed: 2026-12-23
- Pinpoint: Implementation Timetable; Funding
- Nation and extent: Scotland. Academic years. An agreement, not legislation.
- File: c-snct-rcct.txt


**Fact:** 90 minutes a week reduction, phased

> Parties agree to introduce a national reduction of class contact time (RCCT) of 90 minutes per week.


**Fact:** Primary and special: 21 hours from August 2027

> All primary teachers and teachers in special schools will have a maximum weekly class contact time of 21 hours from the commencement of the academic year in August 2027.


**Fact:** Secondary: 21 hours from August 2029

> All secondary teachers will have a maximum weekly class contact time of 21 hours from the commencement of the academic year in August 2029.


**Fact:** Full funding promised

> The Parties agree that the Scottish Government will provide full funding for the implementation of the reduction in class contact time, including all necessary workforce expansion and associated costs.


## 6. Additional support for learning


### C26. Education (Additional Support for Learning) (Scotland) Act 2004, s. 1


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/asp/2004/4/section/1
- Accessed: 2026-12-23
- Pinpoint: s. 1(1), (3)(a)
- Nation and extent: Scotland. Revised text; page says no known outstanding effects for this provision.
- File: c-asl2004-s1.txt


**Fact:** Definition of additional support needs

> (1)A child or young person has additional support needs for the purposes of this Act where, for whatever reason, the child or young person is, or is likely to be, unable without the provision of additional support to benefit from school education provided or to be provided for the child or young person.


### C27. 2004 Act, s. 4


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/asp/2004/4/section/4
- Accessed: 2026-12-23
- Pinpoint: s. 4(1)-(2)
- Nation and extent: Scotland. Revised text; page says no known outstanding effects for this provision.
- File: c-asl2004-s4.txt


**Fact:** Authority duty to make adequate and efficient provision

> (1)Every education authority must— (a)in relation to each child and young person having additional support needs for whose school education the authority are responsible, make adequate and efficient provision for such additional support as is required by that child or young person, and


**Fact:** Limit: unreasonable public expenditure

> (2)Subsection (1)(a) does not require an education authority to do anything which— (a)they do not otherwise have power to do, or (b)would result in unreasonable public expenditure being incurred.


### C28. Audit Scotland / Accounts Commission, Additional support for learning briefing


- Type: agency document
- Issuer: Auditor General and Accounts Commission
- Date: February 2025
- URL: https://audit.scot/uploads/2025-02/briefing_250227_additional_support_for_learning.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraphs 34-39
- Nation and extent: Scotland. Figures are 2022/23 to 2025/26, not 2026-27.
- File: c-as-asl2025.txt


**Fact:** Funded through the general resource grant; formulae do not reflect ASL

> The Scottish Government provides councils with funding to deliver education, both in mainstream and special schools, through the general resource grant. Funding allocation methodologies for councils do not reflect the ASL legislation, the presumption of mainstreaming and the continued growth in recorded additional support needs.


**Fact:** £15 million a year specific ASL funding since 2020/21

> Since 2020/21, the Scottish Government has also provided councils with £15 million of specific funding each year towards ASL provision.


**Fact:** Grant-aided special schools £10.7 million (2024/25), paid directly

> The Scottish Government also provides funding directly to grant- aided special schools (£10.7 million in 2024/25)


**Fact:** About 12% of education spending; £926 million in 2022/23, incomplete

> Annually, councils estimate that they spend around 12 per cent of their education expenditure on ASL. In 2022/23, this was £926 million. However, it does not fully capture how much councils spend on ASL.


### C29. SPICe briefing SB 26-37, Additional Support for Learning


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 26 June 2026
- URL: https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2026/6/26/sb-2637/pdf
- Accessed: 2026-12-23
- Pinpoint: Resources and funding, pp. 11-12
- Nation and extent: Scotland
- File: c-sb2637.txt


**Fact:** ASN spend cannot be isolated

> Identifying specific spend on ASN is not possible.


**Fact:** Planned special education spend about £990 million in 2025-26 (not all ASL)

> Collectively, councils planned to spend around £990 million on Special education in 2025-26.


### C30. Education and Gaelic Committee report EGS072026R02: ASL funding in Budget 2026-27


- Type: committee report quoting minister
- Issuer: Scottish Parliament (parliament.scot)
- Date: 5 November 2026
- URL: https://www.parliament.scot/chamber-and-committees/committees/committee-reports/eg/2026/11/5/egs072026r02
- Accessed: 2026-12-23
- Pinpoint: ASL section
- Nation and extent: Scotland. FY 2026-27.
- File: c-egs-report.txt


**Fact:** £29 million additional for ASL in Budget 2026-27: £28 million to councils

> “an additional £29 million was dedicated to additional support for learning: £28 million went to councils, and £1 million was used by Education Scotland to create training tools to support the workforce who are involved in that work.”


### C31. Education (Scotland) Act 1980, s. 73 (grants, including to managers of schools)


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/ukpga/1980/44/section/73
- Accessed: 2026-12-23
- Pinpoint: s. 73(a), (c)
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. Listed unapplied effects (ss. 6A-6C, 8(1A)) do not concern s. 73.
- File: c-ed1980-s73.txt


**Fact:** Ministers may pay grants to authorities and school managers under regulations

> The Secretary of State may out of money provided by Parliament apply, in accordance with regulations made by him, such sums as he thinks necessary or expedient for any or all of the following purposes:— (a)the payment of grants to education authorities; (b)the payment of grants to universities; (c)the payment of grants to the managers of educational establishments;


## 7. Short items: early years, senior phase, independent and grant-aided schools, Gaelic, buildings


### C32. Children and Young People (Scotland) Act 2014, s. 48


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/asp/2014/8/section/48
- Accessed: 2026-12-23
- Pinpoint: s. 48(1) and F1
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. Listed unapplied effects are to s. 7.
- File: c-cyp2014-s48.txt


**Fact:** 1,140 hours a year of early learning and childcare

> (1)The “mandatory amount”, for the purposes of section 47(1), means— (a)[F11140 hours] in each year for which a child is an eligible pre-school child,


**Fact:** In effect from 1 August 2021

> F1Words in s. 48(1)(a) substituted (1.8.2021) by The Children and Young People (Scotland) Act 2014 (Modification) Order 2021 (S.S.I. 2021/127), arts. 1, 2


### C33. SPICe briefing SB 26-47, early learning and childcare funding


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 28 July 2026
- URL: https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2026/7/28/sb-2647/pdf
- Accessed: 2026-12-23
- Pinpoint: Funding sections
- Nation and extent: Scotland. Outturn is FY 2024-25.
- File: c-sb2647.txt


**Fact:** Councils spent £1,041 million on ELC in 2024-25

> The latest outturn data from local authorities is from 2024-25. In that year, councils spent £1,041 million resourcei on ELC.


**Fact:** Average cost per place 2024-25: pre-primary £12,055; primary £7,605; secondary £9,338

> The average costs per pre-primary place in Scotland in 2024-25 was £12,055. This is more expensive than either the average cost of primary school places (£7,605) or secondary school places (£9,338).


### C34. Non-Domestic Rates (Scotland) Act 2020, s. 17


- Type: statute
- Issuer: legislation.gov.uk
- Date: revised text
- URL: https://www.legislation.gov.uk/asp/2020/4/section/17
- Accessed: 2026-12-23
- Pinpoint: s. 17(1)-(2)
- Nation and extent: Scotland. Revised text, "up to date with all changes known to be in force on or before" the date shown on the page (22 or 24 December 2026); the page lists unapplied or future effects for the Act. The listed unapplied effect concerns an earlier commencement schedule.
- File: c-ndr2020-s17.txt


**Fact:** Independent schools excluded from charitable rates relief (with exceptions)

> (2)In subsection (9) (which provides for certain lands and heritages to be ineligible for reduction or remission of rates), after “1956,” insert “ to lands and heritages which are wholly or mainly used for the purpose of carrying on an independent school other than a school falling within subsection (9A), ”.


### C35. Committee paper ECYP/S6/26/7/2, VAT and independent schools


- Type: secondary (committee paper)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 2026
- URL: https://www.parliament.scot/~/media/committ/12501/Paper-2--VAT-and-Independent-Schools
- Accessed: 2026-12-23
- Pinpoint: pp. 5, 9
- Nation and extent: Scotland
- File: c-ecyp-vat.txt


**Fact:** Mainstream independent schools no longer get charitable NDR relief

> Following the commencement of the Non-Domestic Rates (Scotland) Act 2020, mainstream independent schools are no longer eligible for charitable relief of non- domestic rates.


**Fact:** Benchmarking average cost per pupil 2024-25: primary £7,615; secondary £9,345; pre-school £12,083

> The Local Government Benchmarking Framework reports that the average costs per pupil in 2024-25 in Scotland were: • Primary: £7,615 • Secondary: £9,345 • Pre-school: £12,083


### C36. Jordanhill School Grant Regulations 1988


- Type: statutory instrument
- Issuer: legislation.gov.uk
- Date: SI 1988/328, made version
- URL: https://www.legislation.gov.uk/uksi/1988/328/made
- Accessed: 2026-12-23
- Pinpoint: regs 3-4
- Nation and extent: Scotland. MADE version only. legislation.gov.uk lists amendments by SSI 2005/355 and SSI 2005/517 not applied to this text. "Company" is the company running the school.
- File: c-jordanhill1988.txt


**Fact:** Capital and recurrent grants paid directly to Jordanhill School

> 3. Subject to the provisions of these Regulations, the Secretary of State may pay to the Company— (a)non-recurrent grants, being grants in aid of expenditure on the acquisition of land and buildings, on the erection, enlargement and improvement of buildings, the supply of equipment and furnishings, the provision and laying out of premises, including playing fields and other facilities for social activities and physical recreation, and generally on works of a permanent character; and (b)recurrent grants, being grants in aid of expenditure on the administration and maintenance of the school and connected purposes, including the employment of staff, provided he is satisfied as to the Company’s financial stability, fitness to receive grants, and competence to manage the school.


**Fact:** Amount set by Ministers

> (1) Grants under these Regulations shall be of such amount or at such rate and in respect of such period as the Secretary of State may determine.


### C37. Audit Scotland supplement (Gaelic specific grant)


- Type: agency document
- Issuer: Audit Scotland
- Date: February 2026
- URL: https://audit.scot/uploads/2026-02/nr_260212_lg_financial_bulletin_supp2.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraph 17
- Nation and extent: Scotland. FY 2026-27.
- File: c-as-bulletin2.txt


**Fact:** Gaelic specific revenue grant £4.5 million, ring-fenced

> Specific Revenue Grants for Gaelic (£4.5 million)


Senior phase (S4-S6): no separate school funding stream was found. Secondary teaching-staff GAE counts secondary pupils (C13). Colleges are funded separately through the Scottish Funding Council and are outside this packet.

LEIP: see C17 (£100.9m combined line for PPP unitary charges and LEIP outcome payments).

## 8. Council tax and how it reaches schools

Route: each council sets and keeps council tax (C7, C38); it goes into general funding with GRG and NDR (C12), from which the council funds education and each DSM school budget (C4). No statute or source found earmarks council tax to schools.


### C38. SPICe SB 26-60, council tax


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 27 August 2026
- URL: https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2026/8/27/sb-2660
- Accessed: 2026-12-23
- Pinpoint: Council tax income
- Nation and extent: Scotland. FY 2026-27.
- File: c-sb2660.txt


**Fact:** Set, collected, retained and spent locally

> Despite these limits and interventions, council tax is "local" in the sense that Band D rates are agreed each year by local councils, and the tax is then collected by local authorities, retained by them and spent on local authority services.


**Fact:** About £3.5 billion, 19% of general funding

> in 2026-27 the tax will likely bring in £3.5 billion for Scotland's councils, an estimated 19% of total local government general funding


**Fact:** Average 2026-27 increase 7.7%, from 4% (Edinburgh) to 10% (Aberdeenshire, Moray)

> This year, the average increase across Scotland amounted to 7.7%, ranging from a 4% increase in Edinburgh to 10% increases in Aberdeenshire and Moray.


## 9. Spending figures

Latest outturn publications (Scottish Local Government Finance Statistics 2024-25; Provisional Outturn and Budget Estimates 2026) are on gov.scot. Figures here are second-hand.


### C39. SPICe SB 26-60, expenditure by service


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 27 August 2026
- URL: https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2026/8/27/sb-2660
- Accessed: 2026-12-23
- Pinpoint: Expenditure by service
- Nation and extent: Scotland. FY 2026-27 budget estimates, net revenue expenditure, all council education services (includes more than schools).
- File: c-sb2660.txt


**Fact:** Education £8.5 billion of £15 billion net revenue expenditure

> Of the total net revenue expenditure of £15 billion in 2026-27, just under half (£8.5 billion) will be spent on education services


### C40. Audit Scotland, Improving outcomes for young people through school education


- Type: agency document
- Issuer: Auditor General and Accounts Commission
- Date: March 2021 (older; 2018/19 data)
- URL: https://audit.scot/uploads/docs/report/2021/nr_210323_education_outcomes.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraphs 124-125
- Nation and extent: Scotland. FY 2018/19. Primary and secondary only; excludes early learning, special schools and community learning.
- File: c-as-edu2021.txt


**Fact:** Most school funding comes through councils; the rest directly from government and agencies

> Most funding for school education comes through councils. Our Local Government in Scotland: Financial Overview 2019/20 reports on the financial position of councils. Councils’ funding and income increased in 2019/20, however reductions over the last seven years are still larger than other areas of the Scottish budget. Councils have limited flexibility over how they use additional funding, and the financial overview provides further detail on this.91 The remainder of funding for school education comes directly from Scottish Government and Scottish Government agencies.


**Fact:** Definition of the school spend figure

> This excludes spending on early learning and childcare and spending on special schools and community learning.


No published split of school spending by funding source (grant, rates, council tax) was found; because GRG, NDR and council tax are pooled, only the all-services split (C12) exists in what was read.

## What to watch (2027-28 and later)


### C41. SPICe Spotlight, initial reflections on the Scottish Budget 2027-28


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 3 December 2026
- URL: https://spice-spotlight.scot/2026/12/03/initial-reflections-on-the-scottish-budget-reading-between-the-budget-lines/
- Accessed: 2026-12-23
- Pinpoint: Budget summary; local government
- Nation and extent: Scotland. FY 2027-28, draft budget.
- File: c-spot-budget2728.txt


**Fact:** Budget 2027-28 presented; local government revenue £15.2 billion (£15.5 billion with pension adjustment)

> Today’s Budget document shows a revenue settlement of £15.2 billion (£15.5 billion with Employer Pension Contribution Adjustments included – this presentational change is discussed in more detail later in this blog)


**Fact:** Forecast council budget gap £487 million in 2027-28; council elections in May

> The Accounts Commission reported a forecasted budget gap of £487 million in 2027-28. In most years, Scottish households would expect to see significant increases to their council tax bills to help fill such large budget gaps. However, with council elections coming in May, Scotland’s 1,226 councillors are facing some very difficult decisions.


### C42. SPICe Spotlight, provisional allocations to local authorities


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 16 December 2026
- URL: https://spice-spotlight.scot/2026/12/16/provisional-allocations-to-local-authorities-following-the-scottish-budget/
- Accessed: 2026-12-23
- Pinpoint: whole post
- Nation and extent: Scotland. FY 2027-28, provisional.
- File: c-spot-prov2728.txt


**Fact:** Settlement described by government as almost £15.9 billion

> According to the Scottish Government, “councils will receive a record settlement of almost £15.9 billion to deliver key public services” in 2027-28.


**Fact:** Provisional per-council figures published 10 December; final vote in February

> It is worth stressing that the allocation figures published on the 10 December are “provisional” – they may change after consultation with COSLA. The Parliament will vote on the final Budget allocations to local authorities in February.


### C43. Scottish Parliament Official Report, 3 December 2026 (Budget 2027-28)


- Type: official report
- Issuer: Scottish Parliament (parliament.scot)
- Date: 3 December 2026
- URL: https://www.parliament.scot/chamber-and-committees/official-report/search-what-was-said-in-parliament/recent-publication?meeting=20382&iob=227395
- Accessed: 2026-12-23
- Pinpoint: DFM statement and answers
- Nation and extent: Scotland. FY 2027-28.
- File: c-plen-20382.txt


**Fact:** 2027-28: £28 million for ASN and £186.5 million for teachers

> The budget makes available £28 million for additional support needs, and it makes available an extra £186.5 million for more teachers in our schools.


**Fact:** Distribution formula is agreed with local government

> the allocation of funding to local government is set by the distribution formula, which is agreed to with local government.


### C44. Finance and Public Administration Committee, Official Report, 23 September 2026 (funding formula)


- Type: official report (witness evidence)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 23 September 2026
- URL: https://www.parliament.scot/chamber-and-committees/official-report/search-what-was-said-in-parliament/FPAC-23-09-2026?meeting=20253&iob=225998
- Accessed: 2026-12-23
- Pinpoint: council witnesses
- Nation and extent: Scotland
- File: c-fpac-sep26.txt


**Fact:** Witness: formula needs a fitness check. No formal review found

> We need to look at the funding formula and ensure that it is still fit for purpose.


**Fact:** Witness: formula essentially re-established in 2007; indicators reviewed yearly

> The last time that the funding formula was essentially re-established was with the concordat back in 2007, when I believe the current First Minister was the finance secretary. However, periodic reviews have been carried out, and we review the indicators every year—in fact, sometimes more often than that, in the settlement and distribution groups.


## Figures behind the conflicts listed below


### C45. SPICe briefing SB 26-04, Scottish Budget 2026-27


- Type: secondary (parliamentary research service)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 16 January 2026
- URL: https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2026/1/16/sb-2604
- Accessed: 2026-12-23
- Pinpoint: Local government table
- Nation and extent: Scotland. FY 2026-27, £m.
- File: c-sb2604.txt


**Fact:** GRG £10,440.7m in Budget document 2026-27 against £9,458.4m

> | General Revenue Grant | 9,458.4 | 10,440.7 | 982.3 | 10.4%


### C46. Official Report, 22 September 2026 (teacher cost estimates)


- Type: official report
- Issuer: Scottish Parliament (parliament.scot)
- Date: 22 September 2026
- URL: https://www.parliament.scot/api/sitecore/CustomMedia/OfficialReport?meetingId=20249
- Accessed: 2026-12-23
- Pinpoint: exchange with witness Stuart Bain
- Nation and extent: Scotland
- File: c-or-22sep26.txt


**Fact:** MSP puts government £186.5m against COSLA £250-310m

> The Government said that it was going to put in £186.5 million, whereas COSLA said that it would cost between £250 million and £310 million.


### C47. Official Report, 3 December 2026 (class contact)


- Type: official report (MSP claim)
- Issuer: Scottish Parliament (parliament.scot)
- Date: 3 December 2026
- URL: https://www.parliament.scot/chamber-and-committees/official-report/search-what-was-said-in-parliament/recent-publication?meeting=20382&iob=227395
- Accessed: 2026-12-23
- Pinpoint: question and reply
- Nation and extent: Scotland
- File: c-plen-20382.txt


**Fact:** Opposition claim

> The Scottish Government has pledged that it will deliver a reduction in class contact time for our teachers by August 2027. That is a big promise, and it is one with a big price tag, but it was intended to drive up educational outcomes. The Government was told that its timescales were unrealistic, and today’s budget confirms that.


**Fact:** Government reply: depends on agreement with COSLA on roll-out

> The tripartite arrangements necessitate agreement with COSLA on the roll-out


## Not found

- **Current (2026-27) GAE indicator list and the 2026-27 Green Book.** Tried SB 26-60, SB 18-60, a web search of parliament.scot, legislation.gov.uk (SSI 2026/118 has no policy note page; /policy-note returned 404). Only the 2018 description was read.
- **SSI 2026/118 policy note.** legislation.gov.uk page lists only the instrument PDF.
- **A national school funding formula.** Searched "devolved school management ... national funding formula" and "DSM guidelines headteachers 90%"; read SB 26-60 and a council scheme. No statement either way in an official national source that I could open; the DSM guidelines are on gov.scot.
- **PEF 2026-27 per-pupil rate, carry-forward and ring-fence conditions** from an openable official source. Tried two searches, education.gov.scot, the committee papers.
- **2026-27 teacher-number conditions and any withholding.** Tried searches, SB 26-04, committee report, official reports. Only the 2023-24 letter (C22) sets out withholding.
- **Regulations prescribing learning hours, made or in draft.** legislation.gov.uk title searches ("teachers learning hours", "Schools (Learning Hours)", "Education (Scotland) Regulations learning") and a parliament.scot search: none. Draft-SSI lists on parliament.scot were not browsed.
- **Teacher census 2026 (pupil-teacher ratio)** from an open official source. parliament.scot search returned only 2025 figures (13.2).
- **Official per-pupil spending read at source** (LGBF is Improvement Service, bot check; SLGFS is gov.scot). data.gov.scot was not searched directly beyond one search restricted to it and other open sites.
- **Separate S4-S6 funding.** Searched budget papers and parliament.scot.
- **Grants for Gaelic Language Education (Scotland) Regulations 1986** (SI 1986/410): page fetched but carries no operative text; current effect not checked. Scottish Languages Act 2025 commencement was not examined.
- **Other Acts since 2000 changing school funding:** none seen. Not an exhaustive sweep. The Schools (Residential Outdoor Education) (Scotland) Act 2026 (asp 3) inserts ss. 6A-6C into the 1980 Act, shown as unapplied; its cost or funding was not examined.

## Conflicts

1. **Cost per pupil 2024-25.** Primary £7,615 and secondary £9,345 (C35, citing the benchmarking framework) against £7,605 and £9,338 (C33, citing finance statistics). Different datasets; pre-primary £12,083 against £12,055.
2. **Totals for 2026-27 differ by definition:** £15.7bn package, £17.1bn revenue funding, about £15bn settlement allocation, £18,305m general revenue funding (C12). Never mix them.
3. **GRG 2026-27:** £10,440.7m in the Budget document (C45), £11,226m budget estimate (C12), and revenue support grant £11,214.339m in the finance order (C8). The differences reflect different dates and definitions; reconciliation not traced.
4. **2027-28 local government total:** "almost £15.9 billion" (C42) against £15.2bn/£15.5bn revenue (C41; C41 also reports capital of £666 million separately).
5. **Class contact time:** C25 sets August 2027 for primary; on 3 December 2026 an opposition MSP said the Budget showed that promise broken, and the government reply did not restate the date (C47).
6. **Teacher-number cost:** government £186.5 million against a COSLA estimate of £250-310 million (C46). Note C24 attributes £250-310 million to reduced class contact, so the witness exchange and the report appear to attach the COSLA range to different policies.


## Owner to open by hand (gov.scot, cosla.gov.uk, improvementservice.org.uk)

1. "Scottish Local Government Finance Green Book 2026-27", https://www.gov.scot/publications/scottish-local-government-finance-green-book-2026-27/ . Need: education GAE sub-service lines, their primary and secondary indicators and amounts; SINA; main floor and 85% floor rules.
2. "Local Government Finance Circular 02/2026", https://www.gov.scot/publications/local-government-finance-circular-2-2026-final-settlement-for-2026-to-2027/ . Need: teacher-number and pupil support conditions, the £186.5m wording, any withholding clause, specific grants.
3. "The Funding of Local Government in Scotland, 2026-27", https://www.gov.scot/publications/funding-local-government-scotland-2026-27/ . Need: official description of GAE, floors, and that GAE is not a spending target.
4. "Pupil Equity Funding: national operational guidance 2026-2027", https://www.gov.scot/publications/pupil-equity-funding-national-operational-guidance-2026-27/ . Need: total, rate per pupil, eligibility, payment route, ring-fence, carry-forward, end date.
5. Devolved School Management guidelines (2019), https://www.gov.scot/policies/schools/devolved-school-management/ . Need: minimum devolved share, what stays central, any statement that there is no national school formula.
6. "Scottish Local Government Finance Statistics 2024-25", https://www.gov.scot/publications/scottish-local-government-finance-statistics-2024-25/documents/ . Need: education, primary, secondary, special spending and what "net" includes.
7. "Local Government 2025-26 Provisional Outturn and 2026-27 Budget Estimates", https://www.gov.scot/publications/local-government-2025-26-provisional-outturn-and-2026-27-budget-estimates/documents/ .
8. "Education: agreement with COSLA" (11 December 2024), https://www.gov.scot/publications/education-agreement-with-cosla/ .
9. "Pupil and teacher characteristics 2026" (on gov.scot; exact address not seen). Need: teacher numbers and pupil-teacher ratio.
10. Scottish Budget 2027-28 and provisional allocations (10 December 2026) (on gov.scot; exact addresses not seen).

---

# United Kingdom source packet, Part D: Wales

Compiled 2026-12-23. All sources accessed that day. Nation: Wales only. No page text is drafted.

## Read first

- **Two funding regimes.** 2026-27 (financial year April to March, in force) runs on the School Funding (Wales) Regulations 2010 (SI 2010/824) and the Education (Budget Statements) (Wales) Regulations 2002. From financial year 2027-28 they are replaced by WSI 2026/111, which revoked and remade WSI 2026/66. Do not describe the 2026 Regulations as current law for 2026-27.
- **Blocked sites** (gov.wales, senedd.wales) were not requested. Items that exist only there are under "Owner to open by hand".
- **Refused by robots.txt** (not fetched): staffnet.swansea.gov.uk, powys.moderngov.co.uk, cardiff.moderngov.co.uk (each disallows ClaudeBot), democracy.merthyr.gov.uk (disallows all).
- **Money units.** StatsWales prints most amounts in GBP thousand. Conversions and sums in "Derived figures" are mine, not quotes.
- **StatsWales files** are extracts of the CSV rows returned by the download API (api.stats.gov.wales/v1/{id}/download/csv); full downloads are in dl/d/.

## 1. Law in force for 2026-27

### D1. School Standards and Framework Act 1998, Part II Chapter IV (ss. 45-51A), as it applies in Wales

- Type: statute
- Issuer: UK Parliament
- Date / version: legislation.gov.uk revised text, "up to date with all changes known to be in force on or before 24 December 2026"
- URL: https://www.legislation.gov.uk/ukpga/1998/31/part/II/chapter/IV
- Accessed: 2026-12-23
- Nation / extent: England and Wales; Wales-specific provisions noted
- File: d-ssfa-ch4.txt
- Note: The Act as a whole lists outstanding effects (e.g. inserted by 2026 c. 21 in ss. 86 and 96); none seen in Chapter IV text. s. 45AA and 47ZA are England only; s. 45AB (Wales) repealed 1.9.2010 by SI 2010/823.

**Fact:** s.45(1) every maintained school has a budget share

> (1)For the purposes of the financing of maintained schools by [F1local authorities], every such school shall have, for each [F2funding period], a budget share which is allocated to it by the authority which maintains it.

**Fact:** s.45(1A) what "maintained school" means

> (1A)In this Chapter “maintained school” means— (a)a community, foundation or voluntary school, (b)a community or foundation special school, F4... (c)a maintained nursery school [F5, or (d)a pupil referral unit in England.

**Fact:** s.45(1B) funding period

> (1B)In this Chapter “funding period” means a financial year or such other period as may be prescribed.

**Fact:** s.45A(1) non-schools education budget

> (1)For the purposes of this Part, a [F9local authority]’s “[F15non-schools education budget]” for a [F16relevant period] is the amount appropriated by the authority for meeting all [F17education] expenditure by the authority in [F18that period] of a class or description prescribed for the purposes of this subsection.

**Fact:** s.45A(2) schools budget

> (2)For the purposes of this Part, a [F9local authority]’s “schools budget” for a [F20funding period] is the amount appropriated by the authority for meeting all [F21education] expenditure by the authority in [F22that period] of a class or description prescribed for the purposes of this subsection (which may include expenditure incurred otherwise than in respect of schools).

**Fact:** s.45A(3) individual schools budget

> (3)For the purposes of this Part, a [F9local authority]’s “individual schools budget” for a [F24funding period] is the amount remaining after deducting from the authority’s schools budget for [F25that period] such planned [F26education] expenditure by the authority in respect of [F25that period] as they may determine should be so deducted in accordance with regulations.

**Fact:** s.45AC(1) regulations may require Welsh authorities to determine the schools budget

> (1)Regulations may require a [F9local authority] in Wales, not later than the prescribed date, to make an initial determination of their schools budget for a funding period.

**Fact:** s.45B(1) Welsh Ministers power to act if a proposed schools budget is inadequate

> (1)If it appears to the National Assembly for Wales that, in all the circumstances, the proposed amount of a [F9local authority]'s schools budget for a funding period is inadequate, the Assembly may, within the period of fourteen days beginning with the schools budget deadline in the funding period preceding that funding period, give the authority a notice under subsection (6) or (7).

**Fact:** s.45B(6) notice fixes a minimum schools budget

> (6)A notice under this subsection is a notice determining the minimum amount of the authority's schools budget for the period under consideration.

**Fact:** s.45C(5) authority must then budget at least that amount

> the [F9local authority] shall determine a schools budget for the period under consideration which is not less than the amount specified in relation to the authority in the notice or order.

**Fact:** ss.45B-45D commencement in Wales

> Ss. 45B-45D substituted for ss. 45B, 45C (1.11.2005 for E., 1.4.2010 for W.) by Education Act 2005 (c. 18), s. 125(4), Sch. 16 para. 5 (with s. 119); S.I. 2005/2034, art. 8; S.I. 2010/735, art. 2(d)

**Fact:** s.47(1) what a budget share is

> (1)For the purposes of this Part a maintained school’s budget share for a [F37funding period] is such amount as the [F9local authority] may determine, in accordance with regulations, to allocate to the school out of the authority’s individual schools budget for [F38that period].

**Fact:** s.47A(1) schools forum

> Every [F9local authority] must, in accordance with regulations, establish for their area a body to be known as a schools forum.

**Fact:** s.48(1) financial schemes

> (1)Each [F9local authority] shall [F57maintain] a scheme dealing with such matters connected with the financing of the schools maintained by the authority [F58or the exercise by the governing bodies of those schools of the power conferred by section 27 of the Education Act 2002 (power of governing body to provide community facilities etc.)] as are required to be dealt with in the scheme by or by virtue of— (a)regulations made by the Secretary of State; or (b)any provision of this Part.

**Fact:** s.48(3) the scheme prevails over other authority rules

> (3)Where there is any inconsistency between a scheme [F61maintained] by a [F9local authority] under subsection (1) and any other rules or regulations made by the authority which relate to the funding or financial management of schools which they maintain, the terms of the scheme shall prevail.

**Fact:** s.49(1) delegated budget

> (1)Every maintained school shall have a delegated budget.

**Fact:** s.49(5) delegated money stays the authority's property until spent

> (5)Any amount made available by a [F9local authority] to the governing body of a maintained school (whether under section 50 or otherwise)— (a)shall remain the property of the authority until spent by the governing body or the head teacher; and (b)when spent by the governing body or the head teacher, shall be taken to be spent by them or him as the authority’s agent.

**Fact:** s.49(7) meaning of delegated budget

> (a)references to a school having a delegated budget are references to the governing body of the school being entitled to manage the school’s budget share;

**Fact:** s.50(3) governing body spends

> (3)Subject to any provision made by or under the scheme, the governing body may spend any such amounts as they think fit— (a)for any purposes of the school; or (b)(subject also to any prescribed conditions) for such purposes as may be prescribed.

**Fact:** s.51 suspension of delegation

> Schedule 15 (which provides for the suspension by a [F9local authority] of a governing body’s right to a delegated budget in the case of failure to comply with requirements as to delegation or of financial mismanagement, etc.) shall have effect.

### D2. School Standards and Framework Act 1998, s. 52 (financial statements: Wales)

- Type: statute
- Issuer: UK Parliament
- Date / version: legislation.gov.uk revised text as displayed
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/52
- Accessed: 2026-12-23
- Nation / extent: Wales (heading "Financial statements: Wales")
- File: d-ssfa-s52.txt

**Fact:** s.52(1) budget statement before each year

> (1)Before the beginning of each [F2financial year] [F2prescribed period] a [F3local authority] [F4in Wales] shall prepare a statement containing such information relating to their planned [F5education] expenditure in [F6that year] [F6that period] as may be prescribed.

**Fact:** s.52(2) outturn statement after each year

> (2)After the end of each [F8financial year] [F8prescribed period] a [F3local authority] [F9in Wales] shall prepare a statement containing such information with respect to the following matters as may be prescribed—

**Fact:** s.52(4) each school gets a copy

> (4)The authority shall furnish the governing body and head teacher of each school maintained by them with a copy of each statement prepared by the authority under this section or, if regulations so provide, with a copy of such part or parts of it as may be prescribed.

### D3. The School Funding (Wales) Regulations 2010, SI 2010/824 (W. 87), as amended

- Type: statutory instrument (in force for 2026-27)
- Issuer: Welsh Ministers
- Date / version: legislation.gov.uk revised text, "up to date with all changes known to be in force on or before 24 December 2026"; made 16 March 2010; in force 1 September 2010
- URL: https://www.legislation.gov.uk/wsi/2010/824
- Accessed: 2026-12-23
- Nation / extent: Wales (marked E+W on the site; reg. 1(3) applies them to Wales)
- File: d-wsi-2010-824.txt
- Note: How checked: legislation.gov.uk "changes affected" feed (180 effects, two pages, saved in dl/d/824-changes*.xml). Textual amendments by SI 2010/1142, SI 2021/296, SI 2022/666 and WSI 2026/66 reg. 2(2) are applied in the text. The only unapplied effects are the revocations by WSI 2026/66 and 2026/111, which operate for financial years from 1 April 2027.

**Fact:** Currency statement

> The School Funding (Wales) Regulations 2010 is up to date with all changes known to be in force on or before 24 December 2026.

**Fact:** reg.1(2) application

> (2) These Regulations apply in relation to financial years beginning on or after 1 April 2011.

**Fact:** reg.3(1) funding period = financial year; maintained school

> “funding period” (“cyfnod cyllido”) means a financial year;

**Fact:** reg.3(1) "maintained school"

> “maintained school” (“ysgol a gynhelir”) means a community, or foundation or voluntary school or a community or foundation special school or a maintained nursery school;

**Fact:** reg.3(6) expenditure is net

> (6) In these Regulations, unless otherwise stated, references to expenditure are references to that expenditure net of— (a)all related specific grants; (b)all related fees, charges and income; and (c)funding received from the Welsh Ministers in respect of PFI scheme unitary payment.

**Fact:** reg.3(12) excepted expenditure

> (12) In these Regulations, references to excepted expenditure are references to the following classes or descriptions of expenditure— (a)capital expenditure other than CERA; (b)expenditure for the purposes of section 26 of the Road Traffic Regulation Act 1984(13) (arrangements for patrolling school crossing); and (c)expenditure incurred by the local authority under section 51A of the 1998 Act(14) (expenditure incurred for community purposes).

**Fact:** reg.4(1) non-schools education budget is Schedule 1

> 4.—(1) The classes or descriptions of local authority expenditure specified in Schedule 1 are prescribed for the purposes of section 45A(1) of the 1998 Act and the determination of a local authority’s [F6non-schools education budget], except in so far as such expenditure is excepted expenditure or falls within paragraph (2).

**Fact:** reg.5(1) schools budget notice before 14 February

> 5.—(1) Before 14 February immediately preceding the beginning of a funding period a local authority must— (a)make an initial determination of their schools budget for that funding period; and (b)give notice of their determination to the Welsh Ministers, to the governing body of every school maintained by them.

**Fact:** reg.5(2) redetermination notice within 28 days

> (2) Where a local authority makes a redetermination of their schools budget, they must give notice of that redetermination to the Welsh Ministers and to the governing bodies of every school maintained by them within 28 days of making the redetermination.

**Fact:** reg.6(2) schools budget contents

> (2) The classes or descriptions of local authority expenditure are— (a)expenditure on the provision and maintenance of maintained schools and on the education of pupils registered at those schools; (b)expenditure on the education of pupils at independent schools, non-maintained special schools, pupil referral units, at home and hospital, and on any other arrangements for the provision of primary and secondary education for pupils otherwise than at schools maintained by a local authority; and (c)all other expenditure incurred in connection with the authority’s functions in relation to the provision of primary and secondary education, in so far as such expenditure does not fall within paragraph (a) or (b), but only in so far as such expenditure— (a)does not fall within a class or description of expenditure prescribed by regulation 4 for the purposes of section 45A(1) of the 1998 Act and the determination of a local authority’s [F7non-schools education budget], and (b)is not excepted expenditure.

**Fact:** reg.7 individual schools budget

> 7. Before 14 February immediately preceding the beginning of a funding period, a local authority must deduct from their schools budget any or all of the classes or descriptions of planned expenditure set out in Schedule 2, in whole or in part, in order to arrive at their individual schools budget for that funding period.

**Fact:** reg.8(1) all of the ISB is allocated as budget shares

> 8.—(1) A local authority must allocate in each funding period in accordance with this Part of these Regulations, all of their individual schools budget for that funding period as the budget shares of schools which they maintain.

**Fact:** reg.8(2) retained amount

> (2) A local authority need not initially allocate all of their individual schools budget in the form of budget shares at the beginning of a funding period, and may instead retain an amount for the purpose of redeterminations or the correction of errors but such amount must be used for that purpose or distributed to schools as required by paragraph (1) before the end of that funding period.

**Fact:** reg.9 budget shares notified before 31 March with two-year estimate

> 9.—(1) Before 31 March immediately preceding the beginning of a funding period, a local authority must (a)make an initial determination of the amount of a school’s budget share for that funding period, and (b)give notice of each school’s budget share for that funding period to the governing bodies of the schools they maintain. (2) The notice given under paragraph (1)(b) must contain an explanation of how the school’s budget share was determined and an estimate of the school’s budget shares for the following two funding periods but that estimate is not binding on the authority as to the actual determinations they make for the following two funding periods.

**Fact:** reg.10(1) each authority determines its own formula

> 10.—(1) A local authority must determine before the beginning of a funding period, and after the consultation referred to in regulation 11, the formula which they will use to determine schools' budget shares in that funding period having regard to the factors, criteria and requirements set out in this Part of these Regulations.

**Fact:** reg.10(2) simple, objective, etc.

> (2) A local authority must have regard to the desirability of such a formula being simple, objective, measurable, predictable in effect and clearly expressed.

**Fact:** reg.10(3) no allowance in formula for Welsh Ministers grants

> (3) A local authority may not use factors or criteria in their formula which make an allowance, in whole or in part, for any amount allocated to the school from any grant paid to the authority by the Welsh Ministers.

**Fact:** reg.11(1) consultation

> 11.—(1) In relation to their formula for a funding period, in addition to consulting the schools forum for their area, a local authority must consult the governing body and head teacher of every school which they maintain about any proposed changes to the factors and criteria which were taken into account, or the methods, principles and rules which were adopted in their formula in the preceding funding period (including any new factors, criteria, methods, principles or rules).

**Fact:** reg.11(3)-(4) timing and feedback

> (3) Consultation under this regulation must take place in sufficient time to allow the outcome to be taken into account in the determination of the authority’s formula and in the initial determination of schools' budget shares. (4) A local authority must inform all those who were consulted of the outcome of the consultation.

**Fact:** reg.13(1) pupil numbers must be taken into account

> 13.—(1) In determining budget shares for maintained nursery, primary and secondary schools, a local authority must take into account in their formula the number of registered pupils at those schools on such dates as may be determined by them weighted if the authority consider it appropriate in accordance with paragraph (7).

**Fact:** reg.13(3) count date

> (3) Where the authority determine only one date for the purposes of paragraph (1) it must be a date which falls— (a)before the beginning of the funding period in question; and (b)in the school year in which the beginning of the funding period in question falls.

**Fact:** reg.13(7) permitted weightings

> (7) A local authority may weight pupil numbers according to any or all of the following factors– (a)age, including weighting according to F9... year group; (b)whether a pupil is provided with nursery education by a school; (c)in the case of pupils aged under five, their exact age when admitted to the school; (d)in the case of pupils aged under five, hours of attendance; (e)special educational needs; (f)whether a pupil at a school is also attending an institution within the further education sector; and (g)whether a pupil is being educated through the medium of Welsh.

**Fact:** reg.15(1) place-led funding permitted

> 15.—(1) In determining and redetermining budget shares a local authority may take into account in their formula the number of places they wish to fund in– (a)special schools; (b)primary or secondary schools with places which the authority recognise as reserved for children with special educational needs; (c)primary schools with places which the authority recognise as reserved for children in a nursery class; or (d)maintained nursery schools.

**Fact:** reg.17 no discrimination by school category

> 17. A local authority must not use in their formula any factors or criteria which discriminate between schools by reference to their category under the 1998 Act except where differences in the functions of the governing bodies of schools of different categories justify such discrimination.

**Fact:** reg.18(1)-(2) Schedule 3 optional factors; deprivation factor compulsory

> 18.—(1) Subject to regulations 16 and 17, a local authority may, in determining budget shares, take into account in their formula, as they consider appropriate, any or all of the factors or criteria set out in Schedule 3, as provided for in that Schedule. (2) A local authority must, in determining budget shares for both primary and secondary schools which they maintain, take into account in their formula a factor or factors based on the incidence of social deprivation among pupils registered at all such schools.

**Fact:** reg.18(5) transitional provision is discretionary

> (5) Where a local authority take new factors or criteria into account in their formula or delete factors from their formula or determine a formula substantially or wholly different from the previous funding period, they may make such transitional provision as they consider reasonable.

**Fact:** reg.19(1) sixth-form amount

> 19.—(1) Subject to regulation 21 (budget share adjustments) the budget share for a secondary school or special school that provides education suitable for the requirements of persons over compulsory school age must include an amount (“the Amount”) in respect of that school’s pupils above compulsory school age.

**Fact:** reg.21(1) pupil number estimates are corrected in the following period

> 21.—(1) To the extent that a school’s budget share for a funding period was— (a)determined by reference to an estimate of the number of registered pupils at the school on a particular date or dates; and (b)differences between the estimated number of pupils on that date or those dates and the actual number of pupils at the school on that date or those dates were not taken into account in a redetermination of the school’s budget share for that funding period, the local authority must determine that school’s budget share for the following funding period so as to take into account those differences.

**Fact:** reg.23(1) the 70 per cent pupil-led requirement (verified)

> 23.—(1) Subject to paragraph (2), in determining and redetermining budget shares for primary and secondary schools a local authority must ensure that their formula provides that at least 70 per cent of the amount which is their individual schools budget is allocated in one or more of the following manners— (a)in accordance with regulation 13(1) or (6); (b)in accordance with any other factors or criteria using pupil numbers which provide for the same funding for pupils of the same age irrespective of the nature of the school which they attend; (c)to places in primary schools which the authority recognise as reserved for children in nursery classes; (d)for children with special educational needs who do not have statements of special educational needs but only up to 5 per cent of the total amount allocated by the authority to primary and secondary schools from their individual schools budget; (e)to places in primary or secondary schools which the authority recognise as reserved for children with special educational needs; (f)for pupils with statements of special educational needs where funding in respect of such pupils forms part of schools' delegated budgets.

**Fact:** reg.23(2) what is excluded from the 70 per cent base

> (2) For the purposes of this regulation, the budget shares of schools providing education only for pupils over compulsory school age, of special schools and any part of the individual schools budget retained pursuant to regulation 8(2) for the purpose of redeterminations or the correction of errors must be excluded from the local authority’s individual schools budget.

**Fact:** reg.24 corrections

> 24. A local authority may at any time during a funding period redetermine a school’s budget share for that funding period in order to correct an error in a determination or redetermination under these Regulations, whether arising from a mistake as to the number of registered pupils at the school or otherwise.

**Fact:** reg.25 Welsh Ministers may authorise other arrangements

> 25. The Welsh Ministers may, where it appears to them to be expedient to do so, authorise a local authority to determine or redetermine budget shares, at any time and to such extent as they may specify, in accordance with arrangements approved by them in place of the arrangements provided for elsewhere in these Regulations.

**Fact:** reg.26 financial schemes

> 26. A scheme maintained by a local authority under section 48(1) of the 1998 Act must deal with the matters connected with the financing of schools maintained by the authority set out in Schedule 4 to these Regulations.

**Fact:** Sch.2 para 2 statemented-pupil provision may be held centrally

> 2. Subject to paragraphs 3 and 4, expenditure in making the provision specified in a pupil’s statement of special educational needs except where the pupil is– (a)a registered pupil at a special school maintained by the authority; or (b)a registered pupil at a nursery, primary or secondary school maintained by the authority who occupies one of a number of places at that school which are recognised by the authority as being reserved for children with special educational needs.

**Fact:** Sch.2 para 9 fees at independent and non-maintained special schools may be held centrally

> 9. Expenditure on the payment of fees in respect of pupils with special educational needs— (a)at independent schools or at special schools which are not maintained by a local authority, under section 348 of the 1996 Act; or (b)at an institution outside England and Wales, under section 320 of the 1996 Act.

**Fact:** Sch.2 para 24 nursery education outside maintained schools

> 24. Expenditure in connection with the provision of nursery education except where such provision is made at a maintained school.

**Fact:** Sch.2 paras 26 and 31: capped deductions

> 31. Expenditure for purposes not falling within any other paragraph of this Schedule provided that the expenditure does not amount in total to more than 0.1 per cent of the authority’s schools budget.

**Fact:** Sch.3 para 5 premises factor

> 5. The size and condition of a school’s buildings and grounds relative to those of other schools maintained by the authority: the funding must be in accordance with scales published by the authority which reflect (so far as appropriate) the statutory duties of governing bodies in relation to school premises and their eligibility for grant from the Welsh Ministers or any government department.

**Fact:** Sch.3 para 20 salaries factor

> 20. Salaries at a school (including actual or estimated cost): the funding must be in accordance with a scale published by the authority.

**Fact:** Sch.3 para 25 protection against losses over 5 per cent (optional, scaled)

> 25. Schools whose budget shares would otherwise be reduced year-on-year by more than 5 per cent: the funding must be in accordance with a scale published by the authority.

**Fact:** Sch.3 para 28 other factors capped at 1 per cent

> 28. Any other factors or criteria not otherwise falling within this Schedule provided that the total amount allocated in accordance with the authority’s formula, having regard to such factors or criteria, does not exceed 1 per cent of the authority’s schools budget.

**Fact:** Sch.4 para 1 surpluses and deficits carry forward

> 1. The carrying forward from one funding period to another of surpluses and deficits arising in relation to schools' budget shares.

**Fact:** Sch.4 para 19 reserves over 5% or GBP 10,000 need a spending statement

> 19. A statement as to the use that a governing body proposes to make of a surplus in the school balance which exceeds 5% of the school budget share or £10,000, whichever is the greater.

**Fact:** Sch.4 para 20 direction and recovery of surpluses over GBP 50,000 / GBP 100,000

> 20. A provision under which–E+W (a)the authority may direct the governing body as to how to spend a surplus in the school balance for a funding period, if— (i)in the case of a primary school the surplus is £50,000 or more, and (ii)in the case of a secondary school or a special school the surplus is £100,000 or more; (b)the authority may, if the governing body do not comply with such a direction, require the governing body to pay all or part of that surplus to the authority to be applied as part of their schools budget for the funding period in question.

### D4. The Schools Forums (Wales) Regulations 2003, SI 2003/2909 (W. 275)

- Type: statutory instrument
- Issuer: National Assembly for Wales
- Date / version: made 12 November 2003; legislation.gov.uk shows the as-made text only
- URL: https://www.legislation.gov.uk/wsi/2003/2909
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-wsi-2003-2909.txt
- Note: Amendments are NOT consolidated. The changes feed (dl/d/sf-changes.xml) lists effects on regs 1, 1(3), 2, 4(5), 6(4), 9(1), 11 by SI 2005/2913, 2005/3238, 2006/5, 2010/1142, 2015/102 and WSI 2024/782. No revocation listed. A title search of WSIs for "schools forums" returned only this instrument.

**Fact:** reg.3(1)-(3) membership

> 3.—(1) A forum must have at least 15 members appointed by the relevant authority. (2) The relevant authority may appoint not more than one quarter of the total membership of the forum as non-schools members to represent relevant bodies. (3) Subject to paragraph (2), the forum must consist of schools members only.

**Fact:** reg.6(1) quorum

> (1) The forum is quorate if at least forty per cent of the total membership is present at a meeting.

**Fact:** reg.7(1) annual consultation

> 7.—(1) The relevant authority must consult the forum annually on — (a)the exercise of the relevant authority’s functions relating to their schools budget; and (b)any prospective revisions to the relevant authority’s scheme for the financing of schools.

**Fact:** reg.8 formula consultation

> 8.—(1) The relevant authority must consult the forum on:— (a)any proposed changes in relation to the factors and criteria that were taken into account, or the methods, principles and rules that have been adopted, in their formula in accordance with regulations made under section 47 of the School Standards and Framework Act 1998, and (b)the likely financial effect of any such change. (2) Consultation under paragraph (1) must take place in sufficient time to allow the views expressed to be taken into account in the determination of the relevant authority’s formula and in the initial determination of schools' budget shares before the beginning of the financial year.

### D5. The Education (Budget Statements) (Wales) Regulations 2002, SI 2002/122 (W. 16)

- Type: statutory instrument (in force for 2026-27; revoked from 2027-28 by WSI 2026/111)
- Issuer: National Assembly for Wales
- Date / version: made 25 January 2002; as-made text only
- URL: https://www.legislation.gov.uk/wsi/2002/122
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-bud-2002-122.txt
- Note: Amended by SI 2005/2913 and SI 2010/1142 (not consolidated on the site). It cross-refers to the 1999 financing regulations since replaced.

**Fact:** reg.4(1)-(4) three parts

> 4.—(1) A budget statement must be prepared in 3 parts.

**Fact:** reg.4(2)-(3) Part 1 per-school spending; Part 2 formula

> (2) Part 1 must be completed in both English and Welsh in the form prescribed in Schedule 1 and must contain the information, with respect to the authority’s planned expenditure for each school for the financial year to which the budget statement relates, specified in the notes in that form; (3) Part 2 must be completed in both English and Welsh in the form prescribed in Schedule 2 and must contain the information with respect to the authority’s allocation formula for the financial year to which the budget statement relates specified in the notes in that form; and

**Fact:** reg.7(1) published before the year

> 7.—(1) A budget statement must be published before the beginning of the financial year to which it relates.

## 2. Local government settlement 2026-27 (financial year)

### D6. Local Government Finance Act 1988, Part V (ss. 84E-84L, revenue support grant: Wales)

- Type: statute
- Issuer: UK Parliament
- Date / version: legislation.gov.uk revised text, "up to date with all changes known to be in force on or before 24 December 2026"
- URL: https://www.legislation.gov.uk/ukpga/1988/41/part/V
- Accessed: 2026-12-23
- Nation / extent: Wales provisions within an England and Wales Act
- File: d-lgfa-pt5.txt

**Fact:** s.84E duty to pay revenue support grant

> (1)The [F35Welsh Ministers] shall pay a grant for each financial year to— (a)receiving authorities, and (b)specified bodies. (2)Grant under this section shall be known as revenue support grant.

**Fact:** s.84F(5) consultation with local government

> (5)Before making a determination under this section, the [F42Welsh Ministers] shall consult such representatives of local government as appear to [F43the Welsh Ministers] to be appropriate.

**Fact:** s.84G(1)-(2) local government finance report states amount and basis

> (1)The [F45Welsh Ministers] shall specify a determination under section 84F in a report, to be called a local government finance report. (2)A local government finance report shall also specify the basis on which the [F46Welsh Ministers propose] to distribute among the receiving authorities to which the report relates the amount stated under section 84F(2)(b) or, as the case may be, section 84F(3)(b) or (4).

**Fact:** s.84H(2) paid once the Senedd approves the report

> (2)If the report is approved by resolution of the Assembly the Welsh Ministers shall pay the amount stated in the determination as the amount of revenue support grant for the year.

### D7. Local Government Finance Act 1992, ss. 32-33 (budget requirement and council tax, Wales)

- Type: statute
- Issuer: UK Parliament
- Date / version: legislation.gov.uk revised text, "up to date with all changes known to be in force on or before 24 December 2026"
- URL: https://www.legislation.gov.uk/ukpga/1992/14/section/32
- Accessed: 2026-12-23
- Nation / extent: Wales (sections headed "by authorities in Wales")
- File: d-lgfa92-s32.txt, d-lgfa92-s33.txt

**Fact:** s.32(4) budget requirement

> (4)If the aggregate calculated under subsection (2) above exceeds that calculated under subsection (3) above, the authority must calculate the amount equal to the difference; and the amount so calculated shall be its budget requirement for the year.

**Fact:** s.32(10) set before 11 March

> (10)Calculations to be made in relation to a particular financial year under this section must be made before 11th March in the preceding financial year, but they are not invalid merely because they are made on or after that date.

**Fact:** s.33(1) basic amount of council tax is found by formula

> (1)In relation to each financial year a billing authority [F2in Wales] shall calculate the basic amount of its council tax by applying the formula—

### D8. StatsWales: Standard Spending Assessments and central government support

- Type: agency data
- Issuer: Welsh Government (StatsWales)
- Date / version: published revision 2026-04-13
- URL: https://api.stats.gov.wales/v1/e3aa4de2-5084-4f57-afeb-f21d17fa9bd5
- Accessed: 2026-12-23
- Nation / extent: Wales, financial year 2026-27, GBP thousand
- File: d-sw-ssa.txt
- Note: "Total Unitary Authorities" = the 22 councils; "Total Wales" adds police bodies.

**Fact:** What an SSA is

> Standard spending assessments (SSAs) are centrally determined assessments of each authority's need to spend on revenue services, on the total standard spending basis.

**Fact:** What central support is

> Central government support comprises revenue support grant, redistributed non-domestic rates and any additional top up funding for county or county borough councils.

**Fact:** SSA, 22 councils, 2026-27 (GBP thousand)

> 8966245.087,£ thousand,2026-27,Total Unitary Authorities,Standard spending assessments and police grant,Total

**Fact:** Total central government support, councils

> 6555644.535,£ thousand,2026-27,Total Unitary Authorities,Total central government support,Total

**Fact:** Revenue support grant, councils

> 5441639.028,£ thousand,2026-27,Total Unitary Authorities,Revenue support grant,Total

**Fact:** Redistributed non-domestic rates, councils

> 1099899,£ thousand,2026-27,Total Unitary Authorities,Share of re-distributed non-domestic rates,Total

**Fact:** Additional top-up funding (floor), councils

> 14106.507,£ thousand,2026-27,Total Unitary Authorities,Additional top-up funding,Total

### D9. StatsWales: Analysis of indicator based assessments (IBAs) by authority

- Type: agency data
- Issuer: Welsh Government (StatsWales)
- Date / version: published revision 2026-04-20
- URL: https://api.stats.gov.wales/v1/506a4af7-dedd-4979-abc0-31229cd91fce
- Accessed: 2026-12-23
- Nation / extent: Wales, 2026-27, GBP thousand
- File: d-sw-iba.txt

**Fact:** IBAs are not spending targets

> It must be remembered that this breakdown is only for the purpose of calculating the total SSA. The indicator based assessments (IBAs) for each service category are in no way intended as spending targets. The ability of local authorities to set their own spending priorities is an important part of the Welsh revenue support grant distribution system. Therefore, the service IBAs shown in this report are not intended for use in determining individual authorities' budgeted expenditure on particular services.

**Fact:** Education school services IBA total

> 3514031.699,IBA (£000s),2026-27,Total Unitary Authorities,Education - School Services,Total

**Fact:** All education IBA total

> 3559544.154,IBA (£000s),2026-27,Total Unitary Authorities,Education - Total,Total

**Fact:** Primary block

> 1486249.776,IBA (£000s),2026-27,Total Unitary Authorities,Pre and Primary school teaching and other services,Total

**Fact:** Secondary block

> 1288918.53,IBA (£000s),2026-27,Total Unitary Authorities,Secondary school teaching and other services,Total

**Fact:** Special education block

> 456743.4739,IBA (£000s),2026-27,Total Unitary Authorities,Special education,Total

**Fact:** ALN co-ordinators pay line

> 4027,IBA (£000s),2026-27,Total Unitary Authorities,ALN Co-ordinators' Pay,Total

### D10. StatsWales: Budget requirement by authority

- Type: agency data
- Issuer: Welsh Government (StatsWales)
- Date / version: downloaded 2026-12-23
- URL: https://api.stats.gov.wales/v1/27b3e04d-fce8-47dc-9e48-7d376c5ef1ca
- Accessed: 2026-12-23
- Nation / extent: Wales, 22 councils, 2026-27, GBP thousand
- File: d-sw-budreq.txt

**Fact:** Budget requirement

> 9003474.218,£ thousand,2026-27,Total Unitary Authorities,Budget requirement,

**Fact:** Revenue support grant (budget-requirement basis; differs from D8, see Conflicts)

> 5455745.535,£ thousand,2026-27,Total Unitary Authorities,Revenue support grant,

**Fact:** Amount to be collected from council tax

> 2452504.194,£ thousand,2026-27,Total Unitary Authorities,Amount to be collected from the council tax,

### D11. StatsWales: Composition of average band D council tax by billing authority

- Type: agency data
- Issuer: Welsh Government (StatsWales)
- Date / version: downloaded 2026-12-23
- URL: https://api.stats.gov.wales/v1/3ca971eb-7d9b-4b79-89fa-6d7f77431aad
- Accessed: 2026-12-23
- Nation / extent: Wales, 2026-27, GBP per band D dwelling
- File: d-sw-bandd.txt

**Fact:** Average band D, total (county, community, police)

> 2283.084475,£ per band D,Total CT for billing authority area,2026-27,Total Unitary Authorities,

**Fact:** Average band D, county council element

> 1830.616175,£ per band D,County council CT (exc. community councils),2026-27,Total Unitary Authorities,

**Fact:** Increase on 2025-26, total

> 5.225477804,Percentage change,Total CT for billing authority area,2026-27,Total Unitary Authorities,

### D12. Vale of Glamorgan Council, Cabinet report: 2027 budget and Medium Term Financial Plan (December 2025 Budget Forum paper)

- Type: local authority report (on the provisional 2026-27 settlement)
- Issuer: Vale of Glamorgan Council
- Date / version: December 2025
- URL: https://www.valeofglamorgan.gov.uk/Documents/Living/Schools/Finance/2025-26/Budget-Forum-December-2025/4.-Budget-2627-and-Medium-Term-Financial-Plan.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-vale-budgetforum.txt
- Note: Figures are PROVISIONAL (24 November 2025); final figures are in D8.

**Fact:** Provisional settlement and floor

> 2.4 Welsh Government published Council level settlement figures on Monday 24th November. Overall, as anticipated there is a 2.7% increase in Aggregate External Finance across Wales, this is the 2.5% publicised in the Draft Welsh Budget plus 0.3% to fund the floor of 2.3% which is the level of funding received by 11 of the 22 Welsh counties including the Vale of Glamorgan.

**Fact:** Provisional all-Wales SSA

> 2.8 The Standard Spending Assessment for Wales is increased by 6.11% to £8.852Bn which is met from increases in Welsh Government Grant, Business Rates and Council Tax.

**Fact:** Provisional AEF and floor top-up

> 2.10 Total Aggregate External Finance (AEF) is £6.442Bn of which £14.107M is Top Up funding from 2025/26 and 2026/27 for the floor protection.

**Fact:** Specific grants outside the settlement formula

> 2.12 Specific grants have also been rolled over with a 2% uplift from £1.302Bn in 2025/26 to £1.328Bn in 2026/27 so again, no real rems growth. There are some 90 different specific grants in the Settlement with Welsh level detail only available at this point.

**Fact:** Capital and Sustainable Communities for Learning

> 2.13 Overall Capital Funding (both General Capital Funding and Capital Grants) reduces from £1.131Bn to £1.080Bn on a like for like basis. This is largely driven by reduction in the Sustainable Communities for Learning as it transitions from Band B to Band C.

## 3. How council formulas differ

### D13. Sibieta, School spending in Wales (2019)

- Type: secondary (independent researcher)
- Issuer: Luke Sibieta
- Date / version: April 2019
- URL: https://sibieta-econ-ed.com/wp-content/uploads/2019/04/school-spending-in-wales-090419-2.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales; data to 2017-18
- File: d-sibieta-2019.txt
- Note: Predecessor to the 2020 review; old figures.

**Fact:** Councils set spending and allocations

> In Wales, local authorities are responsible for setting the level of school spending in their area and how much is allocated to individual schools (subject to various regulations).

**Fact:** Education SSA indicators and its status

> The main grant received by local authorities is the Revenue Support Grant, which includes a specific component that reflects education spending needs as assessed by the Welsh Government (the Education Standard Spending Assessment or Education SSA). The main indicators used to calculate the Education SSA are pupil numbers, the proportion of pupils eligible for free school meals and the proportion of the population living in small settlements. Whilst local authorities can set their own level of spending, the level of the Education SSA has a major bearing on how much they are able to spend and sets a clear expectation too.

### D14. Vale of Glamorgan Council, School Finance page

- Type: local authority web page
- Issuer: Vale of Glamorgan Council
- Date / version: as displayed
- URL: https://www.valeofglamorgan.gov.uk/en/living/schools/School-Finance/School-Finance.aspx
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-vale-page.txt

**Fact:** The two parts of a section 52 budget statement as published

> This part summarises the formulae used to generate each individual school budget. It shows the Age Weighted Pupil Unit (AWPU) funding, Special Educational Needs (SEN) funding and other factors used to generate a school's formula allocation or budget share.

### D15. Vale of Glamorgan Council, Mainstream Schools Funding Formula 2026/27 (illustration, one of 22)

- Type: local authority document
- Issuer: Vale of Glamorgan Council
- Date / version: 2026/27
- URL: https://www.valeofglamorgan.gov.uk/Documents/Living/Schools/Finance/2026-27/01.-Mainstream-Schools-funding-Formula-2627-Updated.docx
- Accessed: 2026-12-23
- Nation / extent: Wales; financial year 2026/27
- File: d-vale-formula.txt

**Fact:** Built by a budget forum sub-group under the 2010 Regulations

> This formula was constructed by the Mainstream schools funding formula review group (a sub-group of the Budget Forum) following the 2016/17 review of the funding formula for schools in accordance with Vale of Glamorgan Council’s Finance Scheme for Schools, the School Funding (Wales) Regulations 2010 and the School Standards and Framework Act 1998.

**Fact:** Pupil count

> Following the 2025/26 formula review, from April 2026 the formula will be driven by pupil numbers on roll on the January plasc date prior to the commencement of the financial year.

**Fact:** Nursery weighting

> Nursery pupils are counted as 0.5FTE within the formula.

**Fact:** Demographic adjustment

> The Local Authority is funded by Welsh Government based on pupil population and therefore overall Council funding will reduce where the pupil population has decreased. As a result, the Council has no option but to reduce the overall funding available to schools via a demographic adjustment.

**Fact:** 70% rule and AWPU share

> In accordance with the School Funding (Wales) Regulations 2010 and the School Standards and Framework Act 1998; at least 70% of the delegated schools’ budget must be allocated via pupil numbers. This allocation should be weighted by age to account for the different levels of funding required throughout the different year groups. The Vale of Glamorgan Council has allocated 70.24% of the schools’ budget (excl. Post 16) via the AWPU.

**Fact:** Primary AWPU amounts

> Primary Age Weighted Pupil Unit (AWPU) Nursery Reception Year 1-2 Year 3-6 Pupil Allocation £4,035.79 £4,171.07 £3,553.07 £3,239.16

**Fact:** Secondary AWPU amounts

> Secondary Age Weighted Pupil Unit (AWPU) Year 7-9 Year 10 Year 11 Pupil Allocation £4,405.93 £5,186.14 £5,326.42

**Fact:** Schools budget totals

> TOTAL Council funding budget 115.777 17.282 133.059 Post 16 Grant 8.591 0.000 8.591 TOTAL Formula Allocation 124.368 17.282 141.650

**Fact:** Post-16 grant in the formula

> The school funding legislation requires that the Post 16 grant is allocated to schools within the mainstream formula. The delegated Post 16 grant for the 2026/27 financial year is £8,591,112.

**Fact:** Secondary ALN distribution

> Secondary ALN funding is now distributed on the basis of one third population, one third deprivation and one third the number of IDPs.

### D16. Vale of Glamorgan Council, Section 52 Budget Statement 2026-27, Part 1 and Parts 2-3

- Type: section 52 budget statement
- Issuer: Vale of Glamorgan Council
- Date / version: 2026-27 (financial year); return date 31 March 2026
- URL: https://www.valeofglamorgan.gov.uk/Documents/Living/Schools/Finance/2026-27/Section-52-Budget-2627-Part-1-Vale-of-Glamorgan.pdf (and ...Parts-2-and-3...)
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-vale-s52-part1.txt, d-vale-s52-parts23.txt

**Fact:** Statutory basis of the return

> The information on this form must be submitted to the Welsh Government under section 52 of the Schools Standards and Framework Act 1998 The latest date for return is 31 March 2026

**Fact:** Part 1 columns (per school)

> School name Official School Date Number Budget share Notional Non-ISB Funds reference number opening/ closing school Per Per pupil S.E.N. budget O/C £k £ £k £k

**Fact:** Example row (Albert Primary: number, pupils, budget share GBP thousand, per pupil GBP, notional SEN GBP, non-ISB GBP thousand)

> Albert Primary School 2109 405 1,900 4,692 91,780 297

**Fact:** Share driven by AWPU or post-16 programme values: primary, secondary, all-age, total

> % budget either AWPU or Post 16 Programme Value Led 65% 76% 78% 71%

**Fact:** Share pupil or place led: primary, secondary, all-age, total

> % budget pupil led 74% 86% 84% 80%

## 4. Grants 2026-27

### D17. Education Act 2002, s. 14 (power to give financial assistance)

- Type: statute
- Issuer: UK Parliament
- Date / version: revised text; the Act has outstanding changes not yet applied
- URL: https://www.legislation.gov.uk/ukpga/2002/32/section/14
- Accessed: 2026-12-23
- Nation / extent: England (Secretary of State) and Wales (Welsh Ministers)
- File: d-ea02-s14.txt

**Fact:** s.14(1) grant power used for Welsh education grants

> (1)The Secretary of State (in relation to England) or the National Assembly for Wales (in relation to Wales) may give, or make arrangements for the giving of, financial assistance to any person for or in connection with any of the purposes mentioned in subsection (2).

### D18. Pupil Development Grant school statements 2026-27 (Ysgol Penrhyn Dewi; Ysgol Llanhari)

- Type: school documents (statutory-style template)
- Issuer: the two schools
- Date / version: academic year stated on each form; published 2026
- URL: https://www.ysgolpenrhyndewi.cymru/wp-content/uploads/2026/08/YPDVA-Pupil-Development-Grant-2026-27.pdf ; https://llanhari.cymru/wp-content/uploads/2026/09/PDG-Ysgol-Llanhari-2026-27-English.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales; school level
- File: d-pdg-penrhyn.txt, d-pdg-llanhari.txt
- Note: Show that PDG reaches schools as a separate allocation. They do NOT state the national per-pupil rate or eligibility rule.

**Fact:** Allocation including early-years PDG

> PDG funding allocation this academic year £89,700 PDG Early Years £9,200 Total budget for this academic year £98,900

**Fact:** Secondary-school example allocation

> PDG funding allocation this academic year £44,400

### D19. WLGA, Welsh councils respond to 2026/27 teachers' pay award

- Type: local government association news
- Issuer: WLGA
- Date / version: 15 October 2026
- URL: https://www.wlga.wales/news/welsh-councils-respond-to-2026-27-teachers-pay-award/
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-wlga-pay.txt

**Fact:** 3.5% award, backdated to 1 September 2026

> The Welsh Local Government Association (WLGA) has responded to the Welsh Government’s decision to award teachers and school leaders a 3.5% pay rise for 2026/27.

**Fact:** Welsh Government committed to fully fund it

> Councils will welcome the Welsh Government’s commitment to fully fund the teachers’ pay award.

## 5. Additional learning needs (ALN)

### D20. Additional Learning Needs and Education Tribunal (Wales) Act 2018, Explanatory Notes

- Type: explanatory notes
- Issuer: Welsh Government / National Assembly for Wales
- Date / version: notes to 2018 anaw 2
- URL: https://www.legislation.gov.uk/anaw/2018/2/notes
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-aln-enotes.txt

**Fact:** Code on ALN

> 16.Section 4 requires the Welsh Ministers to issue and publish on their website a code on ALN. This can contain guidance about the exercise of functions under Part 2 of the Act, and about other matters relating to ALN and it must include guidance on a governing body’s duty to take all reasonable steps to secure ALP for a pupil or student whilst an IDP is being prepared for that person (see section 47(3)).

**Fact:** s.12 governing body duty to prepare and maintain an IDP

> Section 12 requires the governing bodies of maintained schools and FEIs to prepare and maintain an IDP for those learners they have decided have ALN; or in the case of a governing body of a maintained school, where it is directed to do so by a local authority; or in the case of a governing body of an FEI, where it has agreed to, or the Welsh Ministers have determined that it should, maintain a plan previously maintained by a local authority (see section 36). They must also consider whether any ALP should be provided in Welsh and where they decide that is the case, specify this in the IDP. 35.The code will set a deadline within which the governing body must prepare the plan and give a copy of it to the child or young person, and if the plan is for a child, to the child’s parent (under section 22), subject to any exceptions specified in the code (see section 4(6)(b)).

**Fact:** s.14 local authority duty

> 47.Where a local authority decides that a child or young person has ALN, section 14 sets out the circumstances where it is required to prepare and maintain an IDP and secure the ALP set out in that IDP; or, if the child or young person attends, or will attend, a maintained school, the local authority may prepare an IDP and direct the governing body of the school to maintain the plan;

**Fact:** s.47 school must take all reasonable steps (no IDP)

> 119.Section 47(1) and (2) requires that where a child or young person with ALN is a registered pupil at a maintained school or an enrolled student at an FEI, but has no IDP maintained for them, the relevant governing body must take all reasonable steps to secure the ALP called for by the person’s ALN.

**Fact:** s.47 school helps deliver a local-authority IDP

> 120.Section 47(4) and (5) require that when a local authority maintains an IDP for a child or young person attending a maintained school or FEI, the relevant governing body takes all reasonable steps to help the local authority secure the ALP set out in the IDP.


### D21. Audit Wales, Additional Learning Needs: Do public bodies know if the system is working?

- Type: audit report
- Issuer: Auditor General for Wales
- Date / version: 7 April 2026
- URL: https://www.audit.wales/sites/default/files/publications/Additional_Learning_Needs_Do_public_bodies_know_if_the_system_is_working_0.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales; financial years to 2025-26
- File: d-aw-aln.txt, d-aw-aln-page.txt

**Fact:** Spending approaching GBP 1 billion

> While we cannot put a firm figure on it, the sums that we can more easily identify suggest current annual spending approaching £1 billion. The true figure will be higher.

**Fact:** How ALN is funded through the settlement; notional special-education amount is not a target

> The revenue support grant is calculated using a complex formula aimed at ensuring fair distribution, reflecting councils’ relative spending needs. The formula also includes assumptions on how much additional revenue councils receive from council tax. Councils can also receive income from other sources. The formula includes a notional amount for special education, but this is not a spending target and does not cover all ALN support.40 Councils can allocate more or less than the notional amount as part of their wider ALN spending. For 2025-26, the Welsh Government’s overall notional allocation for special education was £398 million. Councils budgeted £668 million for ALN services overall.

**Fact:** Councils use different formulas

> Councils use different formulas to set their ALN revenue budgets.41 This, coupled with other factors including varying demand, results in significant variation in ALN budgets per pupil.

**Fact:** 2025-26 range per pupil

> For 2025-26, Merthyr Tydfil had the largest ALN budget per pupil at £2,258, whilst Rhondda Cynon Taf had the smallest at £1,086.

**Fact:** ALN budgets growth 2018-19 to 2025-26

> Exhibit 4 shows that between 2018-19 and 2025-26 council revenue budgets for ALN or SEN services increased from £381 million to £668 million. This is an increase of 75% in cash terms and 34% in real terms.

**Fact:** Delegated / retained split 2025-26

> Delegated budget – which councils distribute to mainstream and special schools. In 2025-26, 40% of councils’ ALN revenue budget was allocated to mainstream schools and 29% to special schools. • Non delegated budget – which is retained by councils for central services, including centrally employed staff, as described in paragraph 58. This accounted for the remaining 31% of councils’ ALN revenue budgets in 2025-26.

**Fact:** ALNCo pay: GBP 4 million in core funding from 2026-27

> From 2026-27, £4 million will be included within core council funding – the revenue support grant – to recognise this additional cost.

**Fact:** Mainstream delegated ALN spending is not reported

> Councils do not need to report their spending in relation to school revenue ALN budgets in mainstream schools.

**Fact:** Review of school funding formula (Feb 2025) recommendation on ALN stream

> The Welsh Government’s review recommended that ALN funding should form its own funding stream within the overall delegated budget for mainstream schools. The review said this would make it clearer that ALN funding is part of the overall mainstream budget and inform debate on the appropriate levels and use of ALN funding.

**Fact:** 2025 consultation on the review

> In 2025, the Welsh Government consulted on the review’s recommendations. The Welsh Government’s summary of consultation responses points to wider recognition that the changes described would provide more consistent, comparable and transparent information, enabling any inequalities to be more easily identified and challenged.

### D22. WLGA, Financial Pressures in Welsh Local Government (October 2025)

- Type: local government association report (advocacy)
- Issuer: WLGA
- Date / version: October 2025
- URL: https://www.wlga.wales/wp-content/uploads/2026/03/Financial-Pressures-in-Welsh-Local-Government-1.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales; forecasts for 2026-27
- File: d-wlga-pressures.txt

**Fact:** Schools share of 2026-27 pressures

> Social care accounts for 36% (£201m) of pressure in 2026-27,

**Fact:** Schools pressure amount

> schools account for 24% (£137m) of the pressure

**Fact:** ALN within school pressures

> ALN pressures are now accounting for just over a quarter of the schools’ pressures in 2026- 27. This is a repeated theme emerging from the survey responses, schools’ budgets are facing relentless pressure from ALN requirements. One such response stated: “The in-year deficit is in the region of £10.5 million and is fuelled by ALN pressures of demand outstripping supply which shows itself not just in placements outside of LA Schools but also within mainstream schools as well. The significant increase in ALN is primarily Emotional Health and Well Being although complex needs numbers are also increasing.” It is not just the ALN provision itself causing strain, but the wider costs incurred as a result of the needs identified. The growing demand for ALN education has led to a corresponding increase in Home-to-School transport contracts. This rise is largely driven by the specific and often complex requirements of ALN pupils, many of whom require tailored transport solutions. Due to logistical constraints, and the individualised nature of support, transport arrangements frequently involve small groups of pupils or, in some cases, single occupancy journeys via private taxis. This provision is expensive. 12 In Summary: Financial Pressures in Welsh Local Government School budgets starting from an already precarious position as reserve levels have been eroded over the previous years is another recurring theme. The starkness of the situation is illustrated by a response stating: “Schools reserve deficit April 2025 is £4m. Schools are running at a recurrent budget deficit of £2.6m based on current funding models. This represents an unsustainable position over the medium term. Whilst budget recovery plans are in place for all schools in deficit, the scale of the deficits alongside the continued challenges faced in ALN, behaviours and attendance will mean that recovery plans will take 8 to 10 years to fully deliver. In the interim, the accumulated deficits are placing significant strain on balance sheet resources” The implications of the declining reserves are clearly stated, with responses noting: • “School budgets are projecting an overall deficit of over £5m at the end of 2025- 26 which is unsustainable and schools are saying they cannot cut further and deliver the curriculum / meet statutory or safe staffing ratios” • Schools <are> currently reliant on around £3.5m use of balances to set budgets. This is unsustainable and needs permanent funding, without which further job losses will be necessary and risk of class sizes being above statutory levels The actual level of school deficits is mentioned in a number of returns, with just some examples being: • Schools continue to draw against their reserves and there is now an overall deficit of £1.1 million which is projected to grow by £1.6 million in 2025-26, based on school budgets submitted in May 2025 • School balances continue to decline, with the majority of schools setting budgets in excess of the funding they receive, fourteen of our 61 schools having deficit balances in 2025-26 • Schools have completely eroded a £15m surplus balance into a £2m deficit and are projecting a £9m in year overspend in 25/26. Not only are we credibly not going to be able to make budget reductions to the single largest area of council spending, it is hard to see how we can set a realistic budget without additional funding 13 In Summary: Financial Pressures in Welsh Local Government • There are 33 primary schools, 6 secondary schools and 2 special schools (69.5% of all schools) projecting a deficit balance at year end • At the end of financial year 2023/24, there were 15 Primary Schools (£0.559m collectively) and 6 Secondary Schools (£2.9m collectively) carrying forward a deficit balance position. As of 31st March 2025, this position is updated to 18 Primary Schools (£1.035m collectively) and 9 Secondary (& Middle) Schools (£5.3m). For 2025/26 we are forecasting this number to increase and to be in an overall deficit position • The majority of our Schools are finding it extremely hard to set a balanced budget for 25/26 and being able to implement deficit recovery plans without losing staff which will impact on teaching & learning, class sizes etc • Total school balances decreased by £3.023 million during 2024-25 to a negative balance of £619,000 at the end of the financial year. At the start of 2025-26, projections indicate an overall deficit balance for school delegated budgets of £5.206 million at year end Many councils highlight significant capital investment needs for school buildings, whilst noting there is not sufficient money in the system to allow for major works, with one authority commenting: “General investment in maintaining school buildings (a responsibility that is delegated to school governing bodies) has been impacted by funding constraints at schools. In order to reduce backlog maintenance issues, we have invested in urgent safeguarding activities across the county, but to fulfil our current capital transformation commitments and invest to achieve net zero across the schools estate, we have broadly estimated investment requirement levels of more than £400m. Borrowing to support this level of investment would require annual revenue contributions of more than £25m, levels clearly beyond affordability” There were comments about how the sustainability of small schools will need to be reviewed as financial pressures persist. However, it was also noted that the increased cost of transport to neighbouring schools could negate savings made, especially in rural areas: “The county still has some smaller schools, the sustainability of which needs to be reviewed as financial pressures persist however the School Reorganisation Code does not always make this straightforward. The increased cost of transport to neighbouring 14 In Summary: Financial Pressures in Welsh Local Government schools offsets some of the savings made in particular as we are a rural county. The strength of political decision-making needed for School Closures can't be underestimated” Local Authorities are doing all they can to relieve cost pressures, as one response demonstrates: “Pressure on Home to School Transport continues but not currently included as waiting to confirm numbers for September and for contract prices to be confirmed for contracts retendered. New matrix processes are in place for evaluating the most appropriate model of transport” The fact remains, however, that faced with the immediate situation of declining balances and £374million of cost pressures in the subsequent three years, schools are already being asked to reduce budgets. One council noted that as part of their medium-term financial strategy, schools had been tasked with a 1% efficiency target for 2025-26. Without additional funding, more authorities are likely to be forced to make similar savings targets of their schools with the impact being felt by future generations. In Summary: Financial Pressures in Welsh Local Government Priority Area 2: Social Care and Prevention Social care plays an essential role in supporting individuals, families, and communities across Wales. It is not only a vital safety net for those with care and support needs, but also a cornerstone of prevention and early intervention—helping people to live independently, stay connected, and avoid crisis. For adults, social care enables older people and those with disabilities or mental health needs to remain in their homes and communities, reducing hospital admissions and facilitating timely discharge from acute settings. For children and families, it provides safeguarding, stability, and support that can prevent escalation into costly statutory interventions. By promoting wellbeing, resilience, and inclusion, social care reduces pressure on the NHS, both primary and secondary care and delivers better health outcomes for citizens. However, this preventative potential can only be fully realised through sustained investment. The survey shows the significant in-year pressures being experienced across both adults and children’s services. The projected in-year overspend for 2025-26 currently stands at £58m. These considerable financial challenges continue into 2026-27 and beyond and builds on an overspend of £106m that was projected this time last year for 2024-25 and £107m in 2023-24. In the next financial year there is a projected £201m pressure equivalent to 7.2% of net revenue expenditure. Figure 5 below shows the breakdown of this considerable pressure. Commissioning costs, pay and non-pay inflation account for £126m (63%). The remainder is due to pure demand which accounts for £70m (35%) and other costs pressures of £5m (2%). 16 In Summary: Financial Pressures in Welsh Local Government Figure 5: Composition of social care pressures, 2026-27, £000s Source: SWT Survey 2025 There are further increases of £201m (6.8%) and £211m (6.7%) in 2027-28 and 2028-29 respectively. Spend on social care will need to rise from £2.8bn in the current financial year to £3.4bn by 2028-29. By the end of the spending review period, it will be 22% higher than now. On current trends, it will reach over £4bn by 2030-31 and will surpass education as the largest local government service in terms of sheer financial spending power. Across councils, social services continue to face acute and escalating financial challenges, driven by a combination of rising demand, an increasing complexity of need, workforce instability and funding issues due to increasing costs for commissioned services, such as the National Insurance increase which was not fully funded by central Government. Councils are reporting significant in-year pressures across both children’s and adult services, with many councils highlighting substantial overspends despite these service areas receiving a level of protection, with a number of councils reporting that social services have received budget uplifts by their council due to demand for services and increased costs. There are also additional risks such as those around the procurement and 17 In Summary: Financial Pressures in Welsh Local Government implementation of the replacement system for the Wales Community Care Information System which may result in further additional costs needing to be met. In children’s services, the cost of out-of-county placements continues to be a major financial burden. For example, one council projects an overspend of £2.3 million in 2025/26, which follows a £2.1 million overspend the previous year, despite efforts to contain costs and keep children in county. For another council despite the children’s services budget being increased by £2 million for 2025-26 (a 21.7% increase) the service is forecast to overspend by £1.5 million, driven in the main by rising costs of placements. Across councils the average cost of residential placements has surged due to the increasing complexity of need being seen and the challenge of finding appropriate placements. This has been further exacerbated by the Welsh Government’s Eliminate Profit agenda with a number of councils reporting that this has led to the withdrawal of some private providers from the market. Councils continue to develop new in-house provision, but this has led to increased costs, with one council noting that parallel running costs during this shift are creating substantial financial pressures. Emergency placements and the lack of foster carers are also specifically identified as driving up costs. Some children require intensive staffing ratios that can result in costs up to £1 million per child annually. The lack of full funding from the Home Office covering the costs of looking after unaccompanied asylum seeker children as part of the National Transfer Scheme, including leaving care costs, also adds to this financial burden. Adult services are similarly strained. One council identifies that across adult services they have seen a 15% increase in demand across all client groups. Domiciliary care, learning disabilities and mental health services are consistently cited as areas experiencing increasing demand and overspend, with one council reporting a £2.7 million pressure in domiciliary care alone. Mental health services received specific mention particularly in regard to councils’ responsibilities under Section 117 aftercare and stepdown from hospital placements. In addition, the mental health legislation which impacts on ordinary residence, which means individuals detained within an area then become the responsibility of that council area, increasing demand and complexity for supported living. Councils consistently highlighted the financial impact of decisions made by health, with the impact meaning that councils are often absorbing health-related costs. Difficulties in securing Continuing Healthcare (CHC) and Funded Nursing Care (FNC) contributions are reflected in many responses. For instance, one council identified a £600k annual shortfall in FNC funding, covering 300 placements, which is being met from core budgets. Another 18 In Summary: Financial Pressures in Welsh Local Government council highlights that linked to underfunded CHC and FNC costs, providers are seeking cross subsidisation from social care. The council report an in-year pressure of circa £650k relating to Top Up Charges applied by Residential and Nursing Care Home providers, with over 100 top up arrangements agreed since January 2025. This is an issue that needs resolving as part of successfully and effectively integrating a health and social care system. Councils also report delays and lack of rehabilitation packages meaning that costs are shifted from NHS to local authorities. One council reported they are facing a financial pressure of around £850k relating to former health funded services transferring to social care. This includes a recent decision to withdraw funding of local EMI community provision and reassesment of Health Funded specialist residential care services (Mental Health & Learning Disability). Workforce challenges also persist. The Real Living Wage (RLW), without sufficient funding being made available in the settlement, and pay differentials are creating additional pressures, particularly where overseas support worker rates exceed RLW, disrupting pay hierarchies. Councils also report high levels of sickness and burnout among staff, further straining budgets and service delivery. For some recruitment and retention issues have led to the reliance on agency staff, with one council reporting over £1 million in overspend due to agency use. Capital investment needs are also emerging as a future risk. Councils report rising construction costs and limited contractor availability, which are affecting the delivery of social care infrastructure. One authority estimates a need for three new residential care homes over the next 5-10 years, each likely to cost around £15-20 million in capital, with no current funding in place Looking ahead, councils anticipate that these pressures will intensify. The demographic shift toward an older population is expected to keep putting pressure on health and social care services, with a growing need for specialist dementia care and other age-related services, with projections indicating that one in four people in Wales will be over 65 by 2038. The financial outlook is further complicated by policy uncertainty and legislative pressures. Councils are being asked to deliver more—such as implementing the Eliminate Profit agenda, expanding early help services and supporting unaccompanied asylum-seeking children—without the required levels of funding to deliver. One authority warned that without full funding for new responsibilities, local government risks being unable to deliver core services, let alone new initiatives. Others expressed concern about reputational risk, compliance with statutory duties, the ability to meet the goals of the Well-being of Future 19 In Summary: Financial Pressures in Welsh Local Government Generations Act, and most importantly, the impact on citizens and those in receipt or need of social services who are waiting longer for services or seeing levels of support reduced. Councils are also concerned about the sustainability of grant funding, such as the Regional Integration Fund (RIF) and Eliminate Profit grants, many of which are due to end or reduce in the coming years. One council noted that the loss of £4 million annually from RIF would severely impact service provision. Another highlights that social services in one council are reliant on around £50 million of various grants to operate, the majority of these are confirmed only until 31 March 2026. The grants provide early help and prevention activity which seeks to intervene early for better outcomes for people, promotes independence and resilience and keeps them out of expensive statutory or crisis services - if these grants disappear or are reduced, the cost pressure on statutory services will significantly increase over the coming years. Councils continue to highlight the need to examine the level at which the maximum weekly charge for non-residential services is set, as a means of better reflecting the rising cost of care, which would enable councils to be able to recover some costs, warning that without sustainable funding support core services will be at risk and that this will be to the further detriment of vital discretionary services. While some funding was announced in 2024-25, including for future years following a consultation exercise on the potential to increase the charge, this did not reflect the additional income that would have been received had the maximum weekly charge been increased by some of the proposed uplifts in the consultation paper, nor does it reflect the inflationary pressures and increased costs experienced since. The pressures facing social services are not just immediate budgetary challenges—they are indicators of a system under significant strain. The financial outlook is increasingly precarious, shaped by rising demand, escalating costs, workforce fragility, and uncertain funding streams. Councils are doing all they can to manage demand, stabilise the workforce, and innovate in service delivery, also supporting a more effective NHS, but without a sustainable funding model, stronger health partnerships, and long-term investment in workforce and infrastructure, the system risks becoming even more fragile. 20 In Summary: Financial Pressures in Welsh Local Government Priority Area 3: Housing and Homelessness Councils have seen the beginnings of a very welcome reduction of the numbers of people in emergency temporary accommodation, particularly households with dependent children over the last 12 months although overall this remains high. There also continues to be high numbers of people, often single person households, seeking support and assistance from councils due to homelessness or the threat of homelessness. Wales has continued with the approach of “no-one left out” in relation to homelessness, effectively permanently extending the arrangements put in place during the public health emergency in relation to the provision of temporary accommodation. This approach is supported by councils, however, the numbers of households approaching authorities for assistance has continued to far exceed the position prior to the pandemic. This sustained increase in homelessness presentations to councils means that core homelessness services are often dealing only with crisis and unable to work to prevent homelessness. This position was recognised in the Audit Wales report Temporary Accommodation, long-term crisis? | Audit Wales published in July 2025. The demand is reflected in the costs. The data in figure 3 below is drawn from council finance returns to Welsh Government over a 10-year period, with the last 2 years’ returns from the budget (RA) forms as no outturn is yet available. Net current spend has increased from £12.8m in 2016-17 to £100.8m in 2025-26. Figure 3: Councils' Net Current Spend on Homelessness and Temporary Accommodation, £000s Source: WG RO/RA Returns Welsh Government housing and homelessness grants are making a contribution to these costs and funding from other sources is being used. In the current financial year some of In Summary: Financial Pressures in Welsh Local Government the grants were incorporated into the settlement in a welcome move. However, the increase in demand for these services is relentless and spend has grown eight-fold over a 10-year period. This is significantly higher than the increases in the general settlement and council tax, which implies that other services have been cut to fund them. The continued early release of prisoners due to overcrowding in prisons, inevitably involves significant numbers of people with no accommodation available at the point of release. This is creating further pressures on housing options teams and increasing demand for temporary accommodation in many areas. The complexity of needs that often accompany prisoners, as well as others who are homeless (and rough sleepers) can make it more difficult to find appropriate temporary accommodation, which can also be more costly, and with councils also taking into account safeguarding duties in relation to the needs of others and in particular, families with children. Additional housing pressures and increased demand and costs for temporary accommodation are also seen in many areas as a result of various migration and humanitarian protection schemes, including competition for private rented sector properties across Wales as a result of asylum dispersal being widened to all council areas, and efforts aimed at reducing the use of hotels. The UK Government’s recently announced decision to speed up reviews and reduce the backlog of asylum decision appeals will also inevitably lead to increased numbers of people leaving accommodation provided by the Home Office and seeking assistance from councils in finding a home, often requiring the provision of temporary accommodation before a permanent home if found. There is no additional funding from the Home Office for the increased pressures on councils for this work and the costs of temporary accommodations are quite literally, rising exponentially. The recently published Homelessness and Social Housing Allocations (Wales) Bill, which is currently undergoing scrutiny in the Senedd will also add further financial pressures on councils, when implemented, and it is important that a further robust and thorough assessment of the financial implications of all legislative proposals is undertaken, in partnership in line with the Partnership Agreement, so that appropriate levels of funding are provided by Welsh Government to support the successful implementation of any legislative changes. Councils have concerns that the Regulatory Impact Assessment accompanying the Bill does not adequately reflect the additional pressures councils will face. The latest data reflects that, despite seeing a welcome slight reduction over the last 12 months, there are currently still nearly 11,000 people in temporary accommodation. This comes at a significant cost to council budgets and the level of funding provided by the Welsh Government, or recoverable from DWP, is not keeping pace with such increased demand. The feedback from the survey undertaken reflects overspend on homelessness 22 In Summary: Financial Pressures in Welsh Local Government budgets and this is an increasing financial pressure on councils. The Housing Support Grant budget is critical in supporting homeless people and those at risk of homelessness, including funding for third sector bodies, and the WLGA stresses the need to at least maintain the current level of funding if additional funding is not available. Building more homes is essential to ensure that we have enough houses for everyone who needs them, including those households who become homeless or are inadequately housed. Those councils with housing stock are implementing ambitious new-build programmes and seeking to acquire existing homes (often former Right to Buy properties) to increase the numbers of homes available for social rent. Increased land, labour and material costs mean that the much-needed building of new council homes has become more expensive - this threatens the viability of many house building schemes without increased capital subsidy from Welsh Government. All councils are also working with Registered Social Landlord (RSL) partners to build new low carbon social rented homes. It is therefore important to ensure that capital funding is available to support the building of social housing at the pace and scale needed to reduce reliance on temporary accommodation and ensure the housing needs of citizens in housing need can be met. However, the September 2024 Audit Wales report on Affordable Housing concluded that if the Welsh Government is to meet the 20,000 social homes target by March 2026 it will need to spend significantly more than planned, this will largely be through increased capital subsidy to councils and RSLs to support the delivery of additional homes. Councils support the achievement of Welsh Government’s key housing objectives, set out in the Programme for Government, however adequate funding is required to enable successful delivery. In addition to the above issues, other financial pressures in housing come from reform of the building safety regime, meeting the revised Wales Housing Quality Standard, workforce pressures and meeting any workforce gaps (for example the Audit Wales report on Building Control) and the ambitions in relation to decarbonisation of more homes. Social landlords, including those councils with housing stock, require long-term certainty over rental income in order to effectively plan for the maintenance and improvement of existing properties, and the development of much-needed new homes. Councils have expressed concerns that the proposed new rent and service charge standard for Wales, which has recently been consulted on by Welsh Government will not allow councils to generate sufficient income to meet the ambitions for investment in existing stock, and the development of much-needed new homes for social rent. It is vital that, when finalised, the 23 In Summary: Financial Pressures in Welsh Local Government social rent standard is affordable to tenants and provides certainty over future levels of sufficient income for landlords to deliver on services and new homes that fully meet the needs of existing and future tenants. To reduce the numbers of people becoming homeless and requiring temporary accommodation, councils need to be fully resourced to support households and intervene in ways which prevent homelessness in the first place. To provide homes for the many thousands of people on housing waiting lists across Wales, and to provide opportunities for those in expensive and unsatisfactory emergency temporary accommodation to ’move-on’ to permanent housing that is suitable and affordable there needs to be significant and sustained increases in the development programmes delivering new homes for councils and RSLs. This will require considerable increases in the level of capital subsidy from Welsh Government, as identified in the Audit Wales report on Affordable Housing. Good Practice example: - Eagleswell Road, Llantwit Major Development, Vale of Glamorgan Council - New development at Eagleswell Road, Llantwit Major In Summary: Financial Pressures in Welsh Local Government Priority Area 4: Regional and Local Economic Development Sustainable economic growth at all spatial levels has been identified as a key way to help ease demands on public services and generate the tax revenues needed to provide these services with the additional funding they require. Creating conditions for 'good growth’ therefore has to be a top priority. Place-based economic development is a key concept in this respect, recognising that improvement in an area should take account of its unique challenges and opportunities. A ‘one size fits all’ approach to policy is much less likely to succeed. Councils play a critical role in place-based development. They bring many different services together to support local and regional economic development. As well as their own economic development and regeneration staff, councils establish and regulate the conditions and environment for growth in many different ways. They have responsibilities for transport, planning, flood defences, trading standards and environmental health. Their role as the local education authority, with links to local further and higher education establishments, is also vital in bringing forward tomorrow’s labour force. As waste collection transforms into recycling collection and promotion of the Circular Economy, this is creating new economic development opportunities. The Packaging Extended Producer Responsibility funding of almost £90m across Wales (along with capital funding available from Welsh Government) has provided welcome additional resource to help develop this area of work. Many place-based services, though, have experienced significant cuts in funding, with spending on ‘people-based’ services accounting for an increasing proportion of each council’s settlement. From 2009/10 to 2022/23 council spending on services other than education and social services reduced by over a quarter (adjusted for inflation). Highways and transport saw a 32% decrease, whilst Planning experienced a reduction of 39%. Economic development experienced a boost from the Shared Prosperity Fund from 2022/3 but there is uncertainty over that funding beyond March 2026. That could result in the end of support for over 2,000 jobs across Wales and a significant reduction in the capacity of councils to support place-based economic development and regeneration. Total budgeted revenue expenditure on environmental services, highways and transport, planning and community and economic development collectively amounts to £1.016bn in 2025/26, which is just 8.8% of total spending by councils. 25 In Summary: Financial Pressures in Welsh Local Government Additionally, National Park Authorities continue to be impacted by cost pressures being significantly higher than increases in core funding and all three are carrying budget deficits of around £1m, which is around 15% to 20% of turnover. This is a consequence of flat line budget settlements over a number of years, when inflation was high. Unlike other Local Authorities organisations, National Park Authorities do not have the option of setting a higher levy, as the NPA levy is based on Welsh Government funding. Neither do National Park Authorities have the opportunity of setting other levies, such as the Visitor Levy. Therefore, significant focus for all three is on generating income from other sources to make up this shortfall, however, the capacity and opportunity to do this varies across the three Authorities and it is unlikely that it will be possible to make up the shortfall through generating additional income alone. Over the medium to long term all three National Park Authorities are faced with making significant reductions in their services, which will have a negative impact on the use and enjoyment of National Parks. However, in some cases consideration will need to be given as to whether some services are able to continue over the short term. To meet this challenge National Park Authorities work with a range of partners, especially Local Authorities, and in areas such as Nature recovery, climate change and use of parks for social prescribing outcomes we could do more, however, the lack of funding limits capacity to do that. Place-based development can be particularly important in addressing social and economic disparities in underperforming areas. Expenditure in these service areas can therefore play an important preventative role. It can ease pressure on other council services (whilst supporting delivery of those services at the same time). Attracting investment to address locally identified priorities and opportunities is central to this approach. It can involve investment in housing, regeneration, infrastructure, clean energy, finance for SMEs, health and in natural capital/ecosystems services. The Shared Prosperity Fund introduced by the former UK Government facilitated this approach. The flexibility of the scheme allowed councils to rebuild their economic development capacity that had steadily diminished over the previous decade. The ability to align the Fund with locally identified needs and opportunities has resulted in many examples of successful interventions by councils throughout Wales. Some examples of place-based interventions made using SPF can be viewed here (similar examples could be found on any council website): Ambition North Wales | Shared Prosperity Fund Projects 26 In Summary: Financial Pressures in Welsh Local Government Cardiff Capital Region - Shared Prosperity Fund and for Cardiff itself (SPF projects supported in Cardiff and Caerphilly Caerphilly SPF projects Growing Mid Wales - Shared Prosperity Fund boosts innovation and social enterprise Swansea Bay City Region - Multi-million pound funding boost benefiting communities and businesses and Neath Port Talbot SPF support Another example of how place-based co-ordination can deliver successfully is Denbighshire County Council’s work to improve Corwen town centre (see box below). In this case it used the former UK Government’s Levelling-up Fund. This improvement work received an award from Ystadau Cymru. Corwen Town centre improvements Name of Organisation: Denbighshire County Council Partner Organisations: Llangollen Railway Trust/ Cadwyn Clwyd/Corwen Town Council Brief Description: This package project includes 4 sub-projects which have been delivered in and around Corwen High Street with the aim of improving visitor connectivity networks, town centre assets and public realm between the new heritage railway and the High Street creating a new and improved visitor entry point to the World Heritage site. Panel’s Recommendation and Comments: A multi-faceted project that provided a strong example of collaboration. Highlighted an integrated approach to improving the experience for residents and visitor and referenced key policies such as Place Making. The panel felt that this was broader than traditional regeneration projects as it combined accessibility, community connectivity, economic sustainability and comprehensive support for local heritage. Panel thought it was a good example of town centre improvement even in times of austerity and could inspire others to follow. It was also replicable and was the only applicant to describe There is potential to build on the foundations SPF has provided and also to seek other barriers and how these were overcome with partnership problem solving. sources of funding, including investment funding. For example, the Wales Pension 27 In Summary: Financial Pressures in Welsh Local Government Partnership has taken an increasing interest in the concept of place-based impact investment. The UK Government has announced that Wales will receive £211m for the next three years, after the SPF ends next March. That represents 23% of the UK total allocation. However, the detail of how this funding will be used and who will oversee it is still to be clarified. Welsh Government believes that control will be returned to it from the UK Government, although it is understood UK Government (via the Wales Office) intends to retain a significant role. The amount of funding is the same as for the current financial year but that was 40% lower than 2024/25 which, in turn, was less than Wales received under former EU funding. That underlines the importance of looking at alternative funding sources, as well as ensuring integration with Welsh Government’s own funding, such as the Transforming Towns programme. WLGA’s Economy Spokespeople have called for a further transition year to enable SPF funded projects that are delivering good results to continue. That may still be a possibility but much depends on the outcome of negotiations between the UK and Welsh Governments. WLGA Executive Board has called for these discussions to be tripartite. Given the vital role of local councils in place-based development, the absence of involvement of councils to date is questionable. Both governments have committed to involve local government as soon as they can. Both Governments appear keen to see Corporate Joint Committees (CJCs) play a greater role in economic development efforts. Discussions are taking place with CJCs over various UK Government funding programmes linked to its Infrastructure Plan and Growth Missions. In that sense, the CJCs are the closest equivalent to the Corporate Strategic Authorities negotiating integrated settlements with UK Government. Welsh Government is keen to see the CJCs have a strategic role in how the £211m of SPF-successor funding is used and is also planning to devolve transport grants to the regions. It is vital that the lessons learned under SPF, including many positive outcomes, are considered in determining future approaches to local and regional economic development. If councils lose access to funds they have been receiving, this could seriously undermine their capacity to promote economic development and regeneration at a local level and support it at a regional level. Local contacts and knowledge are crucial to successful economic development, as well as councils’ ability to co-ordinate support across their full range of services. This underlines the importance of lobbying for councils to continue to have a central role in any successor programme(s) and funding arrangements. 28 In Summary: Financial Pressures in Welsh Local Government Priority Area 5: Capital and Investment In a letter to the Treasury before the spending review we highlighted the impact that capital investment has on local economies and place-based investment can also play a key role as we have highlighted in previous section. The importance of sustained public sector investment to long-term economic growth has recently been underlined by the Office for Budget Responsibility4 . Across councils’ capital programmes we are seeing an increase in the costs approved at feasibility stage, to the design and development stage of capital projects, due to the current inflation rates and volatility of the construction market. The survey responses show that with little or no additional funding available, there has been a lot of reprioritising between schemes and scaling back where possible. Although inflation has returned to more normal levels, costs have remained at the inflated levels whereas core capital funding has not kept up with inflation, resulting in core capital budgets remaining static. Increases in costs are being experienced across the whole programme resulting in some schemes being unaffordable and/or not providing value for money. General Capital Funding does not keep up with general construction inflation5 . There is no shortage of projects across councils that are looking for additional funding. In schools the Sustainable Communities for Learning project had led to major investment in new builds and refurbishments. In ALN provision there is a need for specialist units and resource bases, and all new builds require additional investment to make them energy efficient and net zero compliant. In social care, residential facilities require expansion and modernisation and Supported Living requires investment as well. Other service areas that require additional funding vary from fleet upgrades and resurfacing in Transport and Highways6, to temporary accommodation upgrades for Housing and Homelessness Support. It is not just in local authorities that capital pressures are felt, with one fire authority noting their transformation program has estimated revenue costs of over £3m in 2026/27 and 4 Discussion paper No.5: Public investment and potential output (obr.uk) 5 ONS Construction Output Price Indices (OPIs) from April 2019 to June 2024, UK. Summary. All construction (new work and repair and maintenance) index 6 The Local Government Borrowing Initiative agreed with local government to enable highways resurfacing works over 2025/6 and 2026/7 has been warmly welcomed by councils. The provision of recurring revenue support by Welsh Government is enabling around £120m of investment to be undertaken over this year and next. However, it is important to find ways to sustain those levels of investment or else the highway condition will start to deteriorate again over time. 29 In Summary: Financial Pressures in Welsh Local Government estimated capital costs of £7.7m which will cause major pressures on their finances. These costs do not include an immediate need to digitalise many of the service's processes and investigate the possibility of AI usage. However, there is a sense of capital being rationed. Where possible, programmes are being reprofiled, however this does not resolve the budget pressure, it may just spread it over a longer period which in itself can then increase the costs even more. Many authorities are finding that contractors have become more adversarial in terms of contracts and cost increases as they are working to very tight prices from subcontractors and suppliers. This can impact the final prices for schemes. The urgent is crowding out the important with burgeoning maintenance backlogs in estates and highways being prioritised over strategic projects because of capital rationing. Due to pressures on the revenue budgets, costs are continually being reviewed and challenged in terms of what can be capitalised, however with no additional capital funding it results in less capital budget to actually spend on scheme delivery. Similarly, any annual revenue funding that was being used to support the capital programme has been removed. PWLB interest rates have eased but are still having an impact on schemes funded by Prudential Borrowing, both in terms of the business cases for borrowing and payback periods (e.g. invest to save schemes) and the impact that the interest costs have on the revenue budget. This comes at a time when significant additional resources will be needed for investing in four main areas: • digital infrastructure to improve services and productivity, for example Connecting Care • residential care investment to support the Eliminate Agenda • housing investment for councils that are social landlords. 30 In Summary: Financial Pressures in Welsh Local Government • estate decarbonisation7 and EV infrastructure to support net zero There are, therefore, major ‘invest to save’ opportunities aligned to the priority areas in this report. These could be accelerated if more capital were to be made available. 7 Some initial work by Local Partnerships (LP) suggests that over £1bn will be needed to cover the capital cost of treating council buildings across Wales if decarbonisation, insulation and renewables measures are installed. LP note that this is an under-estimate of total costs as: their capital cost figures are based on floor space details, which were provided for only 83% of the buildings reported they note that they have not included other project costs which will be incurred, which could add 30-40% to the total delivery cost (e.g. survey, design, contingencies). Further work is underway to enable a more accurate picture to be developed by each council. 31 In Summary: Financial Pressures in Welsh Local Government Conclusion In a statement to the Senedd on 1 July, the Rt Hon Mark Drakeford MS, Cabinet Secretary for Finance and the Welsh Language (CSFWL) set out his intentions for a one-year budget, to be published in October. Under current plans, this will increase departmental budgets by inflation and create a pool of unallocated funding that will be available for the next Welsh Government. This was discussed in our meeting with both Cabinet Secretaries on the 15 July when we met in the Finance Sub-Group. This outcome would be extremely damaging for local services. A 2% rollover budget is a high-risk scenario for local government set against the backdrop of our own financial pressures and such an approach causes significant concern. The default legislative position under section 127 of the Government of Wales Act would be even worse and would be quite catastrophic from the point of view of all public services in Wales, and you will know that councils – unlike other parts of the public sector – have a legal duty to set balanced budgets by 11 March 2026. A rollover budget would mean that councils would have to prepare for a combination of unconscionably high council tax rises, cuts to services and/or job reductions to mitigate the risk of significant budget shortalls - all of which could harm our local communities. Now that we have the full results of survey from Treasurers there is a clear picture emerging of unrelenting inflation and demand that we currently estimate will be in the region of £560m in 2026-27.

**Fact:** Reserves largely exhausted

> Exacerbating the challenge is the reality that reserves have been largely exhausted. Numerous reports highlight growing school deficits, leaving reserves no longer available as the financial buffer they once provided.

## 6. Figures: budgets and reserves

### D23. StatsWales: Budgeted education revenue expenditure by authority and service

- Type: agency data (accredited)
- Issuer: Welsh Government (StatsWales)
- Date / version: published revision 2026-09-03
- URL: https://api.stats.gov.wales/v1/3ec7377f-0e31-421a-ab65-8a29002e1c5a
- Accessed: 2026-12-23
- Nation / extent: Wales, financial year 2026-27, GBP thousand, revenue only; "Budgeted cost" includes grant-funded spending, with "Grants" shown separately as a negative
- File: d-sw-budeduc.txt
- Note: The linked Welsh Government release is "Local authority budgeted expenditure on schools" (gov.wales, blocked).

**Fact:** Coverage

> Education expenditure data covers nursery, primary, secondary and special schools including teacher costs, home to school transport and schools repairs and maintenance. Education expenditure also covers out of schools services such as youth service, community and further education.

**Fact:** Individual schools budget row (= delegated, including devolved grants)

> 3248882.354,£ thousand,2026-27,Individual schools budget,Budgeted cost,Total Unitary Authorities,

**Fact:** Schools budget

> 3622147.978,£ thousand,2026-27,Schools budget,Budgeted cost,Total Unitary Authorities,

**Fact:** Non-school (LEA) budget

> 541568.2353,£ thousand,2026-27,LEA Budget,Budgeted cost,Total Unitary Authorities,

**Fact:** All education

> 4163716.213,£ thousand,2026-27,Education,Budgeted cost,Total Unitary Authorities,

**Fact:** ALN (school line)

> 152214.9453,£ thousand,2026-27,Additional learning needs (school),Budgeted cost,Total Unitary Authorities,

**Fact:** ALN (authority line)

> 69829.43828,£ thousand,2026-27,Additional learning needs (LEA),Budgeted cost,Total Unitary Authorities,

**Fact:** School improvement

> 39141.23777,£ thousand,2026-27,School improvement,Budgeted cost,Total Unitary Authorities,

**Fact:** Access to education, school

> 68231.23105,£ thousand,2026-27,Access to education (excluding transport) - school,Budgeted cost,Total Unitary Authorities,

**Fact:** Strategic management, schools

> 63863.70661,£ thousand,2026-27,Strategic management - schools,Budgeted cost,Total Unitary Authorities,

**Fact:** Other LEA budget, schools

> 5374.237993,£ thousand,2026-27,Other LEA budget - schools,Budgeted cost,Total Unitary Authorities,

**Fact:** Home to school transport

> 218097.3741,£ thousand,2026-27,Home to school transport,Budgeted cost,Total Unitary Authorities,

### D24. StatsWales: Delegated school budgets by individual school

- Type: agency data (accredited)
- Issuer: Welsh Government (StatsWales)
- Date / version: published revision 2026-07-02
- URL: https://api.stats.gov.wales/v1/cf7e1c71-9912-40ef-866e-8fdf3b308470
- Accessed: 2026-12-23
- Nation / extent: Wales, 2026-27 (financial year)
- File: d-sw-delegated.txt

**Fact:** Definition

> Delegated school budgets are the amounts of funding that each local authority has allocated directly to each individual school at the beginning of each financial year.

**Fact:** Pupils (FTE basis of the dataset)

> 442245.31,Number of pupils,2026-27,Wales,

**Fact:** ISB, GBP thousand

> 2885542.04,Individual schools budget (£ thousand),2026-27,Wales,

**Fact:** ISB per pupil, GBP

> 6524.754418,Individual schools budget per pupil (£),2026-27,Wales,

**Fact:** Non-ISB funds devolved to schools, GBP thousand

> 363339.4405,Non-ISB funds devolved to schools (£ thousand),2026-27,Wales,

**Fact:** Notional SEN budget, GBP thousand

> 312197.1281,Notional SEN budget (£ thousand),2026-27,Wales,

**Fact:** Example school: Cardiff High, ISB per pupil

> 4016.129032,Individual schools budget per pupil (£),2026-27,5524039 - Cardiff High School,

**Fact:** Example school: Fitzalan High, ISB per pupil

> 5444.619423,Individual schools budget per pupil (£),2026-27,5524042 - Fitzalan High School,

### Derived figures (my arithmetic on D23 and D24; not quotes)

- **Total "schools expenditure" 2026-27: about GBP 4,087 million.** Schools budget 3,622,147,978 + ALN (LEA) 69,829,438 + school improvement 39,141,238 + access to education (school) 68,231,231 + strategic management (schools) 63,863,707 + other LEA budget (schools) 5,374,238 + home to school transport 218,097,374 = GBP 4,086,685,204.
- **Per pupil: GBP 9,241** (that total / 442,245.31).
- **Delegated: GBP 3,249 million, 79.5%.** ISB row 3,248,882,354 = D24 ISB 2,885,542,040 + devolved non-ISB funds 363,339,441.
- These match the Welsh Government release (D39), which is the source to cite.
- Includes: revenue spending only, gross of specific grants, financial year 2026-27. Excludes capital.

### D25. StatsWales: Delegated school outturn by individual school (school reserves)

- Type: agency data
- Issuer: Welsh Government (StatsWales)
- Date / version: downloaded 2026-12-23; latest year 2025-26
- URL: https://api.stats.gov.wales/v1/dd52942a-45f6-4f2c-ad9b-9e786513bd4b
- Accessed: 2026-12-23
- Nation / extent: Wales, financial years, GBP thousand; delegated schools only, net of deficits
- File: d-sw-outturn.txt
- Note: From the full CSV (dl/d/sw-outturn.csv), my count: 494 of 1,451 school rows had negative reserves carried forward at end 2025-26.

**Fact:** What the data is

> Under section 52 of the Schools Standards and Framework Act 1998, Local Authorities are required to provide an outturn statement at the end of each financial year. The purpose of the statement is to provide information on the local authorities actual education spending.

**Fact:** Reserves carried forward at end of 2020-21

> 180585.972,£ thousand,2020-21,Wales,Reserves carried forward,

**Fact:** Reserves carried forward at end of 2021-22

> 301435.509,£ thousand,2021-22,Wales,Reserves carried forward,

**Fact:** Reserves carried forward at end of 2022-23

> 208248.531,£ thousand,2022-23,Wales,Reserves carried forward,

**Fact:** Reserves carried forward at end of 2023-24

> 114522.91,£ thousand,2023-24,Wales,Reserves carried forward,

**Fact:** Reserves carried forward at end of 2024-25

> 66111.389,£ thousand,2024-25,Wales,Reserves carried forward,

**Fact:** Reserves carried forward at end of 2025-26

> 14030.449,£ thousand,2025-26,Wales,Reserves carried forward,

### D26. Audit Wales, Vale of Glamorgan Council: School Balances

- Type: audit report (web summary)
- Issuer: Audit Wales
- Date / version: 2026
- URL: https://www.audit.wales/publication/vale-glamorgan-council-school-balances
- Accessed: 2026-12-23
- Nation / extent: Wales, one council
- File: d-aw-vale-page.txt

**Fact:** Finding on deficit recovery

> The Council is supporting and challenging its schools to address their deficits, but some of these activities are in the early stages of implementation and not yet having the desired impact. Many schools in deficit either don’t have recovery plans or the plans aren’t robust.

## 7. Short items: early years, sixth forms, independent schools, buildings, school categories, academies

### D27. Tertiary Education and Research (Wales) Act 2022, s. 101 (school sixth forms)

- Type: statute (Act of Senedd Cymru)
- Issuer: Senedd Cymru
- Date / version: revised; "no known outstanding effects"; subss. (1), (2), (4), (5) fully in force 1.4.2026
- URL: https://www.legislation.gov.uk/asc/2022/1/section/101
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-tera-s101.txt

**Fact:** s.101(1) Medr grant to local authorities for sixth forms

> (1)The Commission may make a grant to a local authority— (a)on the condition that the grant be applied as part of the authority’s schools budget for a funding period, and (b)with a view to the grant being used for the purposes of, or for purposes connected with, the provision by schools of education suitable to the requirements of persons over compulsory school age.

**Fact:** Commencement

> S. 101(1)(2)(4)(5) in force at 1.4.2026 in so far as not already in force by W.S.I. 2026/62, art. 2(aa)

### D28. Medr, Annex A: Local authority sixth form allocations 2026/27

- Type: agency document
- Issuer: Medr (Commission for Tertiary Education and Research)
- Date / version: 2026/27 (academic year per Medr; confirm by hand)
- URL: https://www.medr.cymru/wp-content/uploads/2026/10/Local-authority-sixth-form-allocations-2026_27-English.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-medr-la6.txt

**Fact:** Components of the allocation

> before Uplifts Deprivation Sparsity Welsh Medium 3% Centrally Retained

**Fact:** All-Wales totals: 2025/26, before uplifts, uplifts, deductions, 2026/27, change

> £119,220,933.33 £105,369,796 £3,745,144 £2,289,600 £2,996,537 £3,161,094 £4,119,959 £121,682,128 £2,461,194.67 2.06%

### D29. Education Act 1996, s. 463 (independent school)

- Type: statute
- Issuer: UK Parliament
- Date / version: legislation.gov.uk revised text, "up to date with all changes known to be in force on or before 24 December 2026"
- URL: https://www.legislation.gov.uk/ukpga/1996/56/section/463
- Accessed: 2026-12-23
- Nation / extent: England and Wales
- File: d-ea96-s463.txt

**Fact:** Definition (opening)

> (1)In this Act “independent school” means any school at which full-time education is provided for— (a)five or more pupils of compulsory school age, or

**Fact:** ...and not maintained

> and which is not a school maintained by a [F5local authority] [F6non-maintained special school].

### D30. School Standards and Framework Act 1998, Schedule 3 (foundation and voluntary schools)

- Type: statute
- Issuer: UK Parliament
- Date / version: revised; Wales versions of paras 3 and 5
- URL: https://www.legislation.gov.uk/ukpga/1998/31/schedule/3
- Accessed: 2026-12-23
- Nation / extent: Wales versions marked W
- File: d-ssfa-sch3.txt

**Fact:** Foundation and voluntary controlled governors do not pay maintenance expenses

> 1(1)The governing body of a foundation, voluntary controlled or foundation special school are (in accordance with section 22(4)) not responsible for any of the expenses of maintaining the school.

**Fact:** Voluntary aided governors pay certain building costs (Wales)

> (2)In addition, any expenses incurred— (a)in making to the school buildings of a voluntary aided school such alterations as may be required by the [F2local authority] for the purpose of securing that the school premises conform to the standards prescribed under section 542 of the M5Education Act 1996, or (b)in effecting repairs to the school buildings, other than repairs falling within sub-paragraph (3), are payable by the governing body of the school.

**Fact:** Grant for voluntary aided capital: at most 85 per cent (Wales)

> (a)shall not exceed 85 per cent. of the expenditure, and

### D31. Academies Act 2010, s. 1

- Type: statute
- Issuer: UK Parliament
- Date / version: revised text
- URL: https://www.legislation.gov.uk/ukpga/2010/32/section/1
- Accessed: 2026-12-23
- Nation / extent: Act extends to England and Wales; Academies are institutions in England
- File: d-acad-s1.txt
- Note: So there are no Academies in Wales under this Act. The maintained-school categories in Wales are those in SSFA s. 45(1A) (D1).

**Fact:** Academy arrangements concern institutions in England

> (a)to establish and maintain an educational institution in England which meets the requirements of any of the following

### D32. Audit Wales, The Building Blocks? Capital Planning in Councils in Wales

- Type: audit report
- Issuer: Audit Wales
- Date / version: January 2026
- URL: https://www.audit.wales/sites/default/files/publications/The-Building-Blocks-Capital-Planning-in-Councils-in-Wales_0.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-aw-building.txt

**Fact:** School capital programmes

> This is mainly due to the two school investment programmes from the Welsh Government – 21st Century Schools and Sustainable Communities for Learning.

### D33. WLGA, Councils welcome extra funding for school maintenance

- Type: local government association news
- Issuer: WLGA
- Date / version: 1 July 2026
- URL: https://www.wlga.wales/news/councils-welcome-extra-funding-for-school-maintenance-reiterate-aln-funding-concerns/
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-wlga-maint.txt
- Note: Announced in a supplementary budget that was then DEFEATED in the Senedd (D36). Do not report the GBP 40m as enacted.

**Fact:** Proposed GBP 40m repairs and GBP 15m free school meals

> In the new Welsh Government’s first Supplementary Budget, an extra £40m has been allocated to address the backlog of school buildings repairs. £15m has been made available to expand free school meals to eligible secondary school pupils.

**Fact:** Repairs backlog estimate

> Let us be clear: the £40m announced by the Welsh Government won’t touch the sides of the estimated total backlog of over £500m needed to repair our schools.

## 8. Reviews and What to watch

### D34. The School Funding, Budget Statements and Outturn Statements (No. 2) (Wales) Regulations 2026, WSI 2026/111

- Type: statutory instrument (made; NOT yet in force on 2026-12-23)
- Issuer: Welsh Ministers
- Date / version: made 29 June 2026; in force 31 January 2027; financial years from 1 April 2027; correction slip December 2026
- URL: https://www.legislation.gov.uk/wsi/2026/111
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-wsi-2026-111.txt, d-wsi-2026-111-cs.txt

**Fact:** reg.1 dates

> (2) These Regulations come into force on 31 January 2027. (3) These Regulations apply in relation to financial years beginning on or after 1 April 2027.

**Fact:** reg.5 dates become "on or before"

> 5.—(1) A local authority must on or before 14 February immediately preceding the beginning of a funding period— (a)make an initial determination of its schools budget for that funding period, and

**Fact:** reg.11(2) consultees

> (2) A local authority must consult with— (a)the schools forum for its area, and (b)the governing body and head teacher of every school it maintains.

**Fact:** reg.12(1) formula must be published online

> 12.—(1) A local authority must publish the formula determined in accordance with regulation 10 (“the determined formula”) free of charge on a website maintained by the local authority and which is accessible to the general public.

**Fact:** reg.14(1) 70% rule kept

> 14.—(1) Subject to paragraph (2), in determining and redetermining schools’ budget shares for primary schools and secondary schools a local authority must ensure that its formula provides that at least 70% of the amount which is its individual schools budget is allocated in one or more of the following manners—

**Fact:** reg.14(1)(e)-(f) ALN places and IDP pupils count as pupil-led

> (e)to school places in primary schools or secondary schools the local authority recognises as reserved for children with additional learning needs; (f)for pupils with an individual development plan where funding in respect of such pupils forms part of the school’s delegated budgets.

**Fact:** reg.21(3)-(4) new two-year 5% loss test

> (3) A local authority must take into account in determining schools’ budget shares whether a budget share for a maintained school would otherwise be reduced in two successive years by more than 5%. (4) Where a local authority determines in accordance with paragraph (3) that the school’s budget shares of a maintained school that it maintains has reduced in two successive years by more than 5% and determines to increase the funding to that school to address that reduction, it must increase the funding in accordance with a scale published by the local authority in its financial scheme.

**Fact:** reg.21(5)-(7) deprivation factor: FSM eligibility or WIMD; excludes meals and ALN money

> (5) A local authority must, in determining the school’s budget shares for the primary schools and secondary schools it maintains, include in its formula a factor or factors based on the incidence of social deprivation (“the social deprivation factor”) among pupils registered at the maintained school. (6) The incidence of social deprivation at a maintained school is to be determined by taking into account at least one of the following criteria— (a)the number of pupils who are eligible for free school meals, or (b)the residency of pupils in relation to the Welsh Index of Multiple Deprivation. (7) The amount determined in respect of the social deprivation factor under paragraph (6) must not— (a)include any funding allocated or to be allocated in respect of the provision of free school meals to those pupils eligible for free school meals, or (b)include any funding allocated or to be allocated for the support of pupils with additional learning needs.

**Fact:** reg.24 federations may get a single budget share

> (2) After carrying out the determination in paragraph (1), the local authority must allocate a single school’s budget share to the governing body of the federation and treat the schools as a single school for that purpose where— (a)the governing body of the federation requests a single school’s budget share, and (b)the local authority considers the governing body is capable of managing a single school’s budget share.

**Fact:** Definition: Additional Learning Needs Core Delegation

> “Additional Learning Needs Core Delegation” (“Dirprwyad Craidd Anghenion Dysgu Ychwanegol”) means that part of the schools budget which relates to expenditure in respect of additional learning needs and which is not set out in Schedule 3 and is allocated by a local authority to its individual schools budget;

**Fact:** Definition: Additional Learning Needs Discretionary Delegation

> “Additional Learning Needs Discretionary Delegation” (“Dirprwyad Disgresiynol Anghenion Dysgu Ychwanegol”) means that part of the schools budget allocated by a local authority to meet the items of expenditure set out in paragraphs 4 to 12 of Schedule 3 and which is then allocated by a local authority to schools maintained by it;

**Fact:** Why remade

> These Regulations revoke and remake the 2026 Regulations prior to the 2026 Regulations coming into force on 1 February 2027, with the errors in the 2026 Regulations corrected as follows—

**Fact:** 2026/66 reg.2(2) survives (amended 2010 Regulations from 1 April 2026)

> These Regulations do not remake regulation 2(2) of the 2026 Regulations. Regulation 2(2) of the 2026 Regulations made a consequential amendment to the 2010 Regulations and came into force on 1 April 2026.

**Fact:** Correction slip: definition of budget share

> Page 67, in the English language version, share” (“cyfran ysgol o’r gyllideb ”): “section 45A(2) regulation 3(1), definition of “school’s budget ” should read “section 47(1) ”. December 2026

### D35. WSI 2026/66 (revoked before coming into force, except reg. 2(2))

- Type: statutory instrument
- Issuer: Welsh Ministers
- Date / version: revised text
- URL: https://www.legislation.gov.uk/wsi/2026/66
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-wsi-2026-66.txt

**Fact:** Original dates

> (2) These Regulations come into force on 1 February 2027 except for regulation 2(2) which comes into force on 1 April 2026. (3) These Regulations apply in relation to financial years beginning on or after 1 April 2027.

### D36. Children's Legal Centre Wales, ALN briefing (September 2026)

- Type: secondary (NGO briefing)
- Issuer: Children's Legal Centre Wales
- Date / version: September 2026
- URL: https://childrenslegalcentre.wales/wp-content/uploads/2026/09/ALN-Briefing-2026-Final.pdf
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-clcw-aln.txt

**Fact:** May 2026 election and new minority government

> A Senedd election was held on 7 May 2026. Plaid Cymru won the largest number of seats but fell short of a majority, and rather than forming a coalition it went on to form a minority government, with Rhun ap Iorwerth confirmed as First Minister on 12 May 2026 and Anna Brychan appointed Cabinet Minister for Education and the Welsh Language.

**Fact:** First supplementary budget defeated, July 2026

> The dispute came to a head in July 2026, when the Welsh Government’s First Supplementary Budget for 2026/27 – which would have provided an additional £294 million for the NHS, childcare, free school meals and other priorities – was defeated by 49 votes to 44 in the Senedd, after Welsh Labour made adequate ALN funding a “red line” for its support, calling for £100 million to be committed to ALN in the current financial year against a Welsh Government offer of up to £120 million phased over three years.

**Fact:** Annual 2026/27 budget remains in force

> Following the defeat, the Welsh Government confirmed that its “affordable and deliverable package on Additional Learning Needs” would not proceed as intended this year, although the previously approved annual budget for 2026/27 remains in force, with a further supplementary budget expected in the autumn.

### D37. WLGA, Councils press for better settlement before Christmas

- Type: local government association news
- Issuer: WLGA
- Date / version: 2 December 2026
- URL: https://www.wlga.wales/news/councils-press-for-better-settlement-before-christmas/
- Accessed: 2026-12-23
- Nation / extent: Wales; 2027-28 provisional settlement
- File: d-wlga-press.txt

**Fact:** Provisional 2027-28: +2.8%, +GBP 182m, floor 2.5%

> The provisional settlement would increase core funding by £182m in 2027-28, with every council receiving an increase of at least 2.5 per cent.

### D38. WLGA, Welsh councils welcome improved settlement

- Type: local government association news
- Issuer: WLGA
- Date / version: 16 December 2026
- URL: https://www.wlga.wales/news/welsh-councils-welcome-improved-settlement-after-push-for-more-funding/
- Accessed: 2026-12-23
- Nation / extent: Wales; 2027-28
- File: d-wlga-improved.txt

**Fact:** Budget deal: 2.8% to 4.0%

> The Welsh Government has announced a deal with the Labour Group raising next year’s council funding increase from 2.8 to 4.0 per cent, following calls from the Welsh Local Government Association’s (WLGA) for a better settlement.

**Fact:** Floor 3.7%

> Every council in Wales will receive an increase of at least 3.7 per cent in 2027-28, up from the 2.5 per cent minimum originally proposed.

**Fact:** Extra GBP 60m ALN

> As part of the updated settlement offer, schools and councils will also receive an extra £60m for children with additional learning needs (ALN).

### D39. Welsh Government, Local authority budgeted expenditure on schools: April 2026 to March 2027

- Type: agency document (official statistics, SB 21/2026)
- Issuer: Welsh Government
- Date: 2 July 2026
- Nation: Wales. Financial year 2026-27. Budgeted revenue spending, from all 22 councils' returns
- URL: https://www.gov.wales/local-authority-budgeted-expenditure-schools-april-2026-march-2027-html
- Accessed: 2026-12-23 (opened and saved as a PDF by the owner; gov.wales refuses automated requests)
- Pinpoint: PDF pp. 3, 9-11
- File: d-gw-schools-budget-2627.txt
- Note: The glossary cites the 2003 regulations for the three budgets. The regulations in force for 2026-27 are SI 2010/824 (D3); cite D3 for the law. Associated data tables (xlsx, gov.wales) not opened.

**Fact:** Total schools expenditure budgeted, 2026-27 (p. 3)

> Schools expenditure is budgeted to be £4,087 million, an increase of 5.6% over the previous year.

**Fact:** Per pupil, and its split between delegated and retained money (p. 3)

> Schools expenditure per pupil is budgeted to be £9,241, a year-on-year increase of 7.2% or £625. The budget per pupil can be broken down into £7,346 per pupil delegated to schools and £1,894 per pupil retained for centrally funded school services.

**Fact:** Delegated total and range between councils (p. 3)

> The funding delegated to schools is budgeted to be £3,249 million. The amount of funding that local authorities delegate directly to schools ranges between 72% and 85% of overall schools budgeted expenditure.

**Fact:** Delegated share (p. 3)

> 79.5% of the total schools budgeted expenditure is delegated directly to schools, a decrease of 0.6 percentage points compared to the previous year.

**Fact:** Who pays: the funding sources of council education budgets (p. 10)

> Local authority budgets for education services are funded mainly from shares of revenue support grant, council tax and redistributed non‑domestic rates. In addition, funding is provided through specific grants provided by the Welsh Government, including grants for post-16 provision in schools.

**Fact:** Pupil count used (p. 9)

> The numbers of pupils used for the calculations are based on full-time equivalent pupil numbers in nursery, primary, secondary and special schools, as shown in S52 Part 1 returns, i.e. the pupil numbers on which Local Authorities (LAs) based their budgets.

**Fact:** What is left out (p. 11)

> To focus comparisons, non-school expenditure such as further education and training for young persons and adults, youth service and home to college transport have been excluded throughout with the exception of table 1

## Not found

- **LAEG 2026-27 (consolidated Local Authority Education Grant): strands, amounts, conditions.** Tried: grep of all saved texts; StatsWales full dataset list; WebSearch twice; Vale budget paper (states only all specific grants). Search located a Flintshire cabinet report (committeemeetings.flintshire.gov.uk, connection timed out) and a Torfaen "All Wales Grants List" (moderngov.torfaen.gov.uk, could not connect). wired-gov.net republishes a Welsh Government release and was deliberately not used.
- **PDG 2026-27 per-pupil rates and eligibility.** Tried: WebSearch twice, two school statements (D18), saved texts. Third-party sites quote GBP 1,150; not a source.
- **An official sentence saying each of the 22 councils has its own formula.** Law gives the duty to each authority (D3 reg. 10(1)); Audit Wales says councils use different formulas for ALN budgets (D21). Searches found only secondary statements.
- **Sibieta, Review of school spending in Wales (2020).** Only on gov.wales; the author's site has only the 2019 briefing (D13).
- **Local government finance report 2026-27, SSA settlement method, funding floor rule.** Only on gov.wales. Figures taken from StatsWales (D8-D9); floor percentage only from the provisional Vale paper (D12).
- **Minimum funding guarantee for schools.** None found in SI 2010/824: protection is optional (reg. 18(5); Sch. 3 para 25). WSI 2026/111 reg. 21(3) requires only that a two-year fall be "taken into account".
- **Early years / childcare funding detail and independent-school funding.** Only the regulation hooks (D3 Sch. 2 paras 9 and 24; D29). Fees paid by parents: no source quoted.
- **National school reserves report.** None found from Audit Wales for 2025-26; used StatsWales outturn (D25).

## Conflicts

- **RSG 2026-27, councils:** GBP 5,441,639,028 (D8) v GBP 5,455,745,535 (D10). Difference GBP 14,106,507 equals the additional top-up funding, so D10 appears to include it (my inference).
- **SSA and external finance:** D12 provisional SSA GBP 8.852bn and AEF GBP 6.442bn v D8 GBP 8,966,245,087 and GBP 6,555,644,535. Provisional (November 2025) against later data; cite D8.
- **Supplementary budget 2026-27:** D33 reports GBP 40m as allocated in July; D36 says that budget was defeated. A search snippet of a gov.wales statement (December 2026) refers to extra schools money in a supplementary budget: check whether an autumn or winter supplementary budget has since passed.
- **70 per cent base:** Vale reports 70.24% via AWPU (excluding post-16, D15) and 71% AWPU-or-programme-value across its mainstream table (D16). Different bases, neither is exactly the reg. 23 base (which also excludes special schools).
- **Schools Forums Regulations** and **Budget Statements Regulations:** legislation.gov.uk shows as-made text although later amendments exist.

## Owner to open by hand

1. "Local authority budgeted expenditure on schools: April 2026 to March 2027", https://www.gov.wales/local-authority-budgeted-expenditure-schools-april-2026-march-2027-html : total, per pupil, delegated share, definition of "schools expenditure" (check against Derived figures).
2. "Local Government Revenue and Capital Settlement / Local Government Finance Report 2026-27" (gov.wales): final SSA, AEF, funding floor percentage, education IBA method, statement that the settlement is unhypothecated.
3. Local Authority Education Grant 2026-27 terms and allocations (gov.wales): total, strands, match funding, whether delegated.
4. Pupil Development Grant guidance 2026-27 (gov.wales): per-pupil rate, early years rate, looked-after rate, eligibility (eFSM, transitional protection).
5. "Review of school spending in Wales" (Sibieta, October 2020) and "Review of the school funding formula" (February 2025), gov.wales: main findings and any statement that the 22 authorities each set their own formula.
6. "The School Funding, Budget Statements and Outturn Statements (Wales) Regulations 2026: summary of responses" (November 2025) and Explanatory Memorandum (gov.wales / senedd.wales): what changes and why. legislation.gov.uk returned 404 for the memorandum addresses tried.
7. Draft Budget 2027-28 and provisional local government settlement (December 2026), and the 16 December budget agreement (gov.wales): council-by-council figures, ALN GBP 60m conditions, date of final settlement.
8. Written Statement "Discussions with NAHT Cymru" (11 December 2026), https://www.gov.wales/written-statement-discussions-naht-cymru : whether GBP 44.8 million was added for schools in 2026-27.

---

# United Kingdom source packet, Part E: Northern Ireland

Compiled 2026-12-23. Nation: Northern Ireland only; nothing here speaks for England, Scotland or Wales. Every statute below extends to Northern Ireland only (the extent attribute in legislation.gov.uk's data.xml), except where no extent is shown. "Financial year" is April to March; the school census is taken in early October.

How law in force was checked: each instrument's data.xml was fetched; the header of each saved file records the version date, extent and every item in the file's UnappliedEffects list (RequiresApplied: true marks a change legislation.gov.uk has not yet made to the text). Commencement was checked through legislation.gov.uk title searches and the commencement orders cited. Yearly scheme: the 2026-27 Common Funding Scheme is the edition listed on the Department's Common funding page.

## Cautions for drafting

- **No agreed 2026-27 budget yet at the date of this packet.** The four Executive parties accepted a UK Government offer on 22 December 2026; the Executive still has to agree and legislate (E30, E31).
- **The Scheme's Annex G and H print Interim Opening values.** Schools' Final Opening budgets use higher AWPU values (E11). Do not mix them.
- **Department figures are printed in £ millions**; convert only by adding zeros and say the source rounds.
- **"Education budget" has several definitions** (resource only, resource plus capital, non-earmarked, DEL, AME). Keep each figure with its own.
- **Table E28 T1 is transcribed by eye** from a page image.

## 1. Law


### E1. Education and Libraries (Northern Ireland) Order 2003, Part II (common funding scheme)

- Type: statute (Order in Council)
- Issuer: legislation.gov.uk
- Date: made 27 February 2003; version 2015-04-01
- URL: https://www.legislation.gov.uk/nisi/2003/424
- Accessed: 2026-12-23
- Pinpoint: arts 3, 4, 6, 7
- File: e-nisi-2003-424.txt
- Note: Outstanding effects: 3, of which two 2014 Act changes are listed as needing no textual change and one 2006 repeal of art. 25 is listed as not applied; none touches Part II text quoted here. The DE Common funding page says all grant-aided schools have been funded this way from 1 April 2005 (E8).

**Fact:** Legal basis of the common funding scheme; who adopts it

> There shall be a scheme ( “the common funding scheme”) for the funding of relevant schools. 2 In this Part “relevant school” means a grant-aided school, other than a special school or a school established in a hospital. 3 The common funding scheme— a shall be prepared and adopted, and b may be varied or replaced, by the Department in accordance with the following provisions of this Article.

**Fact:** Which schools are covered (special and hospital schools are not)

> In this Part “relevant school” means a grant-aided school, other than a special school or a school established in a hospital.

**Fact:** Consultation before adoption

> The Department shall prepare a draft scheme after consultation with— a the Authority ; b the Council for Catholic Maintained Schools; and c such other bodies and persons as it thinks fit.

**Fact:** A change that is not significant can be adopted without consultation

> If in the opinion of the Department a subsequent scheme prepared by it does not make any significant change to the previous scheme, paragraphs (5) to (8) do not apply in relation to that scheme and the Department may adopt and publish the scheme.

**Fact:** The Education Authority must give effect to the scheme

> It shall be the duty of the Authority to give effect to the common funding scheme for the time being adopted under this Article.

**Fact:** The formula and budget share

> The common funding scheme shall include— a provision requiring the budget share of each relevant school for a financial year to be determined by the application of a formula ( “the common funding formula”) set out in the scheme; b provision requiring the delegation by the Authority to the Board of Governors of each relevant controlled or maintained school of the management of the school's budget share for each financial year; and c such other provisions as are required by this Part or Part VII of the 1998 Order to be included in the scheme. 2 The common funding scheme may include such other provisions— a as are authorised by this Part or Part VII of the 1998 Order to be included in the scheme; or b as appear to the Department to be necessary or expedient in connection with the funding of relevant schools. 3 For the purposes of this Part and Part VII of the 1998 Order a school's budget share in respect of a financial year is— a in relation to a controlled or maintained school, the amount management of which falls to be delegated to the Board of Governors of the school under the common funding scheme in respect of that year; b in relation to a voluntary grammar school, the amount of the grant to be made to that school under Article 60(3)(a) of the 1989 Order or Article 61(2)(a) of the 1998 Order in respect of that year; and c in relation to a grant-maintained integrated school, the amount of the grant to be made to that school under Article 77(2)(a) of the 1989 Order or Article 63(2)(a) of the 1998 Order in respect of that year.

**Fact:** What a budget share is for each school type

> For the purposes of this Part and Part VII of the 1998 Order a school's budget share in respect of a financial year is— a in relation to a controlled or maintained school, the amount management of which falls to be delegated to the Board of Governors of the school under the common funding scheme in respect of that year; b in relation to a voluntary grammar school, the amount of the grant to be made to that school under Article 60(3)(a) of the 1989 Order or Article 61(2)(a) of the 1998 Order in respect of that year; and c in relation to a grant-maintained integrated school, the amount of the grant to be made to that school under Article 77(2)(a) of the 1989 Order or Article 63(2)(a) of the 1998 Order in respect of that year.

**Fact:** Pupil numbers and ages must be in the formula; school-specific factors may be

> The common funding formula— a shall include provision for taking into account, in the case of each relevant school, the number and ages of pupils who— i are, or are expected to be, registered at the school on such date or dates (whether before or during that year) as may be determined by or under the scheme; and ii are not of a class or description excluded by the scheme from being taken into account for the purposes of any such provision; b may include provision for taking into account factors affecting the particular needs of any class or description of school; c may include provision for taking into account factors affecting the needs of individual schools which are subject to variation from school to school.

**Fact:** Budget set before the year, revisable

> shall provide for a school's budget share for a financial year to be determined initially before the beginning of that year; but b may provide for that budget share to be revised from time to time.

**Fact:** Controlled and maintained schools: money put at the governors' disposal

> In the case of each controlled and maintained school with a delegated budget, the Authority shall put at the disposal of the Board of Governors in respect of each financial year a sum equal to the school's budget share for that year, to be spent for the purposes of the school.

**Fact:** Governors spend as they think fit

> shall be entitled, subject to any provision made by or under the scheme, to spend any sum made available to it in respect of the school's budget share for a financial year as it thinks fit for the purposes of the school; and

### E2. Education (Northern Ireland) Order 1998, Part VII (financing of schools) and art. 89

- Type: statute (Order in Council)
- Issuer: legislation.gov.uk
- Date: 1998; version 2025-02-26
- URL: https://www.legislation.gov.uk/nisi/1998/1759
- Accessed: 2026-12-23
- Pinpoint: arts 55, 59, 60, 61, 63, 68, 89
- File: e-nisi-1998-1759.txt
- Note: Outstanding effects: 11. Eight are 2006 text amendments (NI 2006/1915) listed against arts 11, 74 to 76, 81 and Schedules not quoted here, plus a repeal schedule; the rest need no textual change.

**Fact:** Part VII is "Financing of Schools" (brief verified)

> PART VII FINANCING OF SCHOOLS

**Fact:** Former scheme provisions replaced by the 2003 Order

> Arts. 44 - 54 rep. by 2003 NI 12

**Fact:** The Authority may suspend delegation

> Where it appears to the Authority, in the case of any relevant school with a delegated budget,, that the Board of Governors of the school— a has been guilty of a substantial or persistent failure to comply with any requirements or conditions applicable under the scheme; or b is not managing the appropriation or expenditure of the sum put at its disposal for the purposes of the school in a satisfactory manner, the Authority may suspend the Board of Governors' right to a delegated budget by giving the Board of Governors (subject to paragraph (4)) not less than one month's notice of suspension.

**Fact:** Special schools may be brought into the scheme by regulations

> The Department may by regulations provide for requiring or authorising the common funding scheme a to cover controlled or maintained special schools;

**Fact:** Special schools outside the scheme receive a sum from the Authority

> in respect of any period during which any special school is not covered by a scheme, it shall be the duty of the Authority to make available a sum of money which the Board of Governors of the school is to be entitled to spend at its discretion during that period (but subject to paragraph (2)) on such heads of expenditure as the Authority may specify or as the Department may direct.

**Fact:** Voluntary grammar schools: maintenance grant from the Authority, excluding premises capital

> Subject to the provisions of this Article and Article 62, the Authority shall in respect of each financial year make grants (known as maintenance grants) to the Board of Governors of a voluntary grammar school

**Fact:** Amount of the voluntary grammar maintenance grant

> The amount of the maintenence grant payable in respect of a voluntary grammar school for a financial year shall be the sum of— a an amount equal to the budget share of the school for that year; and b such other amount determined by or in accordance with the common funding scheme as, in accordance with that scheme, falls to be paid by way of maintenence grant.

**Fact:** Grant-maintained integrated schools: maintenance grant from the Authority

> Subject to the provisions of this Article and Article 64, the Authority shall in respect of each financial year make grants (known as maintenance grants) to the Board of Governors of a grant-maintained integrated school situated in its area in respect of expenditure incurred or to be incurred in that year in carrying on the school, other than expenditure of a capital nature.

**Fact:** Capital grants to voluntary schools: 100, 85 or 65 per cent

> incurred for the provision or alteration of the premises of a voluntary school, a sum equal to— i that expenditure where, when that expenditure is approved, the school is— A a maintained school in relation to which an agreement under paragraph 1 of Schedule 5 to the 1986 Order is in force; or B a voluntary grammar school in relation to which an agreement under paragraph 1(1)(a) of Schedule 6 to the 1986 Order is in force; ii eighty-five per cent. of that expenditure where, when that expenditure is approved, the school is— A a maintained school not falling within head (i)(A); or B a voluntary grammar school in relation to which an agreement under paragraph 1(1)(b) of Schedule 6 to the 1986 Order is in force; iii sixty-five per cent. of that expenditure in any other case;

**Fact:** No 65 per cent grant for voluntary grammar premises other than meals

> No grant shall be paid under paragraph (1)(a)(iii) to a person in respect of expenditure incurred for the provision or alteration of any premises of a voluntary grammar school other than school meals premises.

**Fact:** Irish-medium duty and definition of Irish-medium education

> It shall be the duty of the Department to encourage and facilitate the development of Irish-medium education.

### E3. Education (1998 Order) (Commencement No. 8) Order (Northern Ireland) 2016, SR 2016/207

- Type: statutory rule
- Issuer: legislation.gov.uk
- Date: made 24 March 2016
- URL: https://www.legislation.gov.uk/nisr/2016/207
- Accessed: 2026-12-23
- Pinpoint: arts 1-2 and note
- File: e-nisr-2016-207.txt

**Fact:** From 1 April 2016 the Education Authority, not the Department, finances voluntary grammar and grant-maintained integrated schools

> This Order brings into operation the Articles of the Education (Northern Ireland) Order 1998 which provide for financing by the Education Authority of voluntary grammar and grant-maintained integrated schools; and the repeal of the Articles of the Education Reform (Northern Ireland) Order 1989 which provide for the financing by the Department of Education of voluntary grammar and grant-maintained integrated schools.

### E4. Education Reform (Northern Ireland) Order 1989 (delegation, charging, integrated and Catholic maintained schools)

- Type: statute (Order in Council)
- Issuer: legislation.gov.uk
- Date: 1989; version 2022-10-26
- URL: https://www.legislation.gov.uk/nisi/1989/2406
- Accessed: 2026-12-23
- Pinpoint: Part V; arts 132, 133, 141
- File: e-nisi-1989-2406.txt
- Note: Outstanding effects: 12, mostly consequential on the 1998 Order; see the file header. The DE Common funding page calls "Part V as amended by the 2003 Order" the basis of local management (E8), but Part V text on the schools' own budgets is now repealed; the operative delegation provisions are in the 2003 Order (see Conflicts).

**Fact:** Part V financing provisions for controlled and maintained schools are repealed; the 2003 Order now governs

> Arts. 46‐59 rep. by 2003 NI 12

**Fact:** Capital fees: some voluntary grammar schools may charge pupils for premises work

> Notwithstanding anything in Articles 128 to 131, the Board of Governors of such a school may make a charge in respect of any pupil registered at the school for the purpose of meeting expenditure incurred or to be incurred— a for the provision or alteration of the premises of the school; b for the provision of equipment provided in connection with the provision or alteration of the premises of the school.

**Fact:** The capital charge may be capped by regulation

> A charge under paragraph (2) shall, in the case of pupils of a prescribed description, not exceed such amount as may be prescribed.

**Fact:** Other voluntary grammar schools may charge for running costs

> The Board of Governors of such a school may, subject to regulations, make charges of such amounts as it may determine in respect of any pupil registered at the school for the purpose of meeting expenditure required to carry on the school.

**Fact:** Definition of Catholic maintained school

> For the purposes of this Order a Catholic maintained school is a maintained school which is for the time being designated in a scheme under paragraph (4).

### E5. Education and Libraries (Northern Ireland) Order 1986 (definitions)

- Type: statute (Order in Council)
- Issuer: legislation.gov.uk
- Date: 1986; version 2026-11-25
- URL: https://www.legislation.gov.uk/nisi/1986/594
- Accessed: 2026-12-23
- Pinpoint: art. 2(2)
- File: e-nisi-1986-594.txt
- Note: Outstanding effects: 8 (see file header); none changes these definitions except an unapplied 1998 amendment to art. 2(2) listed by legislation.gov.uk.

**Fact:** Controlled school

> “controlled school” means a grant-aided school under the management of the Authority ;

**Fact:** Maintained school

> “maintained school” means a voluntary school other than a grammar school

**Fact:** Voluntary school

> “voluntary school” means a grant-aided school other than a controlled school or a grant‐maintained integrated school;

**Fact:** Independent school

> “independent school” means a school at which full‐time education is provided for pupils of compulsory school age (whether or not such education is also provided for pupils under or over that age), not being a grant‐aided school;

### E6. Education Act (Northern Ireland) 2014

- Type: statute (Act of the Assembly)
- Issuer: legislation.gov.uk
- Date: Royal Assent 11 December 2014; version 2022-10-26
- URL: https://www.legislation.gov.uk/nia/2014/12
- Accessed: 2026-12-23
- Pinpoint: ss. 1-3
- File: e-nia-2014-12.txt
- Note: No outstanding effects.

**Fact:** Establishes the Education Authority

> There shall be a body corporate to be known as the Education Authority

**Fact:** The Authority takes over the five education and library boards' functions

> The functions exercisable immediately before the transfer date by education and library boards under any statutory provision are on that date transferred to the Authority.

### E7. Education Authority as funding authority (Common Funding Scheme 2026-27, para 1.3)

- Type: agency document
- Issuer: Department of Education (DE)
- Date: April 2026
- URL: https://www.education-ni.gov.uk/publications/common-funding-scheme-2026-27
- Accessed: 2026-12-23
- Pinpoint: para 1.3
- File: e-cfs2627.txt

**Fact:** One funding authority for every school type

> 1.3 The Education Authority is the Funding Authority for all grant-aided schools covered by the Common Funding Scheme. All controlled and maintained schools are funded by the Education Authority (EA), established by the Education Act (NI) 2014/12 (formerly the 5 Education and Library Boards).

**Fact:** Voluntary grammar and grant-maintained integrated schools have separate financial memoranda

> Voluntary grammar schools and grant-maintained integrated schools are subject to separate funding arrangements with the relevant Financial Memoranda operated by the EA.

## 2. Common Funding Scheme 2026-27


### E8. Department of Education, "Common funding" page

- Type: agency document
- Issuer: DE
- Date: accessed 2026-12-23
- URL: https://www.education-ni.gov.uk/articles/common-funding
- Accessed: 2026-12-23
- Pinpoint: page text
- File: e-page-common.txt

**Fact:** All grant-aided schools funded by the common formula since April 2005

> From 1st April 2005, all grant-aided schools have been funded under the common funding formula arrangements set out in the Common Funding Scheme.

**Fact:** The page's statement of the legal basis of local management

> The basis for Local Management of Schools (LMS), with delegated responsibilities and delegated budgets, is the Education Reform (Northern Ireland) Order 1989 (Part V as amended by the 2003 Order).

### E9. Common Funding Scheme for the Local Management of Schools 2026-27: framework and pupil count

- Type: agency document (statutory scheme)
- Issuer: DE
- Date: April 2026; page published 15 June 2026
- URL: https://www.education-ni.gov.uk/sites/default/files/2026-06/Draft%20Common%20funding%20scheme%202026-2027.pdf
- Accessed: 2026-12-23
- Pinpoint: Introduction, Parts 1-3, Annex B
- File: e-cfs2627.txt

**Fact:** Status: adopted from 1 April 2026 (although the file name says "Draft")

> This document is the Common Funding Scheme for the 2026-27 financial year and it is now adopted with effect from 1 April 2026.

**Fact:** No significant formula change from 2025-26

> No significant changes have been made to the formula factors or methodologies for distributing funds in 2026-27 compared to 2025-26.

**Fact:** General Schools Budget and its three parts

> 2.2 The total sum to be expended by the Funding Authority under the terms of this Scheme will continue to be referred to as the General Schools Budget (GSB). This will be made up of the following constituent parts: • The Aggregated Schools Budget (ASB); (the Nursery & Primary schools funding stream and the Post-primary schools funding stream), is the total amount delegated to schools under the two LMS funding streams, using the respective formulae; • Resources Held at Centre which are amounts allocated to school budgets other than by the funding stream formulae; and • Centrally Held Resources Attributed to Schools which are amounts held by the EA for services provided to schools. Some of these services are available to all schools, while others are available only to controlled and maintained schools.

**Fact:** What the General Schools Budget leaves out

> 2.3 The General Schools Budget excludes: a) The costs of special schools; b) School costs which are not grant aided (e.g. boarding department costs and part of preparatory department costs); and c) The cost of community provision in schools, including adult education, the youth service, sports facilities, and services provided by voluntary organisations. The cost of youth tutors is, however, to be included in the General Schools Budget.

**Fact:** Two funding streams

> 2.5 The Aggregated Schools Budget for all schools is distributed under two funding streams, with their own formula and funding factors

**Fact:** The Department calculates each school's allocation

> 3.2 The total resources available for allocation by means of the two funding streams will be known as the “Aggregated Schools Budget”. The Department will, following validation of each school’s data by the EA as Funding Authority for all schools, calculate the funding stream allocation for each school and provide the EA with details of the allocations for each of its schools.

**Fact:** Census date and enrolment

> a pupil should be included in a school’s statistical return for funding purposes only if the pupil has been enrolled in the school by the census date. The Annual School Census will normally take place on the first Friday of the first full week in October.

**Fact:** Enrolment definition

> Enrolment is defined as having occurred when the school has accepted an application for admission and the child in question has attended the school for at least one day on or before the census date 3.

**Fact:** Pupils excluded or zero-weighted: over enrolment capacity

> Should a school exceed its enrolment capacity as determined under the open enrolment arrangements, then excess pupils (other than statemented pupils, pupils admitted on appeal or on the basis of an attendance order) must be weighted zero.

**Fact:** Over-19s weighted zero

> Over age pupils (i.e. pupils who have attained the age of 19 before 2 July prior to the start of a school year) must be weighted zero in the calculation of a school’s budget share.

**Fact:** Sixth-form weighting rule

> Pupils qualify for the higher sixth form weighting only if they are enrolled in Years 13 or 14 and are following a course leading to a qualification at either GCE Advanced Level or AS Level or broadly equivalent to GCE Level 3.

### E10. Scheme: every formula factor (Parts 4 and 5)

- Type: agency document (statutory scheme)
- Issuer: DE
- Date: April 2026
- URL: https://www.education-ni.gov.uk/publications/common-funding-scheme-2026-27
- Accessed: 2026-12-23
- Pinpoint: paras 4.1-4.65, 5.1-5.50
- File: e-cfs2627.txt
- Note: The Scheme contains no transitional-protection factor for 2026-27 among the factors listed in Parts 4 and 5; Annex E's budget-statement format still has a "Transitional Funding" line (E12).

**Fact:** AWPU: census year before the financial year; year group, not age

> 4.1 Pupil numbers for age weighting purposes will be calculated, except in the case of new schools, using the enrolment at each individual school as shown on the school census immediately preceding the financial year to which funding relates.

**Fact:** AWPU cash value is the remainder of the stream divided by all weighted pupils

> 4.3 The cash value of the Nursery & Primary AWPU is determined by dividing the total number of AWPUs across all nursery and primary schools into the amount remaining in this funding stream, after amounts allocated under all other non-AWPU formula factors have been deducted. Each school’s AWPU funding is calculated by multiplying the total number of AWPUs generated by the pupils in the school, by the AWPU cash value.

**Fact:** Premises: total is floor area times a rate, doubled

> 4.6 The Department will determine an amount per square metre which will be multiplied by the total approved floor area for all nursery and primary schools (in square metres). This total will then be doubled to determine the overall amount of funding to be distributed under these elements.

**Fact:** Premises split 40 per cent size, 60 per cent pupils

> 40% of the funding allocated under this factor will be distributed according to the size of the school building; and • 60% will be distributed on a per pupil basis.

**Fact:** Landlord maintenance (grant-maintained integrated primary)

> 4.13 Each grant-maintained integrated primary school will be allocated an additional amount per square metre for landlord maintenance expenditure.

**Fact:** Targeting Social Need: free school meals measure

> 4.14 This factor distributes funding to nursery and primary schools using a social deprivation element which recognises the additional costs faced by schools in educating children from socially deprived backgrounds, regardless of ability, and the particular challenges faced in schools with high proportions of children from such backgrounds. The measure used to determine social disadvantage is entitlement to free school meals (with nursery children also being assessed against parents in receipt of Job Seekers Allowance, Income Support or Universal Credit).

**Fact:** Primary TSN: incremental by proportion entitled to free school meals

> 4.20 In the primary sector, funding is distributed on an incremental basis as the proportion of children entitled to free school meals at a school increases.

**Fact:** Additional Social Deprivation: £10m, £5.5m nursery and primary

> 4.25 For the 2026-27 year, (as in previous years) a fund of £10m has been set aside for ‘Additional’ Social Deprivation. £5.5m has been made available for the Nursery & Primary funding stream.

**Fact:** Small schools support (primary)

> 4.35 A lump sum equivalent to 1.0 times the salary (inclusive of employer’s National Insurance and Pension contributions) of a teacher on point UPS 1 of the Teachers’ Upper Pay Scale at the rate as at October 2025, will be allocated to schools of up to 100 pupils tapering to zero at 300 pupils.

**Fact:** Foundation Stage factor

> 4.38 Primary schools that have a combined primary year 1 and year 2 enrolment of up to 10 pupils will be allocated a minimum lump sum amount determined by the Department, with an additional per pupil amount allocated thereafter for each pupil above 10 in the combined primary year 1 & year 2 cohort.

**Fact:** Principals' release time

> 4.43 Primary schools with enrolments of up to 100 pupils will receive a maximum lump sum amount as determined by the Department, tapering to zero at 300 pupils.

**Fact:** Teachers' salary protection: eligibility

> 4.44 Schools will be eligible for compensation where their overall teaching salary costs, including employer’s superannuation and national insurance contributions, are above the average for the relevant school phase.

**Fact:** Teachers' salary protection: taper

> Compensation is payable at 100% of the above average costs for schools of 4 teachers or less tapering to 10% of the above average costs for schools of 30 teachers or more.

**Fact:** Administrative costs (grant-maintained integrated primary)

> 4.50 Grant-maintained integrated primary schools are allocated an amount per pupil based on the equivalent spend per pupil on comparable functions by the Education Authority for their schools.

**Fact:** Traveller pupils: 0.5 AWPU

> 4.52 Each full-time pupil designated in the school census as being of the Traveller Community, including Roma children, will generate an additional allocation for the school equivalent to 0.5 of the Nursery & Primary AWPU cash value.

**Fact:** Children looked after: 0.5 AWPU

> 4.53 Each full-time pupil designated in the school census as being a Child Looked After will generate an additional allocation for the school equivalent to 0.5 of the Nursery & Primary AWPU cash value.

**Fact:** Newcomer definition (first limb)

> a) the child was born in a country other than the UK and the child needs to learn the language of instruction (including basic communication and comprehension) whether that is English or Irish, and does not have a language in common with the teacher. The child does not normally speak English or Irish at home; and/or

**Fact:** Newcomer eligibility lasts three further years

> Eligibility for funding will continue for the following three years of the child’s school life, beginning when the child is first recorded as a Newcomer pupil in the annual school census.

**Fact:** Newcomer weighting

> 4.56 Schools will receive an additional 0.5 of the Nursery & Primary AWPU cash value for each full-time pupil designated in the school census as a Newcomer pupil.

**Fact:** Service children: 0.2 AWPU

> 4.59 Primary schools will receive an additional 0.2 of the Nursery & Primary AWPU cash value for each full-time pupil designated in the school census as being of a Service Personnel family.

**Fact:** Irish-medium curricular support (primary) 0.055 AWPU

> 4.60 Irish-medium primary schools and Irish-medium units attached to primary schools will be allocated an amount per pupil equivalent to 0.055 of the Nursery & Primary AWPU cash value, to reflect costs associated with the development of curricular materials and the teaching of English at Key Stage 2.

**Fact:** Irish-medium unit support (primary)

> 4.61 Irish-medium units attached to primary schools will be allocated additional support based on a lump sum equivalent to 1.1 times the salary (inclusive of employer contributions) of a teacher on point M6 of the Teachers’ Main Pay Scale as at the rate paid at October 2025. This will operate on a sliding scale, tapering to zero at 300 pupils.

**Fact:** Statemented pupils in mainstream classes carry the ordinary weighting; the Authority pays statement costs

> Pupils with statements of special educational need who are in attendance/registered in a mainstream class will generate the same AWPU weighting as applicable to non-statemented pupils. In addition, the Funding Authority will meet the additional costs required to fulfil the terms of the statement.

**Fact:** Specialist provision classes: reduced weighting because the Authority pays staffing

> This reduced weighting in each phase reflects the fact that the Funding Authority meets the full cost of staffing in specialist provision classes.

**Fact:** Post-primary AWPU includes preparatory department pupils

> 5.3 The cash value of the Post-Primary AWPU is determined by dividing the total number of AWPUs across all Post-Primary schools (including Preparatory Department pupils in grammar schools), into the amount remaining in this funding stream after amounts allocated under all other non-AWPU formula factors have been deducted. Each school’s AWPU funding is calculated by multiplying the total number of AWPUs generated by the pupils in the school, by the post-primary AWPU cash value.

**Fact:** Post-primary TSN has two elements

> a Social Deprivation element, which recognises the additional costs faced by schools in educating children from socially deprived backgrounds, regardless of ability, and the particular challenges faced in schools with high proportions of children from such backgrounds. The measure used to determine social disadvantage is entitlement to free school meals; and • an educational attainment element which recognises the extra support required by pupils performing below the expected level for their age, regardless of social background. The measure used in post-primary schools is attainment at Key Stage 2 (or Key Stage 3 for Senior High schools).

**Fact:** Post-primary additional deprivation goes only to Band 3

> 5.19 As in the 2025-26 year, 100% of this funding is distributed to the Band 3 schools – in line with the focus on increased funding support for those schools with the greatest concentration of pupils identified as most socially deprived.

**Fact:** Attainment element uses Key Stage 2 (Key Stage 3 for senior high)

> Within the post-primary sector, funding under the educational attainment element will be distributed using Key Stage 2 assessment results for English and Maths (Key Stage 3 assessment results for Senior High Schools).

**Fact:** Attainment results averaged over up to three years

> Key Stage results will be averaged on a rolling 3 year basis (or as many years as are available, up to 3) to compensate for annual fluctuations

**Fact:** Small schools support (post-primary)

> 5.28 A lump sum equivalent to 3.4 times the salary (inclusive of employers’ National Insurance and Pension contributions) of a teacher on point UPS 1 of the Teachers’ Upper Pay Scale at the rate as at October 2025, will be allocated to schools of up to 200 pupils, tapering to zero at 550 pupils.

**Fact:** Irish-medium post-primary 0.2 AWPU

> 5.45 Irish-medium post-primary schools and Irish-medium units attached to post- primary schools will be allocated an amount per pupil equivalent to 0.2 of the post- primary AWPU cash value, to reflect costs associated with the development of curricular materials.

### E11. Scheme Annexes G and H: 2026-27 weights and cash values (Interim Opening position)

- Type: agency document (statutory scheme)
- Issuer: DE
- Date: April 2026
- URL: https://www.education-ni.gov.uk/publications/common-funding-scheme-2026-27
- Accessed: 2026-12-23
- Pinpoint: Annexes G, H, I
- File: e-cfs2627.txt

**Fact:** Nursery and primary total and AWPU value (Interim)

> Total CFF Allocations for Nursery & Primary Schools in 2026-27 £788,315,419 ALL worked examples rounded to nearest £ and percentages rounded for illustration Revised Final Variance (£) ASB 2025-26 CFF (£) 771,678,167 2026-27 CFF (£) 788,315,419 16,637,252 AWPU Cash Value 3,094.1097 3,202.8806 108.7709

**Fact:** AWPU funding and share (Interim)

> £3,202.8806 £624,736,049 through pupil AWPU funding 79.25%

**Fact:** Nursery weights

> Full -Time Nursery School pupils 1.452 Part -Time Nursery School pupils 0.955 Full -Time Nursery School Specialist Provision pupils (1) 1.049 Part -Time Nursery School Specialist Provision pupils (1) 0.690 Full -Time Nursery Class pupils 1.350

**Fact:** Primary weights

> Primary Reception pupils 1.08 Primary years 1 - 7 1.08 Primary Special Unit pupils years 1-7(1) 0.78

**Fact:** Specialist provision lump sum £3,000

> Schools also receive a lump sum of £3,000

**Fact:** Premises rates, nursery and primary

> The amount per square metre used to determine the total funding allocated under the Premises Factor in 2026-27 is £10.77 Cash value £8.6160 Percentage split of total funding Total funding distributed % Formula Size element 40% £10,490,092 Pupil element 60% £88.9916 £15,735,138 Total 26,225,230 3.33%

**Fact:** Landlord maintenance £13 per square metre

> Amount per metre2 £13 Total funding distributed £598,585

**Fact:** TSN total, nursery and primary

> Total funding distributed £40,504,323 % of Formula 5.14%

**Fact:** Nursery TSN bands

> Band Weight JSA/IS/UC/FSME% Cash value 1 1.00 up to 40.09% £672.54 2 1.25 above 40.09% up to 56.00% £840.67 3 2.00 above 56.00% £1,345.08

**Fact:** Primary TSN bands

> Average FSME % 26.68% Mid-point FSME % 39.19% Total funding distributed £31,043,960 Weighted FSME bandings for Primary Schools Band Weight FSME% Cash value 1 1.00 up to 26.68% £613.60 2 1.25 above 26.68% up to 39.19% £767.00 3 2.00 above 39.19% £1,227.20

**Fact:** Additional deprivation cash values

> Band 1 Band 2 Band 3 Nursery school £38.72 £127.84 £115.57 Nursery Class £31.33 £115.99 £146.09 Primary School £31.73 £147.95 £117.09

**Fact:** Primary small schools salary and taper

> Relevant Salary to be used for the Small Schools Support Factor £66,550 Primary Schools 1.0 x Relevant Salary (maximum support) £66,550 FTE pupil number at which maximum support is allocated 100 FTE pupil number at which support tapers to zero 300 Adjustment in funding per FTE pupil from 101 to 299 - £332.75

**Fact:** Foundation Stage values

> Primary schools that have a combined Year 1 and Year 2 enrolment of up to 10 pupils will be allocated a minimum lump sum of £12,000, with an additional amount of £350.45 allocated thereafter for each pupil above 10 in the combined Year 1 and Year 2 cohort.

**Fact:** Principals' release values

> Maximum support £16,420 FTE pupil number at which maximum support is allocated 100 FTE pupil number at which support tapers to zero 300 Adjustment in funding per FTE pupil from 101 to 299 - £82.10

**Fact:** Administration values (grant-maintained integrated primary)

> Minimum basic allocation up to 100 FTE pupils £14,000 Maximum allocation £150,000 Allocation per FTE pupil above minimum £120.00 Total funding distributed £890,260

**Fact:** Salary protection percentages and averages (nursery, primary)

> Total funding distributed £6,083,656 % of Formula 0.77% Average Teacher Salary costs Nursery schools £82,053 Primary & Infant schools £74,632

**Fact:** Newcomer value, nursery and primary

> Funding per pupil £1,601.44 Total funding distributed £24,451,591

**Fact:** Post-primary totals and AWPU (Interim)

> ASB £973,650,833 £994,642,581 £20,991,748 AWPU Cash Value £3,112.8524 £3,183.0888 £70.2364

**Fact:** Post-primary AWPU funding and weights

> £3,183.0888 £884,455,570 Funding 88.92% AWPU Weights Preparatory Department pupils primary years 1 – 7 0.27 Post-primary Post-primary years 8 - 12 1.68 Post-primary years 13 – 14(2) 2.18 Post-primary Specialist Provision pupils years 8-14(1) (2) 1.28 Senior High School years 11-12 1.848

**Fact:** Preparatory department weight

> Preparatory Department pupils primary years 1 – 7 0.27

**Fact:** Post-primary premises rates

> Size element 40% £8.62 £16,347,773 Pupil element 60% £156.53 £24,521,660 Total £40,869,433 4.11%

**Fact:** Post-primary TSN bands and attainment unit

> Average FSME % 23.07% Mid-point FSME % 33.87% Total funding distributed £15,866,695 Weighted FSME bandings for Post-primary Schools Band Weight % FSME Cash value 1 1.00 up to 23.07% £379.18 2 1.25 above 23.07% up to 33.87% £473.97 3 2.00 above 33.87% £758.36

**Fact:** Key Stage funding unit

> Funding per Key Stage Funding Unit £1,037.99 Total funding distributed £11,204,852

**Fact:** Post-primary additional deprivation value

> Additional TSN Amount per Weighted FSM in Band 3 Schools = £219.91

**Fact:** Post-primary small schools values

> 3.4 x Relevant Salary £226,269 FTE pupil number at which maximum support is allocated 200 FTE pupil number at which support tapers to zero 550 Adjustment in funding per FTE pupil from 201 to 549 -£646.48

**Fact:** Post-primary administration total

> Total funding distributed £7,372,720

**Fact:** Post-primary salary average

> Post-Primary schools £75,583

**Fact:** Post-primary Irish-medium values

> Funding per post-primary pupil (Schools and Units) £636.62

**Fact:** Post-primary AWPU-linked values (newcomer)

> Funding per pupil £1,591.54 Total funding distributed £8,199,637

### E12. Scheme Part 6 and Annex A: who runs which budgets; centre-held resources

- Type: agency document (statutory scheme)
- Issuer: DE
- Date: April 2026
- URL: https://www.education-ni.gov.uk/publications/common-funding-scheme-2026-27
- Accessed: 2026-12-23
- Pinpoint: Parts 4-7, Annexes A1-A3, E
- File: e-cfs2627.txt

**Fact:** What delegated budgets must pay for (teacher costs first)

> Each school’s funding stream allocation is expected to meet the following items of expenditure: i. Teacher costs (other than those assisted under excepted items) e.g. the cost of teacher salaries including short-term sickness absence.

**Fact:** Voluntary grammar and integrated schools pay their own administration and landlord maintenance

> In the case of voluntary grammar and grant-maintained integrated schools, each school will be responsible for expenditure incurred in respect of administration of those activities carried out on behalf of controlled and maintained schools by the EA, e.g. making of payments, certain personnel functions, etc, insurance, legal costs and repairs and building maintenance defined as “Landlord Maintenance” (See Annex C).

**Fact:** Controlled and maintained governors must agree a financial plan

> In particular, the Board of Governors of each controlled and maintained school must agree a financial plan for its school and submit it to the Funding Authority for approval in accordance

**Fact:** Statemented pupils are funded on top of the formula

> 6.9 The additional costs associated with meeting the "statemented" needs of an individual child will be in addition to a school’s formula allocation.

**Fact:** Rates paid from centre funds

> 6.11 The cost of rates levied against approved accommodation, including caretaker residences within the school grounds, will be met from centre funds.

**Fact:** Voluntary grammar schools pay no rates on teaching space

> Voluntary grammar schools are not liable for rates on teaching accommodation

**Fact:** VAT reimbursed to voluntary grammar and integrated schools

> 6.25 The EA is entitled to reclaim VAT on behalf of controlled and maintained schools. However, voluntary grammar and grant-maintained integrated schools are unable to reclaim VAT. In order to provide equity in the funding arrangements the EA, as the Funding Authority for these school sectors, will make provision for VAT reimbursement for these schools from centre funds.

**Fact:** Contingency fund

> 6.26 The Funding Authority must establish an LMS Contingency Fund to meet certain unexpected costs.

**Fact:** In-year growth threshold

> 6.30 Assistance will be provided from the Contingency Fund where the number of children enrolled in a school increases by 5% of the original enrolment or by 10 pupils whichever threshold is the lesser.

**Fact:** Funding Authority initiatives capped at 0.25 per cent of the ASB

> must not exceed 0.25% of the aggregate of its overall ASB (i.e. Nursery & Primary and Post-primary funding stream allocations), unless otherwise approved by the Department.

**Fact:** Department initiative money is earmarked

> 6.38 The Department of Education may make funds available to meet certain specified needs or promote certain policies. Where such funds are made available, the school concerned must use them for the purposes specified

**Fact:** Services held centrally for all schools include home-to-school transport

> Home/School Transport for all eligible pupils residing in the locality

**Fact:** Capital works for controlled schools are met by the Authority

> 13. Capital Works: in the case of controlled schools, the EA will also meet the cost of approved major and minor works (including temporary accommodation), purchase of sites and/or buildings.

**Fact:** Budget-statement format still shows "Transitional Funding"

> (Sections A + B & Transitional Funding)

### E13. Final Opening CFF cash values 2026-27 compared with 2025-26

- Type: agency document
- Issuer: DE
- Date: 3 September 2026
- URL: https://www.education-ni.gov.uk/publications/final-opening-common-funding-formula-budgets-schools-2026-27
- Accessed: 2026-12-23
- Pinpoint: 1 page
- File: e-awpu2627.txt

**Fact:** Extra £8m takes the Final Opening formula total to £1,791m (financial year 2026-27)

> The Minister has allocated additional funding of £8m to schools through the 2026-27 Common Funding Formula (CFF). This brings the Final Opening CFF to £1,791m.

**Fact:** Nursery and primary final total and AWPU

> Nursery and Primary Final Opening 2025-26 CFF Final Opening 2026-27 CFF Variance £ £ £ CFF 771,678,167 791,870,659 20,192,492 AWPU Cash Value 3,094.11 3,220.12 126.01

**Fact:** Post-primary final total and AWPU

> Post-primary Final Opening 2025-26 CFF Final Opening 2026-27 CFF Variance £ £ £ CFF 973,650,833 999,128,341 25,477,508 AWPU Cash Value 3,112.85 3,199.00 86.15

### E14. All schools: Final Opening 2026-27 CFF allocations

- Type: agency document
- Issuer: DE
- Date: 3 September 2026
- URL: https://www.education-ni.gov.uk/sites/default/files/2026-09/Final%20Opening%20CFF%20Budgets%20for%202026-27.pdf
- Accessed: 2026-12-23
- Pinpoint: pp. 1, 27
- File: e-final2627.txt
- Note: Formula budget only. It excludes centre-held funds, earmarked funds, statement costs and capital.

**Fact:** Total for all schools, financial year 2026-27 (the figure follows the last school in the list)

> £751,913 £1,790,999,000

**Fact:** Interim total and difference

> £1,782,958,000 £8,041,000

**Fact:** Ballyholme Primary School: Final, Interim, variance

> 401-1650 PS Ballyholme Primary School £2,313,989 £2,302,543 £11,447

### E15. Worked check: Ballyholme Primary School, Bangor (DE ref 401-1650), financial year 2026-27

- Type: calculation by this researcher
- Script: ../dl/e/rebuild.py (run with `python3 -I`)
- Inputs: E16 (census), E11 (values), E13 (Final AWPU), E14 (published budget)

Controlled primary, 614 pupils in Years 1-7, no nursery class, no specialist provision class, 0 newcomers, 30 entitled to free school meals (4.9%, so Band 1 only).

| Line | £ |
|---|---|
| AWPU: 614 x 1.08 x 3,220.12 | 2,135,325.97 |
| Premises, pupil element: 614 x 88.9916 | 54,640.84 |
| Social deprivation Band 1: 30 x 613.60 | 18,408.00 |
| Additional deprivation Band 1: 30 x 31.73 | 951.90 |
| Foundation Stage: 12,000 + 160 x 350.45 | 68,072.00 |
| Small schools, release time, newcomer, landlord, administration | 0 |
| **Calculated** | **2,277,399** |
| **Published** | **2,313,989** |
| **Not reproducible** | **36,590** |

Missing inputs: (1) the school's approved floor area (size element, £8.616 per square metre; if the whole gap were this element the area would be about 4,247 square metres, an inference, not a finding); (2) its October 2025 teacher salary bill and teacher count (salary protection); (3) counts of looked-after, Traveller and service-family pupils (not in the school-level file). Cross-check: the Interim to Final change calculated from the AWPU alone is £11,432; published £11,447.


### E16. School enrolment, primary school level data 2025/26 (census 10 October 2025)

- Type: official statistics
- Issuer: DE Statistical Analysis Team
- Date: published 12 March 2026, revised 29 July 2026
- URL: https://www.education-ni.gov.uk/publications/school-enrolment-school-level-data-20252026
- Accessed: 2026-12-23
- Pinpoint: workbook sheets Enrolments, FSM, Newcomer
- File: e-census-primary2526.txt

**Fact:** Census date

> In 2025/26, the school census date was 10th October.

**Fact:** School type

> 4011650 | Ballyholme Primary School, Bangor | 6 | Glenburn Park | Bangor | BT20 5RG | Primary | Controlled |

**Fact:** Enrolment by year group

> 4011650 | Ballyholme Primary School, Bangor | 0 | 0 | 0 | 78 | 92 | 83 | 93 | 92 | 86 | 90 | 614 |

**Fact:** Free school meals: 30 of 614

> 4011650 | Ballyholme Primary School, Bangor | 614 | 30 | 4.9%

**Fact:** Newcomers: none

> 4011650 | Ballyholme Primary School, Bangor | 0 | 0.0% | 614

## 3. The chain of decisions: 2026-27 budget


### E17. Written statement, Department of Education response to the draft multi-year budget

- Type: ministerial statement
- Issuer: NI Assembly
- Date: 6 January 2026
- URL: https://www.niassembly.gov.uk/siteassets/bv186_de_06012026.pdf
- Accessed: 2026-12-23
- Pinpoint: p. 1
- File: e-rais-bv186.txt

**Fact:** The draft was issued without Executive agreement

> This draft budget has been issued without prior agreement by the Northern Ireland Executive.

**Fact:** The Minister said the draft would require about £826m savings in 2026-27

> Under the proposed allocations, my Department would be required to make savings of approximately £826 million in 2026-27, £1.01 billion in 2027-28, and £1.15 billion in 2028-29.

### E18. RaISe briefing on the draft Budget 2026-29/30

- Type: secondary (Assembly research service)
- Issuer: NI Assembly Research and Information Service
- Date: 2026
- URL: https://www.niassembly.gov.uk/globalassets/documents/raise/publications/2022-2027/2026/pfsu/2626.pdf
- Accessed: 2026-12-23
- Pinpoint: Education bullet
- File: e-rais-2626.txt

**Fact:** Draft (not agreed) Education allocation: £3,244.6m in 2026/27

> Education: The Department of Education has been allocated £3,244.6m in 2026/27, rising to £3,393.1m by 2028/2985.

**Fact:** Non-earmarked education budget rises 1.2% in that draft (footnote numbers run into the text)

> earmarked Education budget increases 1.2% in 2026-2786

### E19. Written statement, 2025-26 provisional outturn and 2026-27 available funding

- Type: ministerial statement
- Issuer: Department of Finance
- Date: 23 June 2026
- URL: https://www.niassembly.gov.uk/globalassets/documents/official-reports/written-ministerial-statements/2022---2027/bv195_dof_230626.pdf
- Accessed: 2026-12-23
- Pinpoint: pp. 2, 5
- File: e-wms-jun.txt

**Fact:** No agreed 2026-27 budget in June 2026

> agreement on a budget for 2026-27 has not yet been reached.

### E20. Budget Act (Northern Ireland) 2026 (c.3)

- Type: statute (Act of the Assembly)
- Issuer: legislation.gov.uk
- Date: version 2026-03-20
- URL: https://www.legislation.gov.uk/nia/2026/3
- Accessed: 2026-12-23
- Pinpoint: ss. 7-9; Schedule 2, Department of Education estimate
- File: e-budgetact2026.txt
- Note: Inference, not quoted: the Schedule 2 current amount is about 45 per cent of the 2025-26 figure, so it is a part-year authority (a vote on account), not a 2026-27 budget. No later 2026-27 Budget Act was listed in legislation.gov.uk's 2026 Northern Ireland Acts feed.

**Fact:** Authorisation for year ending 31 March 2027, all departments

> In that year, the use of resources by the persons mentioned in subsection (3) is authorised up to the amount of £14,821,328,000.

**Fact:** Department of Education, Schedule 2 (2026-27) amounts

> Authorised Amounts(£)Departmental expenditure limitNet resources for current purposes1,614,314,000Net resources for capital purposes182,005,000Annually managed expenditureNet resources for current purposes60,779,000Net resources for capital purposes17,000Non-budget expenditureNet resources for current purposes-Net resources for capital purposes-MoneyMoney requirement1,902,803,000

**Fact:** For comparison, the Department's 2025-26 revised estimate in the same Act

> Net resources for current purposes3,587,365,000357,103,000

**Fact:** Purposes include grants to the Education Authority

> Pre-school, primary and secondary school education (including library and support services for schools and pupils), the youth service, children’s services, childcare services, community relations measures for young people, and other related services; services for children, young people and families; departmental administration and services, including settlement of NICS equal pay claims; grants and grants-in-aid to the Education Authority for certain services (including for core and school-related administration);

### E21. Finance Minister on the budget gap, November 2026

- Type: agency news release
- Issuer: Department of Finance
- Date: 18 November 2026
- URL: https://www.finance-ni.gov.uk/news/bluster-and-theatrics-are-no-substitute-facts-and-figures
- Accessed: 2026-12-23
- Pinpoint: quotes
- File: e-fn-bluster-and-theatrics-are-no-substitute-facts-and-figures.txt

**Fact:** No budget yet on 18 November

> Actions continue to be taken to address the funding gap and pressures are reducing, but a significant gap remains.

### E30. Secretary of State statement on acceptance of the £1.5 billion offer

- Type: UK government press release
- Issuer: Northern Ireland Office
- Date: 22 December 2026
- URL: https://www.gov.uk/government/news/secretary-of-state-welcomes-decision-by-executive-parties-to-accept-15-billion-budget-offer
- Accessed: 2026-12-23
- Pinpoint: whole
- File: e-nio-offer.txt

**Fact:** All four Executive parties accepted the offer

> “I welcome the decision of all four parties in the Northern Ireland Executive to accept the UK Government’s budget offer of £1.5 billion over the next three years.

**Fact:** The Executive must still agree and legislate for a multi-year budget

> Under the terms of the agreement, the Executive must now agree and legislate for a multi-year Budget ahead of the pre-election period, to secure this vital funding.

### E31. Five-year education budget strategy (consultation)

- Type: agency document (consultation; proposals)
- Issuer: DE
- Date: 4 February 2026
- URL: https://consultations.nidirect.gov.uk/de/five-year-education-budget-strategy/user_uploads/de-five-year-budget-strategy-4-2-26-updated--1-.pdf
- Accessed: 2026-12-23
- Pinpoint: chapters 2 and 4
- File: e-strategy.txt

**Fact:** Resource budget definition and 2025-26 amount

> The Education Resource Budget represents all annual education funding, excluding capital funding for improving school buildings. In 2025-26, this budget is approximately £3,362.5m.

**Fact:** Aggregated Schools Budget: over half, £1.78bn

> Over half of the Education Resource Budget (£1.78billion) is delegated to schools through the Aggregated Schools Budget. This funding is distributed using the Common Funding Formula and covers the everyday costs of running schools, including teachers’ and support staff salaries, tenant maintenance, classroom resources, heating and lighting, exam fees and furniture.

**Fact:** Education Authority block grant about £1.19bn

> The next largest share of the budget, about £1.19billion, goes to the Education Authority (EA) block grant. Most of this funding is also allocated to schools or supports pupils directly.

**Fact:** What centre funds in the block grant pay

> Through funds held at centre, the EA Block Grant also meets a range of staffing costs in schools including costs for those on maternity, adoption and paternity leave; staff substitution costs for long term sickness absences; and other items such as reorganisation allowances, rates, and insurance for premises and equipment in maintained schools.

**Fact:** Central administration staffing

> Central administrative staffing costs are approximately £79million, of which £39million relates to administrative services delivered to schools.

**Fact:** Earmarked funds about £90m

> The Education Resource Budget also includes approximately £90million of earmarked funding, which is money set aside for specific programmes that cannot be used for anything else.

**Fact:** Earmarked programmes include Extended Schools, Entitlement Framework, Shared Education

> These earmarked funding lines include programmes such as Extended Schools, Entitlement Framework, Nurture Provision, TransformED projects, A Fair Start projects, Mainstreaming Shared Education, the Learning to Learn Pre-School Programme, as well as a wide range of other education programmes delivered in schools and in communities.

**Fact:** About £20m ring-fenced maintenance

> In addition, around £20million of resource funding is ring-fenced for school maintenance, although actual costs are often higher because emergency and statutory repairs cannot be delayed.

**Fact:** Pre-school providers, youth, bodies and departmental staff

> Beyond schools, the Education Resource Budget funds non-statutory pre-school providers (around £45million) and youth services (around £43million). It also covers the costs of education bodies such as CCEA and CCMS (around £30million) and the Department’s own staffing costs (just over £40million).

**Fact:** Staff costs are 82 per cent

> 82% of the budget relates to staff costs.

**Fact:** Schools in deficit 2024-25

> by 2024–25, 60% of schools were in deficit, with a combined shortfall of £179million.

**Fact:** Small schools support 2024-25

> In 2024–25 alone, £26million was allocated through the Small Schools’ Support Factor, with a further £7million provided for FIVE–YEAR EDUCATION BUDGET STRATEGY primary principal release time.

### E28. Table 1 of the strategy, transcribed by eye

- Type: transcription
- Issuer: DE
- Date: 4 February 2026
- URL: as E31
- Accessed: 2026-12-23
- Pinpoint: p. 6
- File: e-strategy-table1-transcribed.txt
- Note: Checked by the script only against the transcription.

**Fact:** T1: Education Resource Budget 2025-26, £ millions, all rows

> TABLE 1: EDUCATION RESOURCE BUDGET 2025-26 (£m) Aggregated Schools Budget 1,780.0 EA Block Grant - SEN 714.9 EA Block Grant - Transport (Excluding SEN Transport) 66.0 EA Block Grant - School Meals 89.5 EA Block Grant - Other 322.3 Earmarked Funds - Maintenance 20.9 Earmarked Funds - Other 91.4 Other Non-Departmental Public Bodies 30.5 Other Education Services 36.4 Early Years provision 44.5 Youth and Community Relations 43.0 Departmental staffing costs 42.3 Pay Awards 35.8 In-year allocation from monitoring rounds 45.0 Total 3,362.5

## 4. Special educational needs


### E22. Education (Northern Ireland) Order 1996, Part II (assessment and statements)

- Type: statute (Order in Council)
- Issuer: legislation.gov.uk
- Date: 1996; version 2022-05-10
- URL: https://www.legislation.gov.uk/nisi/1996/274
- Accessed: 2026-12-23
- Pinpoint: art. 16
- File: e-nisi-1996-274.txt
- Note: Outstanding effects: 118, mostly SEND Act 2016 amendments that are not yet in force; the file lists each.

**Fact:** Duty to make and maintain a statement

> If, in the light of an assessment under Article 15 of any child's educational needs and of any representations made by the child's parent, it is necessary for the Authority to determine the special educational provision which any learning difficulty he may have calls for, the Authority shall make and maintain a statement of his special educational needs.

**Fact:** Duty to arrange the provision in the statement

> shall arrange that the special educational provision indicated in the statement is made for the child

### E23. Special Educational Needs and Disability Act (Northern Ireland) 2016, commencement provision

- Type: statute
- Issuer: legislation.gov.uk
- Date: version 2022-04-01
- URL: https://www.legislation.gov.uk/nia/2016/8
- Accessed: 2026-12-23
- Pinpoint: s. 18
- File: e-nia-2016-8.txt
- Note: Outstanding effects: 1 (s. 13 repeal).

**Fact:** Only ss. 15, 16, 18, 19 started automatically; the rest needs orders

> The following provisions come into operation on the day after that on which this Act receives Royal Assent— a section 15; b section 16; c this section; and d section 19. 2 The other provisions of this Act come into operation on such day or days as the Department may by order appoint.

### E24. SEND (2016 Act) Commencement No. 1 Order, SR 2016/327

- Type: statutory rule
- Issuer: legislation.gov.uk
- Date: 13 September 2016
- URL: https://www.legislation.gov.uk/nisr/2016/327
- Accessed: 2026-12-23
- Pinpoint: art. 2
- File: e-nisr-2016-327.txt

**Fact:** Section 6 in operation 30 September 2016

> The day appointed for the coming into operation of section 6 of the Special Educational Needs and Disability Act (Northern Ireland) 2016 is 30th September 2016.

### E25. SEND (2016 Act) Commencement No. 2 Order, SR 2020/309

- Type: statutory rule
- Issuer: legislation.gov.uk
- Date: 7 December 2020
- URL: https://www.legislation.gov.uk/nisr/2020/309
- Accessed: 2026-12-23
- Pinpoint: art. 2
- File: e-nisr-sen2.txt

**Fact:** Section 1 in operation 18 December 2020; no later commencement order found

> The day appointed for coming into operation of section 1 of the Special Educational Needs and Disability Act (Northern Ireland) 2016 is 18th December 2020.

### E26. Minister on the delay of the SEN Regulations 2026

- Type: agency news release
- Issuer: DE
- Date: 26 June 2026
- URL: https://www.education-ni.gov.uk/news/givan-voices-disappointment-over-delay-sen-regulations
- Accessed: 2026-12-23
- Pinpoint: paras 1-2
- File: e-de-sendelay.txt

**Fact:** New SEN Regulations moved from September 2026 to September 2027

> The Regulations, which are intended to strengthen support for children and young people with special educational needs (SEN) have been subject to extended scrutiny by the Assembly’s Education Committee. As a result, implementation that was originally planned for 1 September 2026 is now expected to be delayed until September 2027.

### E27. SEN funding outside the formula (strategy)

- Type: agency document
- Issuer: DE
- Date: 4 February 2026
- URL: as E31
- Accessed: 2026-12-23
- Pinpoint: chapters 1, 2
- File: e-strategy.txt

**Fact:** SEN block grant line £714.9m (2025-26) and what it funds

> The biggest element within the block grant is Special Educational Needs (SEN) provision, which accounts for £714.9million. This funds special schools, specialist classes in mainstream schools, classroom assistants for Statemented pupils and transport for children with SEN.

**Fact:** SEN share of the budget

> SEN accounted for 13% of the education budget. This increased to 21% in 2025-26.

### E29. NIAO, Landscape Review of the Education Authority: progress report

- Type: audit report
- Issuer: NI Audit Office
- Date: 2026
- URL: https://www.niauditoffice.gov.uk/publications/html-document/landscape-review-education-authority-progress-report-implementation
- Accessed: 2026-12-23
- Pinpoint: paras 1.5, 1.29
- File: e-niao-ea.txt

**Fact:** Authority scale: over £3 billion, 85 per cent payroll

> EA spends most of Northern Ireland’s annual education budget with operating expenditure of over £3 billion. As well as funding over 1,100 schools it employs around 44,000 people. Approximately 85 per cent of EA annual expenditure is incurred on payroll costs, including pay for teachers and school support staff.

**Fact:** Opening 2026-27 gap about £600 million

> The Department told us that the quantum of funding gap is growing rapidly. 2025-26 in-year allocations were over £300 million and the opening 2026-27 funding gap is approximately £600 million.

## 5. Other earmarked money


### E32. Extended Schools programme

- Type: agency document
- Issuer: DE
- Date: accessed 2026-12-23
- URL: https://www.education-ni.gov.uk/articles/extended-schools-programme
- Accessed: 2026-12-23
- Pinpoint: intro
- File: e-de-extprog.txt

**Fact:** Targeted at disadvantaged areas; latest amount shown is 2023/24

> Launched in May 2006, over £167 million of funding has been provided through the extended schools programme over the last 17 years. Over £8.1m in funding has been provided in 2023/24. The funding allows those schools serving the most disadvantaged areas to offer a wide range of services or activities outside of the normal school day

### E33. Entitlement Framework

- Type: agency document
- Issuer: DE
- Date: accessed 2026-12-23
- URL: https://www.education-ni.gov.uk/articles/entitlement-framework
- Accessed: 2026-12-23
- Pinpoint: intro
- File: e-de-ef.txt

**Fact:** Contribution to collaborative KS4 and post-16 courses

> The Department provides a contribution towards meeting costs associated with the collaborative delivery of KS4 and post-16 courses. For a school to be eligible to receive funding to support the implementation of the EF it has to deliver eligible courses in collaboration with another school, Further Education College, or training organisation.

**Fact:** Statutory basis

> The Education (NI) Order 2006 (articles 18-22) gives Statutory effect to the EF and requires schools to offer access to at least the specified number of courses at KS4 and Post-16; of which at least one third must be general and one third applied.

### E34. Shared Education programmes

- Type: agency document
- Issuer: DE
- Date: accessed 2026-12-23
- URL: https://www.education-ni.gov.uk/articles/shared-education-programmes
- Accessed: 2026-12-23
- Pinpoint: intro
- File: e-de-sharedprog.txt

**Fact:** PEACE PLUS shared learning investment area

> This includes the Shared Learning Together investment area (worth a total of €51.2m over the programming period) which will seek to expand, enhance and amplify existing Shared Education provision

## 6. Pre-school, post-16, independent schools, capital


### E35. Pre-school education expansion

- Type: agency news release
- Issuer: DE
- Date: accessed 2026-12-23
- URL: https://www.education-ni.gov.uk/news/education-minister-announces-expansion-pre-school-education-provision
- Accessed: 2026-12-23
- Pinpoint: quotes
- File: e-de-preexp.txt
- Note: Nursery schools and nursery classes are funded inside the Common Funding Formula (E10, E11); non-statutory providers are funded outside it (E31).

**Fact:** About half of funded pre-school full time (22.5 hours) from September 2026

> A further 102 settings have been approved to move to full time sessions from September 2026. This will mean that approximately 50% of pre-school provision, in every area of Northern Ireland, will be full time.

### E36. Post-16 in schools (Scheme weighting)

- Type: agency document
- Issuer: DE
- Date: April 2026
- URL: https://www.education-ni.gov.uk/publications/common-funding-scheme-2026-27
- Accessed: 2026-12-23
- Pinpoint: Annex B para 9
- File: e-cfs2627.txt

**Fact:** Level 1 or 2 post-16 study is funded at the Year 11-12 weighting

> This means that post-16 pupils staying on to undertake study of GCE level 1 or 2 type qualifications are funded at the AWPU weighting appropriate to Key Stage 4 (currently 1.68).

### E37. Independent schools register

- Type: agency document
- Issuer: DE
- Date: accessed 2026-12-23
- URL: https://www.education-ni.gov.uk/articles/independent-schools
- Accessed: 2026-12-23
- Pinpoint: intro
- File: e-de-independent.txt
- Note: Independent schools are outside the grant-aided definition (E5) and so outside the Common Funding Scheme (E1). No statement about any public money to them was found.

**Fact:** Department keeps a list of registered independent schools

> A list of Independent Schools currently registered in Northern Ireland.

### E38. Capital grant-aid rates by school type

- Type: agency document
- Issuer: DE
- Date: accessed 2026-12-23
- URL: https://www.education-ni.gov.uk/articles/glossary-terms
- Accessed: 2026-12-23
- Pinpoint: table and notes
- File: e-de-devprop.txt

**Fact:** Grant rates

> Category A voluntary grammar schools | 100 per cent or 85 per cent ** | Category B voluntary grammar schools | 65 percent on school meals accommodation 0 percent on other capital development 65 percent on furniture and equipment relating to capital development | Grant maintained integrated schools (GMI) | 100 per cent (after three year viability period and GMI status confirmed) | Irish medium schools | 100 per cent (after three year viability period and GM status confirmed)

**Fact:** Who maintains buildings

> Maintenance of the education estate is the responsibility of the Education Authority except in the case of Voluntary Grammar and Grant Maintained Integrated schools. In these cases, the school authorities receive an element from within their Local Management of Schools budgets, allocated by the Department, which provide for such costs.

### E39. Schools estate backlog

- Type: agency news release
- Issuer: DE
- Date: 30 November 2026
- URL: https://www.education-ni.gov.uk/news/givan-urgent-investment-needed-address-challenges-facing-schools-estate
- Accessed: 2026-12-23
- Pinpoint: quotes
- File: e-dn-givan-urgent-investment-needed-address-challenges-facing-schools-estate.txt

**Fact:** Over 1,100 schools; maintenance backlog about £800 million

> The Department is responsible for an estate of over 1,100 schools, many of which are ageing buildings in increasingly poor condition. The scale of the challenge is significant, with a maintenance backlog of approximately £800 million.

## 7. Rates and local government


### E40. Rates (Northern Ireland) Order 1977

- Type: statute (Order in Council)
- Issuer: legislation.gov.uk
- Date: version 2026-04-01
- URL: https://www.legislation.gov.uk/nisi/1977/2157
- Accessed: 2026-12-23
- Pinpoint: arts 6, 7, 9, 41
- File: e-nisi-1977-2157.txt
- Note: Outstanding effects: 11 (listed in the file header; 2004 and 2005 amendments and a 2026 insertion).

**Fact:** Two rates: regional (Department of Finance) and district (council)

> In this Order, a rate made by the Department is referred to as a “regional rate” and a rate made by a district council is referred to as a “district rate”.

**Fact:** Who makes each

> A regional rate shall be made by an order of the Department which shall be subject to affirmative resolution. 2 A district rate shall be made by a resolution of the district council.

**Fact:** Levied together by the Department

> A regional rate and a district rate shall be levied by the Department in every district as if they were items of a single rate.

**Fact:** Exemption for public-service property

> any hereditament which is altogether of a public nature and is occupied and used for purposes of the public service;

### E41. What rates pay for

- Type: government guidance
- Issuer: nidirect
- Date: accessed 2026-12-23
- URL: https://www.nidirect.gov.uk/articles/what-rates-pay
- Accessed: 2026-12-23
- Pinpoint: intro
- File: e-nid-whatrates.txt
- Note: The district list on the page does not include schools. No source found says district councils fund schools.

**Fact:** Regional rate is set annually, same in every council area, and funds education among other services

> The regional rate is set annually. The rate applies in each council area in Northern Ireland. This pays for services including: education

**Fact:** No ring-fence

> All ratepayers contribute towards public services. There is no specific amount linked to availability or usage of any particular public service.

**Fact:** District rate pays for local services

> Each council sets an annual district rate for their area in Northern Ireland. This pays for local services including:

### E42. Regional rate 2026/27 statement

- Type: ministerial statement
- Issuer: Department of Finance
- Date: 12 February 2026
- URL: https://www.niassembly.gov.uk/assembly-business/official-report/written-ministerial-statements/department-of-finance---regional-rate-202627
- Accessed: 2026-12-23
- Pinpoint: whole
- File: e-wms-rate.txt

**Fact:** Rates raised over £1.6 billion for central and local services

> This year rates have raised over £1.6 billion providing funding, including for health, education, council services and supporting the local economy.

**Fact:** 5 per cent domestic, 3 per cent non-domestic rise

> The Executive has taken the same approach as 2025/26 in respect of their decision with an increase of 5.0% for domestic properties and an increase of 3.0% for non-domestic properties.

**Fact:** Regional rate forecast just over £900m for 2026-27

> The revenue from regional rate income is forecasted to generate just over £900m for the 2026-27 year.

### E43. Rate poundages 2026 to 2027

- Type: agency document
- Issuer: Department of Finance
- Date: accessed 2026-12-23
- URL: https://www.finance-ni.gov.uk/articles/rate-poundages
- Accessed: 2026-12-23
- Pinpoint: first table
- File: e-fin-poundages.txt
- Note: Northern Ireland has domestic rates, based on capital value (E44), and no council tax; no source quoting the words "no council tax" was saved.

**Fact:** Belfast: domestic district 0.004492, regional 0.005559

> | Belfast | 0.342388 | 0.307900 | 0.650288 | 0.004492 | 0.005559 | 0.010051

### E44. How rate bills are calculated

- Type: government guidance
- Issuer: nidirect
- Date: accessed 2026-12-23
- URL: https://www.nidirect.gov.uk/articles/how-rate-bills-are-calculated
- Accessed: 2026-12-23
- Pinpoint: formula
- File: e-nid-calc.txt

**Fact:** Domestic rates formula

> Your domestic rates bill is calculated by multiplying your rateable capital valuation by the domestic rate for your council area. The domestic rate for your area is made up of the regional rate and the district rate.

**Fact:** Valuation date

> Rateable Capital Value is the capital value of your property, based on property values on 1 January 2005.

## 8. Figures, reviews, what to watch


### E45. Independent Review of Education, Volume 1

- Type: report of an independent panel (commissioned by DE)
- Issuer: Independent Review of Education
- Date: 13 December 2023
- URL: https://www.education-ni.gov.uk/publications/independent-review-education-final-report
- Accessed: 2026-12-23
- Pinpoint: Case for Investment
- File: e-ire-v1.txt

**Fact:** Panel finding of underfunding

> Education in Northern Ireland is highly underfunded – this is largely a result of historical and systemic cuts in spending.

**Fact:** Per-pupil funding down about 11 per cent in real terms over 11 years (to 2022/23)

> During that time, per-pupil funding reduced in real-terms by around 11%

### E46. Independent Area Planning Commission

- Type: agency news release
- Issuer: DE
- Date: 7 December 2026
- URL: https://www.education-ni.gov.uk/news/education-minister-establishes-new-independent-area-planning-commission
- Accessed: 2026-12-23
- Pinpoint: text
- File: e-dn-education-minister-establishes-new-independent-area-planning-commission.txt

**Fact:** Projected enrolment fall of about 15.7 per cent

> Over the next decade, pupil enrolments are projected to decline by around 15.7%.

**Fact:** Commission to report by December 2027

> The Commission is expected to submit its final report to the Minister by December 2027.

### E47. What to watch: 2027-28 proposals (strategy)

- Type: agency document (proposals, not decisions)
- Issuer: DE
- Date: 4 February 2026
- URL: as E31
- Accessed: 2026-12-23
- Pinpoint: chapter 4
- File: e-strategy.txt

**Fact:** Gap projected above £1.15bn by 2028-29

> widens dramatically to over £0.8billion by 2026–27 and over £1.15billion by 2028-29.

**Fact:** Review of earmarked budgets

> The Department will undertake a review of all earmarked budgets to identify where reductions or cessation in funding can be implemented.

### E48. What to watch: SEN budget for schools and financial management (ministerial statement)

- Type: ministerial statement
- Issuer: DE
- Date: 4 February 2026
- URL: https://www.niassembly.gov.uk/globalassets/documents/official-reports/written-ministerial-statements/2022---2027/bv188_de_04022026.pdf
- Accessed: 2026-12-23
- Pinpoint: pp. 3-4
- File: e-wms-de-feb.txt

**Fact:** Proposed SEN budget paid to schools

> It is proposed to establish a SEN budget for schools. This new model will provide funding directly to schools, giving them the autonomy to develop flexible, evidence-based approaches tailored to the needs of their pupils.

**Fact:** Proposed central staffing model for schools in significant deficit

> a centralised staffing model, similar to that used in the Republic of Ireland, will be implemented for schools in significant deficit

### E49. NIAO, The Financial Health of Schools (older, historical)

- Type: audit report
- Issuer: NI Audit Office
- Date: not captured; data to 2016-17
- URL: https://www.niauditoffice.gov.uk/publications/html-document/financial-health-schools
- Accessed: 2026-12-23
- Pinpoint: key facts, para 1.8
- File: e-niao-finhealth.txt

**Fact:** General and Aggregated Schools Budgets 2016-17

> £1.79 billion: The General Schools Budget in 2016-17

**Fact:** Recommendation to review the Scheme

> a review of the Common Funding Scheme and its funding factors to ensure that it has no unintended consequences for the funding of schools;

## Not found

- **Official per-pupil spending figure for 2026-27.** Searched DE, NISRA, NIAO, RaISe and finance-ni (two web searches, the strategy, the Scheme, the school-level data page). Only E45's real-terms trend and per-school formula values were found. Do not divide budgets by pupils and publish it as official.
- **Current Education Authority block grant and earmarked amounts for 2026-27.** Only the 2025-26 table (E28) and the draft 2026-27 total (E18).
- **A 2027-28 Common Funding Scheme consultation, or a current review of the scheme.** Searched the DE Common funding page (lists nothing for 2027-28) and the strategy (proposes changes to financial management, not to the formula).
- **The 2012/13 Independent Review of the Common Funding Scheme (Salisbury)** text itself: named by NIAO (E49 file), not fetched.
- **Voluntary grammar capital fee cap:** the power is in E4; the regulations fixing the amount were not located.
- **Extended Schools, Entitlement Framework and Shared Education amounts for 2026-27.**
- **Approved floor area and teacher salary bill by school** (E15).
- **SEND Act commencement orders after No. 2:** legislation.gov.uk title search returned only Nos. 1 and 2.
- **Commencement order for Part II of the 2003 Order:** not fetched; E8 gives the operating date.
- **Whether the SEN Regulations 2026 have since been approved:** not confirmed after June 2026.

## Conflicts

- **Scheme file name and body:** the PDF is named "Draft Common funding scheme 2026-2027" (E9 URL) but says it "is now adopted with effect from 1 April 2026".
- **Interim vs Final values:** Annexes G and H give AWPU £3,202.8806 and £3,183.0888; the September document gives £3,220.12 and £3,199.00 (E11, E13).
- **Post-primary premises year:** Annex H says the £10.77 rate is used "in 2025-26" inside the 2026-27 annex.
- **Post-primary additional deprivation value:** the Annex H narrative prints "a cash value (£213.63)" (the 2025-26 value) then applies £219.91.
- **Irish-medium unit salary:** Annex G (primary) prints M6 £39,946 (Oct 2025) with 39.76%; Annex H and Annex I print £43,830 and 40.13% for 2026-27. Both give £61,419.
- **Legal basis of local management:** the DE page cites the 1989 Order Part V as amended; the 1989 text shows arts 46-59 repealed by the 2003 Order (E4, E8).
- **SEN spending 2024-25:** the strategy says £671 million; the Department's written statement of the same date says £714 million (close to the Table 1 SEN line of £714.9m for 2025-26, so possibly a year mislabel: inference); RaISe paper 3826 says £622 million combined EA and DE spending.
- **2026-27 gap:** about £826m (6 January statement), over £0.8bn (strategy), about £600m (NIAO, "opening").

## Owner to open by hand

- Education Authority (eani.org.uk, blocked): 2026-27 school budget statement and 2024-25 and 2025-26 LMS outturn statements (needed: Ballyholme Primary's floor area, salary protection and pupil-factor lines); EA annual report and accounts 2025-26; the "Special Educational Needs" funding pages.

---

# United Kingdom source packet, Part F: court cases and reform legislation history

Researcher: source-researcher (Part F). Accessed 2026-12-23. No page text is drafted here.

Retrieval: plain curl only. Court text comes from judiciary.uk, judiciaryni.uk, supremecourt.uk and judiciary.scot. National Archives Find Case Law and BAILII were not used. legislation.gov.uk quotes are mostly the **original (as enacted or as made) versions**, which the site labels as such; they show what each instrument did when passed and are NOT statements of current law.

## Answer on formula rulings

No ruling was found, in England, Wales, Scotland or Northern Ireland, that decides the lawfulness of a school funding formula itself (national funding formula, a local formula, the Welsh or Scottish local schemes, or the Northern Ireland common funding formula). This is a search result, not proof that none exists (see the search log). The nearest rulings concern council budget decisions on special educational needs (England), tax on private school fees (England, on UK tax law), a per-child funding rate for pre-school milk and snacks (Scotland) and integrated-education duties (Northern Ireland).

Candidates sharing a year: 2016 (DAT; Cunningham), 2018 (KE), 2019 (Hollow; Simone; AD at first instance), 2025 (ALR; AB v Bristol; IEF strategy; JR335/JR336; Humphries), 2026 (BYL appeal; ST v Carmarthenshire).

# Court cases


### F1. R (AD) v London Borough of Hackney [2020] EWCA Civ 518

- Type: court opinion
- Issuer: Court of Appeal (Civil Division): Bean LJ, Baker LJ, Cobb J
- Date: 8 April 2020
- Nation / extent: England. Parties: AD and other pupils v Hackney council
- URL: https://www.judiciary.uk/wp-content/uploads/2020/04/AD-v-Hackney-Judgment.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraphs 1-6, 22, 50; the passage quoting Surrey, DAT and KE
- File: f-hackney.txt


**Fact:** Parties, the first-instance dismissal ([2019] EWHC, printed as below) and the single ground on appeal (paragraph 1). The number after EWHC is as the text extraction gives it; see Conflicts

> 1. The Appellants are children who have special educational needs and disabilities (“SEND”) and attend mainstream schools in Hackney. By a claim for judicial review issued on 21 May 2018 they challenged two policies operated by the Respondent (“the Council”) in relation to the provision required to meet their special needs. They obtained permission to seek judicial review by an order of Lang J on 2nd July 2018. The substantive claim came on before Supperstone J at an oral hearing lasting three days. By a judgment handed down on 12 April 2019 ([2019] EWHC 9430 (Admin)) the judge dismissed the claim on all grounds. The Claimants applied for permission to appeal to this court. By an order made on 1 November 2019 Leggatt LJ granted permission on the issue of whether the Council was in breach of a duty to consult under s 27 of the Children and Families Act 2014 (“the 2014 Act”) but refused permission on all other issues.


**Fact:** How SEN money reaches a mainstream school: notional SEND budget ("Element 2"), set out from council evidence, as at the time of the case

> The needs of most of this group of children are met using up to £6,000 of "notional SEND" budget per pupil, also known as "Element 2 funding". This per pupil amount is set nationally. Schools are allocated an "additional needs budget", from which £6,000 of "notional SEND" funding is drawn for all children with SEND, based on specific indicators of need in their area.


**Fact:** Top-up ("Element 3") funding from the Dedicated Schools Grant for children with plans

> For children with an education, health and care plan (“EHCP”), the school still contributes £6,000 of "notional SEN" funding, supplemented by "top-up" or "Element 3" funding. For children in mainstream schools, top-up funding from the Dedicated Schools Grant (“DSG”) is available at one of five pre-set Resource Levels.


**Fact:** Holding: a 5% cut to Element 3 top-up funding did not trigger a wide consultation duty under section 27 of the Children and Families Act 2014; Schools Forum consultation was required and happened

> I do not consider that this modest reduction in one element of SEND funding was sufficient to trigger a strategic review under s 27(1)-(2) with the consequent requirement of widespread consultation under s 27(3). It did necessitate consultation with the Schools Forum under the 2012 Regulations, which is what occurred.


**Fact:** Order: appeal dismissed (Bean LJ; Baker LJ and Cobb J agreed)

> I would accordingly dismiss this appeal.


**Fact:** The Court of Appeal adopts the Surrey reading of section 27

> The decision in Surrey is not binding on this court; and it is therefore an academic question whether the Divisional Court’s interpretation of s 27 was essential to the decision or merely obiter. Whichever it was, I agree with it


**Fact:** The Court of Appeal's own disapproval of DAT paragraph 30 and KE paragraph 113

> It follows that, like the Divisional Court in Surrey, I respectfully disagree with the observation of Elisabeth Laing J, in the final sentence of paragraph [30] of her judgment in West Berkshire (albeit with misgivings, as she made clear), that a duty to consult under s 27(3) arises whenever a local authority makes a decision which will necessarily affect the scope of its SEND provision; and with paragraph [113] of Judge Cotter’s decision in Bristol.


**Fact:** This paragraph is quoted by the Court of Appeal from the Divisional Court in Surrey (Hollow): DAT and KE were wrong on section 27

> 106. The decision in KE which referred to and relied on the decision in DAT, carries the claimants' case in this regard no further; the judge in KE did not refer to the terms of section 27, referring only to a duty to consult "relevant children and their parents" without reference to the actual breadth of the consultation requirement. In the circumstances, and with great respect to the judges concerned, we consider their interpretation of section 27 of the 2014 was wrong, and we would decline to follow it


**Fact:** Also quoted from Hollow: the section 27 claim in Surrey failed

> 107. In the circumstances, in our judgment, both the claimants' substantive and procedural case under section 27, namely that it gave rise to a duty to consult, must fail.


### F2. R (KE) v Bristol City Council [2018] EWHC 2103 (Admin), as quoted in F1

- Type: court opinion (quotation inside a later official judgment)
- Issuer: HHJ Cotter QC, quoted by the Court of Appeal
- Date: 2018; quoted 8 April 2020
- Nation / extent: England. Official copy of KE itself not opened
- URL: https://www.judiciary.uk/wp-content/uploads/2020/04/AD-v-Hackney-Judgment.pdf
- Accessed: 2026-12-23
- Pinpoint: KE paragraphs 112-113, quoted in F1
- File: f-hackney.txt


**Fact:** What KE said about a significant cut to the high needs schools budget. The Court of Appeal later declined to follow KE on section 27 (F1). Other grounds and the quashing order: owner to confirm

> In my judgment a potential decision to significantly reduce provision (which axiomatically follows from a decision to significantly reduce the budget) plainly brings into question, and therefore requires consideration of, the adequacy of what would be the remaining provision


### F3. R (DAT) v West Berkshire Council [2016] EWHC 1876 (Admin), as quoted in F1

- Type: court opinion (quotation inside a later official judgment)
- Issuer: Elisabeth Laing J, quoted by the Court of Appeal
- Date: 2016; quoted 8 April 2020
- Nation / extent: England. Short breaks for disabled children: social care funding, not a school budget
- URL: https://www.judiciary.uk/wp-content/uploads/2020/04/AD-v-Hackney-Judgment.pdf
- Accessed: 2026-12-23
- Pinpoint: DAT paragraph 30, quoted in F1
- File: f-hackney.txt


**Fact:** DAT paragraph 30 on the section 27 duty. Disapproved later (F1)

> Section 27(1)(a) of the 2014 Act imposes a duty on a local authority to keep under review, among other things, its social care provision for children with disabilities. Section 27(2) requires it to consider the extent to which that provision is sufficient


### F4. R (ALR and others) v Chancellor of the Exchequer [2025] EWHC 1467 (Admin)

- Type: court opinion
- Issuer: Divisional Court: Dame Victoria Sharp P, Newey LJ, Chamberlain J
- Date: 13 June 2025
- Nation / extent: England and Wales court; challenge to VAT on private school fees (Finance Act 2025)
- URL: https://www.judiciary.uk/wp-content/uploads/2025/06/ALR-and-others-v-Chancellor-of-the-Exchequer-private-schools-VAT-judgment.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraph 5
- File: f-alr-hc.txt


**Fact:** The government parties' submission (not a finding): projected revenue

> It is projected to bring in on average £1.6 billion per annum in revenue, which will help deliver the Government’s commitments relating to education and young people, including the 94 per cent of school children who attend state schools.


**Fact:** Holding (paragraph 5), first part; continues on the next page

> We conclude that the legislation interferes with the individual claimants’ rights under A2P1 and Article 14 read with A2P1. In the circumstances of this case, however, the legislature has a broad


**Fact:** Holding and order (paragraph 5): rights interfered with, but within the legislature's margin; permission granted, claims dismissed

> margin of discretion in deciding how to balance the interests of those adversely affected by the policy against the interests of others who may gain from public provision funded by the money it will raise. We have concluded that the challenged legislation falls within that broad margin. Even when considering the claims under Article 14, where the margin of discretion is somewhat less broad, we conclude that the challenged provisions fall within it. The Claim 3 claimants’ rights under A1P1 are not engaged and in any event any interference is proportionate. In all three claims, we grant permission to apply for judicial review, but dismiss the claims.


### F5. R (BYL) v Chancellor of the Exchequer [2026] EWCA Civ 170

- Type: court opinion
- Issuer: Court of Appeal: Sir Geoffrey Vos MR, Singh LJ, Falk LJ
- Date: 27 February 2026
- Nation / extent: England and Wales. Appellants: BYL, BAU, Emmanuel School (Derby) and other Christian schools and families
- URL: https://www.judiciary.uk/wp-content/uploads/2026/02/BYL.APPROVED-JUDGMENT-2.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraph 185
- File: f-byl-ewca.txt


**Fact:** Order: both appeals dismissed

> 185. For the reasons we have given, these appeals are dismissed.


**Fact:** Holding on refusing an exemption for low-cost schools

> we are satisfied that the Government has provided an objective and reasonable justification for declining to make that exemption.


### F6. UK Supreme Court case page UKSC/2026/0045 (Emmanuel School and others)

- Type: court case page
- Issuer: UK Supreme Court
- Date: status as displayed 2026-12-23
- Nation / extent: UK court; appeal from F5
- URL: https://www.supremecourt.uk/cases/uksc-2026-0045
- Accessed: 2026-12-23
- Pinpoint: hearing dates; permission
- File: f-uksc0045.txt


**Fact:** Status on 2026-12-23: no judgment yet

> Awaiting Judgment


**Fact:** Appeal heard 1-2 December 2026 (What to watch)

> Start date 1 December 2026 End date 2 December 2026


**Fact:** Permission to appeal granted 22 May 2026

> Permission to Appeal decision date 22 May 2026 Permission to Appeal decision Granted


### F7. UK Supreme Court case page UKSC/2026/0056 (BYL and BAU)

- Type: court case page
- Issuer: UK Supreme Court
- Date: status as displayed 2026-12-23
- Nation / extent: UK court; linked with F6
- URL: https://www.supremecourt.uk/cases/uksc-2026-0056
- Accessed: 2026-12-23
- Pinpoint: status; facts
- File: f-uksc0056.txt


**Fact:** Status on 2026-12-23

> Awaiting Judgment


**Fact:** Court summary of the challenge

> The Finance Act 2025 imposed VAT on private school fees. Several groups of claimants brought judicial review claims, arguing the imposition of VAT on private school fees was incompatible with the European Convention on Human Rights.


### F8. School and Nursery Milk Alliance v Scottish Ministers [2022] CSOH 11 (court summary)

- Type: court communication (summary, not the opinion)
- Issuer: Judiciary of Scotland; Outer House, Lord Braid
- Date: 28 January 2022
- Nation / extent: Scotland. Early-years funding rate, not a school budget
- URL: https://judiciary.scot/home/sentences-judgments/judgments/2022/01/28/school-and-nursery-milk-alliance-v-scottish-ministers
- Accessed: 2026-12-23
- Pinpoint: summary page. Neutral citation taken from the file name of the opinion link on that page (2022csoh11.pdf); that link returned 404
- File: f-snma.txt


**Fact:** Background to the scheme

> For many years, pre-school children in Scotland have received a publicly funded 189 millilitre (1/3 of a pint) serving of milk on each day they attend nursery school or other childcare setting. Until 1 August 2021, funding was provided under the Nursery Milk Scheme, a UK wide scheme. Since that date a new scheme has been operational in Scotland by virtue of the 2021 regulations.


**Fact:** Holding: consultation was unfair

> Lord Braid has upheld the petitioner’s case, ruling that in the particular circumstances, where the petitioner had been assured that it would be involved in the development of proposals, and had never had the opportunity to comment on the LSRs, it was unfair of the Scottish Ministers to proceed as they did.


**Fact:** Holding: the funding rates were arrived at irrationally

> Additionally, Lord Braid agreed that the means by which the LSRs had been arrived at were irrational. It was irrational not to have inquired into, or taken account of, the cost of non-dairy alternatives.


**Fact:** Remedy was left to a later hearing; outcome not found

> A further hearing has been fixed for the Court to decide what orders to make in light of this decision.


## Court search log

| Site | Court / years | Search | Full text or titles | Result |
|---|---|---|---|---|
| judiciary.uk `/?s=...&post_type=judgment` | England and Wales courts; no year limit | school funding; Hackney special educational needs; Bristol City Council; Hollow Surrey; private school VAT; West Berkshire; Simone Chancellor; pupil premium; academy funding; schools budget | WordPress page search; does not reliably search PDF text | 6; 1; 37; no count; 309; 5; 1; no count; no count; 2. Mostly anonymity orders; missed the Hackney judgment |
| judiciary.uk judgment sitemaps (11 files, 10,381 addresses) | as published | hackney, hollow, surrey, bristol, west-berkshire, simone, devon, carmarthenshire, humphries, educat, school, academ, college, pupil | addresses (titles) only | Found AD v Hackney and R (Durand Education Trust) [2020] EWCA Civ 1651 (academy land transfer, not used). No KE, Hollow, DAT, Simone, AB v Bristol, ST or Humphries judgment |
| judiciaryni.uk `/judicial-decisions?query_decisions=` | NI courts; no year limit | common funding formula; common funding scheme; school budget; integrated education funding; delegated budget; Education Authority budget; special educational needs funding; Drumragh; Coláiste Feirste; school funding; Integrated Education Fund; Cunningham; Children's Law Centre budget; school closure budget; small schools; Irish medium education funding; age weighted pupil unit; strategy for integrated education benchmarks; Integrated Education Act 2022 targets | site search (loose word matching; first page read only) | 23; 30; 35; 60; 3; 67; 47; 1; 1; 43; 68; 2613; 149; 35; 39; 96; 126; 1483; 2563. No common-funding-formula challenge seen |
| supremecourt.uk | UK | the two UKSC/2026 VAT case pages | case pages | 2 |
| scotcourts.gov.uk sitemap.xml; judiciary.scot | Scotland | school, educat, milk | addresses only | no matching judgment in the sitemap; SNMA summary found on judiciary.scot |
| WebSearch (leads only, never a source) | all four | about 30 queries on formula, delegated budgets, SEN cuts, VAT, integrated schools, Scottish and Welsh council education cuts, safety valve, 2026 rulings | snippets | leads listed below |
| GOV.UK search API | all | case names | titles | nothing useful |

Northern Ireland opinions opened and read in part, not used as funding rulings:
- Drumragh Integrated College [2014] NIQB 69 (Article 64 integrated education duty; development proposal to raise enrolment; not a funding decision).
- Department of Education v Cunningham [2016] NICA 12 (rural school closure; common funding formula figures appear in the facts; appeal turned on whether the Minister misread the school's finances; remitted).
- [2025] NIKB 56 (JR335, JR336: refusal of transformation to integrated status; not funding).
- Children's Law Centre [2024] NIKB 4 (leave stage; process behind the 2023-24 Northern Ireland budget; not school-specific).
- Coláiste Feirste [2011] NIQB 98 (school transport). JR264 [2023] NIKB 68 and JR283 [2023] NIKB 130 (not funding rulings).

Scotland: DE and FG v West Lothian Council [2026] CSOH 52 (school toilets; not funding) appeared in search and was not opened.

# Reform legislation and policy history

## England and Wales


### F20. Education Act 1944, sections 15 and 100 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 1944
- Nation / extent: England and Wales
- URL: https://www.legislation.gov.uk/ukpga/Geo6/7-8/31/section/100/enacted
- Accessed: 2026-12-23
- Pinpoint: ss. 15(3), 100(1)
- File: f-e44s100.txt, f-e44s15.txt


**Fact:** Funding split for voluntary schools: controlled school governors bear no maintenance expenses; aided schools treated differently (s. 15(3))

> (3)The managers or governors of a controlled school shall not be responsible for any of the expenses of maintaining the school, but the following provisions shall have effect with respect to the maintenance of aided schools and special agreement schools:


**Fact:** Central government grants to local education authorities (s. 100(1)(a)), made under regulations

> (a)for the payment by him to local education authorities of annual grants in respect of the expenditure incurred by such authorities in the exercise of any of their functions relating to education, other than their functions relating to the medical inspection and treatment of pupils ;


### F21. Education Reform Act 1988, sections 33, 36, 38, 52 and 79 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 1988
- Nation / extent: England and Wales
- URL: https://www.legislation.gov.uk/ukpga/1988/40/section/33/enacted
- Accessed: 2026-12-23
- Pinpoint: ss. 33, 36, 38, 52, 79
- File: f-e88s33.txt, f-e88s36.txt, f-e88s38.txt, f-e88s52.txt, f-e88s79.txt


**Fact:** Local management of schools: a formula-based "budget share" (s. 33)

> (a)the determination in respect of each financial year of the authority, for each school required to be covered by the scheme in that year, of the share to be appropriated for that school in that year of the part of the general schools budget of the authority for that year which is available for allocation to individual schools under the scheme (referred to below in this Chapter, in relation to such a school, as the school’s budget share); and


**Fact:** Governing body with a delegated budget spends it (s. 36(5))

> (a)shall be entitled, subject to any provision made by or under the scheme, to spend any sum made available to them in respect of the school’s budget share for any financial year as they think fit for the purposes of the school; and


**Fact:** Budget shares set by formula (s. 38(1))

> (1)The provision to be included in a scheme for determining the budget share for any financial year of each school required to be covered by the scheme in that year shall require that share to be determined (and from time to time revised) by the application of a formula laid down by the scheme for the purpose of dividing among all such schools the aggregated budget for that year of the local education authority concerned.


**Fact:** Grant-maintained schools: maintained by the Secretary of State (s. 52)

> (3)A school to which the Secretary of State’s duty under this section for the time being applies shall be known as a grant-maintained school.


**Fact:** Maintenance grants to grant-maintained schools (s. 79(1))

> (1)The payments the Secretary of State is required to make in pursuance of his duty to maintain a grant-maintained school are annual grants to the governing body of the school in respect of expenditure for the purposes of the school incurred or to be incurred by the governing body in the financial year to which any such grant relates (to be known as maintenance grants).


### F22. School Standards and Framework Act 1998, sections 45, 47 and 48 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 1998
- Nation / extent: England and Wales
- URL: https://www.legislation.gov.uk/ukpga/1998/31/section/45/enacted
- Accessed: 2026-12-23
- Pinpoint: ss. 45(1), 47(1), 48(1)
- File: f-s98s45.txt, f-s98s47.txt, f-s98s48.txt


**Fact:** Every maintained school has a budget share (s. 45(1))

> (1)For the purposes of the financing of maintained schools by local education authorities, every such school shall have, for each financial year, a budget share which is allocated to it by the authority which maintains it.


**Fact:** Budget share taken from the individual schools budget, under regulations (s. 47(1))

> (1)For the purposes of this Part a maintained school’s budget share for a financial year is such amount as the local education authority may determine, in accordance with regulations, to allocate to the school out of the authority’s individual schools budget for that year.


**Fact:** Local schemes for financing schools (s. 48(1))

> (1)Each local education authority shall prepare a scheme dealing with such matters connected with the financing of the schools maintained by the authority as are required to be dealt with in the scheme by or by virtue of—


### F23. Education Act 2002, sections 14, 42 and 43 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 2002
- Nation / extent: England and Wales
- URL: https://www.legislation.gov.uk/ukpga/2002/32/section/14/enacted
- Accessed: 2026-12-23
- Pinpoint: ss. 14, 42, 43
- File: f-e02s14.txt, f-e02s42.txt, f-e02s43.txt


**Fact:** General power to give financial assistance (s. 14); later the legal basis of the Dedicated Schools Grant and academy funding (F24, F25)

> (1)The Secretary of State (in relation to England) or the National Assembly for Wales (in relation to Wales) may give, or make arrangements for the giving of, financial assistance to any person for or in connection with any of the purposes mentioned in subsection (2).


**Fact:** Schools forums (s. 43)

> (1)Every local education authority shall in accordance with regulations establish for their area before such date as may be prescribed a body, to be known as a schools forum, representing the governing bodies and head teachers of schools maintained by the authority


**Fact:** Reserve power to set a minimum schools budget (s. 42, inserting provisions into the 1998 Act)

> (2)Where the local education authority have given notice of their objection under subsection (1), the notice under section 45B(4) shall cease to have effect, but the Secretary of State may by order prescribe the minimum amount of the authority’s schools budget for the year under consideration.


### F24. DfE, Clarifying the specific grant and ring-fenced status of the Dedicated Schools Grant (consultation response)

- Type: agency document
- Issuer: Department for Education
- Date: January 2020
- Nation / extent: England
- URL: https://assets.publishing.service.gov.uk/media/5e319a21ed915d093a45fd2d/Clarifying_status_of_DSG_consultation_response.pdf
- Accessed: 2026-12-23
- Pinpoint: background section
- File: f-dsg.txt


**Fact:** Dedicated Schools Grant since 2006, made under section 14 of the 2002 Act

> Since 2006 the Department for Education has funded local authorities for their current expenditure on schools, early years and children and young people with high needs through a specific grant known as the Dedicated Schools Grant (DSG), made under section 14 of the Education Act 2002. This specific grant must be spent on the local authority’s Schools Budget


### F24a. School Finance (England) Regulations 2006, SI 2006/468, explanatory note

- Type: instrument note (not part of the regulations)
- Issuer: Secretary of State
- Date: 2006
- Nation / extent: England
- URL: https://www.legislation.gov.uk/uksi/2006/468/note/made
- Accessed: 2026-12-23
- Pinpoint: explanatory note
- File: f-si2006.txt


**Fact:** First two funding periods of the 2006 arrangements (the note does not name the Dedicated Schools Grant)

> These Regulations make, in a single instrument, provision for the financial arrangements of local education authorities (“LEAs”) in relation to the funding of schools over the financial years 2006–07 and 2007–08.


### F25. Academies Act 2010, section 1 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 2010
- Nation / extent: England (Academy arrangements)
- URL: https://www.legislation.gov.uk/ukpga/2010/32/section/1/enacted
- Accessed: 2026-12-23
- Pinpoint: s. 1(1)-(4)
- File: f-a10s1.txt


**Fact:** Academy arrangements (s. 1(1))

> (1)The Secretary of State may enter into Academy arrangements with any person (“the other party”).


**Fact:** Academy financial assistance is given under section 14 of the Education Act 2002 (s. 1(4))

> (4)Academy financial assistance is financial assistance given by the Secretary of State under section 14 of EA 2002 on terms that require the other party to give the undertakings in subsection (5).


### F26. Ofsted, The pupil premium: an update

- Type: agency document
- Issuer: Ofsted
- Date: July 2014
- Nation / extent: England
- URL: https://assets.publishing.service.gov.uk/media/5a7ede06e5274a2e8ab48b4b/The_20pupil_20premium_20-_20an_20update.pdf
- Accessed: 2026-12-23
- Pinpoint: opening paragraphs
- File: f-pp.txt


**Fact:** Pupil premium introduced April 2011 (financial year 2011-12)

> The pupil premium was introduced in April 2011. It is additional funding given to publicly funded schools in England to raise the attainment of disadvantaged pupils.


### F27. DfE, School funding reform: arrangements for 2013-14

- Type: agency document
- Issuer: Department for Education
- Date: 2012
- Nation / extent: England
- URL: https://assets.publishing.service.gov.uk/media/5a75a97fed915d506ee80887/school_funding_reform_-_final_2013-14_arrangements.pdf
- Accessed: 2026-12-23
- Pinpoint: chapter 1, paragraph 1
- File: f-arr1314.txt


**Fact:** 2013-14 formula simplification: fewer local formula factors, weighted to pupils

> b. a significant reduction in the number of factors that local authorities can use in their formulae for allocating funding to schools. The allowable factors are weighted towards pupil characteristics rather than school organisation or premises characteristics;


**Fact:** Maximum delegation of the Schools Block

> a. our intention to achieve maximum delegation, meaning that only in exceptional circumstances will funding from the Schools Block be held by the local authority for the provision of central education services;


### F27a. DfE, 2010 to 2015 government policy: school and college funding and accountability

- Type: agency document (archived policy paper)
- Issuer: Department for Education
- Date: updated 8 May 2015
- Nation / extent: England
- URL: https://www.gov.uk/government/publications/2010-to-2015-government-policy-school-and-college-funding-and-accountability/2010-to-2015-government-policy-school-and-college-funding-and-accountability
- Accessed: 2026-12-23
- Pinpoint: history section
- File: f-gov-polhtml.txt


**Fact:** Simplified system introduced from April 2013

> We began introducing this fairer school funding system from April 2013.


### F28. Secretary of State, statement to Parliament on school funding

- Type: ministerial statement
- Issuer: Department for Education (Justine Greening)
- Date: 17 July 2017
- Nation / extent: England
- URL: https://www.gov.uk/government/speeches/justine-greening-statement-to-parliament-on-school-funding
- Accessed: 2026-12-23
- Pinpoint: full statement
- File: f-gov-greening.txt


**Fact:** National funding formula to start in 2018-19 (academic or financial year not stated in the sentence)

> I am today confirming our plans to get on with introducing a national funding formula in 2018-19.


**Fact:** "Soft" formula: indicative school budgets, local authority totals

> In 2018-19 and 2019-20, the national funding formula will set indicative budgets for each school, and the total schools funding received by each local authority will be allocated according to our national fair funding formula and transparently for the first time.


### F29. Secretary of State, statement on the national funding formula

- Type: ministerial statement
- Issuer: Department for Education (Justine Greening)
- Date: September 2017
- Nation / extent: England
- URL: https://www.gov.uk/government/speeches/justine-greening-statement-on-national-funding-formula
- Accessed: 2026-12-23
- Pinpoint: full statement
- File: f-gov-greening2.txt


**Fact:** Minimum per-pupil levels announced: £4,800 secondary, £3,500 primary for 2019-20

> Under the national funding formula, in 2019-20 all secondary schools will attract at least £4,800 per pupil. Today I can announce that all primary schools will attract at least £3,500 per pupil through the formula in 2019-20.


### F30. School and Early Years Finance (England) Regulations 2020, SI 2020/83, explanatory memorandum

- Type: explanatory memorandum
- Issuer: Department for Education
- Date: 2020
- Nation / extent: England
- URL: https://www.legislation.gov.uk/uksi/2020/83/pdfs/uksiem_20200083_en.pdf
- Accessed: 2026-12-23
- Pinpoint: section on main changes
- File: f-uksiem2020.txt


**Fact:** Minimum per-pupil levels made mandatory in local formulae

> Most notably, in the 2020 Regulations the minimum per pupil levels within the national formula are mandatory for local authorities to use, as an important step towards a ‘hard’ schools NFF.


**Fact:** Mandatory from 2020-21, regulation 22

> The minimum per pupil funding levels set in the NFF will become mandatory to use in local formulae for 2020-21, as set out in Regulation 22.


### F31. DfE, Schools Bill factsheet: national funding formula reforms

- Type: agency document
- Issuer: Department for Education
- Date: May 2022
- Nation / extent: England
- URL: https://assets.publishing.service.gov.uk/media/628bab80d3bf7f1f487b7489/National_Funding_Formula_reforms_-_Schools_Bill_Factsheet.pdf
- Accessed: 2026-12-23
- Pinpoint: "The direct NFF"
- File: f-dnff.txt


**Fact:** Proposed "direct" formula (a Bill proposal; never law)

> Our intention since the introduction of the NFF has always been to move in time to a “direct” NFF in England where every school’s final funding allocation is determined by the same, national formula, and no longer be subject to further adjustment from one of 150 local authority formulae.


### F32. Ofsted Annual Report 2022/23

- Type: agency document
- Issuer: Ofsted
- Date: November 2023
- Nation / extent: England
- URL: https://assets.publishing.service.gov.uk/media/655f2551c39e5a001392e4ca/31587_Ofsted_Annual_Report_2022-23_WEB.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraph on unregistered schools
- File: f-ofsted.txt


**Fact:** The Schools Bill was dropped in December 2022, so the direct formula was not enacted through it (inference from F31 and this sentence)

> The Schools Bill was intended to close loopholes in the registration system and to strengthen Ofsted’s powers to investigate unregistered schools. However, it was unfortunately dropped in December 2022.


### F33. DfE, Children's Wellbeing and Schools Act 2026: policy summary notes

- Type: agency document
- Issuer: Department for Education
- Date: 2026
- Nation / extent: Mainly England; check each provision against the Act
- URL: https://assets.publishing.service.gov.uk/media/6a2a8a83c39255c595b506c3/CWSA_Policy_Summary_Notes.pdf
- Accessed: 2026-12-23
- Pinpoint: summary; academy pay; breakfast clubs
- File: f-cwsa.txt


**Fact:** The Act received Royal Assent on 29 April 2026

> The following policy summary notes provide information on the Children’s Wellbeing and Schools Act (2026), which received Royal Assent on 29 April.


Funding content seen in the notes: academy teachers' statutory pay and conditions, free breakfast clubs in state-funded primary schools, free school meals changes. No change to the school funding formula was seen (the notes were searched for "fund", not read in full).


### F34. DfE, Every child achieving and thriving (schools white paper)

- Type: white paper
- Issuer: Department for Education
- Date: 23 February 2026
- Nation / extent: England
- URL: https://www.gov.uk/government/publications/every-child-achieving-and-thriving/every-child-achieving-and-thriving-html-version
- Accessed: 2026-12-23
- Pinpoint: SEND reform and funding passages
- File: f-gov-wp26h.txt


**Fact:** No 2025-26 SEND statute: current duties and funding routes remain until new legislation

> From now until new legislation begins, the current SEND system – including all existing duties, rights and funding routes – will remain in place, and we will ensure these duties continue to be met.


**Fact:** What to watch: shift of money from high needs to school budgets

> Over time, there will be further rebalancing of funding from the High Needs budget, and this will also be part of these accountability arrangements.


### F35. The King's Speech 2026: background briefing notes

- Type: government policy document
- Issuer: Prime Minister's Office
- Date: May 2026
- Nation / extent: England for the schools content; confirm extent when the Bill is published
- URL: https://assets.publishing.service.gov.uk/media/6a18713db95db968c8f3bbfd/The_King_s_Speech_2026_-_background_briefing_notes.pdf
- Accessed: 2026-12-23
- Pinpoint: Education for All Bill
- File: f-ks.txt


**Fact:** What to watch: Education for All Bill announced. No introduced Bill was found

> “A Bill will be brought forward to raise standards in schools and introduce generational reforms of the special educational needs system”


## Wales


### F40. Government of Wales Act 1998, section 80 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 1998
- Nation / extent: Wales (devolution)
- URL: https://www.legislation.gov.uk/ukpga/1998/38/section/80/enacted
- Accessed: 2026-12-23
- Pinpoint: s. 80(1)
- File: f-gw98.txt


**Fact:** Block payments to the National Assembly for Wales

> (1)The Secretary of State shall from time to time make payments to the Assembly out of money provided by Parliament of such amounts as he may determine.


### F41. Government of Wales Act 2006, Schedule 7 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 2006
- Nation / extent: Wales. Schedule 7 was later replaced (Wales Act 2017, not opened)
- URL: https://www.legislation.gov.uk/ukpga/2006/32/schedule/7/enacted
- Accessed: 2026-12-23
- Pinpoint: Part 1, heading 5
- File: f-gw06.txt


**Fact:** Education listed as a subject of Assembly Acts

> 5Education, vocational, social and physical training and the careers service. Promotion of advancement and application of knowledge.


### F42. School Funding (Wales) Regulations 2010, SI 2010/824 (W. 87), explanatory note

- Type: instrument note
- Issuer: Welsh Ministers
- Date: 2010
- Nation / extent: Wales. Current amendments not checked here (another part)
- URL: https://www.legislation.gov.uk/wsi/2010/824/note/made
- Accessed: 2026-12-23
- Pinpoint: explanatory note
- File: f-w10r.txt


**Fact:** Replaced the 2003 and 2004 regulations from financial year 2011-12

> These Regulations revoke and replace the LEA Budget, Schools Budget and Individual Schools Budget (Wales) Regulations 2003, the Schools Budget Shares (Wales) Regulations 2004 and the Education (LEA Financial Schemes) (Wales) Regulations 2004 in relation to financial years that commence on or after 1 April 2011.


**Fact:** Local authority formula

> Regulation 10 requires an authority to determine a formula for the budget shares.


### F43. Additional Learning Needs and Education Tribunal (Wales) Act 2018, section 1 (as enacted)

- Type: act
- Issuer: National Assembly for Wales
- Date: 2018
- Nation / extent: Wales. anaw 2; no school funding formula content is described in s. 1
- URL: https://www.legislation.gov.uk/anaw/2018/2/section/1/enacted
- Accessed: 2026-12-23
- Pinpoint: s. 1
- File: f-w18s1.txt


**Fact:** ALN system replaces the SEN system in Wales

> (1)Part 2 of this Act establishes the statutory system in Wales for meeting the additional learning needs of children and young people;


## Scotland


### F50. Education (Scotland) Act 1980, section 1 (latest available, revised)

- Type: act
- Issuer: Parliament
- Date: 1980; site states up to date to 21 December 2026
- Nation / extent: Scotland
- URL: https://www.legislation.gov.uk/ukpga/1980/44/section/1
- Accessed: 2026-12-23
- Pinpoint: s. 1(1)
- File: f-s80s1.txt


**Fact:** Education authorities (councils) must secure adequate and efficient provision

> (1)Subject to [F1subsections [F2(1A)] and (2A)] below, it shall be the duty of every education authority to secure that there is made for their area adequate and efficient provision of school education and further education.


**Fact:** Version statement

> Education (Scotland) Act 1980, Section 1 is up to date with all changes known to be in force on or before 21 December 2026. There are changes that may be brought into force at a future date.


### F51. Education Scotland, Local authority roles and duties

- Type: agency document
- Issuer: Education Scotland
- Date: undated page
- Nation / extent: Scotland
- URL: https://education.gov.scot/about-education-scotland/local-authority-role-and-duties/
- Accessed: 2026-12-23
- Pinpoint: Devolved school management
- File: f-dsm.txt


**Fact:** Devolved school management introduced 1993 (non-statutory at the start)

> Local Authorities devolve the management of certain expenditure to school level. Devolved school management (DSM) was introduced in 1993 with the twin aims of improving local decision making and providing more flexibility to head teachers in meeting the needs of individual schools.


### F52. Standards in Scotland's Schools etc. Act 2000, section 8 (as enacted)

- Type: act
- Issuer: Scottish Parliament
- Date: 2000
- Nation / extent: Scotland
- URL: https://www.legislation.gov.uk/asp/2000/6/section/8/enacted
- Accessed: 2026-12-23
- Pinpoint: s. 8(1)-(2)
- File: f-s00s8.txt


**Fact:** Statutory delegation schemes: headteacher manages a budget share

> (1)An education authority shall have a scheme for delegating to the headteacher of a school— (a)managed by them; and (b)of a category of school which is stated in the scheme to be covered by the scheme, management of that share of the authority’s budget for a financial year which is available for allocation to individual schools and is appropriated for the school; or management of part of that share.


### F53. Scottish Parliament Official Report, 14 November 2007 (budget statement announcing the concordat)

- Type: official report
- Issuer: Scottish Parliament (Cabinet Secretary for Finance)
- Date: 14 November 2007
- Nation / extent: Scotland
- URL: https://www.parliament.scot/chamber-and-committees/official-report/search-what-was-said-in-parliament/meeting-of-parliament-14-11-2007?meeting=4753&iob=39195
- Accessed: 2026-12-23
- Pinpoint: opening statement
- File: f-concordat.txt


**Fact:** Concordat with COSLA: reduced ring-fencing of council money

> I am therefore delighted to tell Parliament that I today signed a concordat with the Convention of Scottish Local Authorities on proposals that we both believe will deliver clear benefits for the people of Scotland. It is an agreement based on mutual respect and belief in our shared responsibility to the people of our country. Scotland's local authorities are key partners and that is why this Government will reduce ring fencing, enabling councils to allocate resources according to local priorities;


### F54. Audit Scotland, Improving outcomes for young people through school education

- Type: audit report
- Issuer: Audit Scotland
- Date: March 2021
- Nation / extent: Scotland
- URL: https://audit.scot/uploads/docs/report/2021/nr_210323_education_outcomes.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraph 64
- File: f-as21.txt


**Fact:** Scottish Attainment Challenge and Attainment Scotland Fund, 2015

> The Scottish Government launched the Scottish Attainment Challenge (SAC) in 2015, supported by the Attainment Scotland Fund (ASF). This funding is intended to tackle the poverty-related attainment gap


**Fact:** Pupil Equity Funding goes directly to schools; £488 million from 2017/18 to 2020/21

> £488 million of the ASF funding was for the Pupil Equity Fund (PEF) between 2017/18 and 2020/21, with this money going directly to schools based on the number of pupils eligible for free school meals.


## Northern Ireland


### F60. Education Reform (Northern Ireland) Order 1989, Part V (as made)

- Type: order in council
- Issuer: Privy Council
- Date: 1989
- Nation / extent: Northern Ireland
- URL: https://www.legislation.gov.uk/nisi/1989/2406/part/V/made
- Accessed: 2026-12-23
- Pinpoint: Article 46 onwards
- File: f-n89a47.txt


**Fact:** Local management of schools: each education and library board prepares a scheme (Art. 46)

> It shall be the duty of every board to prepare a scheme in accordance with this Part and submit it for the approval of the Department in accordance with Article 47.


**Fact:** Budget shares by formula

> (1) The provision to be included in a scheme for determining the budget share for any financial year of each school required to be covered by the scheme in that year shall require that share to be determined (and from time to time revised) by the application of a formula laid down by the scheme for the purpose of dividing among all such schools the aggregated budget for that year of the board concerned.


### F61. Education (Northern Ireland) Order 1998, Part VII (as made)

- Type: order in council
- Issuer: Privy Council
- Date: 1998
- Nation / extent: Northern Ireland
- URL: https://www.legislation.gov.uk/nisi/1998/1759/part/VII/made
- Accessed: 2026-12-23
- Pinpoint: Articles 46, 50. Arts. 44-54 were later repealed by the 2003 Order
- File: f-n98p7.txt


**Fact:** 1998 restatement: board schemes for financing schools

> 46.—(1) Each board shall have a scheme prepared in accordance with this Chapter and submitted for the approval of the Department in accordance with Article 47.


**Fact:** Board-by-board allocation formulae (not yet a single common formula)

> “allocation formula” under a scheme is a formula laid down by the scheme for the purpose of dividing among all schools required to be covered by the scheme in any financial year the board’s aggregated budget for the year.


### F62. Education and Libraries (Northern Ireland) Order 2003, Article 3 (as made)

- Type: order in council
- Issuer: Privy Council
- Date: 2003
- Nation / extent: Northern Ireland
- URL: https://www.legislation.gov.uk/nisi/2003/424/article/3/made
- Accessed: 2026-12-23
- Pinpoint: Art. 3
- File: f-n03a3.txt


**Fact:** Single common funding scheme

> (1) There shall be a scheme (“the common funding scheme”) for the funding of relevant schools.


**Fact:** Boards must give effect to it

> (11) It shall be the duty of every board to give effect to the common funding scheme for the time being adopted under this Article.


### F63. Education Act (Northern Ireland) 2014, sections 2 and 4 (as enacted)

- Type: act
- Issuer: Northern Ireland Assembly
- Date: 2014
- Nation / extent: Northern Ireland
- URL: https://www.legislation.gov.uk/nia/2014/12/section/2/enacted
- Accessed: 2026-12-23
- Pinpoint: ss. 2, 4
- File: f-n14s2.txt, f-n14s4.txt


**Fact:** Education Authority takes over the education and library boards' functions

> (2) The functions exercisable immediately before the transfer date by education and library boards under any statutory provision are on that date transferred to the Authority.


**Fact:** Grants to sectoral bodies

> 4. The Department may, subject to such conditions as it thinks fit, pay grants to any body which is recognised by the Department as representing the interests of controlled schools, or any body which is recognised by the Department as representing grant-aided schools of any other particular description.


### F64. Integrated Education Act (Northern Ireland) 2022, section 9 (as enacted)

- Type: act
- Issuer: Northern Ireland Assembly
- Date: 2022
- Nation / extent: Northern Ireland
- URL: https://www.legislation.gov.uk/nia/2022/15/enacted
- Accessed: 2026-12-23
- Pinpoint: s. 9
- File: f-n22all.txt


**Fact:** Integrated education strategy must quantify funding (s. 9(2)(d))

> (d)quantify funding commitments and identify respective resources made available for the support for and provision of integrated education (including resources for facilitating the establishment of new integrated schools, the expansion of existing integrated schools and the transformation of existing schools into integrated schools);


## United Kingdom level


### F70. HM Treasury, Statement of funding policy

- Type: agency document
- Issuer: HM Treasury
- Date: June 2025
- Nation / extent: UK: Scotland, Wales, Northern Ireland block grants
- URL: https://assets.publishing.service.gov.uk/media/684859e3d0ca5d7801e4e6f6/Statement_of_Funding_Policy.pdf
- Accessed: 2026-12-23
- Pinpoint: paragraphs 3.4, 3.6, 3.7
- File: f-sfp.txt


**Fact:** Barnett formula first used in the 1978 Public Expenditure Survey

> 3.4 This system was first used in the 1978 Public Expenditure Survey.


**Fact:** Population share of changes in spending

> 3.6 Under the Barnett formula the Scottish Government, Welsh Government and Northern Ireland Executive receive a population-based proportion of changes in planned UK Government spending on services in England, England and Wales, or Great Britain


**Fact:** It changes the block grant; it does not set a school budget

> 3.7 The Barnett formula therefore determines changes to each devolved government’s funding with reference to changes in DEL funding for UK Government departments; it does not determine the total allocation for each devolved government afresh each time it is applied.


### F71. Scotland Act 1998, section 64 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 1998
- Nation / extent: Scotland
- URL: https://www.legislation.gov.uk/ukpga/1998/46/section/64/enacted
- Accessed: 2026-12-23
- Pinpoint: s. 64(1)-(2)
- File: f-sa98.txt


**Fact:** Scottish Consolidated Fund and payments into it

> (1)There shall be a Scottish Consolidated Fund. (2)The Secretary of State shall from time to time make payments into the Fund out of money provided by Parliament of such amounts as he may determine.


### F72. Northern Ireland Act 1998, section 58 (as enacted)

- Type: act
- Issuer: Parliament
- Date: 1998
- Nation / extent: Northern Ireland
- URL: https://www.legislation.gov.uk/ukpga/1998/47/section/58/enacted
- Accessed: 2026-12-23
- Pinpoint: s. 58
- File: f-ni98.txt


**Fact:** Payments into the Consolidated Fund of Northern Ireland

> The Secretary of State shall from time to time make payments into the Consolidated Fund of Northern Ireland out of money provided by Parliament of such amounts as he may determine.


## Not found

- Any ruling on a school funding formula itself, in England, Wales, Scotland or Northern Ireland (tried: the search log above).
- Any court ruling on pupil premium, academy revenue funding, private school business rates, or a Welsh delegated budget. WebSearch queries on each returned nothing on point.
- Any Scottish ruling on a council school budget. WebSearch reports that the Glasgow City Parents Group was refused permission to challenge 2024 education cuts; no opinion found.
- What followed each case in funding terms (Bristol's redecision, Surrey, West Berkshire, the milk scheme remedy): no official document found.
- An official government statement that the Schools Bill was withdrawn: only the Ofsted sentence (F32). bills.parliament.uk answered with a bot challenge and was not used.
- An introduced Education for All Bill or any enacted 2025-26 SEND statute.
- The IEF strategy judgment (2025) on judiciaryni.uk (two searches).
- A primary source for the 1993 Scottish DSM circular itself.

## Conflicts

- F1 prints the first-instance citation as "[2019] EWHC 9430 (Admin)" in the extracted text. The last digit may be a footnote mark or an error; check before citing.
- F6 and F7: case pages give different issue dates (14 April 2026 for 0045; 6 May 2026 for 0056). These are separate appeals, so probably not a true conflict.
- F28 and F29: F28 (July 2017) gives only the £4,800 secondary level; F29 adds £3,500 primary. No inconsistency.
- DAT paragraph 30 and KE paragraph 113 are disapproved on section 27 by the Divisional Court in Surrey and by the Court of Appeal in F1. Do not present either as current law on that point.

## Owner to open by hand

All from Find Case Law or BAILII, which were not used.

1. R (KE) v Bristol City Council [2018] EWHC 2103 (Admin): the date; the paragraphs holding the February 2018 high needs cut unlawful (consultation, children's welfare duty under s. 11 Children Act 2004, equality duty); the order (what was quashed). Secondary copy: files.monckton.com/wp-content/uploads/2018/08/KE-others-v-Bristol-City-Council.pdf
2. R (Hollow) v Surrey County Council [2019] EWHC 618 (Admin): the budget decision challenged; holding on consultation and the equality duty; order.
3. R (DAT) v West Berkshire Council [2016] EWHC 1876 (Admin): the amount of the short breaks cut; holding; order.
4. Simone and others v Chancellor of the Exchequer and Secretary of State for Education [2019] EWHC 2609 (Admin): the only lead found on a challenge to national high needs funding levels. Need: date, judge, which funding decisions, grounds, holding, order, any appeal.
5. AB v Bristol City Council and ES and JX v Devon County Council [2025] EWHC 893 (Admin): safety valve agreements (DfE deficit funding); holding and order.
6. ST v Carmarthenshire County Council [2026] EWHC 2038 (Admin) (Wales): school closure where per-pupil cost was argued; whether funding was decided.
7. Humphries v Welsh Ministers [2025] EWHC 2196 (Admin) (Wales): post-19 funding; outside the 4-16 scope unless wanted.
8. Integrated Education Fund v Department of Education (NI), about September 2025: neutral citation, holding on section 9(2)(e), order. Secondary pointer: ief.org.uk/2025/09/02/department-of-education-in-breach-of-act/
9. School and Nursery Milk Alliance v Scottish Ministers [2022] CSOH 11: the full opinion and the remedy decision.
10. UKSC/2026/0045 and 0056: check for judgment after 2026-12-23.

## Lay-reader pass on the split pages (2026-12-23): definitions added

### F80. Education Act 1944, section 9 (as enacted)

- Type: statute
- Issuer: UK Parliament
- URL: https://www.legislation.gov.uk/ukpga/Geo6/7-8/31/section/9/enacted
- Accessed: 2026-12-23
- Nation / extent: England and Wales
- File: f-ea1944-s9.txt

**Fact:** Voluntary schools were maintained by an authority but not set up by one

> if established by a local education authority or by a former authority, be known as county schools and, if established otherwise than by such an authority, be known as voluntary schools

### F81. Integrated Education Act (Northern Ireland) 2022, section 1 (as enacted)

- Type: statute (Act of the Assembly)
- Issuer: legislation.gov.uk
- URL: https://www.legislation.gov.uk/nia/2022/15/section/1/enacted
- Accessed: 2026-12-23
- Nation / extent: Northern Ireland
- File: f-integrated2022-s1.txt

**Fact:** Meaning of integrated education

> those of different cultures and religious beliefs and of none, including reasonable numbers of both Protestant and Roman Catholic children or young persons

**Fact:** An integrated school is grant-maintained integrated or controlled integrated

> (i) grant-maintained integrated status, or (ii) controlled integrated status under the Education Reform (Northern Ireland) Order 1989.

### F82. Education and Libraries (Northern Ireland) Order 1986, art. 2(2): grammar school

- Type: statute (Order in Council)
- URL: https://www.legislation.gov.uk/nisi/1986/594
- Accessed: 2026-12-23
- Nation / extent: Northern Ireland
- File: e-nisi-1986-594.txt

**Fact:** Meaning of grammar school

> was a school in which fees were charged or could have been charged in respect of pupils admitted to the school, or a school which replaces such a school or schools; or is established after the coming into operation of that Article and is designated by the Department as a grammar school

### F83. Audit Scotland, Additional support for learning, 2025: Strategic Equity Funding

- Type: agency document
- URL: https://audit.scot/uploads/2025-02/briefing_250227_additional_support_for_learning.pdf
- Accessed: 2026-12-23
- Nation / extent: Scotland
- File: c-as-asl2025.txt

**Fact:** Purpose and basis of Strategic Equity Funding

> to support education recovery and tackle the poverty-related attainment gap. Funding is allocated to all councils based on data on children in low-income households.

### F84. Pupil Development Grant school statement, Ysgol Penrhyn Dewi, 2026-27: use

- Type: school document
- Accessed: 2026-12-23
- Nation / extent: Wales
- File: d-pdg-penrhyn.txt
- Note: Shows how one school uses the grant. It is not the grant's official purpose, which is on the Welsh Government website and could not be read.

**Fact:** Use for disadvantaged pupils

> To provide wellbeing support for our most disadvantaged learners

