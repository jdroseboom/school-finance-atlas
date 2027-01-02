# Sweden source packet

Gathered 2027-01-01 in three parts: A, how the money is allocated; B, spending, revenue and history; C, courts and independent schools. Read it in parts with `node scripts/sources/packet.mjs list sweden`. Quotes are in Swedish, verbatim from the texts in `source-text/`. Translations are the Atlas's. The saved laws are consolidated through acts of December 2026.

## Cautions

- **Three kinds of rule.** In force on January 1, 2027; passed but not yet in force (act 2026:1634, from July 1, 2027); and proposals (SOU 2025:72, SOU 2026:65). Keep them apart.
- **Preschool class still exists in 2027.** The consolidated Education Act shows chapter 9 as repealed by act 2025:729, but that act's transition rule applies the older rules to teaching before July 1, 2028 (A4, B40).
- **2027 equalization figures** are Statistics Sweden's December calculation. The Tax Agency makes a preliminary decision by January 20 and sets the amounts by April 15, 2027 (A6).
- **Knowledge grant 2027.** The appropriation is SEK 8,544,600,000 (A14); the agency's posted frames total SEK 7,583,200,000 (A16). The gap, SEK 961,400,000, equals the planned cut that the budget did not carry out.
- **Standard cost in the equalization system is per resident, not per pupil** (A9).
- **HFD 2020 ref. 8** is a preschool case. **HFD 2021 ref. 69** concerns preschool class and leisure-time centers. **HFD 2020 ref. 22** was decided 3 to 2, and the section it read has since been amended.
- **The Gothenburg judgment of June 2024** (C10) is a first-instance ruling; no appeal outcome was found.
- **The price list SKOLFS 2026:7** is for 2026. None was found for 2027.

## Verification

- Quote checks rerun by the main session: A 111, B 130, C 101, all matched.
- `rebuild.py` rerun by the main session: income equalization 2027 for four municipalities within SEK 1 per resident of the published amount; Flen's and Stockholm's 2027 amounts for independent schools within SEK 1.

## Part A: how the money is allocated

Accessed 2027-01-01 (all sources). Quotes are in Swedish, copied from the saved text; translations are the Atlas's. Rebuild script: `research/sweden/rebuild.py` (results at the end). All sources are primary.

Read before using: act 2025:729 (ten-year compulsory school) is in the consolidated Education Act text, but teaching before 1 July 2028 still follows the older law (A4). Preschool class therefore still exists in 2027.

### A1. Education Act: who provides schools, and resource distribution

- Type: statute (law in force). Issuing body: Riksdag. Date: SFS 2010:800, consolidated through December 2026.
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- File: source-text/sfs-2010-800.txt
- Pinpoint: ch. 2, ss. 2, 4, 5, 8 b.

**Fact:** Municipalities provide compulsory school (ch. 2, s. 2, as worded by Lag 2025:729).
> Kommuner är huvudmän för förskola, grundskola, anpassad grundskola, gymnasieskola, anpassad gymnasieskola, kommunal vuxenutbildning och fritidshem, om inte annat följer av 4 §.

Atlas translation: Municipalities are the responsible providers of preschool, compulsory school, adapted compulsory school, upper secondary school, adapted upper secondary school, municipal adult education and leisure-time centres, unless section 4 provides otherwise.

**Fact:** The state provides the special and Sami schools (ch. 2, s. 4).
> Staten är huvudman för specialskolan och sameskolan samt för fritidshem vid en skolenhet med specialskola eller sameskola.

Atlas translation: The state is the provider of the special school and the Sami school and of leisure-time centres at a school unit with either.

**Fact:** Private parties may be approved as providers (ch. 2, s. 5; this wording ends 1 July 2027, when Lag 2026:1634 replaces it).
> Enskilda får efter ansökan godkännas som huvudmän för förskola, grundskola, anpassad grundskola, gymnasieskola, anpassad gymnasieskola och fritidshem.

Atlas translation: Private parties may, on application, be approved as providers of preschool, compulsory school, adapted compulsory school, upper secondary school, adapted upper secondary school and leisure-time centres.

**Fact:** Municipalities must distribute resources by pupils' differing circumstances and needs (ch. 2, s. 8 b).
> Kommuner ska fördela resurser till utbildning inom skolväsendet efter barnens och elevernas olika förutsättningar och behov.

Atlas translation: Municipalities shall distribute resources to education within the school system according to children's and pupils' differing circumstances and needs.

### A2. Education Act: compulsory schooling, home municipality, placement, border pupils

- Type: statute (law in force, subject to A4). Issuing body: Riksdag. Date: SFS 2010:800, consolidated through December 2026.
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- File: source-text/sfs-2010-800.txt
- Pinpoint: ch. 7 s. 10; ch. 10 ss. 10, 24, 29, 30, 34; ch. 29 s. 6.

**Fact:** Compulsory schooling starts at age six (ch. 7, s. 10).
> Skolplikten inträder höstterminen det kalenderår då barnet fyller sex år.

Atlas translation: Compulsory schooling begins in the autumn term of the calendar year in which the child turns six.

**Fact:** Education is free (ch. 10, s. 10).
> Utbildningen ska vara avgiftsfri.

Atlas translation: The education shall be free of charge.

**Fact:** The home municipality is responsible for compulsory school (ch. 10, s. 24).
> Hemkommunen ansvarar för att utbildning i grundskolan kommer till stånd för alla som enligt denna lag har rätt att gå i grundskolan och som inte fullgör sin skolgång på annat sätt.

Atlas translation: The home municipality is responsible for providing compulsory school for all who have a right to attend it under this Act and do not complete their schooling in another way.

**Fact:** Placement follows parents' wishes, subject to another pupil's right to a school near home (ch. 10, s. 30).
> En elev ska placeras vid den av kommunens skolenheter där elevens vårdnadshavare önskar att eleven ska gå. Om den önskade placeringen skulle medföra att en annan elevs berättigade krav på placering vid en skolenhet nära hemmet åsidosätts, ska dock kommunen placera eleven vid en annan skolenhet inom sin grundskola.

Atlas translation: A pupil shall be placed at the municipal school unit the guardians wish. If that would override another pupil's legitimate claim to a school unit near home, the municipality shall place the pupil at another unit.

**Fact:** Inter-municipal compensation (ch. 10, s. 34).
> En kommun som i sin grundskola har en elev från en annan kommun ska ersättas för sina kostnader för elevens utbildning av elevens hemkommun, om elevens skolgång i kommunen grundar sig på 25 §, 26 § eller 28 § andra stycket.

Atlas translation: A municipality with a pupil from another municipality in its compulsory school shall be compensated for its costs by the home municipality, if the attendance rests on section 25, 26 or 28 second paragraph.

> Även i de fall som avses i 27 § ska hemkommunen betala ersättning till den mottagande kommunen. Om kommunerna i ett sådant fall inte kommer överens om annat, ska ersättningen bestämmas med hänsyn till kommunens åtagande och elevens behov efter samma grunder som hemkommunen tillämpar vid fördelning av resurser till de egna grundskolorna.

Atlas translation: Also in cases under section 27 (the parents' choice) the home municipality pays the receiving municipality. Unless the two agree otherwise, the amount is set with regard to the municipality's undertaking and the pupil's needs, on the same grounds the home municipality uses for its own compulsory schools.

**Fact:** Definition of home municipality (ch. 29, s. 6).
> Med en persons hemkommun avses i denna lag den kommun som personen är folkbokförd i.

Atlas translation: A person's home municipality means the municipality where the person is registered in the population register.

### A3. Education Act: grants to independent compulsory schools

- Type: statute (law in force). Issuing body: Riksdag. Date: SFS 2010:800, consolidated through December 2026.
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- File: source-text/sfs-2010-800.txt
- Pinpoint: ch. 10, ss. 37-39.

**Fact:** The home municipality pays a grant per pupil (s. 37).
> Hemkommunen ska lämna bidrag till huvudmannen för varje elev vid skolenheten.

Atlas translation: The home municipality shall pay a grant to the provider for each pupil at the school unit.

**Fact:** Seven cost items, set on the same grounds as for municipal schools (s. 38).
> Grundbeloppet ska avse ersättning för 1. undervisning, 2. lärverktyg, 3. elevhälsa, 4. måltider, 5. administration, 6. mervärdesskatt, och 7. lokalkostnader. Grundbeloppet ska bestämmas efter samma grunder som hemkommunen tillämpar vid fördelning av resurser till den egna grundskolan.

Atlas translation: The basic amount covers teaching, learning tools, pupil health, meals, administration, value added tax and premises costs. It shall be set on the same grounds the home municipality applies when distributing resources to its own compulsory school.

**Fact:** Supplementary amount (s. 39).
> Tilläggsbelopp ska lämnas för elever som 1. har ett omfattande behov av särskilt stöd, 2. ska erbjudas modersmålsundervisning, eller 3. deltar i lovskola.

Atlas translation: A supplementary amount is paid for pupils who have extensive special support needs, are to be offered mother-tongue tuition, or attend holiday school.

### A4. Education Act: transition rules of act 2025:729 (ten-year compulsory school)

- Type: statute, transition rules (law in force; point 3 as amended by Lag 2026:716 from 1 January 2027). Issuing body: Riksdag. Date: 2025, amended 2026.
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- File: source-text/sfs-2010-800.txt
- Pinpoint: transition rules to 2025:729, points 3 and 4.

**Fact:** Older law applies to education before 1 July 2028 (so the old ch. 9, preschool class, still applies in 2027).
> Äldre bestämmelser gäller fortfarande för utbildning och annan verksamhet som bedrivs före den 1 juli 2028, med undantag för bestämmelserna i 3 kap. 12 j §

Atlas translation: Older provisions still apply to education and other activities conducted before 1 July 2028, except the provisions in ch. 3 s. 12 j.

### A5. School Ordinance: how the independent-school grant is calculated

- Type: statute (government ordinance, law in force). Issuing body: Government. Date: SFS 2011:185, consolidated.
- URL: https://data.riksdagen.se/dokument/sfs-2011-185.text
- File: source-text/sfs-2011-185.txt
- Pinpoint: ch. 14, ss. 1, 2, 4, 6.

**Fact:** Set per calendar year, on the home municipality's budget, before the year starts (s. 1).
> Bidraget ska grunda sig på hemkommunens budget för det kommande budgetåret och beslutas före kalenderårets början.

Atlas translation: The grant shall be based on the home municipality's budget for the coming financial year and decided before the calendar year begins.

**Fact:** Additional resources during the year follow to independent providers (s. 2).
> Om ytterligare resurser ges till hemkommunens verksamhet under budgetåret, ska motsvarande tillskott ges till de enskilda huvudmännen.

Atlas translation: If further resources are given to the home municipality's own activity during the year, a corresponding addition shall go to the independent providers.

**Fact:** Administration is 3 percent and VAT 6 percent (s. 4).
> 5. administration avse administrativa kostnader som ska beräknas till tre procent av grundbeloppet, 6. mervärdesskatt avse ett schablonbelopp som uppgår till sex procent av det totala bidragsbeloppet (grundbelopp och i förekommande fall tilläggsbelopp), och

Atlas translation: Administration means administrative costs calculated at three percent of the basic amount; value added tax means a flat amount of six percent of the total grant (basic and any supplementary amount).

**Fact:** Premises compensation is the municipality's average cost per pupil (s. 6).
> Ersättning för lokalkostnader enligt 4 § 7 ska motsvara hemkommunens genomsnittliga lokalkostnad per barn eller elev i motsvarande verksamhet.

Atlas translation: Compensation for premises shall equal the home municipality's average premises cost per child or pupil in the corresponding activity.

### A6. Equalization Act (2004:773)

- Type: statute (law in force; s. 8 has a later version from 1 July 2028). Issuing body: Riksdag. Date: SFS 2004:773, amended through 2025:735.
- URL: https://data.riksdagen.se/dokument/sfs-2004-773.text
- File: source-text/sfs-2004-773.txt
- Pinpoint: ss. 3-18.

**Fact:** Income equalization threshold is 115 percent (s. 4).
> Vid beräkning av skatteutjämningsunderlaget för en kommun och för en region ska procentsatsen vara 115 procent.

Atlas translation: In calculating the tax equalization base for a municipality and a region, the percentage shall be 115.

**Fact:** Grant below the base, fee above it (ss. 5 and 6).
> En kommun eller region vars skatteutjämningsunderlag är högre än det uppräknade skatteunderlaget har rätt till ett inkomstutjämningsbidrag som motsvarar mellanskillnaden, multiplicerad med den skattesats som fastställs enligt 7 §.

> En kommun eller region vars skatteutjämningsunderlag är lägre än det uppräknade skatteunderlaget ska betala en inkomstutjämningsavgift som motsvarar mellanskillnaden, multiplicerad med den skattesats som fastställs enligt 7 §.

Atlas translation: A municipality or region whose equalization base is higher than its adjusted tax base receives a grant equal to the difference times the rate under s. 7; one whose equalization base is lower pays a fee computed the same way.

**Fact:** County-specific rates (s. 7).
> De länsvisa skattesatserna ska för bidragsberättigade kommuner fastställas utifrån 95 procent av medelskattesatsen år 2003

> För avgiftsskyldiga kommuner och regioner ska de länsvisa skattesatserna i stället fastställas utifrån 85 procent av medelskattesatsen år 2003.

Atlas translation: County rates for recipient municipalities are based on 95 percent of the 2003 average tax rate; for paying municipalities and regions, on 85 percent.

**Fact:** Cost equalization covers preschool class and compulsory school (s. 8, version in force in 2027) and pays or charges the difference from the national average (ss. 9-10).
> 2. förskoleklass och grundskola,

> En kommun eller region vars strukturkostnad per invånare överstiger den för landet genomsnittliga strukturkostnaden per invånare har rätt till ett kostnadsutjämningsbidrag som motsvarar mellanskillnaden, multiplicerad med antalet invånare i kommunen eller regionen.

Atlas translation: "2. preschool class and compulsory school". A municipality or region whose structural cost per resident exceeds the national average receives a cost equalization grant equal to the difference times its number of residents (s. 10 sets the matching fee).

**Fact:** Structural grant (s. 11), introduction grant (s. 13).
> En kommun som år 2004 haft en beräknad standardkostnad för svagt befolkningsunderlag har rätt till bidrag med motsvarande belopp.

> En kommun eller region som får en bidragsminskning har rätt till ett årligt införandebidrag för den del av bidragsminskningen som överstiger 250 kronor per invånare.

Atlas translation: A municipality that in 2004 had a calculated standard cost for a weak population base receives a grant of that amount. A municipality or region whose grant falls receives an annual transition grant for the part of the fall above SEK 250 per resident.

**Fact:** Adjustment grant or fee balances the total to the appropriation (ss. 15-16).
> ska skillnaden för- delas till kommuner respektive regioner som regleringsbidrag, med ett enhetligt belopp per invånare i landet.

Atlas translation: The difference is distributed to municipalities and regions as an adjustment grant, a uniform amount per resident (s. 16 provides a fee in the opposite case).

**Fact:** The Tax Agency decides (s. 18).
> Skatteverket beslutar senast den 20 januari under utjämningsåret preliminärt om bidrag respektive avgifter för varje kommun och region.

> Skatteverket fastställer bidrag respektive avgifter för varje kommun och region senast den 15 april under utjämningsåret.

Atlas translation: The Tax Agency makes a preliminary decision on grants and fees by 20 January of the equalization year and sets them finally by 15 April. (Complaints about the data are due by 15 February.) So the SCB figures for 2027 are not yet Tax Agency decisions on 2027-01-01.

### A7. Equalization Ordinance (2004:881): preschool class and compulsory school standard cost

- Type: statute (government ordinance, law in force). Issuing body: Government. Date: SFS 2004:881, amended through 2026:1888.
- URL: https://data.riksdagen.se/dokument/sfs-2004-881.text
- File: source-text/sfs-2004-881.txt
- Pinpoint: ss. 7, 29; annex (version from 2027-01-01).

**Fact:** Five components (s. 7).
> En kommuns standardkostnad för förskoleklass och grundskola ska beräknas genom att summera 1. åldersersättning, 2. tillägg eller avdrag för modersmålsundervisning och undervisning i svenska som andraspråk, 3. tillägg eller avdrag för merkostnader för små skolor och skolskjutsar, 4. tillägg eller avdrag för lönekostnadsskillnader i förskoleklass och grundskola, och 5. tillägg eller avdrag för förändringar av antalet barn i åldern 6-15 år.

Atlas translation: A municipality's standard cost for preschool class and compulsory school is the sum of the age-based amount, and additions or deductions for mother-tongue and Swedish-as-second-language teaching, for small schools and school transport, for wage cost differences, and for changes in the number of children aged 6-15.

**Fact:** National average standard costs and wage share (annex).
> Förskoleklass 842 Grundskola 13 770

> Lönekostnadsandelen i förskoleklass och grundskola är 0,688.

Atlas translation: Preschool class SEK 842 and compulsory school SEK 13,770 per resident (before indexing to the equalization year). The wage cost share is 0.688.

### A8. SCB: description of the 2027 equalization (PRELIMINARY edition)

- Type: agency document. Issuing body: Statistics Sweden (SCB). Date: 2026 (preliminary results edition; no final-edition description found).
- URL: https://www.scb.se/contentassets/d93ddb5be2504691ba3912701fc1e32a/beskrivning-av-kommunalekonomisk-utjamning-2027_prel.pdf
- File: source-text/a-scb-beskrivning-2027-prel.txt
- Pinpoint: pp. 5-6, 9-10 (ss. 1.6, 2.2).

**Fact:** Population data.
> I beräkningarna används befolkning enligt Registret över totalbefolkningen (RTB) som ej har behandlats med den röjandeskyddsmetod som den officiella befolkningsstatistiken har.

Atlas translation: The calculations use population from the total population register without the disclosure protection applied to official statistics.

**Fact:** How the standard cost is built (s. 2.2).
> Standardkostnaden för förskoleklass och grundskolan beräknas utifrån kommunens åldersstruktur för andelen barn i åldrarna 7–15 år samt andelen 6-åringar. Därtill kommer tillägg/avdrag för modersmålsundervisning och svenska som andraspråk, gleshet, löner och befolkningsförändringar.

> Kostnad per barn i de aktuella åldersgrupperna beräknas utifrån räkenskapssammandraget för kommunerna två år före utjämningsåret. Uppdateras årligen.

Atlas translation: The standard cost is calculated from the municipality's age structure (share of children 7-15 and of six-year-olds), plus or minus amounts for mother-tongue and Swedish as a second language, sparse settlement, wages and population change. The cost per child comes from the municipal annual accounts two years before the equalization year and is updated yearly.

**Fact:** Role of SCB's December calculation (s. 1.6).
> SCB:s decemberberäkning utgör underlag för Skatteverkets preliminära beslut om vilka bidrag och avgifter som ska utgå under utjämningsåret.

Atlas translation: SCB's December calculation is the basis for the Tax Agency's preliminary decision on the year's grants and fees.

### A9. SCB: equalization results 2027 (final), municipalities

- Type: agency document (spreadsheet). Issuing body: SCB. Date: December 2026.
- URL: https://www.scb.se/contentassets/776d4664115d48e9882526a79297d0c0/kommun-2027_utfall_publicering.xlsx
- File: source-text/a-scb-kommun-2027.txt
- Pinpoint: tables 1, 2, 3, 5, 14, 15. Extract lines read "sheet row: column=value".

Column keys. Table 1 (kr per resident): B income, C cost, D structural, E transitional, F adjustment, H net per resident, I net in kronor. Table 2: B tax base 2026, C adjusted tax base, D adjusted base per resident, E percent of national average, F 115 percent base, G difference, H grant rate, I fee rate, J income equalization per resident. Table 5 (kr per resident): B standard cost, D age-based, E mother tongue/Swedish as second language, F sparsity, G wages, H decline, I increase, K share of six-year-olds, L share aged 7-15, M share foreign background, N wage index, O sparsity index, P population change.

**Fact:** National net to municipalities (table 1, kr).
> A=Hela riket | I=125763420996

Atlas translation: Whole country: SEK 125,763,420,996.

**Fact:** Table 1, the four municipalities (kr per resident; I in kronor).
> A=Danderyd | B=-40088 | C=5206 | D=0 | E=0 | F=2576 | H=-32306 | I=-1057640193

> A=Stockholm | B=-7560 | C=-1251 | D=0 | E=0 | F=2576 | H=-6235 | I=-6260010486

> A=Uppsala | B=9971 | C=-5021 | D=0 | E=0 | F=2576 | H=7526 | I=1890805973

> A=Flen | B=19729 | C=6812 | D=0 | E=0 | F=2576 | H=29117 | I=432675731

Atlas translation: Municipality rows with columns as keyed above.

**Fact:** Table 2, tax base.
> A=Hela riket | B=2972220066500 | C=3242466203825 | D=305233 | E=100 | F=3728835952437 | G=486369748612

> A=Danderyd | B=17618835100 | C=19220810063 | D=587110 | E=192.3 | F=11491625647 | G=-7729184416 | H=19.05 | I=16.98 | J=-40088

> A=Stockholm | B=364016281700 | C=397114098097 | D=395540 | E=129.6 | F=352415001441 | G=-44699096656 | H=19.05 | I=16.98 | J=-7560

> A=Uppsala | B=68843258500 | C=75102762936 | D=298925 | E=97.9 | F=88190802812 | G=13088039876 | H=19.14 | I=17.07 | J=9971

> A=Flen | B=3428872400 | C=3740639194 | D=251725 | E=82.5 | F=5216126737 | G=1475487543 | H=19.87 | I=17.8 | J=19729

Atlas translation: Rows with columns as keyed above.

**Fact:** Table 5, preschool class and compulsory school standard cost.
> A=Danderyd | B=17715 | D=16877 | E=-100 | F=-198 | G=732 | H=425 | I=-20

> A=Stockholm | B=12813 | D=12847 | E=0 | F=-366 | G=355 | H=-3 | I=-20

> A=Uppsala | B=13539 | D=13717 | E=9 | F=-129 | G=-32 | H=-20 | I=-7

> A=Flen | B=14606 | D=14205 | E=127 | F=302 | G=-157 | H=149 | I=-20

Atlas translation: Rows with columns as keyed above. Standard cost per resident (not per pupil).

Note: population is not in the workbook. SCB's official 1 November 2026 figures (A10) are Danderyd 32,738; Stockholm 1,003,979; Uppsala 251,243; Flen 14,859.

### A10. SCB Statistical Database: population 1 November 2026 and tax rates 2026-2027

- Type: agency document (database). Issuing body: SCB. Date: tables updated 2026-12-08 and 2026-12-14.
- URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/BE/BE0101/BE0101A/FolkmangdNovCKM (tax rates: https://api.scb.se/OV0104/v1/doris/sv/ssd/OE/OE0101/Kommunalskatter2000)
- File: source-text/a-scb-folkmangd-2026-11-01.txt, source-text/a-scb-skattesatser-2026-2027.txt

**Fact:** Population (disclosure-protected official figures).
> 00 Riket | 2026 | 10622920 0162 Danderyd | 2026 | 32738 0180 Stockholm | 2026 | 1003979 0380 Uppsala | 2026 | 251243 0482 Flen | 2026 | 14859

Atlas translation: Whole country and the four municipalities.

**Fact:** Municipal tax rate, percent (third column after year: total, then municipal, then region).
> 0162 Danderyd | 2026 | 30.58 | 18.25 | 12.33 0162 Danderyd | 2027 | 30.43 | 18.15 | 12.28 0180 Stockholm | 2026 | 30.55 | 18.22 | 12.33 0180 Stockholm | 2027 | 30.50 | 18.22 | 12.28 0380 Uppsala | 2026 | 32.85 | 21.14 | 11.71 0380 Uppsala | 2027 | 32.85 | 21.14 | 11.71 0482 Flen | 2026 | 33.10 | 22.27 | 10.83 0482 Flen | 2027 | 33.80 | 22.27 | 11.53

Atlas translation: Municipal rates 2026 to 2027: Danderyd 18.25 to 18.15; Stockholm 18.22 unchanged; Uppsala 21.14 unchanged; Flen 22.27 unchanged.

### A11. State budget 2027, expenditure area 25: Riksdag decision on 2026/27:FiU3

- Type: agency document (Riksdag committee report page and report; decided). Issuing body: Riksdag. Date: decided 2026-12-18.
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/utgiftsomrade-25-allmanna-bidrag-till-kommuner_he01fiu3/
- File: source-text/a-fiu3-riksdagen-sida.txt, source-text/a-fiu3-2026-27.txt

**Fact:** Total of area 25 and approval.
> Totalt cirka 181,9 miljarder kronor ur statens budget för 2027 går till utgiftsområdet Allmänna bidrag till kommuner. Riksdagen sa ja till regeringens förslag i budgetpropositionen för hur pengarna inom utgiftsområdet ska fördelas.

> Betänkandet beslutades i kammaren 18 december 2026.

Atlas translation: About SEK 181.9 billion of the 2027 state budget goes to general grants to municipalities. The Riksdag approved the government's proposed distribution. Decided in the chamber 18 December 2026.

**Fact:** Appropriation 1:1 (thousand kronor).
> Kommunalekonomisk utjämning | 175 360 793

Atlas translation: Municipal financial equalization: SEK 175,360,793,000.

### A12. Budget bill 2027, expenditure area 25: split municipalities/regions

- Type: bill (government budget bill; its figures were approved by A11). Issuing body: Government. Date: submitted 2026-11-12.
- URL: https://www.regeringen.se/contentassets/8fc046c8c0af47b487c3263425c3780a/utgiftsomrade-25-allmanna-bidrag-till-kommuner.pdf
- File: source-text/a-prop-2026-27-1-uo25.txt
- Pinpoint: pp. 17-19 (amounts in SEK million for the split).

**Fact:** Split of 1:1.
> Summa 125 763 126 697 127 456 49 597 50 533 50 557

> Regeringen föreslår att 175 360 793 000 kronor anvisas under anslaget 1:1 Kommunalekonomisk utjämning för 2027.

Atlas translation: Total (2027, 2028, 2029 for municipalities, then for regions): municipalities SEK 125,763 million and regions SEK 49,597 million in 2027. "The government proposes SEK 175,360,793,000 under appropriation 1:1 for 2027." The municipal figure matches SCB's national net (A9).

### A13. State budget 2027, expenditure area 16: Riksdag decision on 2026/27:UbU1

- Type: agency document (Riksdag committee report page; decided). Issuing body: Riksdag. Date: decided 2026-12-17.
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/utgiftsomrade-16-utbildning-och_he01ubu1/
- File: source-text/a-ubu1-riksdagen-sida.txt

**Fact:** The government's distribution was approved.
> Riksdagen sa ja till regeringens förslag i budgetpropositionen för 2027 om hur pengarna inom utgiftsområdet ska fördelas.

> Betänkandet beslutades i kammaren 17 december 2026.

Atlas translation: The Riksdag approved the government's proposal in the 2027 budget bill on how the money in the area is distributed. Decided in the chamber 17 December 2026.

### A14. Budget bill 2027, expenditure area 16: school grant appropriations

- Type: bill (figures approved by A13). Issuing body: Government. Date: submitted 2026-11-12.
- URL: https://www.regeringen.se/contentassets/8fc046c8c0af47b487c3263425c3780a/utgiftsomrade-16-utbildning-och-universitetsforskning.pdf
- File: source-text/a-prop-2026-27-1-uo16.txt
- Pinpoint: p. 8 (appropriation table), pp. 81-83.

**Fact:** Appropriations (thousand kronor).
> 1:13 Bidrag till lärarlöner 4 875 000

> 1:15 Statligt stöd för stärkt kunskapsutveckling 8 544 600

Atlas translation: Teacher salary grant SEK 4,875,000,000; strengthened knowledge development grant (the "knowledge grant") SEK 8,544,600,000.

**Fact:** Purpose and changes to 1:15.
> Anslaget får användas för utgifter för statsbidrag som syftar till att stärka kunskaps- utvecklingen i förskoleklassen, grundskolan och fritidshemmet.

> De principer som tillämpats vid utformningen av denna proposition innebär att den tillfälliga förstärkningen av Kunskapsbidraget upphör vid årsskiftet 2026. Anslaget minskas därför med 820 000 000 kronor fr.o.m. 2027.

> innebär tillämpningen av principerna också att den tidigare beräknade minskningen av anslaget med 961 400 000 kronor för förändrade nivåer av Kunskapsbidraget inte genomförs utan medel tillförs anslaget även 2027.

Atlas translation: The appropriation funds grants to strengthen learning in preschool class, compulsory school and leisure-time centres. Under the principles used for this bill (a caretaker government), the temporary boost ends at the turn of 2026 (minus SEK 820 million), and an earlier planned cut of SEK 961.4 million is not carried out.

### A15. Ordinance (2018:49) on the knowledge grant: how it is shared out

- Type: statute (government ordinance, law in force). Issuing body: Government. Date: SFS 2018:49, amended through 2025:87.
- URL: https://data.riksdagen.se/dokument/sfs-2018-49.text
- File: source-text/a-sfs-2018-49.txt
- Pinpoint: ss. 1, 2, 4.

**Fact:** Frames proportional to a socio-economic index and pupil numbers.
> Bidragsramen ska bestämmas proportionellt utifrån huvudmannens indexvärde och elevantalet i aktuella skolformer hos huvudmannen. Grunden för indexvärdet ska vara ett av Statistiska centralbyrån beräknat socioekonomiskt index som omfattar alla huvudmän för förskoleklass eller grundskola.

Atlas translation: Each provider's grant frame is set in proportion to its index value and its pupil numbers. The index value rests on a socio-economic index, calculated by SCB, covering all providers of preschool class or compulsory school.

### A16. Skolverket: knowledge grant 2027 and grant frames

- Type: agency document. Issuing body: Swedish National Agency for Education (Skolverket). Date: frames 2026-05-25 (Dnr 2026:1668); page read 2027-01-01.
- URL: https://www.skolverket.se/styrning-och-ansvar/statsbidrag/hitta-statsbidrag/statsbidrag-for-starkt-kunskapsutveckling-2027 (frames: https://www.skolverket.se/download/18.3e7a86df19e631b9adac6/1779781165744/Bidragsramar%20f%C3%B6r%20statsbidraget%20f%C3%B6r%20st%C3%A4rkt%20kunskapsutveckling%202027.pdf)
- File: source-text/a-skolverket-statsbidrag-2027.txt, source-text/a-skolverket-bidragsramar-2027.txt

**Fact:** Current frames total, and pending update.
> Det totala beloppet för bidraget år 2027 är 7 583 200 000 kronor. Beloppet är lägre jämfört med tidigare år. Om regeringen beslutar om en höjning av anslaget för statsbidraget uppdaterar vi bidragsramarna.

> Ansökan är öppen 15 januari–15 februari 2027

Atlas translation: The total for 2027 is SEK 7,583,200,000, lower than earlier years; if the government raises the appropriation the frames will be updated. Applications are open 15 January to 15 February 2027.

**Fact:** Frames for the four municipalities (own schools).
> DANDERYDS KOMMUN 9 358 625 kr FLENS KOMMUN 14 507 471 kr

> STOCKHOLMS KOMMUN 384 681 185 kr UPPSALA KOMMUN 123 852 089 kr

Atlas translation: Grant frames in kronor.

Difference to note: appropriation SEK 8,544,600,000 (A14) against frames of SEK 7,583,200,000 here, a gap of SEK 961,400,000. The page had not been updated for the Riksdag's decision. Do not state the frames as final.

### A17. Stockholm: budget 2027 (per-pupil amounts)

- Type: agency document (adopted municipal budget). Issuing body: Stockholm Municipal Council. Date: decided 15-16 December 2026, Dnr KS 2026/889.
- URL: https://start.stockholm/globalassets/start/om-stockholms-stad/sa-anvands-dina-skattepengar/stadens-budget-ar-fran-ar/stockholms-stads-budget-2027.pdf
- File: source-text/a-stockholm-budget-2027.txt
- Pinpoint: annex 6 (school standard amounts); the area section for the education committee (UtbN:2, about p. 163).

**Fact:** Adoption.
> behandlades av kommunfullmäktige den 15 och 16 december 2026. Kommunfullmäktige beslutade i enlighet med kommunstyrelsens förslag.

Atlas translation: Considered by the council 15 and 16 December 2026; the council decided as the executive board proposed.

**Fact:** Basic standard amount per pupil (kronor; 2026, 2027 spring, 2027 autumn).
> Grundschablon skolår 0-3 102 348 105 519 107 165 Grundschablon skolår 4-6 104 622 107 125 108 796 Grundschablon skolår 7-9 121 681 124 591 131 880

Atlas translation: Years 0-3, 4-6, 7-9.

**Fact:** The autumn amounts are conditional.
> Schablonnivåerna för höstterminen är villkorade utifrån att regleringen av lärares undervisningstid träder i kraft enligt plan.

Atlas translation: The autumn levels depend on the regulation of teachers' teaching time taking effect as planned; otherwise the spring levels apply all year unless the council decides otherwise.

**Fact:** Amount paid to independent schools, spring term (amount, VAT compensation, total).
> Peng skolår 0-3 Peng skolår 4-6 105 519 107 125 6 331 6 428 111 850

> Peng skolår 7-9 124 591 7 475 132 066

Atlas translation: Years 0-3: 105,519 + 6,331 = 111,850. Years 4-6: 107,125 + 6,428 = 113,553 (the total sits on the next line of the extract). Years 7-9: 124,591 + 7,475 = 132,066.

### A18. Stockholm: education committee plan 2026 and provider page (method; 2026 figures)

- Type: agency document. Issuing body: Stockholm education committee and City of Stockholm. Date: plan decided for 2026 (meeting 2025-12-11); page read 2027-01-01.
- URL: https://meetingspublic.stockholm.se/welcome-sv/namnder-styrelser/utbildningsnamnden/mote-2025-12-11/agenda/verksamhetsplan-2026-utbildningsnamndenpdf?downloadMode=open (provider page: https://leverantor.stockholm/fristaende-forskola-skola/grundskola/ersattning/)
- File: source-text/a-stockholm-vp-utbn-2026.txt, source-text/a-stockholm-leverantor-ersattning.txt
- Pinpoint: plan pp. 64-68.

**Fact:** Same standard amount for municipal and independent schools (2026 plan).
> Schablonen är olika för olika årskurser, men samma belopp gäller oavsett huvudman, det vill säga om eleven går i en kommunal skola eller i en fristående skola.

> För elever i kommunala grundskolor i Stockholms stad (egen regi) har kommunfullmäktige beslutat att minst 71 procent av schablonbeloppet ska betalas ut till grundskolorna.

Atlas translation: The standard amount differs by year group but is the same whatever the provider. For municipal schools, at least 71 percent of it is paid out to the schools (the rest funds premises, central administration, some IT and principals' salaries).

**Fact:** Structural and socio-economic compensation (2026, not 2027).
> Strukturersättningen för grundskola uppgår till 2 591,1 mnkr

> Resterande 1 464,1 mnkr av strukturersättningen fördelas till skolor i egen regi och till fristående skolor enligt den socioekonomiska modellen.

> viktas mot följande variabler: invandringsår, vårdnadshavares utbildningsbakgrund, om vårdnadshavaren uppbär ekonomiskt bistånd, familjesituation, vårdnadshavarnas inkomst,

> Modellen innehåller en fördelning av ett basbelopp på 2 600 kr per elev för att garantera en miniminivå av ersättning för varje skola.

Atlas translation: Structural compensation for compulsory school is SEK 2,591.1 million; SEK 1,464.1 million of it follows the socio-economic model in both municipal and independent schools, weighted by year of immigration, guardians' education, income support, family situation, income (also school and housing environment). A base of SEK 2,600 per pupil guarantees each school a minimum.

**Fact:** Current provider description of the method.
> Resursfördelningen görs utifrån en prognos över hur många av skolans elever som beräknas uppnå behörighet till ett nationellt gymnasieprogram.

Atlas translation: Resources are distributed on a forecast of how many of the school's pupils will qualify for a national upper secondary programme.

### A19. Danderyd: 2027 rates (kronor per pupil per year)

- Type: agency document (municipal rate list, adopted by A20). Issuing body: Danderyd Municipal Council. Date: 2026-11.
- URL: https://meetingsplus.danderyd.se/valkommen-till-danderyds-kommuns-motesportal-sv/namnder-styrelser/kommunfullmaktige/kommunfullmaktige-2026-11-09-och-2026-11-12-budget/agenda/ersattningsnivaer-till-anordnare-av-verksamhet-inom-pedagogisk-verksamhet-2027pdf?downloadMode=open
- File: source-text/a-danderyd-ersattningsnivaer-2027.txt
- Pinpoint: pp. 1-3.

**Fact:** Basic amounts.
> Förskoleklass 75 648 Årskurs 1–3 100 176 Årskurs 4–6 105 588 Årskurs 7–9 115 008

Atlas translation: Preschool class; years 1-3; 4-6; 7-9.

**Fact:** What is included and what is added.
> Ersättning för lokalkostnader ingår i ovanstående belopp utifrån kommunens genomsnittliga kostnader i motsvarande skolformer. Ersättning för administration ingår i ovanstående belopp med 3 procent. Momskompensation till fristående förskolor, pedagogisk omsorg, skolor och fritidshem tillkommer med 6 procent.

Atlas translation: Premises (at the municipality's average) and 3 percent administration are included; 6 percent VAT compensation is added for independent providers.

**Fact:** Mother-tongue supplement and resource-school structural grant.
> Modersmål grundskola 10 728

> Strukturbidrag per elev 57 660

Atlas translation: Mother tongue SEK 10,728; structural grant per pupil in resource schools SEK 57,660. The list shows no socio-economic supplement and no small-school supplement (that is an observation about this document, not a finding that none exists).

### A20. Danderyd: council decision on budget 2027

- Type: agency document (minutes). Issuing body: Danderyd Municipal Council. Date: meeting 2026-11-09 (and 11-12), § 149, KS 2026/0062.
- URL: https://meetingsplus.danderyd.se/committees/kommunfullmaktige/kommunfullmaktige-2026-11-09-och-2026-11-12-budget/protocol/protokoll-kf-2026-11-09-2026-11-12-gdpr-versionpdf?downloadMode=open
- File: source-text/a-danderyd-kf-protokoll-2026-11-09.txt
- Pinpoint: § 149, points 23 and 25.

**Fact:** Uprating and adoption of the rates.
> Kommunfullmäktige fastställer uppräkning av bidragsbelopp (peng) för pedagogisk omsorg och förskola med i genomsnitt 3 procent, och fritidshem, förskoleklass och grundskola med i genomsnitt 2,0 procent, och genomsnitt för gymnasiet med 2,5 procent.

> Kommunfullmäktige fastställer ersättningsnivåer (peng) enligt handling: Ersättningsnivåer till anordnare av verksamhet inom förskola, pedagogisk omsorg, förskoleklass, grundskola, fritidshem och anpassad grundskola 2027.

Atlas translation: The council sets an average uprating of 2.0 percent for leisure-time centres, preschool class and compulsory school, and adopts the 2027 rate list.

### A21. Flen: resource allocation model with grant amounts 2027

- Type: agency document (committee papers; the model is adopted by A22). Issuing body: Flen child, education and culture committee. Date: 2026-12-17, BUK/2026:226.
- URL: https://flen.se/download/18.244461e21a24ff26f772050a/1796996089182/Kallelse%202026-12-17.pdf
- File: source-text/a-flen-bukn-kallelse-2026-12-17.txt
- Pinpoint: "Resursfördelningsmodell" appendix, pp. 53-57 of the meeting packet.

**Fact:** Per-pupil amounts. Preschool class columns: own schools, inter-municipal, independent.
> Undervisning 26 121 26 121 26 121 Måltider 10 451 10 451 10 451 Läromedel 1 097 1 097 1 097 Lokalkostnad 21 525 21 525 21 525 Elevhälsa 6 911 6 911 6 911 Admin egen regi −1 344 −1 344 Summa 66 105 64 761 64 761 Admin (3%) 1 943 1 943 Moms (6%) 4 002 Bidragsbelopp 66 105 66 703 70 706

Atlas translation: Teaching, meals, learning materials, premises, pupil health, less own-administration; 3 percent administration and 6 percent VAT for outside providers. Totals: 66,105 own; 66,703 other municipality; 70,706 independent.

**Fact:** Compulsory school. Columns: own 1-6, own 7-9, inter-municipal 1-6, 7-9, independent 1-6, 7-9.
> Summa 102 995 108 376 101 038 106 419 101 038 106 419 Admin (3%) 3 031 3 193 3 031 3 193 Moms (6%) 6 244 6 577 Bidragsbelopp 102 995 108 376 104 069 109 612 110 314 116 189

Atlas translation: Independent schools: SEK 110,314 (years 1-6) and 116,189 (7-9).

**Fact:** Small-school grant.
> - 17 500 kronor per elev och år till grundskolor med 1-80 elever - 14 000 kronor per elev och år till grundskolor med 81-140 elever

Atlas translation: SEK 17,500 per pupil for schools with 1-80 pupils and 14,000 for 81-140, outside the town of Flen.

**Fact:** Socio-economic compensation.
> Den totala socioekonomiska ersättningen uppgår till ca 35 miljoner kronor år 2027, varav 20 miljoner är en tillfällig politisk prioritering. Ersättningen utgår från den socioekonomiska strukturen och baseras på kön, föräldrarnas utbildningsnivå, biståndsbehov, utländsk bakgrund, om eleven bor med en eller två vårdnadshavare samt skolans betygsstatistik de senaste åren.

Atlas translation: About SEK 35 million in 2027, of which 20 million is a temporary political priority; based on sex, parents' education, income support, foreign background, one or two guardians at home and the school's recent grades.

Share of all school money: not stated.

### A22. Flen: committee minutes adopting the 2027 model and small-school criteria

- Type: agency document (minutes). Issuing body: Flen child, education and culture committee. Date: 2026-12-17, §§ 67 and 69.
- URL: https://flen.se/download/18.3870698c1a2787f78d8126d3/1797508899767/Protokoll%202026-12-17%20%C2%A7%C2%A7%2066-73.pdf
- File: source-text/a-flen-bukn-protokoll-2026-12-17.txt

**Fact:** Adoption (§ 69).
> att anta Flens kommuns resursfördelningsmodell med bidragsbelopp för 2027.

> Elevpengen består av undervisning, måltider, läromedel och lokalkostnader.

> Den socioekonomiska strukturersättningen för grundskola och förskoleklass uppgår 2027 till 35 miljoner kronor, varav 20 miljoner är en tillfällig politisk prioritering.

Atlas translation: The committee adopts the 2027 model. The per-pupil amount consists of teaching, meals, materials and premises. Socio-economic compensation for compulsory school and preschool class is SEK 35 million in 2027, 20 million of it temporary.

**Fact:** Small-school criteria (§ 67).
> att fastställa kriterier för strukturbidrag till små skolor enligt förslag nedan.

Atlas translation: The committee sets the criteria for structural grants to small schools.

### A23. Uppsala: amounts 2027

- Type: agency document. Issuing body: Uppsala education administration. Date: 2026-11-26, UBN-2026-02213.
- URL: https://utforareskola.uppsala.se/globalassets/utforare-skola/dokument/ersattningar-och-bidrag/ersattningar-inom-pedagogisk-verksamhet-2027-belopp.pdf
- File: source-text/a-uppsala-ersattningar-2027-belopp.txt
- Pinpoint: tables 10, 14, 56; annex 4.

**Fact:** Basic amounts, excluding VAT (amount, 3 percent administration, total).
> Förskoleklass 64 829 1 945 66 774 Årskurs 1–3 83 197 2 496 85 693 Årskurs 4–6 94 270 2 828 97 098 Årskurs 7–9 109 709 3 291 113 000

> Samtliga ersättningar anges exklusive moms.

Atlas translation: Preschool class, years 1-3, 4-6, 7-9. All amounts exclude VAT.

**Fact:** Average structural (socio-economic) supplement, mother tongue, rural schools.
> Genomsnittlig strukturersättning för grundskola är 10 422 kr per elev och år.

> Modersmål 10 119

> Liten skola F - 6 229 500 Liten skola 7 - 9 306 000 Större skola F - 6 114 750 Större skola 7 - 9 153 000

Atlas translation: Average structural supplement for compulsory school SEK 10,422 per pupil; mother tongue 10,119; rural school support per year-stage and year (small school years F-6 229,500, and so on).

### A24. Uppsala: description of the 2027 method

- Type: agency document. Issuing body: Uppsala education administration. Date: 2026.
- URL: https://utforareskola.uppsala.se/globalassets/utforare-skola/dokument/ersattningar-och-bidrag/beskrivning-av-ersattningar-inom-pedagogisk-verksamhet-2027.pdf
- File: source-text/a-uppsala-beskrivning-2027.txt
- Pinpoint: ss. 2, 4, 7.

**Fact:** Structural supplement method.
> Strukturersättningen grundar sig på den socioekonomiska sammansättningen av barn/elever inskrivna i respektive enhet.

> Den risk som skattas är att eleven inte har uppnått behörighet till gymnasieskolans yrkesprogram och/eller inte fått godkänt i minst två ämnen i årskurs 9.

Atlas translation: The supplement rests on the socio-economic mix of pupils in each unit. The risk estimated is that a pupil does not qualify for an upper secondary vocational programme and/or does not pass at least two subjects in year 9.

**Fact:** Premises.
> Lokalkostnaden per barn och elev grundar sig på den kommunala huvudmannens budgeterade lokalkostnad samt det budgeterade barn- och elevantalet för det kommande budgetåret.

Atlas translation: Premises cost per child or pupil rests on the municipal provider's budgeted premises cost and budgeted pupil numbers for the coming year.

### A25. Upper secondary (short): Education Act ch. 16 and Skolverket's national price list

- Type: statute and agency regulation (law in force). Issuing body: Riksdag; Skolverket. Date: SKOLFS 2026:7, decided 2026-01-29, for 2026.
- URL: https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2026:7/pdf (page: https://www.skolverket.se/styrning-och-ansvar/anordna-utbildning/anordna-gymnasieutbildning/riksprislistan-for-ersattning-till-fristaende-skolor/riksprislistan)
- File: source-text/a-skolfs-2026-7.txt, source-text/a-skolverket-riksprislista-2026.txt, source-text/sfs-2010-800.txt

Correction to the lead: SKOLFS 2026:7 is the price list for 2026, not 2027. No 2027 list was found on 2027-01-01.

**Fact:** Grant duty (Education Act 16:52).
> Hemkommunen ska lämna bidrag till huvudmannen för varje elev på ett nationellt program vid skolenheten

Atlas translation: The home municipality pays a grant for each pupil in a national programme at the unit (subject to the conditions in s. 52).

**Fact:** What the price list is for.
> Riksprislistan innehåller de grundbelopp per elev, program och inriktning som kommunerna ska betala till enskilda huvudmän när en elev har antagits till en utbildning som hemkommunen inte erbjuder själv eller i samverkan med andra kommuner.

Atlas translation: The list gives basic amounts per pupil, programme and specialisation that municipalities pay independent providers when a pupil is admitted to education the home municipality does not offer itself or jointly.

**Fact:** Examples, 2026 (excluding and including meals; amounts include VAT).
> El- och energiprogrammet | 141 800 | 148 700 | Ekonomiprogrammet | 95 200 | 102 000

> Alla belopp som redovisas är inklusive moms.

Atlas translation: Electricity and energy SEK 141,800 / 148,700; Economics 95,200 / 102,000. All amounts include VAT.

### A26. Preschool (short): maximum fee

- Type: agency document and government ordinance (law in force). Issuing body: Skolverket; Government. Date: page updated 2026-12; SFS 2001:160.
- URL: https://www.skolverket.se/styrning-och-ansvar/statsbidrag/hitta-statsbidrag/statsbidrag-for-maxtaxa-2027
- File: source-text/a-skolverket-maxtaxa-2027.txt

**Fact:** 2027 ceilings.
> Högsta avgiftsgrundande inkomst för 2027 är 53 920 kronor.

> För det första barnet är avgiftstaket 3 procent, men högst 1 618 kronor.

Atlas translation: The highest income on which fees are based in 2027 is SEK 53,920 a month; the preschool fee for the first child is at most 3 percent, and no more than SEK 1,618.

Preschool and leisure-time grants to independent providers follow the same basic-amount model (A5, s. 5). State budget appropriation 1:7 (maximum fee) is SEK 6,260,000,000 (A14 file, p. 8).

**Rebuild**

`python3 -I research/sweden/rebuild.py` (output 2027-01-01).

Income equalization 2027, kronor per resident. The main session changed the script to use SCB's published tax base per resident (A9, table 2, column D), which gives: Stockholm -7,559.8 (published -7,560), Danderyd -40,088.4 (-40,088), Flen 19,729.5 (19,729), Uppsala 9,970.6 (9,971). The researcher's first version used the official population count, which differs from the count SCB uses, and missed Flen by SEK 2.9.

Per-pupil amounts paid to independent schools, 2027:

- Flen, from parts (A21): preschool class 70,706 published and computed; years 1-6 110,314 published, 110,313 computed (rounding); years 7-9 116,189 both.
- Stockholm, standard amount plus 6 percent (A17): all six amounts match within 1 krona.

Not rebuilt: cost equalization and the school standard cost (the per-child costs and population shares are not published at full precision in the sources saved); Danderyd and Uppsala totals including VAT (neither publishes a total to compare with); the derivation of any municipality's teaching amount from its budget (the budgeted totals and pupil counts behind it are not published in these documents).

**Not found**

- Text of the old ch. 9 (preschool class, including its grant sections) that still applies before 1 July 2028: the consolidated act shows ch. 9 as repealed. Uppsala cites ch. 9 ss. 19-20; not quoted here.
- A separate School Ordinance rule on inter-municipal compensation for compulsory school: not checked beyond the Act (ch. 10 s. 34).
- SCB's method description for the final 2027 results: only the preliminary edition was found.
- Tax Agency preliminary decision for 2027: not due until 20 January 2027.
- Skolverket grant frames updated for the Riksdag's decision (A16).
- National price list for 2027 (upper secondary): searched Skolverket's page and SKOLFS; latest is 2026.
- Stockholm education committee's 2027 plan and 2027 socio-economic amounts: not published when checked (2026-12-10 committee agenda had other items). The 2027 budget mentions a review of structural compensation.
- Small-school supplement in Stockholm and Danderyd, and socio-economic supplement in Danderyd: none seen in the documents read; not a finding that none exists.
- Socio-economic share of total school money for any of the four municipalities.
- Date on which Uppsala's education committee adopted A23: the document is dated 2026-11-26; the decision minutes were not opened.

**Conflicts**

- Knowledge grant 2027: appropriation SEK 8,544,600,000 (A14) and Skolverket frames SEK 7,583,200,000 (A16). Skolverket's page explains the difference as not yet updated.

No site refused automated requests.

## Part B: spending, revenue and history

Accessed 2027-01-01. Quotes are verbatim from the saved texts (whitespace collapsed; cut from those files by script). "mnkr" = million kronor; "tkr" = thousand kronor. SCB = Statistics Sweden.

**Notes for the drafter (read first)**

- **2025 compulsory school, by provider (SCB, mnkr):** municipal 133,425; independent 24,276; Sami school (state) 45; total 162,091. Sum of the three is 157,746. The 4,345 difference is school transport (4,264, not split by provider) plus 81 that no provider row carries (157,827 total excluding transport, less 157,746). Skolverket's footnote says the total includes school transport and newly started or closed independent schools. The 81 is my subtraction.
- **Matches:** Skolverket's "drygt 133" and "knappt 24,3" billion agree with SCB. Totals agree for preschool, compulsory and upper secondary school.
- **Conflicts:** (1) preschool class: Skolverket 9,678,228 tkr, SCB 9,676 mnkr. (2) Leisure-time centres: Skolverket 23,811,643 tkr and SCB table UtbKostForskola 23,812 mnkr, but SCB table UtbKostSkolformer 25,724 mnkr (a wider line; definition not checked). (3) Cost per pupil 2023: the Skolverket overview gives inflation-adjusted figures, not comparable with the 2025 ones. (4) SOU 2022:53 says in one place that the sector grant came in 1993 and elsewhere that it was removed in 1993 (it ran 1991-1993). (5) Revenue shares: SKR's tax share (66.8 percent) is on SKR's own basis and does not follow from the raw SCB income-statement lines.
- **Leads corrected:** the duty to distribute resources by need came in **2014** (act 2014:458, then 2 kap. 8 a §), not 2018; act 2018:608 renumbered it to 8 b §. The 75 percent floor took effect 1 July 1995 and the "same grounds" rule in 1997 (in force 1 January, applied from 1 July).
- **Preschool class law:** the consolidated Education Act shows chapter 9 (preschool class) as repealed by act 2025:729, although the old rules still apply until 1 July 2028. The chapter 9 wording, including its fee rule, is therefore not in the saved text.
- **Pending law:** no government bill on a national funding norm was found. The 2027 budget's expenditure area 16 and finance plan were searched for "skolpeng", "resursfördel", "vinstförbud", "förstatlig" and similar: no school-funding bill is announced.

**1. Spending in 2025**

### B1. Kostnader för skolväsendet och annan pedagogisk verksamhet 2025

- Type: agency document (official statistics)
- Issuing body: Skolverket (National Agency for Education)
- Date: 2026-09-29, Dnr 2026:2729
- URL: https://www.skolverket.se/download/18.615052d71a0adaf499e4b1f6/1790336879514/pdf13436.pdf (landing page https://www.skolverket.se/publikationer?id=13436) (accessed 2027-01-01)
- Pinpoint: PDF pages 4-19
- File: b-skolverket-kostnader-2025.txt

**Fact:** Total 2025 cost of preschool, leisure-time centres, other pedagogical activity, schools and municipal adult education (p. 7).

> Under verksamhetsåret 2025 uppgick den totala kostnaden för förskola, fritidshem, annan pedagogisk verksamhet, skola och kommunal vuxenutbildning till drygt 371,9 miljarder kronor. I jämförelse med 2024 har kostnaden ökat med knappt 1,1 miljarder kronor i fasta priser, en ökning motsvarande 0,3 procent.

Atlas translation: In 2025 the total cost of preschool, leisure-time centres, other pedagogical activity, schools and municipal adult education was just over SEK 371.9 billion. Compared with 2024 it rose by just under SEK 1.1 billion in fixed prices, 0.3 percent.

**Fact:** What the statistics cover and how they are collected (p. 5).

> Statistiken över kostnader ingår i Sveriges officiella statistik och avser kostnader under kalenderåret 2025 för förskola, fritidshem, annan pedagogisk verksamhet, skola och kommunal vuxenutbildning, inklusive sfi. Skolverket begär in uppgifter från kommunala och enskilda huvudmän via Statistiska centralbyrån (SCB).

Atlas translation: The cost statistics are part of Sweden's official statistics and cover calendar year 2025 costs for preschool, leisure-time centres, other pedagogical activity, schools and municipal adult education, including Swedish for immigrants. Skolverket collects data from municipal and independent providers through Statistics Sweden.

**Fact:** How independent schools are financed (p. 5).

> Fristående grund- och gymnasieskolor finansierar sin verksamhet i huvudsak genom bidrag från elevernas hemkommuner.

Atlas translation: Independent compulsory and upper secondary schools finance their activity mainly through grants from the pupils' home municipalities.

**Fact:** Compulsory school 2025: total, municipal, independent (p. 10).

> År 2025 uppgick den totala kostnaden för grundskolan till nästan 162,1 miljarder kronor.6 I fasta priser motsvarar det en ökning med 0,8 procent jämfört med föregående år. Antalet elever i grundskolan har samtidigt minskat med 0,9 procent medan antalet lärare omräknat till heltidstjänster är oförändrad. Merparten av den totala kostnaden år 2025 avsåg kommunal grundskola, drygt 133 miljarder kronor. För fristående grundskolor var kostnaden knappt 24,3 miljarder kronor, vilket motsvarar 15 procent av den totala kostnaden för grundskolan. Denna andel är i nivå med tidigare år.

Atlas translation: In 2025 total compulsory-school cost was almost SEK 162.1 billion. In fixed prices that is 0.8 percent up on the year before... Most of it was municipal compulsory school, just over SEK 133 billion. Independent compulsory schools cost just under SEK 24.3 billion, 15 percent of the total.

**Fact:** What the total includes (p. 10, footnote 6).

> 6 Inklusive kostnad för skolskjuts och nystartade eller nedlagda fristående skolor.

Atlas translation: Including cost of school transport and newly started or closed independent schools.

**Fact:** Preschool class, adapted schools, adult education (p. 8).

> Den kommunala vuxenutbildningen3 står för 3 procent (11,2 miljarder), anpassad grund- och gymnasieskola för 3,8 procent (14,2 miljarder) och förskoleklass för 2,6 procent (9,7 miljarder).

Atlas translation: Municipal adult education accounts for 3 percent (SEK 11.2 billion), adapted compulsory and upper secondary school 3.8 percent (14.2 billion) and preschool class 2.6 percent (9.7 billion).

**Fact:** Preschool class and compulsory school exact totals and per pupil (annex, p. 19; the text layout runs the columns together).

> Förskoleklass Komvux Total kostnad Total kostnad (tkr) per elev (kr) Kostnad 2025 9 678 228 82 900 Faktisk 2024 9 620 456 80 948

Atlas translation: Preschool class 2025: SEK 9,678,228 thousand, SEK 82,900 per pupil (2024: 9,620,456 thousand; 80,948).

**Fact:** Compulsory school exact total (annex, p. 19).

> Kostnad 2025 162 091 258 146 900

Atlas translation: Compulsory school cost 2025: SEK 162,091,258 thousand; SEK 146,900 per pupil.

**Fact:** Preschool and upper secondary exact totals (annex, p. 19).

> Kostnad 2025 93 250 259 195 900

Atlas translation: Preschool 2025: SEK 93,250,259 thousand; SEK 195,900 per child.

**Fact:** Upper secondary exact total (annex, p. 19).

> Kostnad 2025 54 982 642 148 100

Atlas translation: Upper secondary school 2025: SEK 54,982,642 thousand; SEK 148,100 per pupil.

**Fact:** Upper secondary by provider (p. 14).

> År 2025 stod dessa för nästan 70 procent (motsvarande knappt 37,4 miljarder kronor) av den totala kostnaden för gymnasieskolan. Gymnasieskolor med enskild huvudman kostade sammanlagt drygt 15,5 miljarder kronor, vilket motsvarar 29 procent av den totala kostnaden för gymnasieskolan.

Atlas translation: In 2025 municipal providers had almost 70 percent (just under SEK 37.4 billion) of upper secondary cost. Independent upper secondary schools cost just over SEK 15.5 billion, 29 percent.

**Fact:** Cost per pupil, municipal and independent compulsory school, 2025 (p. 11).

> År 2025 kostade en elev i fristående grundskola i genomsnitt 131 700 kronor medan den genomsnittliga kostnaden för en elev i grundskola med kommunal huvudman låg på 145 300 kronor.

Atlas translation: In 2025 a pupil in an independent compulsory school cost on average SEK 131,700; the average for a pupil in a municipal one was SEK 145,300.

**Fact:** Average home-municipality payment per pupil to independent compulsory schools, 2025 (p. 12).

> Den genomsnittliga ersättningen per elev från hemkommuner till grundskolor med enskild huvudman var 117 800 kronor år 2025, en ökning med 1,6 procent jämfört med år 2024 i fasta priser.

Atlas translation: The average payment per pupil from home municipalities to independent compulsory schools was SEK 117,800 in 2025, up 1.6 percent on 2024 in fixed prices.

**Fact:** Caution on comparing municipal and independent: stated by Skolverket for preschool only (p. 5).

> Vad gäller förskolor är kostnaderna för fristående och kommunala förskolor inte helt jämförbara. För fristående förskolor finns det endast uppgifter om kommunal ersättning till verksamheten, inte om den totala kostnaden.

Atlas translation: For preschools, costs of independent and municipal ones are not fully comparable. For independent preschools there are only data on the municipal payment, not on total cost.

### B2. SCB statistics database, tables UF/UF0514: UtbKostGrundGym (compulsory and upper secondary), calendar year 2025

- Type: agency document (official statistics database)
- Issuing body: Statistics Sweden (SCB)
- Date: updated 2026-11-25
- URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/UF/UF0514/UtbKostGrundGym (accessed 2027-01-01)
- Pinpoint: rows for year 2025; columns: mnkr current, mnkr fixed, SEK per pupil current, SEK per pupil fixed
- File: b-scb-UtbKostGrundGym-2025.txt

**Fact:** Compulsory school, all providers.

> grundskola | samtliga huvudmän | total kostnad | 2025 | 162091 | 162091 | 146900 | 146900

Atlas translation: All providers: SEK 162,091 million; 146,900 per pupil.

**Fact:** All providers excluding school transport.

> grundskola | samtliga huvudmän | total kostnad exklusive skolskjutsar | 2025 | 157827 | 157827 | 143000 | 143000

Atlas translation: Excluding school transport: SEK 157,827 million; 143,000 per pupil.

**Fact:** School transport.

> grundskola | samtliga huvudmän | skolskjutsar/reseersättning | 2025 | 4264 | 4264 | 3900 | 3900

Atlas translation: School transport and travel allowances: SEK 4,264 million.

**Fact:** Municipal.

> grundskola | kommunal huvudman | total kostnad | 2025 | 133425 | 133425 | 145300 | 145300

Atlas translation: Municipal provider: SEK 133,425 million; 145,300 per pupil.

**Fact:** Independent.

> grundskola | fristående huvudman | total kostnad | 2025 | 24276 | 24276 | 131700 | 131700

Atlas translation: Independent provider: SEK 24,276 million; 131,700 per pupil.

**Fact:** State-run Sami school.

> grundskola | sameskola | total kostnad | 2025 | 45 | 45 | 232000 | 232000

Atlas translation: Sami school: SEK 45 million; 232,000 per pupil.

**Fact:** Upper secondary, all.

> gymnasieskola | samtliga huvudmän | total kostnad | 2025 | 54983 | 54983 | 148100 | 148100

Atlas translation: Upper secondary, all: SEK 54,983 million.

**Fact:** Upper secondary, municipal.

> gymnasieskola | kommunal huvudman | total kostnad | 2025 | 37356 | 37356 | 148400 | 148400

Atlas translation: Municipal: SEK 37,356 million.

**Fact:** Upper secondary, independent.

> gymnasieskola | fristående huvudman | total kostnad | 2025 | 15502 | 15502 | 132600 | 132600

Atlas translation: Independent: SEK 15,502 million.

**Fact:** Upper secondary, regional.

> gymnasieskola | regional huvudman | total kostnad | 2025 | 588 | 588 | 253700 | 253700

Atlas translation: Regional: SEK 588 million.

### B3. SCB statistics database, table UtbKostForskola (preschool, preschool class, leisure-time centres), 2025

- Type: agency document (official statistics database)
- Issuing body: Statistics Sweden (SCB)
- Date: updated 2026-11-25
- URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/UF/UF0514/UtbKostForskola (accessed 2027-01-01)
- Pinpoint: rows for 2025
- File: b-scb-UtbKostForskola-2025.txt

**Fact:** Preschool class, all providers.

> förskoleklass | samtliga huvudmän | total kostnad | 2025 | 9676 | 9676 | 82900 | 82900

Atlas translation: All: SEK 9,676 million; 82,900 per pupil.

**Fact:** Preschool class, independent.

> förskoleklass | fristående | total kostnad | 2025 | 1557 | 1557 | 105800 | 105800

Atlas translation: Independent: SEK 1,557 million; 105,800 per pupil.

**Fact:** Preschool class, municipal.

> förskoleklass | kommunal | total kostnad | 2025 | 8110 | 8110 | 79500 | 79500

Atlas translation: Municipal: SEK 8,110 million; 79,500 per pupil.

**Fact:** Preschool, independent.

> förskola | fristående | total kostnad | 2025 | 18157 | 18157 | 172800 | 172800

Atlas translation: Independent preschool: SEK 18,157 million (municipal payment only).

**Fact:** Preschool, municipal.

> förskola | kommunal | total kostnad | 2025 | 73881 | 73881 | 199200 | 199200

Atlas translation: Municipal preschool: SEK 73,881 million.

**Fact:** Leisure-time centres.

> fritidshem | samtliga huvudmän | total kostnad | 2025 | 23812 | 23812 | 48000 | 48000

Atlas translation: Leisure-time centres: SEK 23,812 million.

### B4. SCB statistics database, table UtbKostSkolformer, 2025 (special schools)

- Type: agency document (official statistics database)
- Issuing body: Statistics Sweden (SCB)
- Date: updated 2026-11-25
- URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/UF/UF0514/UtbKostSkolformer (accessed 2027-01-01)
- Pinpoint: rows for 2025; columns: mnkr current, mnkr fixed, share of GDP
- File: b-scb-UtbKostSkolformer-2025.txt

**Fact:** State special school.

> specialskola | 2025 | 796 | 796 | 0.0

Atlas translation: Special school: SEK 796 million.

**Fact:** Adapted compulsory school.

> anpassad grundskola | 2025 | 9801 | 9801 | 0.1

Atlas translation: Adapted compulsory school: SEK 9,801 million.

### B5. SCB quality declaration, Kostnader för utbildningsväsendet 2007-2025

- Type: agency document (method)
- Issuing body: Statistics Sweden (SCB)
- Date: 2026-11-25
- URL: https://www.scb.se/contentassets/f5dd72e3d39a4cc8b2c9ec721b3ca539/uf0514_kd_20072025_261125.pdf (accessed 2027-01-01)
- Pinpoint: section 5.2, p. 8; section 2, p. 5
- File: b-scb-uf0514-kvalitet.txt

**Fact:** SCB on comparing groups per pupil (s. 5.2).

> Eftersom kostnaderna för barn- och ungdomsskolan samlas in på liknande sätt och med samma variabler är det möjligt att jämföra dessa grupper per elev över tid.

Atlas translation: Because costs for children's and youth schooling are collected in a similar way with the same variables, these groups can be compared per pupil over time.

**Fact:** Who reports for independent schools (s. 2).

> Uppgifter från fristående skolor, sameskolan och svenska utlandsskolor samlas in från varje skola.

Atlas translation: Data from independent schools, the Sami school and Swedish schools abroad are collected from each school.

**2. Who pays**

### B6. Grundskolans ekonomi – en översikt (rapport 2025:16)

- Type: agency document (analysis report)
- Issuing body: Skolverket
- Date: 2025-06-25; rules of 2025, data for 2023
- URL: https://www.skolverket.se/download/18.5e8cb66197a1e39a70b0f3/1750937665059/pdf13293.pdf (accessed 2027-01-01)
- Pinpoint: pp. 5-6, 8-11, 15, 17
- Status: Estimate, with stated assumptions
- File: b-skolverket-grundskolans-ekonomi.txt

**Fact:** Headline estimate (p. 5).

> • De riktade statsbidragen står för ungefär 7 procent av kostnaderna. Givet antaganden om hur det generella statsbidraget används av kommuner går det att uppskatta statens del av finansieringen av grundskolan till ungefär 20 procent.

Atlas translation: Targeted state grants are about 7 percent of costs. Given assumptions about how municipalities use the general grant, the state's share of compulsory-school financing can be estimated at about 20 percent.

**Fact:** Basis of the report (p. 6).

> Rapporten utgår ifrån det regelverk som gäller 2025 och använder data från 2023.

Atlas translation: The report is based on the rules in force in 2025 and uses data from 2023.

**Fact:** 2023 totals (p. 8).

> Under 2023 uppgick kommunernas totala kostnader för grundskolan till cirka 152 miljarder kronor, vilket motsvarade drygt 18 procent av kommunernas totala verksamhetskostnader.8 Kostnaderna hos enskilda huvudmän uppgick till 22 miljarder kronor, vilket motsvarade knappt 15 procent av grundskolans totala kostnader.

Atlas translation: In 2023 municipalities' total compulsory-school cost was about SEK 152 billion, just over 18 percent of their total operating cost. Independent providers' costs were SEK 22 billion (the "8" in the passage is a footnote marker), just under 15 percent.

**Fact:** General grant estimate and its assumption (p. 9).

> Det generella statsbidraget till kommunerna uppgick totalt till 114 miljarder kronor under 2023.11 Under antagandet att det generella statsbidraget fördelas proportionellt i förhållande till kommunernas olika verksamhetskostnader, var cirka 21 miljarder kronor av grundskolans kostnader finansierade genom det generella statsbidraget. Det motsvarar nästan 14 procent av de 152 miljarder kronor som kommunerna spenderade på grundskolan under 2023.12 Detta är ett genomsnitt, det generella statsbidraget påverkas av en mängd faktorer som skiljer sig åt mellan kommuner, vilket innebär att andelen kan förväntas variera mellan kommuner.

Atlas translation: The general state grant to municipalities was SEK 114 billion in 2023. Assuming it is spread in proportion to municipalities' various operating costs, about SEK 21 billion of compulsory-school cost was financed by it: almost 14 percent of the SEK 152 billion. This is an average; the share can be expected to vary between municipalities.

**Fact:** Caveat on that estimate (p. 9, footnote 12).

> 12 Det är viktigt att betona att dessa siffror grundar sig på en uppskattning om kommunernas användning av det generella statsbidraget. I verkligheten kan andelen som går till grundskolan vara både högre och lägre.

Atlas translation: It is important to stress that these figures rest on an estimate of how municipalities use the general grant. In reality the share going to compulsory school may be higher or lower.

**Fact:** Targeted grants and their assumption (p. 11).

> År 2023 fanns det 79 olika riktade statsbidrag fördelade över olika skolformer, med en sammanlagd omfattning på knappt 24 miljarder kronor. Under antagandet att de riktade statsbidragen fördelas proportionellt i förhållande till kostnaderna för olika skolformer, motsvarade bidragen cirka 7 procent av de 152 miljarder kronor som kommunerna spenderade på grundskolan under 2023.

Atlas translation: In 2023 there were 79 targeted state grants across school forms, just under SEK 24 billion in all. Assuming they are spread in proportion to the costs of the school forms, they were about 7 percent of the SEK 152 billion spent on compulsory school in 2023.

**Fact:** Caveat on the targeted-grant assumption (p. 11, footnote 13).

> 13 Det här är ett osäkert antagande, eftersom det är möjligt att en större andel av de riktade statsbidragen avser grundskolan jämfört med andra skolformer. Det är dock förenat med svårigheter att beräkna omfattningen av de riktade statsbidragen uppdelat per skolform, då det för många bidrag saknas data som möjliggör en sådan uppdelning. I kapitel 4 görs ett försök att frångå detta antagande. En granskning av riktade statsbidrag för grundskolan (enligt räkenskapssammandraget) visar att de motsvarar 7,6 procent av den totala kostnaden, vilket tyder på att antagandet är rimligt.

Atlas translation: This is an uncertain assumption... A review of targeted grants for compulsory school (according to the accounts summary) shows they are 7.6 percent of total cost, which suggests the assumption is reasonable.

**Fact:** Per-pupil cost 2023 (inflation-adjusted to 2023) (p. 15).

> Diagram 2 visar att den genomsnittliga kostnaden per elev under 2023 var 121 700 kronor i fristående grundskolor, jämfört med 135 400 kronor i kommunala grundskolor.

Atlas translation: The average cost per pupil in 2023 was SEK 121,700 in independent and SEK 135,400 in municipal compulsory schools (school transport excluded, see p. 18 footnote 32).

**Fact:** Payment 2023 and share of cost covered (p. 15, footnote 29).

> 29 Det är värt att notera att den genomsnittliga ersättningen per elev från hemkommuner till grundskolor med enskild huvudman uppgick till 109 200 kronor år 2023, vilket innebär en minskning i fasta priser jämfört med 2021 och 2022. Ersättningen täcker knappt 90 procent av de totala kostnaderna per elev för grundskolor med enskild huvudman.

Atlas translation: The average payment per pupil from home municipalities to independent compulsory schools was SEK 109,200 in 2023... It covers just under 90 percent of those schools' total cost per pupil.

**Fact:** Caution on comparing provider types (p. 17, footnote 30).

> 30 Instruktionerna för hur kostnadsslaget Övrigt ska redovisas skiljer sig något mellan kommunala och enskilda huvudmän. Det kan bidra till att enskilda huvudmän redovisar lägre kostnader än kommunala huvudmän inom denna kategori.

Atlas translation: The instructions for reporting the cost type "Other" differ somewhat between municipal and independent providers. This may contribute to independent providers reporting lower costs than municipal ones in that category.

**3. Where municipalities' money comes from**

### B7. SCB, Räkenskapssammandrag: municipal income statement, whole country, 2025 (ResultKnN)

- Type: agency document (official statistics database)
- Issuing body: Statistics Sweden (SCB)
- Date: updated 2026-08-28; year 2025; thousand SEK, all municipal services
- URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/OE/OE0107/OE0107A/ResultKnN (accessed 2027-01-01)
- Pinpoint: region Riket
- File: b-scb-ResultKnN-2025.txt

**Fact:** Operating revenue (fees, sales, rents, targeted grants).

> Riket | verksamhetens intäkter | 2025 | 187287523

Atlas translation: Operating revenue: SEK 187,287,523 thousand.

**Fact:** Tax revenue.

> Riket | skatteintäkter | 2025 | 613727422

Atlas translation: Tax revenue: SEK 613,727,422 thousand.

**Fact:** General state grants and equalization.

> Riket | generella statsbidrag och utjämning | 2025 | 146053042

Atlas translation: General state grants and equalization: SEK 146,053,042 thousand.

**Fact:** Financial income.

> Riket | finansiella intäkter | 2025 | 24446465

Atlas translation: Financial income: SEK 24,446,465 thousand.

### B8. SCB, Räkenskapssammandrag: municipal operating revenue by account (VerksInt), 2025

- Type: agency document (official statistics database)
- Issuing body: Statistics Sweden (SCB)
- Date: year 2025; thousand SEK
- URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/OE/OE0107/OE0107A/VerksInt (accessed 2027-01-01)
- Pinpoint: region Riket
- File: b-scb-VerksInt-2025.txt

**Fact:** Fees.

> Riket | TAXOR OCH AVGIFTER, TOTALT | 2025 | 50190407

Atlas translation: Charges and fees, total: SEK 50,190,407 thousand.

**Fact:** Targeted grants and reimbursements from the state (all services, not only schools).

> Riket | Kostnadsersättningar och riktade bidrag, motpart staten o statliga myndigheter ej investeringar | 2025 | 43556589

Atlas translation: Cost reimbursements and targeted grants from the state and state agencies, excluding investment: SEK 43,556,589 thousand.

### B9. SCB, tax revenue, equalization and general grants by account (SkatteIntKnN), 2025

- Type: agency document (official statistics database)
- Issuing body: Statistics Sweden (SCB)
- Date: year 2025; thousand SEK
- URL: https://api.scb.se/OV0104/v1/doris/sv/ssd/OE/OE0107/OE0107A/SkatteIntKnN (accessed 2027-01-01)
- Pinpoint: region Riket
- File: b-scb-SkatteIntKnN-2025.txt

**Fact:** Municipal income tax.

> Riket | Allmän kommunalskatt | 2025 | 618653901

Atlas translation: General municipal tax: SEK 618,653,901 thousand.

**Fact:** Municipal property fee.

> Riket | KOMMUNAL FASTIGHETSAVGIFT | 2025 | 24996987

Atlas translation: Municipal property fee: SEK 24,996,987 thousand.

### B10. Statistik över kommuner och regioners ekonomi (Sektorn i siffror)

- Type: secondary
- Issuing body: SKR (Swedish Association of Local Authorities and Regions)
- Date: page current 2027-01-01; figures for 2025
- URL: https://skr.se/ekonomiochbudgetplanering/statistikoverkommunerochregionersekonomi.8290.html (accessed 2027-01-01)
- Pinpoint: "Kommunernas intäkter"
- Status: secondary
- File: b-skr-sektorn-i-siffror.txt

**Fact:** Shares of municipal revenue 2025, all services, percent.

> Kommunernas intäkter 2025, procent | Intäkter | % | Skatteintäkter | 66,8 | Generella statsbidrag | 15,9 | Specialdestinerat statsbidrag | 5,1 | Taxor och avgifter | 5,4 | Försäljning av verksamhet och entrep | 0,5 | Hyror och arrenden | 2,8 | Övriga intäkter | 3,3

Atlas translation: Municipal revenue 2025: tax 66.8; general state grants 15.9; targeted state grants 5.1; charges and fees 5.4; sales of services 0.5; rents 2.8; other 3.3.

### B11. Kommunala skatten ökar med 2 öre (Kommunalskatterna 2027)

- Type: agency document (statistical news)
- Issuing body: Statistics Sweden (SCB)
- Date: 2026-12-14
- URL: https://www.scb.se/hitta-statistik/statistik-efter-amne/offentlig-ekonomi/finanser-for-den-kommunala-sektorn/kommunalskatterna/pong/statistiknyhet/kommunalskatterna-2027/ (accessed 2027-01-01)
- Pinpoint: table "Vägt medelvärde för riket"
- File: b-scb-kommunalskatterna-2027.txt

**Fact:** Average rates 2024-2027, percent of taxable earned income.

> Skattesats till kommun | 20,70 | 20,71 | 20,69 | 20,69 | Skattesats till region | 11,67 | 11,69 | 11,69 | 11,71 | Total kommunal skattesats | 32,37 | 32,41 | 32,38 | 32,40

Atlas translation: Municipal rate 20.70 / 20.71 / 20.69 / 20.69; regional 11.67 / 11.69 / 11.69 / 11.71; total 32.37 / 32.41 / 32.38 / 32.40 (2024 to 2027).

**Fact:** How the average is weighted.

> Den genomsnittliga skattesatsen för hela landet beräknas genom att väga den totala kommunala skattesatsen med skatteunderlaget i respektive kommun.

Atlas translation: The national average is calculated by weighting the total municipal rate by each municipality's tax base.

**Fact:** Range of municipal rates and total.

> Österåker fortsätter att ha landets lägsta totala skattesats, och 2027 uppgår den till 28,88. Högst total skattesats har invånarna i Dorotea med 35,65.

Atlas translation: Österåker has the lowest total rate, 28.88 in 2027. Dorotea has the highest, 35.65.

### B12. Regeringsformen (Instrument of Government, 1974:152), ch. 14

- Type: statute (constitution)
- Issuing body: Riksdag
- Date: consolidated, current
- URL: https://data.riksdagen.se/dokument/sfs-1974-152.text (accessed 2027-01-01)
- Pinpoint: 14 kap. 2, 4, 5 §§ (Lag 2010:1408)
- Status: law in force
- File: sfs-1974-152.txt

**Fact:** Local self-government.

> 2 § Kommunerna sköter lokala och regionala angelägenheter av allmänt intresse på den kommunala självstyrelsens grund.

Atlas translation: Municipalities attend to local and regional matters of general interest on the basis of local self-government.

**Fact:** Power to tax.

> 4 § Kommunerna får ta ut skatt för skötseln av sina angelägenheter.

Atlas translation: Municipalities may levy tax for the management of their affairs.

**Fact:** Contribution to others' costs.

> 5 § Kommunerna får i lag åläggas att bidra till kostnaden för andra kommuners angelägenheter, om det krävs för att uppnå likvärdiga ekonomiska förutsättningar.

Atlas translation: Municipalities may be obliged by law to contribute to the cost of other municipalities' affairs, if required to achieve equivalent economic conditions.

### B13. Kommunallag (Local Government Act, 2017:725)

- Type: statute
- Issuing body: Riksdag
- Date: consolidated, current
- URL: https://data.riksdagen.se/dokument/sfs-2017-725.text (accessed 2027-01-01)
- Pinpoint: 11 kap. 6, 8, 10 §§
- Status: law in force
- File: sfs-2017-725.txt

**Fact:** The budget sets the tax rate.

> 6 § I budgeten ska skattesatsen och anslagen anges.

Atlas translation: The budget shall state the tax rate and the appropriations.

**Fact:** Who adopts the budget and when.

> 10 § Budgeten fastställs av fullmäktige före november månads utgång.

Atlas translation: The budget is adopted by the municipal council before the end of November.

### B14. Lag (2007:1398) om kommunal fastighetsavgift

- Type: statute
- Issuing body: Riksdag (Finansdepartementet)
- Date: 2007-12-18, amended to SFS 2012:743
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-20071398-om-kommunal-fastighetsavgift_sfs-2007-1398/ (accessed 2027-01-01)
- Pinpoint: 1 and 3 §§
- Status: law in force
- File: b-sfs-2007-1398.txt

**Fact:** What is charged.

> 1 § Fastighetsavgift ska, i den utsträckning som framgår av 3 och 3 a §§, betalas för sådana fastigheter som vid fastighetstaxeringen betecknas som småhusenhet, ägarlägenhetsenhet, hyreshusenhet eller lantbruksenhet om det på lantbruksenheten finns vad som vid fastighetstaxeringen betecknas som småhus eller tomtmark för småhus.

Atlas translation: A property fee is paid, to the extent set out in 3 and 3 a §§, for properties assessed as single-family houses, owner-occupied apartments, apartment buildings, or farm units with a house or house plot.

**Fact:** Indexation from 2009.

> För år 2009 och senare kalenderår uppgår fastighetsavgiften per småhus, fastighetsavgiften per bostadslägenhet och fastighetsavgiften per värderingsenhet för ägarlägenhet till fastighetsavgiften för år 2008 ökad eller minskad med ett belopp motsvarande inkomstbasbeloppets förändring mellan år 2008 och det aktuella kalenderåret uttryckt i procent med två decimaler. Avgiften uttrycks i hela krontal så att öretal faller bort.

Atlas translation: For 2009 and later, the fee per house or dwelling is the 2008 fee increased or decreased by the percentage change in the income base amount between 2008 and the year in question, to whole kronor.

### B15. Prop. 2007/08:27 Avskaffad statlig fastighetsskatt, m.m.

- Type: bill
- Issuing body: Government (Finansdepartementet)
- Date: 2007/08 session
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/avskaffad-statlig-fastighetsskatt-m-m_gv0327/html/ (accessed 2027-01-01)
- Pinpoint: section on the municipal property fee
- Status: bill (enacted as 2007:1398)
- File: b-prop-2007-08-27.txt

**Fact:** The fee goes to municipalities; the 2008 grant was reduced to match.

> En kommunal fastighetsavgift föreslås införas 2008 i enlighet med vad som tidigare redovisats. Avgiften ska tillfalla kommunerna och beslutas av riksdagen. Med de föreslagna reglerna beräknas det belopp som 2008 kommer att överföras till kommunerna till 12 060 miljoner kronor. Avsikten är att för 2008 neutralisera effekterna av införandet av fastighetsavgiften för såväl staten som för varje enskild kommun, medan intäktsförändringar åren efter 2008 ska tillfalla respektive kommun.

Atlas translation: A municipal property fee is proposed for 2008. It is to accrue to municipalities and be decided by the Riksdag. The amount to be transferred in 2008 is estimated at SEK 12,060 million. The aim is to neutralize the effect for 2008 for the state and each municipality, while revenue changes after 2008 accrue to each municipality.

### B16. Fastighetsavgift och fastighetsskatt (Skatteverket web page)

- Type: agency document
- Issuing body: Skatteverket (Tax Agency)
- Date: current 2027-01-01
- URL: https://www.skatteverket.se/privat/fastigheterochbostad/fastighetsavgiftochfastighetsskatt.4.69ef368911e1304a625800013531.html (accessed 2027-01-01)
- Pinpoint: "Småhus"
- File: b-skv-fastighetsavgift-sida.txt

**Fact:** Cap per house, income year 2027.

> Inkomståret 2027 (deklarationen 2028) Fastighetsavgiften är 0,75 procent av fastighetens taxeringsvärde för 2027, men aldrig mer än 10 824 kronor (takbeloppet) per bostadsbyggnad.

Atlas translation: Income year 2027: the fee is 0.75 percent of the assessed value, but never more than SEK 10,824 per dwelling building.

### B17. Skollag (2010:800): no fees

- Type: statute
- Issuing body: Riksdag
- Date: consolidated to SFS 2026:1636
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/ (accessed 2027-01-01)
- Pinpoint: 10 kap. 10-11 §§ (compulsory school, municipal and independent; Lag 2023:951)
- Status: law in force
- File: sfs-2010-800.txt

**Fact:** Compulsory school is free.

> 10 § Utbildningen ska vara avgiftsfri. Eleverna ska utan kostnad ha tillgång till läroböcker, andra läromedel och andra lärverktyg som behövs för en god kunskapsutveckling i enlighet med utbildningens mål. Eleverna ska utan kostnad erbjudas näringsriktiga skolmåltider. Avgifter i samband med ansökan om plats får inte tas ut.

Atlas translation: The education shall be free of charge. Pupils shall have free access to textbooks, other learning materials and tools needed... Pupils shall be offered nutritious school meals free of charge. No fees may be charged in connection with applying for a place.

**Fact:** Only minor incidental costs.

> 11 § Trots 10 § får det förekomma enstaka inslag som kan medföra en obetydlig kostnad för eleverna.

Atlas translation: Notwithstanding 10 §, there may be occasional elements that cause pupils an insignificant cost.

**4. Reform history**

### B18. SOU 2014:5 Staten får inte abdikera – om kommunaliseringen av den svenska skolan

- Type: agency document (official government inquiry; background, not law)
- Issuing body: Utredningen om skolans kommunalisering
- Date: 2014
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/statens-offentliga-utredningar/staten-far-inte-abdikera-om-kommunaliseringen_h2b35/html/ (accessed 2027-01-01)
- Pinpoint: section 2.6 and summary
- File: b-sou-2014-5.txt

**Fact:** State grants before municipalization were earmarked, mainly for teacher and head posts.

> De bidrag som staten fördelade till skolan var före kommunalise- ringen specialdestinerade, vilket innebar att medlen endast fick användas till skolverksamheten på det sätt staten slagit fast. Kom- munerna kunde således inte använda de statliga bidragen till annat än vad de var avsedda för, nämligen främst för att täcka kostnader för lärar- och skolledartjänster.

Atlas translation: Before municipalization the state grants to schools were earmarked... mainly to cover the costs of teacher and school-leader posts.

**Fact:** The 1989 decision, strike and vote.

> Riksdagens beslut om propositionen föregicks av en utdragen konflikt med stora grupper lärare. Lärarnas Riksförbund, som i huvudsak organiserade ämneslärare för grundskolans senare års- kurser och gymnasieskolan, hade under hösten 1989 tagit ut sina medlemmar i strejk. I riksdagen fick den socialdemokratiska rege- ringen stöd av Vänsterpartiet Kommunisterna (VPK, sedermera Vänsterpartiet) och riksdagen antog därmed regeringens förslag i december 1989 med en knapp majoritet med röstsiffrorna 162 för och 157 emot.

Atlas translation: The decision was preceded by a long conflict with large groups of teachers... The Social Democratic government had the support of the Left Party Communists, and the Riksdag adopted the proposal in December 1989 by a narrow majority, 162 to 157.

**Fact:** The 1990 decision: freer use of the sector grant.

> Den andra propositionen som Skolprojektet resulterade i var den så kallade ansvarspropositionen som beslutades av riksdagen i december 1990. Riksdagsbeslutet innebar att kommunerna fick en friare dispositionsrätt över det statliga sektorsbidraget till skolan

Atlas translation: The second bill, the "responsibility bill", was passed by the Riksdag in December 1990. It gave municipalities freer disposal of the state sector grant to schools.

**Fact:** 1993: earmarked grants folded into a general grant with equalization.

> Det specialdestinerade statsbidraget avskaffades 1993 genom den s.k. statsbidragsreformen (prop. 1991/92:150, bet. 1991/92:FiU29, rskr. 1991/92:345). Reformen innebar att de riktade bidragen till skolan inordnades i det generella statsbidraget till kommunerna.

Atlas translation: The earmarked state grant was abolished in 1993 by the state-grant reform (prop. 1991/92:150, bet. 1991/92:FiU29, rskr. 1991/92:345). The targeted grants to schools were folded into the general state grant to municipalities.

### B19. Prop. 1989/90:41, handled in bet. 1989/90:UbU9 Kommunalt huvudmannaskap för lärare m.fl.

- Type: bill / committee report
- Issuing body: Utbildningsutskottet (Education Committee)
- Date: 1989/90 (chamber vote December 1989; rskr. 58 per SOU 2014:5)
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/kommunalt-huvudmannaskap-for-larare-m-fl-pa_gd01ubu9/html/ (accessed 2027-01-01)
- Pinpoint: summary of bill; committee proposal
- Status: enacted decision
- File: b-bet-1989-90-ubu9.txt

**Fact:** State regulation of teacher posts ends after 1990.

> I proposition 1989/90:41 föreslås att den statliga regleringen av tjänsterna som lärare, skolledare, biträdande skolledare och syofunktionärer vid grundskolan, gymnasieskolan, den kommunala vuxenutbildningen, grundutbildningen för vuxna, skolväsendet i kommun, särskolan och vuxenutbildningen för psykiskt utvecklingsstörda skall upphöra med utgången av år 1990.

Atlas translation: Prop. 1989/90:41 proposes that state regulation of posts as teacher, school leader, assistant school leader and study counsellor ... cease at the end of 1990.

### B20. Bet. 1990/91:UbU4 Ansvaret för skolan (prop. 1990/91:18)

- Type: committee report
- Issuing body: Utbildningsutskottet
- Date: 1990/91 (decided December 1990; rskr. 1990/91:76 per SOU 2014:5)
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/ansvaret-for-skolan_ge01ubu4/html/ (accessed 2027-01-01)
- Pinpoint: Sammanfattning
- Status: committee report on an enacted decision
- File: b-bet-1990-91-ubu4.txt

**Fact:** Goal and result steering.

> Utskottet tillstyrker propositionen i dess huvuddrag. Statens styrning av skolan skall vara mål- och resultatorienterad.

Atlas translation: The committee supports the bill in its main features. State steering of schools is to be goal- and result-oriented.

### B21. SOU 2022:53 Statens ansvar för skolan – ett besluts- och kunskapsunderlag, vol. 2

- Type: agency document (official inquiry; background)
- Issuing body: Utredningen om ett statligt huvudmannaskap för skolan
- Date: 2022-11-07
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/statens-offentliga-utredningar/statens-ansvar-for-skolan-ett-besluts-och_hab353d2/html/ (accessed 2027-01-01)
- Pinpoint: ch. 6 history (pp. ca. 1340 ff.)
- File: b-sou-2022-53-v2.txt

**Fact:** Sector grant 1991, removed 1993.

> År 1993 skedde en förändring av det statsbidragssystem som inför- des i och med kommunaliseringen. Då avskaffades sektorsbidraget till skolan genom den så kallade statsbidragsreformen.99 Reformen innebar att sektorsbidraget till skolan inordnades i det generella stats- bidraget till kommunerna.

Atlas translation: In 1993 the grant system introduced with municipalization changed: the sector grant to schools was abolished through the state-grant reform and folded into the general state grant to municipalities.

**Fact:** The 1992-1993 independent-school reform.

> Regeringen lade i mars 1992 fram en proposition om valfrihet och fristående skolor.109 Våren 1993 lade regeringen sedan fram den pro- position som ledde till att ett skolval till fristående skolor infördes.110 I och med dessa två propositioner ökade antalet fristående skolor snabbt. Dessförinnan hade de fristående skolorna varit ett marginellt fenomen. Det här brukar betecknas som friskolereformen.

Atlas translation: In March 1992 the government presented a bill on school choice and independent schools. In spring 1993 it presented the bill that introduced school choice to independent schools. With these two bills the number of independent schools grew quickly... This is usually called the independent-school reform.

### B22. Bet. 1991/92:UbU22 Valfrihet och fristående skolor (prop. 1991/92:95)

- Type: committee report
- Issuing body: Utbildningsutskottet
- Date: 1992 (in force 1 July 1992 per prop. 1995/96:200)
- URL: https://data.riksdagen.se/dokument/GF01UbU22 (accessed 2027-01-01)
- Pinpoint: Sammanfattning
- Status: enacted; later replaced
- File: b-bet-1991-92-ubu22.txt

**Fact:** Original 85 percent minimum.

> Regeringens förslag innebär att en skyldighet för kommunerna att lämna medel till fristående skolor, godkända för vanlig skolplikt, skrivs in i skollagen. Kommunerna föreslås bli skyldiga att tilldela fristående skolor minst 85 % av sin egen genomsnittskostnad per elev i grundskolan.

Atlas translation: The government proposes writing into the Education Act a duty for municipalities to pay independent schools approved for compulsory schooling. Municipalities would have to allot them at least 85 percent of their own average cost per compulsory-school pupil.

### B23. Prop. 1994/95:157 and bet. 1994/95:UbU16 (the 75 percent floor)

- Type: bill / committee report
- Issuing body: Government; Utbildningsutskottet
- Date: 1995 (in force 1 July 1995 per the bill)
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/bidragsbestammelserna-for-fristaende-skolor_gi01ubu16/html/ ; bill: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/andring-av-bidragsbestammelserna-for-fristaende_gi03157/ (accessed 2027-01-01)
- Pinpoint: Sammanfattning; bill transition rule
- Status: enacted; later replaced
- File: b-bet-1994-95-ubu16.txt, b-prop-1994-95-157.txt

**Fact:** Deduction raised from 15 to at most 25 percent.

> I avvaktan på resultatet av den översyn av reglerna för bidragsgivning som regeringen har beslutat skall kommunerna vid tilldelningen av bidrag få göra ett avdrag som uppgår till högst 25 % av den framräknade genomsnittskostnaden (för närvarande är avdraget 15 %).

Atlas translation: Pending the ordered review of the grant rules, municipalities may make a deduction of at most 25 percent of the calculated average cost (the deduction is currently 15 percent).

**Fact:** Entry into force as proposed.

> Denna lag träder i kraft den 1 juli 1995.

Atlas translation: This act enters into force on 1 July 1995.

### B24. Prop. 1995/96:200 Fristående skolor m.m. (bet. 1996/97:UbU4, rskr. 1996/97:14, per SOU 2022:53 footnote)

- Type: bill
- Issuing body: Government (Utbildningsdepartementet)
- Date: 1996
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/fristaende-skolor-m-m_gj03200/html/ (accessed 2027-01-01)
- Pinpoint: Propositionens huvudsakliga innehåll; ikraftträdande
- Status: enacted; later replaced
- File: b-prop-1995-96-200.txt, b-sou-2022-53-v2.txt

**Fact:** Grants on the same grounds as municipal schools.

> En godkänd fristående grundskola som förklarats berättigad till bidrag föreslås fa bidrag av elevernas hemkommuner enligt samma grunder som gäller för kommunernas egna grundskolor.

Atlas translation: An approved independent compulsory school declared entitled to grants would receive them from the pupils' home municipalities on the same grounds as apply to the municipalities' own compulsory schools.

**Fact:** Applies to education after 1 July 1997.

> utbildning som äger rum efter den 1 juli 1997.

Atlas translation: ... education that takes place after 1 July 1997.

**Fact:** Decision record.

> Prop. 1995/96:200 Fristående skolor m.m. Bet. 1996/97:UbU4, rskr. 1996/97:14.

Atlas translation: Bill 1995/96:200; committee report 1996/97:UbU4; Riksdag communication 1996/97:14.

### B25. Prop. 2008/09:171 Offentliga bidrag på lika villkor; bet. 2008/09:UbU13

- Type: bill / committee report
- Issuing body: Government; Utbildningsutskottet
- Date: decided 10 June 2009
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/offentliga-bidrag-pa-lika-villkor_GW01UbU13/ ; bill: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/offentliga-bidrag-pa-lika-villkor_gw03171/html/ (accessed 2027-01-01)
- Pinpoint: decision summary
- Status: enacted; now carried in the 2010 Education Act
- File: b-bet-2008-09-ubu13.txt

**Fact:** Same grounds as the municipality's own activity; appeal to administrative court; dates.

> Reglerna för kommunala bidrag till fristående skolor och enskilt drivna förskolor, fritidshem och förskoleklasser blir tydligare. Bidraget ska bestämmas efter samma grunder som kommunen använder för den egna verksamheten. Den friskola som anser att kommunens bidrag är orättvist beräknat ska kunna överklaga kommunens beslut hos allmän förvaltningsdomstol. Reglerna börjar gälla den 1 juli 2009 och får tillämpas första gången på bidrag för kalenderåret 2010.

Atlas translation: The rules on municipal grants to independent schools and privately run preschools, leisure-time centres and preschool classes become clearer. The grant is to be set on the same grounds as the municipality uses for its own activity. An independent school that considers the grant unfairly calculated can appeal to a general administrative court. The rules enter into force on 1 July 2009 and may first be applied to grants for calendar year 2010.

**Fact:** Date of the chamber decision.

> Betänkandet beslutades i kammaren 10 juni 2009.

Atlas translation: The report was decided in the chamber on 10 June 2009.

### B26. Prop. 1991/92:150 / bet. 1991/92:FiU29 and the 1993 equalization grant, as summarized in prop. 2003/04:155

- Type: bill (background section)
- Issuing body: Government (Finansdepartementet)
- Date: 2004-05-13
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/andringar-i-det-kommunala-utjamningssystemet_gr03155/html/ (accessed 2027-01-01)
- Pinpoint: background; summary
- Status: background to the 2005 act
- File: b-prop-2003-04-155.txt

**Fact:** Equalization grant from 1993.

> År 1993 infördes ett statligt utjämningsbidrag för kommuner efter förslag i 1992 års kompletteringsproposition (prop. 1991/1992:150 del II, bet. 1991/92:FiU29, rskr. 1991/92:345).

Atlas translation: In 1993 a state equalization grant for municipalities was introduced following a proposal in the 1992 supplementary budget bill (prop. 1991/92:150 part II, bet. 1991/92:FiU29, rskr. 1991/92:345).

**Fact:** The system from 1 January 1996.

> Sedan nuvarande utjämningssystem infördes den 1 januari 1996 har förutom Utjämningskommittén ytterligare tre kommittéer haft uppdraget att följa upp och/eller utveckla systemet

Atlas translation: Since the current equalization system was introduced on 1 January 1996, three further committees besides the Equalization Committee have had the task of following up and/or developing the system

**Fact:** 2005 reform: state-funded income equalization to 115 percent, cost equalization retained.

> Ett nytt system för inkomstutjämning föreslås som i huvudsak innebär att staten finansierar utjämningen. Kommuner och landsting föreslås få ett inkomstutjämningsbidrag som beräknas utifrån skillnaden mellan deras beskattningsbara inkomster och ett skatteutjämningsunderlag som för kommuner motsvarar 115 procent

Atlas translation: A new income equalization system is proposed in which the state mainly finances the equalization. Municipalities and county councils receive an income equalization grant calculated from the difference between their taxable income and a base that for municipalities equals 115 percent

**Fact:** Entry into force.

> Den nya lagen föreslås träda i kraft den 1 januari 2005.

Atlas translation: The new act is proposed to enter into force on 1 January 2005.

### B27. Prop. 1995/96:64 Ett nytt utjämningssystem för kommuner och landsting, m.m.

- Type: bill
- Issuing body: Government (Finansdepartementet)
- Date: 1995
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/ett-nytt-utjamningssystem-for-kommuner-och_GJ0364/html/ (accessed 2027-01-01)
- Pinpoint: Propositionens huvudsakliga innehåll
- Status: bill; system in force from 1996 (B26)
- File: b-prop-1995-96-64.txt

**Fact:** Income and cost equalization from 1996.

> Regeringen föreslår i propositionen att ett nytt statsbidrags- och ut- jämningssystem för kommuner och landsting införs år 1996. Förslaget till utjämningssystem innebär att en utjämning av skillnader i skatte- inkomster (inkomstutjämning) och för skillnader i strukturella för- hållanden (kostnadsutjämning)

Atlas translation: The government proposes a new state grant and equalization system for municipalities and county councils in 1996, equalizing differences in tax income (income equalization) and in structural conditions (cost equalization).

### B28. Lag (2004:773) om kommunalekonomisk utjämning; amendment 2019:916

- Type: statute
- Issuing body: Riksdag
- Date: 2004-10-28; amendment in force 2020-01-01 (parts 2020-01-02)
- URL: https://data.riksdagen.se/dokument/sfs-2004-773.text (accessed 2027-01-01)
- Pinpoint: transition rule to 2019:916
- Status: law in force
- File: sfs-2004-773.txt

**Fact:** Date of the 2020 amendment.

> Denna lag träder i kraft den 2 januari 2020 i fråga om 3, 8, 13 och 17 a §§ och i övrigt den 1 januari 2020.

Atlas translation: This act enters into force on 2 January 2020 as regards 3, 8, 13 and 17 a §§ and otherwise on 1 January 2020.

### B29. Prop. 2019/20:11 Ändringar i kostnadsutjämningen för kommuner och landsting (bet. 2019/20:FiU18)

- Type: bill
- Issuing body: Government (Finansdepartementet)
- Date: 2019-09
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/andringar-i-kostnadsutjamningen-for-kommuner-och_H70311/html/ ; committee: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/andringar-i-kostnadsutjamningen-for-kommuner-och_h701fiu18/html/ (accessed 2027-01-01)
- Pinpoint: Propositionens huvudsakliga innehåll; FiU18 Sammanfattning
- Status: enacted as 2019:916
- File: b-prop-2019-20-11.txt, b-bet-2019-20-fiu18.txt

**Fact:** What changed.

> I kostnadsutjämningen för kommuner föreslås tre nya delmodeller för kommunal vuxenutbildning, infrastruktur och skydd respektive verksamhetsövergripande kostnader. Delmodellerna för barn och ungdomar med utländsk bakgrund, befolkningsförändringar, bebyggelsestruktur och löner föreslås utgå.

Atlas translation: In municipal cost equalization three new sub-models are proposed (municipal adult education, infrastructure and protection, cross-cutting costs). The sub-models for children and young people of foreign background, population change, settlement structure and wages are to be dropped.

**Fact:** Committee support.

> Utskottet ställer sig bakom regeringens förslag om ändringar i lagen om kommunalekonomisk utjämning med den ändringen att 17 a § ska ha den lydelse som utskottet föreslår i bilaga 3.

Atlas translation: The committee supports the government's proposed amendments, with the change that 17 a § should have the committee's wording.

### B30. Bet. 2009/10:UbU21 (prop. 2009/10:165), the Education Act 2010:800

- Type: committee report
- Issuing body: Utbildningsutskottet
- Date: 2010; act issued 2010-06-23
- URL: https://data.riksdagen.se/dokument/GX01UbU21 (accessed 2027-01-01)
- Pinpoint: Sammanfattning
- Status: enacted as 2010:800
- File: b-bet-2009-10-ubu21.txt, sfs-2010-800.txt

**Fact:** Dates.

> Den nya skollagen föreslås träda i kraft den 1 augusti 2010. Enligt förslaget ska lagen tillämpas på utbildning och annan verksamhet fr.o.m. den 1 juli 2011.

Atlas translation: The new Education Act is proposed to enter into force on 1 August 2010 and to apply to education and other activity from 1 July 2011.

**Fact:** Act issue date.

> Utfärdad: 2010-06-23

Atlas translation: Issued 23 June 2010.

### B31. Prop. 2013/14:148 Vissa skollagsfrågor, and act 2014:458

- Type: bill / statute transition rule
- Issuing body: Government; Riksdag
- Date: 2014 (in force 2014-07-01)
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/vissa-skollagsfragor_h103148/html/ (accessed 2027-01-01)
- Pinpoint: new 2 kap. 8 a §
- Status: enacted; now 2 kap. 8 b §
- File: b-prop-2013-14-148.txt, sfs-2010-800.txt

**Fact:** The duty to distribute resources by need.

> 8 a § Kommuner ska fördela resurser till utbildning inom skolväsendet efter barnens och elevernas olika förutsättningar och behov.

Atlas translation: Municipalities shall allocate resources to education within the school system according to the children's and pupils' differing circumstances and needs.

**Fact:** Entry into force (transition rule of 2014:458).

> Denna lag träder i kraft den 1 juli 2014 i fråga om 2 kap. 1, 8 a, 10, 17 och 20 §§, 3 kap. 3 §, 10 kap. 16 och 34 §§, 11 kap. 19 och 33 §§, 12 kap. 16 § samt 13 kap. 17 § och i övrigt den 1 juli 2015.

Atlas translation: This act enters into force on 1 July 2014 as regards 2 kap. 1, 8 a, 10, 17 and 20 §§ ... and otherwise on 1 July 2015.

### B32. Skollag 2 kap. 8 b § (Lag 2018:608); prop. 2017/18:182

- Type: statute and bill
- Issuing body: Riksdag; Government
- Date: renumbered, in force 2018-07-01
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/ ; bill: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/samling-for-skolan_h503182/html/ (accessed 2027-01-01)
- Pinpoint: 2 kap. 8 b §
- Status: law in force
- File: sfs-2010-800.txt, b-prop-2017-18-182.txt

**Fact:** Current wording.

> 8 b § Kommuner ska fördela resurser till utbildning inom skolväsendet efter barnens och elevernas olika förutsättningar och behov. Lag (2018:608).

Atlas translation: Municipalities shall allocate resources to education within the school system according to the children's and pupils' differing circumstances and needs.

**Fact:** 2018 only renumbered it.

> dels att nuvarande 2 kap. 8 a § ska betecknas 2 kap. 8 b §,

Atlas translation: ... that current 2 kap. 8 a § shall be designated 2 kap. 8 b §.

### B33. SOU 2020:28 En mer likvärdig skola

- Type: agency document (official inquiry; proposal only)
- Issuing body: Government inquiry
- Date: 2020-04-27
- URL: https://regeringen.se/rattsliga-dokument/statens-offentliga-utredningar/2020/04/sou-202028/ (accessed 2027-01-01)
- Pinpoint: summary page
- Status: proposal, not law
- File: b-sou-2020-28-sida.txt

**Fact:** Proposed deduction from independent-school payment.

> En förändring ska genomföras av hur ersättningen till enskilda huvudmän, den s.k. skolpengen, beräknas. Avdrag ska göras för de merkostnader som uppstår p.g.a. att olika huvudmän har olika ansvar.

Atlas translation: A change should be made in how the payment to independent providers is calculated. Deductions should be made for the extra costs that arise because providers have different responsibilities.

**Fact:** Most targeted grants merged into a sector grant.

> Flertalet riktade statsbidrag slås samman till ett sektorsbidrag till skolan.

Atlas translation: Most targeted state grants are merged into a sector grant to schools.

### B34. SOU 2022:53 Statens ansvar för skolan (summary page)

- Type: agency document (official inquiry; proposal only)
- Issuing body: Government inquiry
- Date: 2022-11-07
- URL: https://www.regeringen.se/rattsliga-dokument/statens-offentliga-utredningar/2022/11/sou-202253/ (accessed 2027-01-01)
- Pinpoint: summary page
- Status: proposal, not law
- File: b-sou-2022-53-sida.txt

**Fact:** Task of the inquiry.

> Utredningen om ökat statligt ansvar för skolan redovisar i detta betänkande uppdraget att ta fram ett beslutsunderlag som kan skapa förutsättningar för ett statligt huvudmannaskap för skolan, samt andra alternativ som stärker statens ansvar för skolan utöver att staten blir huvudman.

Atlas translation: The inquiry on increased state responsibility for schools reports its task of producing material that could enable state operation of schools, and other alternatives that strengthen the state's responsibility.

**5. Changes now under way (status at 2027-01-01)**

### B35. Act 2026:716 (prop. 2025/26:191, bet. 2025/26:UbU20): public access to documents at independent providers

- Type: committee report and statute
- Issuing body: Riksdag
- Date: decided 2026-05-26; in force 2027-01-01
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/offentlighetsprincipen-med-lattnadsregler-for_hd01ubu20/ ; https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/ (accessed 2027-01-01)
- Pinpoint: decision summary; transition rule
- Status: law in force (from 2027-01-01). Concerns access to records, not funding
- File: b-bet-2025-26-ubu20-sida.txt, sfs-2010-800.txt

**Fact:** Content.

> Riksdagen sa ja till regeringens förslag om att offentlighetsprincipen ska införas för fristående förskolor, fristående skolor och fristående fritidshem.

Atlas translation: The Riksdag approved the government's proposal to apply the principle of public access to independent preschools, schools and leisure-time centres.

**Fact:** Date in force.

> De nya reglerna börjar gälla den 1 januari 2027.

Atlas translation: The new rules apply from 1 January 2027.

**Fact:** Chamber date.

> Betänkandet beslutades i kammaren 26 maj 2026.

Atlas translation: Decided in the chamber on 26 May 2026.

**Fact:** Municipal access to independent schools (transition rule as amended by 2026:716).

> I stället för den upphävda 9 kap. 22 § gäller att den kommun där den fristående skolan är belägen har rätt till insyn i verksamheten så att kommunen ska kunna fullgöra sina skyldigheter enligt denna lag.

Atlas translation: In place of the repealed 9 kap. 22 §, the municipality where the independent school is located has a right of insight into its activity so that it can meet its obligations under this act.

### B36. Bet. 2025/26:UbU30 Skärpta villkor för friskolesektorn (prop. 2025/26:292)

- Type: committee report and decision
- Issuing body: Utbildningsutskottet; Riksdag
- Date: decided 2026-08-13 (rskr. 2025/26:438 per prop. 2026/27:1)
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/skarpta-villkor-for-friskolesektorn_hd01ubu30/ (accessed 2027-01-01)
- Pinpoint: decision summary
- Status: passed, not in force until 2027-07-01
- File: b-bet-2025-26-ubu30-sida.txt, b-bp2027-uo16.txt

**Fact:** Decision, three situations.

> Riksdagen sa ja till regeringens lagförslag som innebär skärpta villkor för friskolesektorn. Bland annat ska ett så kallat värdeöverföringsförbud införas i tre situationer: vid nyetablering, ägandeförändring och tillsynsföreläggande. Förbudet innebär att pengarna ska stanna kvar i verksamheterna.

Atlas translation: The Riksdag approved the government's bill tightening conditions for the independent-school sector. Among other things a ban on value transfers is introduced in three situations: new establishment, change of ownership and supervisory order. The ban means the money must stay in the operations.

**Fact:** In force.

> Lagändringarna börjar gälla den 1 juli 2027.

Atlas translation: The amendments apply from 1 July 2027.

**Fact:** Date.

> Betänkandet beslutades i kammaren 13 augusti 2026.

Atlas translation: Decided in the chamber on 13 August 2026.

**Fact:** Riksdag communication number.

> (prop. 2025/26:292, bet. 2025/26:UbU30, rskr. 2025/26:438)

Atlas translation: (bill 2025/26:292, committee report 2025/26:UbU30, communication 2025/26:438)

### B37. Act 2026:1634 in the consolidated Education Act: value-transfer ban (2 a kap. 16-21 §§, 26 kap. 10 a §) and transition rules

- Type: statute
- Issuing body: Riksdag
- Date: consolidated; in force 2027-07-01
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/ (accessed 2027-01-01)
- Pinpoint: 2 a kap. 16-21 §§; 26 kap. 10 a §; transition rule to 2026:1634
- Status: passed, not in force until 2027-07-01
- File: sfs-2010-800.txt

**Fact:** Definition of value transfer (2 a kap. 17 §).

> 17 § Med värdeöverföring avses i denna lag en affärshändelse som medför att den delen av en juridisk persons förmögenhet som är hänförlig till en enhet minskar, såvida inte affärshändelsen är av rent affärsmässig karaktär för enheten.

Atlas translation: Value transfer means a business event that reduces the part of a legal person's assets attributable to a unit, unless the event is of a purely commercial nature for the unit.

**Fact:** Effect (18 §).

> 18 § En enskild huvudman får inte besluta om eller verkställa några värdeöverföringar från en enhet under tid som det finns ett förbud för huvudmannen att göra sådana överföringar från enheten (värdeöverföringsförbud). Lag (2026:1634).

Atlas translation: An independent provider may not decide on or carry out value transfers from a unit while there is a ban on such transfers from the unit.

**Fact:** Situation 1, new establishment: five years from first home-municipality payment (19 §).

> 19 § Vid nyetablering av en enhet ska den som godkänt den enskilde som huvudman besluta om värdeöverföringsförbud för enheten. Med nyetablering avses att en enskild huvudman börjar bedriva verksamhet med stöd av ett godkännande enligt 2 kap. 5 § i en ny enhet. Värdeöverföringsförbud enligt första stycket gäller under fem år från och med den tidpunkt som bidrag från ett barns eller en elevs hemkommun enligt denna lag för första gången betalas ut till den enskilde huvudmannen. Lag (2026:1634).

Atlas translation: On establishment of a new unit, whoever approved the provider shall impose a value-transfer ban on it... The ban applies for five years from when a grant from a child's or pupil's home municipality is first paid to the provider.

**Fact:** Situation 2, change of ownership: up to three years (20 §).

> 20 § Om en ny fysisk eller juridisk person uppnår ett bestämmande inflytande över en enskild huvudman genom en förändring av det direkta eller indirekta ägandet inträder ett värdeöverföringsförbud för huvudmannens enheter. Värdeöverföringsförbudet gäller från och med den tidpunkt då det bestämmande inflytandet förändrades fram till dess att tillsynsmyndigheten har fattat ett beslut enligt andra stycket, dock längst under tre år.

Atlas translation: If a new natural or legal person gains decisive influence over a provider through a change of direct or indirect ownership, a ban on the provider's units takes effect. It applies from the change until the supervisory authority has decided, at most three years.

**Fact:** Supervisory decision on ownership change.

> Tillsynsmyndighetens beslut om värdeöverföringsförbud gäller under tre år från och med den tidpunkt då det bestämmande inflytandet förändrades. Lag (2026:1634).

Atlas translation: The supervisory authority's ban applies for three years from when the decisive influence changed.

**Fact:** Situation 3, supervisory order: two years (26 kap. 10 a §).

> 10 a § /Träder i kraft I:2027-07-01/ Ett föreläggande enligt 10 § till en enskild huvudman får förenas med ett sådant värdeöverföringsförbud som avses i 2 a kap. 18 §. Värdeöverföringsförbudet gäller under två år från och med beslutet om föreläggande. Lag (2026:1634).

Atlas translation: An order under 10 § to an independent provider may be combined with a value-transfer ban under 2 a kap. 18 §. The ban applies for two years from the decision on the order.

**Fact:** First application: new-establishment ban only for applications for education starting after 30 June 2028.

> 2. Bestämmelserna i 2 kap. 5 § i den nya lydelsen och de nya 2 a kap. 2-12 och 19 §§ tillämpas första gången i fråga om ansökningar om godkännande som huvudman inom skolväsendet för utbildning som startar efter den 30 juni 2028. I fråga om sådana ansökningar får de nämnda bestämmelserna tillämpas även före ikraftträdandet.

Atlas translation: The new wording of 2 kap. 5 § and the new 2 a kap. 2-12 and 19 §§ apply first to applications for approval for education starting after 30 June 2028; for such applications they may be applied before entry into force.

**Fact:** Natural-person providers exempt from these bans.

> 9. De nya bestämmelserna i 2 a kap. 19, 20 och 22 §§ och 26 kap. 10 a § tillämpas inte på en enskild huvudman som är en fysisk person.

Atlas translation: The new 2 a kap. 19, 20 and 22 §§ and 26 kap. 10 a § do not apply to an independent provider that is a natural person.

**Fact:** Only consolidated change dated 2026:1636 seen in the text: a definition in 1 kap. 3 § (not funding).

> - utbildning: verksamhet som bedrivs av en huvudman enligt denna lag inom vilken barn eller elever deltar i undervisning och andra aktiviteter. Lag (2026:1636).

Atlas translation: "Education": activity run by a provider under this act in which children or pupils take part in teaching and other activities.

### B38. SOU 2025:72 Verktyg för en mer likvärdig resursfördelning till skolan

- Type: agency document (official inquiry)
- Issuing body: Utredningen om en nationell skolpengsnorm (U 2023:05)
- Date: 2025-06-12
- URL: https://www.regeringen.se/contentassets/7029b43b7bb24f64b25fd24e6d2d5a24/verktyg-for-en-mer-likvardig-resursfordelning-till-skolan-sou-202572.pdf (accessed 2027-01-01)
- Pinpoint: summary pp. 17-23; entry-into-force sections
- Status: proposal, not law; no bill found
- File: b-sou-2025-72.txt

**Fact:** No binding norm for now; main proposals (p. 17).

> Utredningen bedömer att det i nuläget inte är lämpligt att införa en bindande skolpengsnorm och lämnar i stället nedanstående huvud- förslag: • Inför en vägledande norm för resursfördelningen till förskole- klass och grundskola i kommunens egen regi.

Atlas translation: The inquiry judges that a binding school-money norm is not suitable at present and instead proposes: introduce a guiding norm for resource allocation to municipally run preschool class and compulsory school.

**Fact:** Six percent deduction (p. 22).

> • Kommunen ska inför varje nytt kalenderår dra av sex procent för merkostnader för utbudsansvaret från grundbeloppet till enskild huvudman.

Atlas translation: Before each calendar year the municipality shall deduct six percent from the basic amount to independent providers for the extra costs of its duty to offer education.

**Fact:** Proposed dates.

> utredningen att bestämmelserna kan träda i kraft den 1 januari 2027.

Atlas translation: ... the inquiry [judges] that the provisions can enter into force on 1 January 2027.

**Fact:** First grant year proposed.

> tillämpas första gången på resursfördelningen för kalenderåret 2028.

Atlas translation: ... applied first to resource allocation for calendar year 2028.

### B39. SOU 2026:65 Verktyg för en mer likvärdig resursfördelning – förslag för gymnasieskolan och anpassade gymnasieskolan; government press release

- Type: agency document (official inquiry) and press release
- Issuing body: Utredningen om en nationell skolpengsnorm; Utbildningsdepartementet
- Date: 2026-10-29
- URL: https://www.regeringen.se/contentassets/18b08f61d7814fb0910a89afac53fcbc/verktyg-for-en-mer-likvardig-resursfordelning--forslag-for-gymnasieskolan-och-anpassade-gymnasieskolan-sou-202665.pdf ; https://www.regeringen.se/pressmeddelanden/2026/10/utredningen-om-en-nationell-skolpengsnorm-har-lamnat-sitt-slutbetankande/ (accessed 2027-01-01)
- Pinpoint: summary pp. 19-24
- Status: proposal, not law (upper secondary only)
- File: b-sou-2026-65.txt, b-sou-2026-65-press.txt

**Fact:** Scope: upper secondary.

> Utredningen har haft i uppdrag att för gymnasieskolan och anpas- sade gymnasieskolan föreslå ett system för resursfördelning som utgår från en nationellt bindande skolpengsnorm.

Atlas translation: The inquiry was to propose, for upper secondary and adapted upper secondary school, an allocation system based on a nationally binding school-money norm.

**Fact:** Proposed exception from equal terms.

> • Möjliggör undantag från principen om bidrag på lika villkor vid särskilda skäl. Ansvaret för att erbjuda utbildning inom gymnasie- skolan och den anpassade gymnasieskolan skiljer sig åt mellan enskilda och kommunala huvudmän.

Atlas translation: Make exceptions from the equal-terms grant principle possible for special reasons. Responsibility for offering upper secondary education differs between independent and municipal providers.

**Fact:** Proposed date.

> Utredningen föreslår att författningsförslagen ska träda i kraft den 1 oktober 2027.

Atlas translation: The inquiry proposes that the legislative changes enter into force on 1 October 2027.

### B40. Ten-year compulsory school: act 2025:729 (prop. 2024/25:143, bet. 2024/25:UbU17)

- Type: committee report and statute
- Issuing body: Riksdag
- Date: decided 2025-06-18
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/en-tioarig-grundskola_hc01ubu17/ ; https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/ (accessed 2027-01-01)
- Pinpoint: decision summary; transition rule points 1-5
- Status: passed; amendments in force 2026-07-01 but applied only to teaching after 2028-06-30
- File: b-bet-2024-25-ubu17.txt, sfs-2010-800.txt

**Fact:** What changes and when.

> Förslaget innebär att förskoleklassen ersätts med en ny första årskurs i skolan. Den nya årskurs 1 blir en del av grundskolan som därmed förlängs med ett år, och årskurs 10 blir den avslutande årskursen.

Atlas translation: Preschool class is replaced by a new first school year; compulsory school is thereby extended by one year and year 10 becomes the final year.

**Fact:** Dates.

> Ändringarna i skollagen börjar gälla den 1 juli 2026 och tillämpas första gången i fråga om utbildning och annan verksamhet som bedrivs efter den 30 juni 2028.

Atlas translation: The Education Act amendments enter into force on 1 July 2026 and apply first to education and other activity after 30 June 2028.

**Fact:** Chamber date.

> Betänkandet beslutades i kammaren 18 juni 2025.

Atlas translation: Decided in the chamber on 18 June 2025.

**Fact:** Transition rule: older provisions govern until 1 July 2028.

> Äldre bestämmelser gäller fortfarande för utbildning och annan verksamhet som bedrivs före den 1 juli 2028, med undantag för bestämmelserna i 3 kap. 12 j § i den äldre lydelsen som gäller för utbildning och annan verksamhet som bedrivs före den 1 januari 2028.

Atlas translation: Older provisions still apply to education and other activity before 1 July 2028, except 3 kap. 12 j § in its older wording, which applies to activity before 1 January 2028.

### B41. Budget bill for 2027 (prop. 2026/27:1), expenditure area 16

- Type: bill
- Issuing body: Government
- Date: 2026-11-06
- URL: https://www.regeringen.se/contentassets/8fc046c8c0af47b487c3263425c3780a/utgiftsomrade-16-utbildning-och-universitetsforskning.pdf (accessed 2027-01-01)
- Pinpoint: Skolinspektionen appropriation
- Status: budget bill; decided budget not checked in this part
- File: b-bp2027-uo16.txt

**Fact:** Only follow-on of the independent-school act found: money for the Schools Inspectorate.

> De ändringar i skollagen som träder i kraft den 1 juli 2027 enligt propositionen Skärpta villkor för friskolesektorn (prop. 2025/26:292, bet. 2025/26:UbU30, rskr. 2025/26:438) innebär ökade åtaganden för Skolinspektionen. Anslaget ökas därför med 14 000 000 kronor 2027.

Atlas translation: The Education Act amendments in force on 1 July 2027 under the independent-school bill mean increased duties for the Schools Inspectorate. The appropriation is raised by SEK 14,000,000 in 2027.

**6. Orientation (secondary)**

### B42. Eurydice: Sweden, Early childhood and school education funding

- Type: secondary
- Issuing body: European Commission (Eurydice)
- Date: last update 2025-07-22
- URL: https://eurydice.eacea.ec.europa.eu/eurypedia/sweden/early-childhood-and-school-education-funding (accessed 2027-01-01)
- Pinpoint: overview
- Status: secondary
- File: b-eurydice-funding.txt

**Fact:** Overview of compulsory-school funding.

> Schools at compulsory level, municipal as well as grant-aided independent schools, are funded by municipal grants from the pupils' home municipalities and by state grants, i.e. both types of schools are grant-aided and free of charge.

Atlas translation: (Original is in English.) Both municipal and independent compulsory schools are funded by municipal grants from pupils' home municipalities and by state grants, and are free of charge.

**Not found**

- Government bill on a national school-funding norm (after SOU 2025:72 or SOU 2026:65): none found in web searches, the inquiry pages, or the 2027 budget bill (expenditure area 16 and finance plan).
- Exact 2025 compulsory-school cost by provider in thousands of kronor: SCB's database publishes millions only; Skolverket's publication gives thousands for totals only. Skolverket's interactive tables were not tried.
- A revenue split for 2025 for schools only: none; only the 2023 estimate (B6).
- Preschool-class fee rule (old 9 kap.): repealed from the consolidated text; not retrieved.
- Riksdag communication numbers for the 2009/10, 2019/20 and 2024/25 decisions, and a chamber-vote record for 2010 and 2019: not quoted from a fetched page.
- Prop. 1989/90:41 itself (page request returned HTTP 308); the committee report (B19) is quoted instead.
- The 1993 general-grant bill (prop. 1991/92:150) and report FiU29 were not opened; cited through B18 and B26.
- SKR's older page "sektornisiffror.71725.html" (cited by Skolverket) returns 404.
- OECD: not used.

## Part C: courts and independent schools

Gathered 2027-01-01. Quotes are copied from the saved texts (line breaks collapsed; hyphenation left as the PDF text has it).

**1. The four approved rulings**

### C1 HFD 2015 ref. 53 (Malmö: extra money during the budget year)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2015-10-01, case no. 3876-14
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2015/hfd-2015-ref.-53.pdf
- Accessed: 2027-01-01
- Pinpoint: referat pp. 1-9
- Status: law in force (precedent)
- File: hfd-2015-ref.-53.txt
- Parties: I.P. (municipal member) v. Malmö municipality. Legality review under the Local Government Act (laglighetsprövning).
- Lower courts: Administrative Court in Malmö (2013-01-11) quashed the decision; Administrative Court of Appeal in Gothenburg (2014-06-13) dismissed the appeal. HFD dismissed the municipality's appeal.
- What changed: the municipal executive committee decision of 29 February 2012 stayed quashed; extra resources added during a year must reach independent providers the same year.

**Fact:** The municipal decision

> Kommunstyrelsen i Malmö kommun beslutade den 29 februari 2012, § 72, att ge FoU Malmö-utbildning i uppdrag att genomföra en skolsatsning inom de pedagogiska verksamheterna i Malmö kommun (Skolsatsning 2012 – Språkutvecklande insatser). Vidare beslutade kommunstyrelsen att anslå medel för skolsatsningen ur kommunstyrelsens anslag till förfogande i budgeten för 2012 och att beakta motsvarande belopp i budgeten för 2013. Beslutet, som omfattade samtliga skolformer samt fritidshem, innebar också att fristående huvudmän skulle få del av motsvarande resurstillskott när de faktiska kostnaderna i de kommunala verksamheterna verifierats genom bokslut.

Atlas translation: The municipal executive committee of Malmö decided on 29 February 2012, section 72, to commission FoU Malmö-utbildning to carry out a school initiative (School Initiative 2012, language development) in the municipality's educational activities, to allocate money from the committee's 2012 budget and to take a matching amount into account in the 2013 budget. The decision also meant that independent providers would receive a matching addition once actual costs had been verified through the annual accounts.

**Fact:** The question

> Frågan i målet gäller om kommunstyrelsens beslut att under budgetåret tillföra skolverksamhet och fritidshem som bedrivs i egen regi ytterligare resurser inom ramen för grundbeloppet strider mot lag eller annan författning på grund av att de fristående verksamheterna får del av motsvarande bidrag först under påföljande budgetår.

Atlas translation: The question is whether the committee's decision to add resources during the budget year to municipally run schools and leisure-time centres, within the basic amount, breaks law or regulation because independent operations receive the matching grant only in the following budget year.

**Fact:** Holding

> I det nu aktuella fallet har kommunstyrelsen beslutat att under löpande budgetår tillföra den egna verksamheten ytterligare resurser inom ramen för grundbeloppet. För de enskilt bedrivna verksamheterna innebar beslutet att de skulle få del av motsvarande tillskott först under påföljande år. Enligt Högsta förvaltningsdomstolens mening medför denna senareläggning av utbetalningen att villkoren för kommunalt och enskilt bedriven verksamhet inte är lika. Beslutet strider därmed mot bestämmelserna i skollagen om att bidrag till enskilt bedrivna verksamheter ska bestämmas efter samma grunder som kommunen tillämpar vid fördelning av resurser till sin egen verksamhet.

Atlas translation: In this case the committee decided to add resources to its own operations during the budget year, within the basic amount. The independent operations would receive the matching addition only the following year. In the Court's view, this later payment means the terms are not equal. The decision therefore breaks the Education Act's rule that grants to independent operations be set on the same grounds the municipality applies to its own.

**Fact:** Operative order

> Högsta förvaltningsdomstolen avslår överklagandet.

Atlas translation: The Supreme Administrative Court dismisses the appeal.

### C2 HFD 2020 ref. 8 (Eskilstuna: size of the additional amount for special support)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2020-02-17, case no. 5544-18
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2020/referat/hfd-2020-ref.-8.pdf
- Accessed: 2027-01-01
- Pinpoint: paragraphs 1-34
- Status: law in force (precedent)
- File: hfd-2020-ref.-8.txt
- Parties: Förskolan Föräldrakooperativet Trollskogen i Torshälla (a parent cooperative preschool) v. Eskilstuna municipality. This is a PRESCHOOL case.
- Lower courts: Administrative Court in Linköping (2017-07-14) dismissed the appeal; Administrative Court of Appeal in Jönköping (2018-09-10) did the same.
- What changed: the municipality's general halving did not stand for this child; the case went back for a new individual assessment.

**Fact:** The facts: a general 50 percent cut

> Eskilstuna kommun beviljade i beslut den 28 juni 2016 tilläggsbelopp med halva det sökta beloppet.

Atlas translation: In a decision of 28 June 2016, Eskilstuna municipality granted an additional amount of half the sum applied for.

**Fact:** The question

> Frågan i målet är om storleken på ett tilläggsbelopp för ett barn kan bestämmas med hänvisning till ett generellt beslut i en kommun om nedsättning av tilläggsbeloppen för en viss grupp barn med omfattande behov av särskilt stöd.

Atlas translation: The question is whether the size of an additional amount for a child can be set by reference to a general municipal decision reducing additional amounts for a group of children with extensive need of special support.

**Fact:** Holding: individual assessment

> Det framgår alltså av skollagen och dess förarbeten samt av rättspraxis, att det beträffande tilläggsbelopp för barn som har ett omfattande behov av särskilt stöd ska göras en individuell bedömn- ing avseende varje barns unika behov. Bedömningen ska, förutom frågan om ett tilläggsbelopp över huvud taget ska lämnas, också avse tilläggsbeloppets storlek. Det står vidare klart att likabehand- lingsprincipen inte gäller direkt i fråga om tilläggsbelopp.

Atlas translation: It thus follows from the Education Act, its preparatory works and case law that for additional amounts for children with extensive need of special support, each child's unique needs must be assessed individually. Besides whether an amount is paid at all, the assessment must cover its size. It is also clear that the equal-treatment principle does not apply directly to additional amounts.

**Fact:** Holding: no budget frame

> Bestämmelserna i 14 kap. 1 och 2 §§ skolförordningen om fastställande av bidrag per kalenderår och ändringar av bidrag under budgetår ger visserligen intryck av att även tilläggsbeloppets storlek ska bestämmas med utgångspunkt i de ekonomiska förhållandena i hemkommunens egen verksamhet eller utifrån en förutbestämd budgetram. Mot bakgrund av reglerna i skollagen och hur dessa kommit att tolkas saknas emellertid lagstöd för en sådan ordning.

Atlas translation: The provisions of chapter 14, sections 1 and 2 of the School Ordinance do give the impression that the size of the additional amount should also be set from the financial conditions of the home municipality's own operations or a predetermined budget frame. Given the Education Act and how it has been interpreted, there is no statutory support for such an arrangement.

**Fact:** Holding: standard for the amount

> Utgångspunkten när storleken på ett tilläggsbelopp ska fastställas ska vara att barnets behov av stöd kan tillgodoses i praktiken. Beloppet ska vara skäligt och bör, även om tilläggs- belopp enligt skollagen endast gäller i förhållande till fristående verksamheter, kunna fastställas genom en jämförelse med vad ett motsvarande stöd inom hemkommunen i allmänhet hade kostat.

Atlas translation: The starting point when setting the size of an additional amount is that the child's need for support can be met in practice. The amount must be reasonable and should, although additional amounts under the Education Act apply only to independent operations, be capable of being set by comparison with what equivalent support within the home municipality would generally have cost.

**Fact:** Operative order

> Högsta förvaltningsdomstolen upphäver underinstansernas avgöranden och visar målet åter till Eskilstuna kommun för förnyad prövning i enlighet med vad som anges i skälen för avgörandet.

Atlas translation: The Court sets aside the lower courts' decisions and remits the case to Eskilstuna municipality for a new assessment as stated in the reasons.

### C3 HFD 2020 ref. 22 (Vintertullsskolan: admission may not depend on the additional amount)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2020-04-23, case no. 314-19
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2020/referat/hfd-2020-ref.-22.pdf
- Accessed: 2027-01-01
- Pinpoint: paragraphs 1-40 and dissent
- Status: law in force (precedent). The current 10:35 (C25) was last amended by act 2022:1104, after this ruling; compare before applying the holding to the current text
- File: hfd-2020-ref.-22.txt
- Parties: Vintertullsskolan i Stockholm AB (independent compulsory school, grades 7-9) v. the Swedish Schools Inspectorate (Statens skolinspektion). The municipality is not a party; the school is in Stockholm.
- Lower courts: the Inspectorate ordered the company, on penalty of SEK 300,000, to stop the condition; the Administrative Court in Stockholm (2018-06-29) and the Administrative Court of Appeal (2018-12-12) upheld the order (the latter changed only the deadline).
- Split decision: two of five justices (Bull, Anderson) dissented and would have allowed the appeal.
- What changed: the order stood; the deadline was moved to one month after service.

**Fact:** The question

> Frågan i målet är om en fristående skola, som har begränsat sin utbildning till att avse elever med ett omfattande behov av särskilt stöd, kan ställa som villkor för att ta emot en elev att hemkommunen först ska ha beviljat en ansökan om tilläggsbelopp för eleven.

Atlas translation: (Appellant school takes grades 7-9.) The question is whether an independent school that has limited its education to pupils with extensive need of special support may require, as a condition for admitting a pupil, that the home municipality first grant an application for an additional amount for the pupil.

**Fact:** Holding: condition not allowed

> I realiteten begränsar skolan således sitt mottagande till att avse elever vars hemkommun lämnar ett visst ekonomiskt bidrag till skolan. En sådan begränsning är inte förenlig med 10 kap. 35 § första stycket skollagen.

Atlas translation: In reality the school limits its admissions to pupils whose home municipality pays the school a certain financial contribution. Such a limitation is not compatible with chapter 10, section 35, first paragraph of the Education Act.

**Fact:** Holding: when a school may refuse for money reasons

> Förutsättningarna för en huvudman för en fristående grundskola att av ekonomiska skäl neka att ta emot eller ge fortsatt utbildning åt en elev regleras uttöm- mande i 10 kap. 35 § andra stycket skollagen. Detta är tillåtet bara när tilläggsbelopp nekas på den i lagen angivna grunden.

Atlas translation: The conditions under which an independent compulsory school may, for financial reasons, refuse to admit or keep educating a pupil are regulated exhaustively in chapter 10, section 35, second paragraph. This is allowed only when an additional amount is refused on the ground stated in the Act.

**Fact:** Operative order

> Högsta förvaltningsdomstolen ändrar underinstansernas avgörand- en endast på så sätt att den tid inom vilken Vintertullsskolan i Stockholm AB ska avhjälpa de brister som påtalas i föreläggandet bestäms till en månad från det att bolaget har delgetts denna dom.

Atlas translation: The Court changes the lower courts' decisions only in that the time within which Vintertullsskolan i Stockholm AB must remedy the shortcomings named in the order is set at one month from service of this judgment.

### C4 HFD 2021 ref. 69 (Malmö: netting deficits against earlier surpluses)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2021-12-14, case no. 2078-20
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2021/referat/hfd-2021-ref.-69.pdf
- Accessed: 2027-01-01
- Pinpoint: paragraphs 1-38
- Status: law in force (precedent)
- File: hfd-2021-ref.-69.txt
- Parties: I.P. v. Malmö municipality (compulsory school board, decision of May 2018). It concerns preschool class and leisure-time centres (fritidshem), not grades 1-9. Legality review.
- Lower courts: Administrative Court in Malmö (2019-05-10) dismissed the appeal; Administrative Court of Appeal in Gothenburg (2020-03-25) allowed it and quashed the decision in part. HFD reversed the Court of Appeal.
- What changed: Malmö's decision not to compensate (preschool class) or only partly compensate (fritidshem) for the 2017 deficit stood.

**Fact:** The question

> Frågan i målet är om en kommuns beslut att helt eller delvis avstå från att kompensera fristående förskoleklasser och fritidshem för de motsvarande kommunala verksamheternas budgetunderskott på den grunden att underskott kvittas mot tidigare års överskott i kommunens egna verksamhet strider mot lag eller annan författning.

Atlas translation: The question is whether a municipal decision to refrain, wholly or partly, from compensating independent preschool classes and leisure-time centres for budget deficits in the corresponding municipal operations, on the ground that the deficit is netted against earlier surpluses in the municipality's own operations, breaks law or regulation.

**Fact:** Background rule: a deficit the municipality absorbs is an addition

> Likabehandlingsprincipen aktualiseras även när ytterligare resurser tillförs den kommunala verksamheten efter budgetårets slut. Om det t.ex. vid en avstämning efter ett avslutat budgetår visar sig att en kommunal skolverksamhet har förbrukat mer resurser än vad som ingått i den budget som legat till grund för grundbeloppet Ref 69 HFD 2021 och kommunen då väljer att inte belasta den kommunala verksam- heten med underskottet, så innebär det att ytterligare resurser har tillförts den kommunala verksamheten.

Atlas translation: The equal-treatment principle also applies when more resources are given to municipal operations after the budget year ends. For example, if a reconciliation shows that a municipal school operation used more than the budget on which the basic amount was based, and the municipality chooses not to charge the deficit to that operation, additional resources have been given to it.

**Fact:** Holding

> Enligt Högsta förvaltningsdomstolens mening kan detta emellertid inte anses stå i strid med likabehandlingsprincipen. Tvärtom förhåller det sig så, att om en kommun alltid skulle behöva kompensera fristående verksamheter för enskilda års underskott i den kommunala verksamheten men samtidigt inte ha möjlighet att utnyttja tidigare uppkomna överskott, skulle det innebära att den HFD 2021 Ref 69 kommunala verksamheten – sett över tid – tilldelas mindre resurser i förhållande till de fristående verksamheterna.

Atlas translation: In the Court's view this cannot be considered to conflict with the equal-treatment principle. On the contrary, if a municipality always had to compensate independent operations for single-year deficits in its own operations but could not use earlier surpluses, the municipal operations would over time receive fewer resources than the independent ones.

**Fact:** Operative order

> Högsta förvaltningsdomstolen upphäver kammarrättens dom och fastställer förvaltningsrättens domslut.

Atlas translation: The Court sets aside the Court of Appeal's judgment and affirms the operative part of the Administrative Court's judgment.

**2. Timeline candidates: other rulings**

### C5 HFD 2012 ref. 46 (Malmö v. Bladins skola: the additional amount)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2012-06-07, case no. 4314-11
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2012/mal-nr-4314-11.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 1 and 6-7. The PDF is the judgment, not the referat; the ref. number is confirmed by the court database (search log) and by HFD 2020 ref. 8 paragraph 25
- Status: law in force as precedent; the Education Act provision was later amended (see HFD 2020 ref. 8, para. 26)
- File: c-hfd-4314-11.txt

**Fact:** Holding

> En förutsättning för att tilläggsbelopp ska kunna lämnas är att eleven har ett omfattande behov av särskilt stöd som inte är förknippat med undervisnings- situationen. Stödåtgärderna ska vara extraordinära. Näst intill alla elevers behov ska därmed kunna tillgodoses inom ramen för grundbeloppet.

Atlas translation: A condition for an additional amount is that the pupil has an extensive need of special support not connected with the teaching situation. The support measures must be extraordinary. Nearly all pupils' needs should therefore be met within the basic amount.

**Fact:** Operative order

> Högsta förvaltningsdomstolen upphäver kammarrättens och förvaltningsrättens domar samt fastställer Malmö kommuns beslut att avslå ansökan om tilläggsbelopp.

Atlas translation: The Court sets aside the judgments of the Court of Appeal and Administrative Court and affirms Malmö municipality's decision to refuse the application for an additional amount.

### C6 HFD 2017 ref. 35 (Umeå / Minervaskolan: general decisions on the basic amount)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2017-06-19, case no. 5998-16
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2017/hfd-2017-ref.-35.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 1-4 (upper secondary case)
- Status: law in force (precedent)
- File: hfd-2017-ref.-35.txt

**Fact:** Holding

> Högsta förvaltningsdomstolen konstaterar att det aktuella beslutet inte riktar sig till någon viss enskild huvudman utan utgör ett generellt beslut om vilken bidragsnivå som kommunen avser att tillämpa kommande kalenderår. Beslutet innefattar således inte något ställningstagande beträffande frågan i vilken mån Minervaskolan har rätt till bidrag för det aktuella kalenderåret. Mot denna bakgrund kan beslutet inte bli föremål för förvaltningsrättsligt överklagande.

Atlas translation: The Court finds that the decision is not directed to any particular private provider but is a general decision on the grant level the municipality intends to apply the coming calendar year. It therefore takes no position on whether Minervaskolan is entitled to a grant. Against this background the decision cannot be appealed by administrative appeal.

**Fact:** Operative order

> Högsta förvaltningsdomstolen avslår överklagandet.

Atlas translation: The Supreme Administrative Court dismisses the appeal.

### C7 HFD 2020 ref. 69 (Umeå / Minervaskolan: same rule for compulsory school)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2020-12-15, case no. 3918-19
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2020/referat/hfd-2020-ref.-69.pdf
- Accessed: 2027-01-01
- Pinpoint: paragraphs 25-31
- Status: law in force (precedent)
- File: hfd-2020-ref.-69.txt

**Fact:** Holding

> Sammanfattningsvis omfattas inte generella beslut om nivån på olika bidrag, liksom inte heller andra generella ställnings- taganden avseende bidrag, av överklagandebestämmelsen i skollagen. Sådana beslut kan i stället bli föremål för en laglighets- prövning enligt reglerna i kommunallagen.

Atlas translation: In summary, general decisions on the level of various grants, like other general positions on grants, are not covered by the Education Act's appeal provision. Such decisions can instead be subject to a legality review under the Local Government Act.

**Fact:** Operative order

> Högsta förvaltningsdomstolen upphäver kammarrättens och förvaltningsrättens domar samt visar målet åter till förvaltnings- rätten för handläggning enligt bestämmelserna om laglighets- prövning i kommunallagen.

Atlas translation: The Court sets aside both lower judgments and remits the case to the Administrative Court to be handled as a legality review under the Local Government Act.

### C8 HFD 2024 ref. 46 (Täby: "quality money" and distribution by need)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2024-09-12, case no. 5519-22
- URL: https://www.domstol.se/globalassets/filer/domstol/hogstaforvaltningsdomstolen/2024/referat/hfd-2024-ref.-46.pdf
- Accessed: 2027-01-01
- Pinpoint: paragraphs 1-15
- Status: law in force (precedent). Found by this search; not among the four approved pop-ups
- File: c-hfd-2024-ref-46.txt
- Concerns how a municipality distributes money among all its compulsory schools, municipal and independent; Education Act ch. 2 s. 8 b. Lower courts had quashed Täby's decision; HFD dismissed Täby's appeal.

**Fact:** The rule

> I 2 kap. 8 b § skollagen föreskrivs att kommuner ska fördela resurser till utbildning inom skolväsendet efter barnens och elevernas olika förutsättningar och behov.

Atlas translation: Chapter 2, section 8 b of the Education Act provides that municipalities shall distribute resources for education in the school system according to children's and pupils' different circumstances and needs.

**Fact:** Holding

> Den modell för prövning av kvalitetspengen som kommunen har beslutat om kan emellertid leda till att en skola som har barn och elever som kräver mer resurser för att nå utbildningens mål blir utan resursförstärkning, trots de behov som finns. Konstruktionen innebär därmed, som underinstanserna funnit, att barnens och elevernas olika förutsättningar och behov inte ligger till grund för fördelningen av resurser.

Atlas translation: The model Täby decided on for assessing the quality money can, however, leave a school whose children and pupils need more resources to reach the goals without reinforcement despite those needs. The design therefore means, as the lower courts found, that children's and pupils' different circumstances and needs are not the basis for distributing resources.

**Fact:** Operative order

> Högsta förvaltningsdomstolen avslår överklagandet.

Atlas translation: The Supreme Administrative Court dismisses the appeal.

### C9 HFD 2017 ref. 50 (Linköping: municipal resource schools)

- Type: court opinion
- Issuing body: Supreme Administrative Court (Högsta förvaltningsdomstolen, HFD)
- Date: 2017-06-28, case no. 3086-16
- URL: https://rattspraxis.etjanst.domstol.se/sok/publicering/cc9e936c-6850-4678-b6ce-0b32c81d2855
- Accessed: 2027-01-01
- Pinpoint: headnote and reasoning (court database text)
- Status: law in force as precedent; school-organisation point, not money. The Education Act has since added rules on resource schools
- File: c-hfd-2017-ref-50.txt

**Fact:** Holding on freedom to organise

> Bestämmelsen bör enligt Högsta förvaltningsdomstolens mening läsas i ljuset av principen om det fria skolvalet och syftar därför främst till att säkerställa vårdnadshavarens frihet vid val av skola för eleven.

Atlas translation: In the Court's view the provision (10:30) should be read in light of the principle of free school choice and therefore mainly aims to secure the guardian's freedom in choosing a school for the pupil.

### C10 Administrative Court in Gothenburg, case 4137-24 (SEK 90 million for pensions)

- Type: court opinion (first instance; not a precedent)
- Issuing body: Förvaltningsrätten i Göteborg
- Date: 2024-06-13
- URL: https://www.domstol.se/globalassets/filer/domstol/forvaltningsratten_goteborg/dom_fr_4137-24.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 1 and 10-11
- Status: first-instance judgment; NO APPEAL OUTCOME FOUND, finality not confirmed (see Not found). The city's companion case is 6279-24 (enforcement)
- File: c-fr-goteborg-4137-24.txt

**Fact:** Operative order

> Förvaltningsrätten upphäver Grundskolenämnden i Göteborgs kommuns beslut att avsätta 90 miljoner kr till elevpengen för att kompensera skolenheternas ökade kostnader avseende avtalade förmånsbestämda pensioner och avslår överklagandena i övrigt.

Atlas translation: The Administrative Court quashes the compulsory school board's decision to set aside SEK 90 million for the per-pupil amount to compensate schools' higher costs for agreed defined-benefit pensions, and otherwise dismisses the appeals.

**Fact:** Reason

> Grundskolenämndens beslut att kräva att de fristående huvudmännen styrker sina pensionskostnader för att få ta del av tillskottet i denna del strider därför redan av den anledningen mot regeln i 10 kap. 38 § skollagen om att grundbeloppsbidraget ska bestämmas efter samma grunder som hemkommunen tillämpar vid fördelning av resurser till den egna grundskolan.

Atlas translation: The board's decision to require independent providers to substantiate their pension costs in order to share in this part of the addition already for that reason conflicts with the rule in 10:38 that the basic amount shall be set on the same grounds the home municipality applies to its own compulsory school.

### C11 Domstol.se news item on the Gothenburg judgment

- Type: agency document
- Issuing body: Förvaltningsrätten i Göteborg (Swedish Courts)
- Date: 2024-06-13
- URL: https://www.domstol.se/nyheter/2024/06/dom-i-mal-om-bidrag-till-friskolor-i-goteborgs-kommun/
- Accessed: 2027-01-01
- Pinpoint: news text
- Status: news release about a court judgment
- File: c-domstol-news-2024.txt

**Fact:** Summary by the court

> Förvaltningsrätten har idag i stora delar upphävt grundskolenämndens beslut om att tilldela extra medel till de kommunala grundskolorna.

Atlas translation: The Administrative Court has today largely quashed the compulsory school board's decision to allocate extra money to the municipal compulsory schools.

**3. Rulings and opinions on equalization, school spending, closures and independent-school grants**

### C12 RÅ 2000 ref. 19 (Täby: equalization fee and the constitution)

- Type: court opinion
- Issuing body: Supreme Administrative Court (then Regeringsrätten)
- Date: 2000-05-02, case no. 4802-99 (three further cases decided the same way the same day)
- URL: https://rattspraxis.etjanst.domstol.se/sok/publicering/b1def253-b492-4fe9-af50-ecdeb57f3392
- Accessed: 2027-01-01
- Pinpoint: court database text, "Regeringsrättens bedömning" and "avgörande"
- Status: Decided under the 1995 acts (1995:1514-1517), since replaced by the Equalization Act (2004:773). It is NOT a ruling on the current act
- File: c-ra-2000-ref-19.txt
- Parties: Täby municipality; application for reopening (resning) of the government's decision on its 1997 equalization fee. Täby argued the laws obviously conflicted with Instrument of Government 1:7 second paragraph (text then in force).

**Fact:** Holding

> På grund av det anförda finner Regeringsrätten att varken lagen om utjämningsavgift eller någon av de övriga lagar som reglerar det nuvarande statsbidrags- och utjämningssystemet för kommuner och landsting står i uppenbar strid med 1 kap. 7 § RF. Täby kommuns resningsansökan skall därför avslås.

Atlas translation: For these reasons the Court finds that neither the act on the equalization fee nor any other act governing the present state grant and equalization system for municipalities and county councils stands in obvious conflict with chapter 1, section 7 of the Instrument of Government. Täby's application for reopening is therefore refused.

**Fact:** Reasoning

> Lagen om utjämningsavgift får anses ansluta till den lagstiftningspraxis som sålunda utbildats under en lång följd av år.

Atlas translation: The act on the equalization fee can be considered to follow the legislative practice thus developed over a long series of years.

**Fact:** Operative order

> Regeringsrätten avslår ansökningen.

Atlas translation: The Supreme Administrative Court refuses the application.

### C13 Prop. 2003/04:155, Changes in the municipal equalization system (what the Council on Legislation had said in 1995)

- Type: bill
- Issuing body: Government (Finance Ministry)
- Date: spring 2004
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/andringar-i-det-kommunala-utjamningssystemet_gr03155/html/
- Accessed: 2027-01-01
- Pinpoint: account of the Council on Legislation (Lagrådet)
- Status: bill behind the Equalization Act (2004:773), which is in force
- File: c-prop-2003-04-155.txt

**Fact:** Lagrådet advised against the spring 1995 draft

> Under riksdagens behandling av kompletteringspropositionen inhämtades Lagrådets yttrande över förslaget till lag om utjämning av skatteinkomster och kostnader i kommuner och landsting. Lagrådet avstyrkte förslaget med motiveringen att det inte var förenligt med bestämmelserna om den kommunala beskattningsrätten i 1 kap. 7 § andra stycket regeringsformen.

Atlas translation: While the Riksdag handled the supplementary budget bill, the opinion of the Council on Legislation was obtained on the draft act on equalizing tax revenue and costs in municipalities and county councils. The Council advised against it on the ground that it was not compatible with the provisions on the municipal power to tax in chapter 1, section 7, second paragraph of the Instrument of Government.

**Fact:** The reworked 1995 version was not opposed

> Regeringen återkom till riksdagen under hösten 1995 med ett förslag som givits en annan lagteknisk utformning och som Lagrådet inte hade motsatt sig (prop. 1995/96:64).

Atlas translation: The government returned in autumn 1995 with a proposal in a different legal-technical form, which the Council on Legislation did not oppose.

### C14 Council on Legislation opinion, 2004-05-06 (draft Equalization Act)

- Type: agency document (Lagrådet opinion)
- Issuing body: Lagrådet
- Date: 2004-05-06
- URL: https://www.lagradet.se/wp-content/uploads/lagradet-attachments/Andringar%20i%20det%20kommunala%20utjamningssystemet.pdf
- Accessed: 2027-01-01
- Pinpoint: 3 pp.; comments on title, s. 3, s. 7, transition
- Status: opinion on a draft; the act passed
- File: c-lagradet-2004-05-06.txt
- The opinion comments on drafting and on giving the government too much discretion over the county tax rates in s. 7; no objection under the constitution's municipal taxation rule appears in it.

**Fact:** Comment on s. 7

> Med det föreliggande förslaget till 7 § jämfört med 6 § ges regeringen ett inflytande över avgiftsskyldigheten utanför riksdagens kontroll i en omfattning som starkt kan ifrågasättas.

Atlas translation: With the present draft of section 7, compared with section 6, the government gets an influence over the liability to pay the fee, outside the Riksdag's control, to an extent that can be strongly questioned.

### C15 RÅ 2009 ref. 3 (Malmö: "same grounds" and premises costs)

- Type: court opinion
- Issuing body: Regeringsrätten
- Date: 2009-01-26, case no. 3431-05
- URL: https://rattspraxis.etjanst.domstol.se/sok/publicering/2614b4f6-d8f7-4191-8323-ed3258f4734a
- Accessed: 2027-01-01
- Pinpoint: court database text
- Status: decided under the old Education Act (1985:1100); upper secondary
- File: c-ra-2009-ref-3.txt

**Fact:** Holding on the purpose of "same grounds"

> Som framgår av förarbetena är avsikten med en beräkning av bidragen efter samma grunder att skapa likvärdiga ekonomiska förutsättningar mellan de fristående och de kommunala skolorna.

Atlas translation: As the preparatory works show, the intention of calculating grants on the same grounds is to create equivalent financial conditions between independent and municipal schools.

### C16 RÅ 2008 ref. 29 (Södertälje: a municipally owned company may run independent schools)

- Type: court opinion
- Issuing body: Regeringsrätten
- Date: 2008-06-12, case no. 4410-07
- URL: https://rattspraxis.etjanst.domstol.se/sok/publicering/0f426ce0-79cf-411b-b4d3-1bf9faae9045
- Accessed: 2027-01-01
- Pinpoint: headnote is in the court database; the Court adopted the Court of Appeal's assessment
- Status: old Education Act; current law restricts this (ch. 2 s. 6, until 2027-07-01)
- File: c-ra-2008-ref-29.txt

**Fact:** Operative reasoning

> Regeringsrätten gör samma bedömning som kammarrätten. Regeringsrättens avgörande: Regeringsrätten avslår överklagandet.

Atlas translation: The Supreme Administrative Court makes the same assessment as the Court of Appeal. Operative order: the Court dismisses the appeal.

### C17 SKR, guide to rulings on grants to private providers (revised 2026-11-04)

- Type: secondary
- Issuing body: Swedish Association of Local Authorities and Regions (SKR), an association of municipalities and regions
- Date: 2026-11-04 (date from the file name)
- URL: https://skr.se/download/18.43ed7a771a1a1979934b37c3/1794218082941/Domar-om-bidragen-reviderad%2020261104.pdf
- Accessed: 2027-01-01
- Pinpoint: sections 1-11; lists HFD 2015:53, 2017:35, 2020:8, 2020:22, 2021:69, 2024:46, 2012:46 and lower-court rulings
- Status: secondary. It replaces the October 2025 list "Intressanta domar fristående skolor", which now returns HTTP 404
- File: c-skr-domar-2026.txt

**Fact:** Weight of lower-court rulings, as SKR puts it

> Högsta förvaltningsdomstolens (HFD) avgöranden väger tyngst. HFD avgöranden är prejudicerande och ska ge vägledning för rättstillämpningen.

Atlas translation: Rulings of the Supreme Administrative Court weigh most. They are precedents and are meant to guide the application of the law.

C16 headnote as shown in the courts database (old law): a municipality owning a limited company did not bar the company from running independent schools.

**4. Independent schools in the Education Act (versions in force 2027-01-01)**

### C18 Education Act ch. 2 s. 5: approval

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800, consolidated; this wording per act 2025:729
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 2 s. 5, version ending 2027-07-01
- Status: law in force on 2027-01-01. A new wording (act 2026:1634) enters into force 2027-07-01: only legal persons may be approved; conditions move to new ch. 2 a (transition: applies to applications for education starting after 2028-06-30; natural persons keep approvals to 2029-06-30). Act 2025:729 text is subject to its own transition rule (older law for teaching before 2028-07-01)
- File: sfs-2010-800.txt

**Fact:** Who may be approved, for which school forms

> Enskilda får efter ansökan godkännas som huvudmän för förskola, grundskola, anpassad grundskola, gymnasieskola, anpassad gymnasieskola och fritidshem.

Atlas translation: Private parties may, on application, be approved as providers of preschool, compulsory school, adapted compulsory school, upper secondary school, adapted upper secondary school and leisure-time centre.

**Fact:** Conditions for approval

> Godkännande ska lämnas om den enskilde 1. genom erfarenhet eller på annat sätt har förvärvat insikt i de föreskrifter som gäller för verksamheten, 2. har ekonomiska förutsättningar att följa de föreskrifter som gäller för verksamheten, och 3. i övrigt har förutsättningar att följa de föreskrifter som gäller för utbildningen.

Atlas translation: Approval shall be given if the applicant (1) has acquired, through experience or otherwise, insight into the rules for the operation, (2) has the financial capacity to follow those rules, and (3) otherwise has the capacity to follow the rules for the education.

**Fact:** Negative consequences and enough pupils

> För att godkännande ska lämnas krävs, utöver det som anges i andra-fjärde styckena, att utbildningen inte innebär påtagliga negativa följder på lång sikt för eleverna eller för den del av skolväsendet som anordnas av det allmänna i den kommun där utbildningen ska bedrivas. Om ansökan avser gymnasieskola eller anpassad gymnasieskola ska följderna i närliggande kommuner för den del av skolväsendet som anordnas av det allmänna också beaktas. Avser ansökan grundskola eller anpassad grundskola krävs därutöver att elevunderlaget är tillräckligt för att verksamheten ska kunna bedrivas långsiktigt.

Atlas translation: Approval further requires that the education does not entail significant negative consequences in the long term for pupils or for the publicly organised part of the school system in the municipality where it is to be run. For upper secondary applications, consequences in neighbouring municipalities are also considered. For compulsory school, the pupil base must also be sufficient for long-term operation.

**Fact:** Future wording (passed, not in force)

> Enskilda som är juridiska personer får efter ansökan godkännas som huvudmän för förskola, grundskola, anpassad grundskola, gymnasieskola, anpassad gymnasieskola och fritidshem. Villkor för godkännande finns i 2 a kap.

Atlas translation: (From 2027-07-01) Private parties that are legal persons may, on application, be approved as providers of preschool, compulsory school, adapted compulsory school, upper secondary school, adapted upper secondary school and leisure-time centre. Conditions for approval are in chapter 2 a.

### C19 Education Act ch. 2 ss. 6 and 7: municipally owned bodies; who approves

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 2 ss. 6 and 7, versions ending 2027-07-01
- Status: law in force until 2027-07-01 (act 2026:1634 rearranges into ch. 2 a)
- File: sfs-2010-800.txt

**Fact:** Limit on municipally influenced companies

> För att ett bolag eller en förening, där en kommun eller en region äger aktier eller andelar eller på annat sätt har ett rättsligt inflytande över verksamheten, ska godkännas som huvudman enligt 5 § gäller utöver vad som föreskrivs där att

Atlas translation: For a company or association in which a municipality or region owns shares or otherwise has legal influence to be approved as provider under section 5, it is also required that

**Fact:** ...the three conditions

> 1. bestämmanderätten inte tillkommer enbart en eller flera kommuner eller regioner eller juridiska personer där en kommun eller en region genom ägande eller på annat sätt har ett rättsligt bestämmande inflytande, 2. samverkan mellan en kommun eller en region och en enskild är nödvändig för att verksamheten ska komma till stånd, och 3. det finns särskilda skäl med hänsyn till utbildningens innehåll eller utformning.

Atlas translation: (1) control does not belong solely to one or more municipalities or regions or bodies they control, (2) cooperation between a municipality or region and a private party is necessary for the operation to come about, and (3) there are special reasons having regard to the content or design of the education.

**Fact:** Approving authority

> Statens skolinspektion handlägger ärenden om godkännande av enskild som huvudman för - grundskola, - anpassad grundskola, - gymnasieskola, - anpassad gymnasieskola, eller - fritidshem som anordnas vid en skolenhet med grundskola eller anpassad grundskola.

Atlas translation: The Swedish Schools Inspectorate handles applications for approval as private provider of compulsory school, adapted compulsory school, upper secondary school, adapted upper secondary school, or a leisure-time centre attached to a school unit with compulsory or adapted compulsory school.

### C20 Prop. 2025/26:292: profit and who runs schools

- Type: bill
- Issuing body: Government (Education Ministry)
- Date: 2026-06-25
- URL: https://regeringen.se/contentassets/3a7707b558fb49479976a3a8bf8ff985/skarpta-villkor-for-friskolesektorn-prop.-202526292.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 39, 53, 57
- Status: bill; passed as act 2026:1634 (consolidated Education Act), in force 2027-07-01. Its description of the current law is used here
- File: c-prop-2025-26-292.txt

**Fact:** No special rule on profit in school law

> Det finns ingen särskild reglering i skollagstiftningen om enskilda huvud- mäns vinster eller vinstutdelning.

Atlas translation: There is no special regulation in school legislation on private providers' profits or profit distribution.

**Fact:** Companies and associations run schools

> Utbildning enligt skollagen bedrivs av såväl offentliga huvudmän, såsom kommuner, som av enskilda huvudmän, t.ex. bolag eller föreningar

Atlas translation: Education under the Education Act is run both by public providers, such as municipalities, and by private providers, for example companies or associations

**Fact:** Share of independent compulsory schools run by limited companies (year not stated in this sentence)

> I dag drivs dock majoriteten av de fristående grundskolorna (63 procent) av aktiebolag, vilket kan jämföras med 1,5 procent år 1991.

Atlas translation: Today, however, the majority of independent compulsory schools (63 percent) are run by limited companies, compared with 1.5 percent in 1991.

**Fact:** Payment rule and free use of the money, as the government describes it

> Dagens reglering innebär att kommuner är skyldiga att ersätta enskilda huvudmän med samma belopp som lämnas till den egna förskole- eller skolverksamheten. Det kommunala bidraget (den s.k. skolpengen) följer dock inte med barnet eller eleven till den valda förskolan eller skolan, utan ersättningen tillfaller den enskilde huvudmannen som kan disponera bidraget fritt.

Atlas translation: Current rules mean that municipalities must pay private providers the same amounts as they give their own preschool or school operations. The municipal grant (the school voucher) does not follow the child or pupil to the chosen preschool or school; the payment goes to the private provider, who may use it freely.

### C21 Education Act ch. 2 a ss. 17-21: value-transfer ban (act 2026:1634)

- Type: statute
- Issuing body: Riksdag
- Date: act 2026:1634, consolidated into SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 2 a ss. 17, 19, 20
- Status: PASSED, NOT IN FORCE until 2027-07-01 (transition: s. 19 first applies to approval applications for education starting after 2028-06-30; ss. 19, 20, 22 do not apply to natural persons)
- File: sfs-2010-800.txt

**Fact:** Definition of value transfer

> Med värdeöverföring avses i denna lag en affärshändelse som medför att den delen av en juridisk persons förmögenhet som är hänförlig till en enhet minskar, såvida inte affärshändelsen är av rent affärsmässig karaktär för enheten.

Atlas translation: In this Act, value transfer means a business event that reduces the part of a legal person's assets attributable to a unit, unless the event is of a purely commercial nature for the unit.

**Fact:** New establishment

> Vid nyetablering av en enhet ska den som godkänt den enskilde som huvudman besluta om värdeöverföringsförbud för enheten.

Atlas translation: When a unit is newly established, whoever approved the private provider shall decide on a value-transfer ban for the unit.

**Fact:** Change of ownership

> Om en ny fysisk eller juridisk person uppnår ett bestämmande inflytande över en enskild huvudman genom en förändring av det direkta eller indirekta ägandet inträder ett värdeöverföringsförbud för huvudmannens enheter. Värdeöverföringsförbudet gäller från och med den tidpunkt då det bestämmande inflytandet förändrades fram till dess att tillsynsmyndigheten har fattat ett beslut enligt andra stycket, dock längst under tre år.

Atlas translation: If a new natural or legal person gains controlling influence over a private provider through a change in direct or indirect ownership, a value-transfer ban takes effect for the provider's units. It applies from the time control changed until the supervisory authority has decided, at most three years.

**Fact:** Transition

> Bestämmelserna i 2 kap. 5 § i den nya lydelsen och de nya 2 a kap. 2-12 och 19 §§ tillämpas första gången i fråga om ansökningar om godkännande som huvudman inom skolväsendet för utbildning som startar efter den 30 juni 2028. I fråga om sådana ansökningar får de nämnda bestämmelserna tillämpas även före ikraftträdandet.

Atlas translation: The new wording of ch. 2 s. 5 and new ch. 2 a ss. 2-12 and 19 apply first to applications for approval as provider for education starting after 30 June 2028. For such applications they may also be applied before entry into force.

### C22 Lagrådet opinion, 2026-06-12: Tighter conditions for the independent-school sector

- Type: agency document (Lagrådet opinion)
- Issuing body: Lagrådet
- Date: 2026-06-12
- URL: https://www.lagradet.se/wp-content/uploads/2026/06/Skarpta-villkor-for-friskolesektorn.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 2-3
- Status: opinion on a draft later enacted as act 2026:1634
- File: c-lagradet-2026-06-12.txt

**Fact:** Breadth of the ban

> Lagrådet noterar att ett värdeöverföringsförbud enligt förslaget innefattar alla medel, dvs. inte bara skolpengen utan också privata donationer och andra medel.

Atlas translation: The Council notes that a value-transfer ban under the proposal covers all funds, that is, not only the school voucher but also private donations and other funds.

### C23 Education Act ch. 10 ss. 24, 29: the home municipality's duty to provide

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 10 ss. 24, 29
- Status: law in force
- File: sfs-2010-800.txt

**Fact:** Duty to provide compulsory school

> Hemkommunen ansvarar för att utbildning i grundskolan kommer till stånd för alla som enligt denna lag har rätt att gå i grundskolan och som inte fullgör sin skolgång på annat sätt. Skyldigheten enligt första stycket ska fullgöras genom att hemkommunen anordnar grundskola i den omfattning som krävs för att bereda utbildning för alla i kommunen som är berörda.

Atlas translation: The home municipality is responsible for compulsory schooling being provided for all who are entitled to it under this Act and do not meet their schooling in another way. The duty is met by the home municipality organising compulsory school to the extent required to provide education for all concerned in the municipality.

### C24 Education Act ch. 29 s. 6: home municipality

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 29 s. 6
- Status: law in force
- File: sfs-2010-800.txt

**Fact:** Definition

> Med en persons hemkommun avses i denna lag den kommun som personen är folkbokförd i.

Atlas translation: A person's home municipality in this Act means the municipality where the person is registered in the population register.

### C25 Education Act ch. 10 ss. 35-36: open to all; selection when full

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 10 s. 35 (version ending 2028-07-02) and s. 36
- Status: law in force. A later wording of s. 35 (act 2026:1243) enters into force 2028-07-02
- File: sfs-2010-800.txt

**Fact:** Open to all, permitted limits

> En fristående grundskola ska vara öppen för alla elever som har rätt till utbildning i grundskolan. Utbildningen får dock begränsas till att avse 1. vissa årskurser, 2. elever som är i behov av särskilt stöd (resursskola), eller 3. vissa elever som utbildningen är speciellt anpassad för.

Atlas translation: An independent compulsory school shall be open to all pupils entitled to compulsory education. The education may, however, be limited to (1) certain school years, (2) pupils in need of special support (resource school), or (3) certain pupils for whom the education is specially adapted.

**Fact:** Refusal only when the extra amount is refused

> stöd som resursskolan erbjuder prioriteras. Huvudmannen behöver inte ta emot eller ge fortsatt utbildning åt en elev om hemkommunen har beslutat att inte lämna bidrag för eleven enligt 39 § tredje stycket.

Atlas translation: (End of the resource-school paragraph, then:) The provider need not admit or continue to educate a pupil if the home municipality has decided not to pay a grant for the pupil under section 39, third paragraph.

**Fact:** Selection when full

> Om det inte finns plats för alla sökande, ska urvalet göras på grunder som är förenliga med 35 § första stycket och som Statens skolinspektion godkänner,

Atlas translation: If there is not room for all applicants, selection shall be made on grounds compatible with section 35, first paragraph, and approved by the Swedish Schools Inspectorate,

### C26 Swedish Schools Inspectorate: independent schools' admission and selection (report)

- Type: agency document
- Issuing body: Statens skolinspektion
- Date: 2022
- URL: https://www.skolinspektionen.se/globalassets/02-beslut-rapporter-stat/granskningsrapporter/ovriga-publikationer/2022/fristaende-skolors-mottagande-och-urval-av-elever-till-forskoleklass-och-grundskola/fristaende-skolors-mottagande-och-urval-av-elever-till-forskoleklass-och-grundskola.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 6-11
- Status: agency finding (2022). The government's bill to set the criteria in law and drop queue time (prop. 2021/22:158) was rejected by the Riksdag except for resource schools (C27)
- File: c-skolinspektionen-urval-2022.txt

**Fact:** Examples of approved grounds, including queue time

> Som en följd av öppenhetskravet får bara sådana urvalsgrunder som inte sätter öppenheten ur spel tillämpas, exempelvis anmälningsdatum, geografisk närhet och syskonförtur.

Atlas translation: Because of the openness requirement, only selection grounds that do not undermine openness may be applied, for example date of registration, geographical proximity and sibling priority.

**Fact:** Queue time

> man i den allmänna debatten i synnerhet fokuserat på anmälningsdatum, vanligen benämnt som kötid.

Atlas translation: public debate has focused especially on date of registration, usually called queue time.

**Fact:** No national application rules

> Det finns inga föreskrifter för hur de urvalsgrunder som hittills är godkända ska användas. Några särskilda regler för hur ett ansökningsförfarande ska se ut, till exempel när och hur eller i vilken form en ansökan ska göras, saknas också på nationell nivå.

Atlas translation: There are no regulations on how the selection grounds approved so far are to be used. There are also no national rules on what an application procedure should look like, such as when, how or in what form an application is made.

### C27 Committee report 2021/22:UbU33, A more equal school choice

- Type: agency document (Riksdag committee report)
- Issuing body: Riksdag Education Committee
- Date: 2022
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/ett-mer-likvardigt-skolval_H901UbU33/html/
- Accessed: 2027-01-01
- Pinpoint: committee proposal
- Status: committee proposal; the current wording of 10:36 (no statutory list of criteria) is consistent with rejection
- File: c-bet-2021-22-ubu33.txt

**Fact:** Committee proposed rejecting the bill except on resource schools

> Utskottet föreslår att riksdagen avslår regeringens förslag till lag om ändring i skollagen förutom i de delar som handlar om att kommunala resursskolor med förskoleklass och fristående resursskolor med förskoleklass, grundskola och grundsärskola ska tillämpa urvalsgrunden att de elever som har störst behov av det särskilda stöd som resursskolan erbjuder ska prioriteras.

Atlas translation: The committee proposes that the Riksdag reject the government's draft amending act except for the parts requiring municipal resource schools with preschool class and independent resource schools to prioritise pupils with the greatest need of the support offered.

### C28 Education Act ch. 10 ss. 37-40: grant from the home municipality; transport

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 10 ss. 37-40
- Status: law in force
- File: sfs-2010-800.txt

**Fact:** Home municipality pays for each pupil

> Hemkommunen ska lämna bidrag till huvudmannen för varje elev vid skolenheten. Bidraget består av ett grundbelopp enligt 38 § och i vissa fall ett tilläggsbelopp enligt 39 §.

Atlas translation: The home municipality shall pay a grant to the provider for each pupil at the school unit. The grant consists of a basic amount under section 38 and in some cases an additional amount under section 39.

**Fact:** Basic amount: cost items and equal grounds

> Grundbeloppet ska avse ersättning för 1. undervisning, 2. lärverktyg, 3. elevhälsa, 4. måltider, 5. administration, 6. mervärdesskatt, och 7. lokalkostnader. Grundbeloppet ska bestämmas efter samma grunder som hemkommunen tillämpar vid fördelning av resurser till den egna grundskolan.

Atlas translation: The basic amount shall cover (1) teaching, (2) learning tools, (3) pupil health, (4) meals, (5) administration, (6) value-added tax and (7) premises costs. It shall be set on the same grounds the home municipality applies when distributing resources to its own compulsory school.

**Fact:** Additional amount

> Tilläggsbelopp ska lämnas för elever som 1. har ett omfattande behov av särskilt stöd, 2. ska erbjudas modersmålsundervisning, eller 3. deltar i lovskola. Tilläggsbeloppet för en elev i behov av särskilt stöd ska vara individuellt bestämt utifrån elevens behov. Hemkommunen är inte skyldig att betala tilläggsbelopp för en elev i behov av särskilt stöd, om betydande organisatoriska eller ekonomiska svårigheter uppstår för kommunen.

Atlas translation: An additional amount shall be paid for pupils who (1) have an extensive need of special support, (2) are to be offered mother-tongue tuition, or (3) attend holiday school. For a pupil needing special support it shall be individually set. The home municipality need not pay it if significant organisational or financial difficulties would arise for the municipality.

**Fact:** School transport to independent schools

> Hemkommunen ska anordna skolskjuts för elever som går i en fristående grundskola inom kommunen under samma förutsättningar som enligt 32 § andra stycket andra meningen gäller för elever som valt en annan skolenhet än den där kommunen annars skulle ha placerat dem.

Atlas translation: The home municipality shall arrange school transport for pupils at an independent compulsory school within the municipality on the same conditions that apply under section 32, second paragraph, second sentence, to pupils who chose a school unit other than where the municipality would otherwise have placed them.

### C29 School Ordinance ch. 14 ss. 1, 2, 4, 6 and 11: when grants are set, changed and paid

- Type: statute (government ordinance)
- Issuing body: Government
- Date: SFS 2011:185, consolidated
- URL: https://data.riksdagen.se/dokument/sfs-2011-185.text
- Accessed: 2027-01-01
- Pinpoint: ch. 14 ss. 1, 2, 6, 11
- Status: law in force. s. 11 has a second version from 2027-07-01 with the same opening sentence plus a deduction rule
- File: sfs-2011-185.txt

**Fact:** Per calendar year, decided in advance; new pupils; August starters

> Bidraget ska grunda sig på hemkommunens budget för det kommande budgetåret och beslutas före kalenderårets början. För barn och elever som börjar i utbildning eller annan pedagogisk verksamhet under kalenderåret ska hemkommunen besluta bidraget omgående. För elever som påbörjar utbildning i augusti ska bidrag enligt 9 kap. 19 §, 10 kap. 37 §, 11 kap. 36 § och 14 kap. 15 § skollagen (2010:800) avse tiden från och med den 1 juli samma år.

Atlas translation: The grant shall be based on the home municipality's budget for the coming budget year and decided before the calendar year begins. For children and pupils who start during the calendar year, the home municipality shall decide the grant immediately. For pupils who start in August, the grant for preschool class, compulsory school, adapted compulsory school and leisure-time centre covers the time from 1 July that year.

**Fact:** Changes during the year

> Om ytterligare resurser ges till hemkommunens verksamhet under budgetåret, ska motsvarande tillskott ges till de enskilda huvudmännen. Om hemkommunen minskar ersättningen till sin motsvarande verksamhet får bidrag till enskilda huvudmän minskas i motsvarande mån genom att återstående utbetalningar under budgetåret sätts ner.

Atlas translation: If additional resources are given to the home municipality's operations during the budget year, a matching addition shall be given to the private providers. If the home municipality reduces the payment to its own corresponding operation, grants to private providers may be reduced correspondingly by lowering the remaining payments in the budget year.

**Fact:** Premises exception

> Om det finns särskilda skäl, ska ersättningen för lokalkostnader i stället högst motsvara den enskilde huvudmannens faktiska kostnader om dessa är skäliga.

Atlas translation: If there are special reasons, compensation for premises costs shall instead be at most the private provider's actual costs, if reasonable.

**Fact:** Paid monthly in twelfths

> Om den enskilda huvudmannen och kommunen inte kommer överens om annat, ska bidragen betalas ut med en tolftedel varje månad.

Atlas translation: Unless the private provider and the municipality agree otherwise, grants shall be paid as one twelfth each month.

Closures: the sections above say nothing specific about payment when a school closes. From 2027-07-01 act 2026:1634 adds a duty for private providers to notify the municipality of a planned closure (bill C20, section 7.2); the sections of the new text were not extracted here.

### C30 Education Act ch. 10 s. 30: wish for a municipal school

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 10 ss. 30-33
- Status: law in force
- File: sfs-2010-800.txt

**Fact:** The wish and its limits

> En elev ska placeras vid den av kommunens skolenheter där elevens vårdnadshavare önskar att eleven ska gå. Om den önskade placeringen skulle medföra att en annan elevs berättigade krav på placering vid en skolenhet nära hemmet åsidosätts, ska dock kommunen placera eleven vid en annan skolenhet inom sin grundskola. Kommunen får annars frångå elevens vårdnadshavares önskemål endast om 1. den önskade placeringen skulle medföra betydande organisatoriska eller ekonomiska svårigheter för kommunen, eller 2. det är nödvändigt med hänsyn till övriga elevers trygghet och studiero.

Atlas translation: A pupil shall be placed at the municipal school unit the guardian wishes. If that would disregard another pupil's legitimate claim to a place near home, the municipality shall place the pupil at another unit. The municipality may otherwise depart from the wish only if the placement would cause significant organisational or financial difficulties for the municipality, or it is necessary for other pupils' safety and study environment.

**Fact:** Free transport, and its limit with school choice

> Elever i grundskola med offentlig huvudman har rätt till kostnadsfri skolskjuts från en plats i anslutning till elevens hem till den plats där utbildningen bedrivs och tillbaka, om sådan skjuts behövs med hänsyn till färdvägens längd, trafikförhållanden, elevens funktionsnedsättning eller någon annan särskild omständighet. Denna rätt gäller dock inte elever som väljer att gå i en annan skolenhet än den där kommunen annars skulle ha placerat dem eller som går i en annan kommuns grundskola med stöd av 25-27 §§. I de fall då det kan ske utan organisatoriska eller ekonomiska svårigheter ska kommunen även anordna skolskjuts i dessa fall.

Atlas translation: Pupils in municipal compulsory school are entitled to free school transport between home and school if needed because of distance, traffic, disability or another special circumstance. The right does not apply to pupils who choose a unit other than where the municipality would otherwise have placed them, or who attend another municipality's school under sections 25-27. Where it can be done without organisational or financial difficulty, the municipality shall arrange transport in these cases too.

### C41 Education Act ch. 10 s. 34: a pupil at another municipality's compulsory school

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 10 s. 34
- Status: law in force
- File: sfs-2010-800.txt

**Fact:** Home municipality pays the receiving municipality

> En kommun som i sin grundskola har en elev från en annan kommun ska ersättas för sina kostnader för elevens utbildning av elevens hemkommun, om elevens skolgång i kommunen grundar sig på 25 §, 26 § eller 28 § andra stycket.

Atlas translation: A municipality that has a pupil from another municipality in its compulsory school shall be compensated for its costs for the pupil's education by the home municipality, if the pupil's schooling there is based on section 25, 26 or 28 second paragraph.

**Fact:** Pupils received at the guardian's wish (section 27)

> Även i de fall som avses i 27 § ska hemkommunen betala ersättning till den mottagande kommunen. Om kommunerna i ett sådant fall inte kommer överens om annat, ska ersättningen bestämmas med hänsyn till kommunens åtagande och elevens behov efter samma grunder som hemkommunen tillämpar vid fördelning av resurser till de egna grundskolorna.

Atlas translation: In the cases under section 27 too, the home municipality shall pay compensation to the receiving municipality. Unless the municipalities agree otherwise, it is set having regard to the municipality's undertaking and the pupil's needs on the same grounds the home municipality applies when distributing resources to its own compulsory schools.

### C31 Education Act ch. 26: supervision

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 26 ss. 3, 10, 13
- Status: versions in force until 2027-07-01; amended versions follow (act 2026:1634 adds sanction fees and value-transfer orders)
- File: sfs-2010-800.txt

**Fact:** Inspectorate supervises

> Statens skolinspektion har tillsyn över 1. skolväsendet, särskilda utbildningsformer och annan pedagogisk verksamhet enligt denna lag,

Atlas translation: The Swedish Schools Inspectorate supervises (1) the school system, special forms of education and other educational activity under this Act,

**Fact:** Orders

> En tillsynsmyndighet får förelägga en huvudman som enligt denna lag står under dess tillsyn att fullgöra sina skyldigheter, om verksamheten inte uppfyller de krav som följer av de föreskrifter som gäller för verksamheten eller, i fråga om enskild huvudman, de villkor som gäller för godkännandet eller beslutet om rätt till bidrag.

Atlas translation: A supervisory authority may order a provider under its supervision to meet its obligations if the operation does not meet the requirements of the rules applying to it or, for a private provider, the conditions of the approval or the decision on entitlement to grants.

**Fact:** Withdrawal

> En tillsynsmyndighet får återkalla ett godkännande, ett medgivande eller ett beslut om rätt till bidrag som myndigheten har meddelat enligt denna lag, om 1. ett föreläggande enligt 10 § inte har följts, och 2. missförhållandet är allvarligt.

Atlas translation: A supervisory authority may withdraw an approval, consent or decision on entitlement to grants that it has issued under this Act if (1) an order under section 10 has not been followed and (2) the shortcoming is serious.

### C32 Education Act ch. 28 s. 5: which municipal decisions may go to the administrative courts

- Type: statute
- Issuing body: Riksdag
- Date: SFS 2010:800
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/skollag-2010800_sfs-2010-800/
- Accessed: 2027-01-01
- Pinpoint: ch. 28 s. 5 point 2, version ending 2027-07-01
- Status: law in force; new versions 2027-07-01 (adds value-transfer bans, sanction fees, reclaims) and 2030-07-01. Note: the consolidated list cites the ten-year-school section numbers and omits 9 kap. 19 § (preschool class), which act 2025:729 keeps in force under its transition rule for teaching before 2028-07-01 (HFD 2020 ref. 69 para. 20 read the older list as including it)
- File: sfs-2010-800.txt

**Fact:** Appeal of grant decisions

> Beslut av en kommun eller en region får överklagas till allmän förvaltningsdomstol i fråga om 1. godkännande enligt 2 kap. 5 § eller 25 kap. 10 § eller återkallelse av sådant godkännande enligt 26 kap. 13, 14, 14 c eller 15 §, 2. bidrag enligt 8 kap. 21 §, 10 kap. 37 §, 11 kap. 36 §, 14 kap. 15 §, 16 kap. 52 §, 17 kap. 35 §, 19 kap. 45 §, 22 kap. 18 § eller 25 kap. 11 §,

Atlas translation: Decisions of a municipality or region may be appealed to the general administrative court concerning (1) approval under ch. 2 s. 5 or ch. 25 s. 10, or its withdrawal, (2) grants under ch. 8 s. 21, ch. 10 s. 37, ch. 11 s. 36, ch. 14 s. 15, ch. 16 s. 52, ch. 17 s. 35, ch. 19 s. 45, ch. 22 s. 18 or ch. 25 s. 11,

Reading with C6 and C7: a decision on a particular provider's grant is appealed to the administrative court (full review); a general decision setting levels can only be challenged by legality review under the Local Government Act ch. 13.

**5. Figures on independent schools**

### C33 Pupils and school units in compulsory school, 2025/26

- Type: agency document (official statistics)
- Issuing body: Swedish National Agency for Education (Skolverket)
- Date: 2026-03-25; counts as of the week of 15 October 2025
- URL: https://www.skolverket.se/download/18.5f56aa0719d2185a9521012/1774422766089/pdf13391.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 4, 7-8, 12, 22-23
- Status: official statistics, school year 2025/26. No 2026/27 publication was found
- File: c-skolverket-grundskola-2025-26.txt
- Definitions: compulsory school (grundskola) only, excluding the Sami school and international schools unless said; "fristående" = private provider (enskild huvudman).

**Fact:** Pupils, 2025/26

> Läsåret 2025/26 går knappt 910 000 grundskoleelever (internationella skolor medräknade) i skolenheter med kommunal huvudman och drygt 179 000 elever i fristående skolor, det vill säga skolenheter med enskild huvudman. Detta motsvarar 84 respektive 16 procent av eleverna i grundskolan.

Atlas translation: In 2025/26 just under 910,000 compulsory-school pupils (international schools included) attend units with a municipal provider and just over 179,000 attend independent schools, that is, units with a private provider. This is 84 and 16 percent of compulsory-school pupils.

**Fact:** School units, 2025/26

> Drygt 3 810 grundskoleenheter har kommunal huvudman och 795 skolenheter har enskild huvudman. Detta motsvarar 82 respektive 17 procent av samtliga skolenheter.

Atlas translation: Just over 3,810 compulsory-school units have a municipal provider and 795 have a private provider. This is 82 and 17 percent of all school units.

**Fact:** Pupils by legal form of provider

> Majoriteten av eleverna i fristående skolenheter, 74 procent, går i en skolenhet där huvudmannens juridiska form är aktiebolag. Utöver aktiebolagsdrivna skolenheter är det vanligast att elever i fristående skolenheter går i skolenheter som drivs av stiftelser (10 procent), ideella föreningar (7,6 procent) och ekonomiska föreningar (7,4 procent).

Atlas translation: Most pupils in independent units, 74 percent, attend a unit whose provider is a limited company. After company-run units, pupils of private providers are most often at units run by foundations (10 percent), non-profit associations (7.6 percent) and economic (cooperative) associations (7.4 percent).

**Fact:** Units by legal form of provider

> Aktiebolag är den vanligaste juridiska formen för de fristående skolenheterna (64 procent). Andra vanliga juridiska former är ekonomiska föreningar (14 procent), ideella föreningar (11 procent) och stiftelser (10 procent).

Atlas translation: Limited companies are the most common legal form for independent school units (64 percent). Other common forms are economic associations (14 percent), non-profit associations (11 percent) and foundations (10 percent).

### C34 Pupils in upper secondary school, 2025/26

- Type: agency document (official statistics)
- Issuing body: Skolverket
- Date: 2026 (school year 2025/26)
- URL: https://www.skolverket.se/download/18.4a4f973719c9357f7ba26278/1772531020461/pdf13382.pdf
- Accessed: 2027-01-01
- Pinpoint: p. 13
- Status: official statistics
- File: c-skolverket-gymnasie-2025-26.txt

**Fact:** Share

> En stor andel av eleverna i gymnasieskolan, cirka 69 procent, går i en gymnasieskola som har en offentlig huvudman och 31 procent går i en gymnasieskola med enskild huvudman.

Atlas translation: A large share of upper secondary pupils, about 69 percent, attend a school with a public provider and 31 percent attend one with a private provider.

**6. Official findings on the grant system, and stated reasons for it**

### C35 Prop. 1991/92:95, On freedom of choice and independent schools (reasons given FOR the system)

- Type: bill
- Issuing body: Government (Education Ministry)
- Date: 1992-03-31 (date submitted)
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/om-valfrihet-och-fristaende-skolor_GF0395/
- Accessed: 2027-01-01
- Pinpoint: section 2, Principiella utgångspunkter (pp. 8-10 of the printed bill)
- Status: historical bill; its 1992 grant formula (a deduction of at most 15 percent from average cost) is not current law
- File: c-prop-1991-92-95.txt

**Fact:** Equal terms as a condition of choice

> För att skapa realistiska möjligheter för föräldrar och elever att välja mellan kommunernas skolor och fristående skolor krävs att de som väljer en fristående skola tillförsäkras rätt till i allt väsentligt sam- ma villkor och ekonomiska förutsättningar som de som väljer en kom- munal skola.

Atlas translation: To create realistic possibilities for parents and pupils to choose between municipal and independent schools, those who choose an independent school must be assured essentially the same conditions and financial prerequisites as those who choose a municipal school.

**Fact:** Quality

> Jag tror också att en stimulerande tävlan mellan olika skolor, med olika inriktning och olika ägandeformer, i sin tur kan bidra till att höja kvaliteten inom hela skolväsendet.

Atlas translation: I also believe that stimulating competition between schools, with different orientations and forms of ownership, can in turn help raise quality in the whole school system.

**Fact:** Cost-effectiveness

> Med större valfrihet och mer utrymme för en skolas profil skapas också bättre incitament för kostnadseffektivitet.

Atlas translation: Greater freedom of choice and more room for a school's profile also create better incentives for cost-effectiveness.

### C36 Prop. 2008/09:171, Public grants on equal terms (reasons for the present rule)

- Type: bill
- Issuing body: Government (Education Ministry)
- Date: 2009
- URL: https://regeringen.se/contentassets/d95939d423c04bcea8b6630b344e562c/offentliga-bidrag-pa-lika-villkor-prop.-200809171
- Accessed: 2027-01-01
- Pinpoint: pp. 25, 29
- Status: bill; its rule (amending the 1985 Act) was carried into the 2010 Education Act (HFD 2021 ref. 69 para. 26)
- File: c-prop-2008-09-171.txt

**Fact:** Principle and reason

> Fristående skolor är en del av den gemensamma skolan för barn och ungdomar. De nationella målen är desamma för alla elever oavsett huvudman. Därför bör i princip samma villkor gälla för fristående skolor som för skolor med kommunal huvudman.

Atlas translation: Independent schools are part of the common school for children and young people. The national goals are the same for all pupils whoever the provider is. In principle, therefore, the same conditions should apply to independent schools as to schools with a municipal provider.

**Fact:** Choice and competition

> Mångfald och konkurrens är, i allt väsentligt, till fördel för kvalitets- utvecklingen i svensk förskola och skola.

Atlas translation: Diversity and competition are, in all essentials, beneficial to quality development in Swedish preschool and school.

**Fact:** Equal terms and real choice

> Likvärdiga ekonomiska villkor för verksamhet i offentlig och enskild regi är också en förutsättning för en verklig valfrihet som ger alla barn och föräldrar möjlighet att välja förskola, fritidshem och skola.

Atlas translation: Equivalent financial conditions for publicly and privately run activities are also a precondition for real freedom of choice that gives all children and parents the opportunity to choose preschool, leisure-time centre and school.

### C37 Lagrådet opinion, 2009-03-05: Public grants on equal terms

- Type: agency document (Lagrådet opinion)
- Issuing body: Lagrådet
- Date: 2009-03-05
- URL: https://www.lagradet.se/wp-content/uploads/lagradet-attachments/Offentliga%20bidrag%20pa%20lika%20villkor.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 1-2
- Status: opinion on a draft later enacted
- File: c-lagradet-2009-03-05.txt

**Fact:** Detail left to regulations

> Mera detaljerade bestämmelser finns dock inte i lagförslaget utan avsikten är att de ska införas genom före- skrifter i en förordning eller föreskrifter av en myndighet. För detta ändamål finns ett stort antal bemyndiganden.

Atlas translation: More detailed provisions are not in the draft act; the intention is that they be introduced by regulations in an ordinance or by an authority. A large number of delegations are provided for this.

### C38 National Audit Office report on the school voucher, as set out in Government Communication 2022/23:44

- Type: agency document
- Issuing body: Government (communication on the Swedish National Audit Office, Riksrevisionen, report RiR 2022:17)
- Date: 2022-12-22
- URL: https://data.riksdagen.se/dokument/HA0344.html
- Accessed: 2027-01-01
- Pinpoint: section 2.2 (the audit's conclusions) and the government's assessment
- Status: findings of the named body; government response. What the Riksdag did with the communication was not checked
- File: c-skr-2022-23-44.txt

**Fact:** Audit Office overall conclusion

> Riksrevisionens övergripande slutsats när det gäller regelverket om ersättning till enskilda huvudmän är att det i vissa avseenden motverkar en likvärdig skola och därför behöver förändras.

Atlas translation: The National Audit Office's overall conclusion on the rules for payment to private providers is that in some respects they work against an equal school and therefore need to be changed.

**Fact:** Audit Office on unequal responsibilities

> Riksrevisionen bedömer att det finns skäl för att ompröva om fristående grundskolor ska ersättas enligt samma grunder som de kommunala. De kommunala huvudmännen har ett ansvar för att alla kommunens skolpliktiga elever får en utbildning, vilket de enskilda huvudmännen inte har.

Atlas translation: The Audit Office judges that there is reason to reconsider whether independent compulsory schools should be paid on the same grounds as municipal ones. Municipal providers are responsible for all the municipality's school-age pupils receiving an education, which private providers are not.

**Fact:** Government response

> Regeringen delar Riksrevisionens bedömning att det finns brister i det nuvarande regelverket om ersättning till fristående skolor och att det finns ett behov av att se över det.

Atlas translation: The government shares the Audit Office's assessment that there are shortcomings in the current rules on payment to independent schools and that they need to be reviewed.

**Fact:** Government support for choice

> Regeringen värnar rätten att välja skola och anser att det är väsentligt att det finns en mångfald av aktörer i skolväsendet.

Atlas translation: The government defends the right to choose a school and considers it essential that there is a diversity of actors in the school system.

### C39 SOU 2025:72, Tools for a more equal allocation of resources to schools (interim inquiry report)

- Type: agency document (official government inquiry)
- Issuing body: Inquiry on a national school voucher norm (Utredningen om en nationell skolpengsnorm för ökad likvärdighet)
- Date: June 2025
- URL: https://www.riksdagen.se/sv/dokument-och-lagar/dokument/statens-offentliga-utredningar/verktyg-for-en-mer-likvardig-resursfordelning-till_hdb372/html/
- Accessed: 2027-01-01
- Pinpoint: Summary
- Status: PROPOSAL of an inquiry, not law. Its description of the present system is an inquiry finding
- File: c-sou-2025-72.txt

**Fact:** Supply responsibility (current system)

> En kommunal huvudman kan inte neka elever plats även om det innebär ytterligare kostnader för kommunen. En enskild huvudman kan däremot neka att ta emot ytterligare elever.

Atlas translation: A municipal provider cannot refuse pupils a place even if that means additional costs for the municipality. A private provider, by contrast, can refuse to admit more pupils.

**Fact:** Inquiry's estimate

> Utredningen har beräknat merkostnaden för detta ansvar till att motsvara sex procent av grundbeloppet till enskild regi.

Atlas translation: The inquiry has calculated the extra cost of this responsibility at six percent of the basic amount to private providers.

**Fact:** Proposal: deduct it (proposal only)

> Kommunen ska inför varje nytt kalenderår dra av sex procent för merkostnader för utbudsansvaret från grundbeloppet till enskild huvudman.

Atlas translation: (Proposed) Before each calendar year the municipality shall deduct six percent for the extra costs of its supply responsibility from the basic amount to a private provider.

**Search log (rulings and Lagrådet opinions)**

All searches 2027-01-01.

Courts' database, https://rattspraxis.etjanst.domstol.se (robots.txt: HTTP 404, no restrictions), queried through the search service its own web page uses (POST /api/v1/sok). "All words" search unless noted. The database holds published precedents; it does not hold ordinary first- or second-instance judgments.

| Topic | Words or filter | Results | What came back |
|---|---|---|---|
| (a) equalization | exact phrase "kommunalekonomisk utjämning" | 1 | HFD 2017 ref. 24 (health-care costs, unrelated) |
| (a) | SFS filter 2004:773 | 0 | nothing tagged with the current Equalization Act |
| (a) | utjämningsavgift | 2 | RÅ 2000 ref. 19; NJA 1998 s. 656 (court jurisdiction over fees) |
| (a) | utjämningsbidrag | 3 | RÅ 2000 ref. 19; NJA 1998 s. 656; AD 1998 nr 11 (unrelated) |
| (a) | inkomstutjämning kommun | 3 | RÅ 2000 ref. 19; two tax cases |
| (a) | regeringsformen kommunal beskattning utjämning | 2 | RÅ 2000 ref. 19; NJA 1998 s. 656 |
| (a)/(b) | kommunala självstyrelsen skola | 7 | HFD 2024 ref. 46, 2017 ref. 50, 2017 ref. 35, 2014 ref. 34 (school transport), RÅ 2000 ref. 19, two labour cases |
| (b) spending | resurser skola kommun otillräckliga | 20 | HFD 2017 ref. 35, RÅ 2006 ref. 7 (withdrawal of an independent school's approval), NJA 2024 s. 386 (disability discrimination by a school provider); none on how much a municipality must spend |
| (b) | skollagen resurser elevernas förutsättningar | run with the above batch | led to HFD 2024 ref. 46 |
| (c) closures | skolnedläggning | 0 | none |
| (c) | nedläggning grundskola kommun | 2 | two labour court cases |
| (c) | skola nedläggas kommunfullmäktige laglighetsprövning | 0 | none |
| (c) | lägga ned skola | 151 (first 100 listed) | unrelated cases; none on closing a municipal school |
| (d) grant | fristående skola bidrag; grundbelopp; friskola hemkommun (12); tilläggsbelopp skola (13) | | HFD 2021:69, 2020:69, 2020:22, 2020:8, 2017:35, 2015:53, 2012:46, RÅ 2010 ref. 26, RÅ 2009 ref. 3, RÅ 2008 ref. 29, RÅ 2002 ref. 43 |
| (d) | SFS filter 2010:800, all | 27 | only HFD 2024 ref. 46 was a 2022-2026 item matching grant or resource words |

Council on Legislation, https://www.lagradet.se/?s=... (robots.txt allows), site search, which matches titles and text loosely.

| Words | Results listed | What came back of relevance |
|---|---|---|
| utjämning | 8 | 2004 draft Equalization Act (C14); 2013 changes (no objection: "Lagrådet lämnar förslaget utan erinran"); 2019 cost equalization changes (no objection); others on transitional equalization and disability costs (not opened) |
| kommunal självstyrelse skola | 98 | mostly unrelated titles; none opened beyond those listed here |
| skolnedläggning | 0 | none |
| nedläggning skola | 48 | no title about closing a municipal school |
| resurser skola kommun | 5 | the new Education Act (2009), Public grants on equal terms (C37); none on a minimum spend |
| fristående skolor | 15 | grants on equal terms (2009), terms for grants to independent operations (2010), additional amount, tighter conditions (2026, C22) |

Web search (general engine) also used for (a)-(d), the Gothenburg appeal and later rulings; it returned no further Supreme Administrative Court ruling on these grants after HFD 2024 ref. 46.

What the page can say: this search found no ruling on whether the CURRENT equalization system is constitutional (the one ruling found, RÅ 2000 ref. 19, concerns the 1995 system), none on how much a municipality must spend on schools, and none on closing a municipal school.

### C40 Lagrådet opinions with no objection: equalization changes 2013 and 2019

- Type: agency document (Lagrådet opinion)
- Issuing body: Lagrådet
- Date: 2013-06-13 and 2019-09-05
- URL: https://www.lagradet.se/wp-content/uploads/lagradet-attachments/andringar%20i%20systemet%20f%C3%B6r%20kommunalekonomisk%20utjamning.pdf (2013); https://www.lagradet.se/wp-content/uploads/2019/09/%C3%84ndringar-i-kostnadsutj%C3%A4mningen-f%C3%B6r-kommuner-och-landsting.pdf (2019)
- Accessed: 2027-01-01
- Pinpoint: 1 p. each
- Status: opinions on amendments to act 2004:773
- File: c-lagradet-2013-06-13.txt, c-lagradet-2019-09-05.txt

**Fact:** 2013: no objection

> Lagrådet lämnar förslaget utan erinran.

Atlas translation: The Council on Legislation leaves the proposal without objection.

**Not found, and cautions**

- Any appeal or final outcome of the Gothenburg case 4137-24 (and 6279-24). Tried: domstol.se news page, two web searches, the courts' database. Confirm with the Administrative Court or the Court of Appeal in Gothenburg before saying whether the judgment stands.
- SKR's October 2025 list "Intressanta domar fristående skolor" at the address search engines give: HTTP 404. The 2026-11-04 replacement is C17.
- The Riksdag decision date/record (rskr.) for prop. 2025/26:292 was not opened; passage is shown by act 2026:1634 in the consolidated Education Act.
- The Riksdag decision on prop. 2021/22:158 was not opened (C27 is the committee proposal).
- The Riksrevisionen report PDF itself was not extracted; C38 quotes the government communication's account of it. SOU 2020:28 was not opened.
- Number of companies (as providers, not units or pupils) running compulsory schools: not found.
- Skolverket statistics for autumn 2026 (school year 2026/27): not found.
- A statutory rule on payment when a school closes: not found in ch. 10 or School Ordinance ch. 14.
- Conflicts: (1) share of independent compulsory schools run by limited companies: 63 percent (C20, year not stated) against 64 percent of units in 2025/26 (C33); different years probably, not confirmed. (2) Pupils' share in independent compulsory schools was 17 percent in 2024/25 (C20) and 16 percent in 2025/26 (C33): different years, not a conflict. (3) Rulings C2 (preschool), C4 (preschool class and fritidshem), C6 (upper secondary) are not grades 1-9 cases.

## Part D: added by the main session

### D1. Flen: how the 2027 amounts are built, with amounts for each school

- Type: agency document (committee papers; the model was adopted December 17, 2026, see A22)
- Issuing body: Flen child, education and culture committee
- URL: https://flen.se/download/18.244461e21a24ff26f772050a/1796996089182/Kallelse%202026-12-17.pdf
- Accessed: 2027-01-01
- Pinpoint: pp. 49, 53-56 of the meeting packet
- File: a-flen-bukn-kallelse-2026-12-17.txt

**Fact:** The parts of the amount for years 1-6 and 7-9 (columns: own 1-6, own 7-9, other municipality 1-6, 7-9, independent 1-6, 7-9).

> Undervisning 54 481 59 862 54 481 59 862 54 481 59 862 Måltider 10 451 10 451 10 451 10 451 10 451 10 451 Läromedel 3 734 3 734 3 734 3 734 3 734 3 734 Lokalkostnad 27 418 27 418 27 418 27 418 27 418 27 418 Elevhälsa 6 911 6 911 6 911 6 911 6 911 6 911 Admin egen regi −1 957 −1 957 −1 957 −1 957 Summa 102 995 108 376 101 038 106 419 101 038 106 419 Admin (3%) 3 031 3 193 3 031 3 193 Moms (6%) 6 244 6 577 Bidragsbelopp 102 995 108 376 104 069 109 612 110 314 116 189

Atlas translation: Teaching, meals, learning materials, premises, pupil health, less own administration; sum; administration (3 percent); VAT (6 percent); grant amount.

**Fact:** The VAT compensation is reclaimed by the municipality (said of preschools on p. 49, and of adapted schools and leisure-time centers later in the same document).

> till fristående förskolor tillkommer även momskompensation om 6%. Momskompensationen återsöks sedan av kommunen via skatteverket varje månad.

Atlas translation: for independent preschools, VAT compensation of 6 percent is added. The municipality then reclaims the VAT compensation through the Tax Agency each month.

**Fact:** Small-school grant, by school (kronor per pupil and year).

> Kommunala skolor Strukturbidrag Belopp i kronor/elev/år Bettna skola 17 500 Bruksskolan 14 000 Kyrkskolan 14 000

> Dunkers skola 17 500 1 050 18 550 Sparreholms skolan 17 500 1 050 18 550

Atlas translation: Municipal schools: Bettna 17,500; Bruksskolan and Kyrkskolan 14,000. Independent schools, amount, VAT and total: Dunker and Sparreholm, 17,500 + 1,050 = 18,550.

**Fact:** Socioeconomic supplement, by school (kronor per pupil and year).

> Ersättningen utgår från den socioekonomiska strukturen och baseras på kön, föräldrarnas utbildningsnivå, biståndsbehov, utländsk bakgrund, om eleven bor med en eller två vårdnadshavare samt skolans betygsstatistik de senaste åren. Index med dessa parametrar beräknas per skola av Statistiska centralbyrån (SCB).

> Bettna skola 19 632 Bruksskolan 22 604 Kyrkskolan 11 016 Malmaskolan 22 009 Stenhammarskolan 25 278

> Sparreholms skola 15 473 928 16 401 Ålidenskolan 20 524 1 231 21 755

Atlas translation: The supplement is based on sex, parents' education, need for assistance, foreign background, whether the pupil lives with one or two guardians, and the school's recent grades. Statistics Sweden calculates the index for each school. Municipal schools, then independent schools (amount, VAT, total).

Atlas arithmetic: Bettna (municipal), years 1-6: 102,995 + 17,500 + 19,632 = 140,127. Sparreholm (independent), years 1-6: 110,314 + 18,550 + 16,401 = 145,265. Before VAT the independent amounts are 104,069 + 17,500 + 15,473 = 137,042.

### D2. Statistics Sweden: number of counties and municipalities

- Type: agency document
- Issuing body: Statistics Sweden (SCB)
- URL: https://www.scb.se/vara-tjanster/bestall-data-och-statistik/bestall-statistiktabeller/geografiska-indelningar-och-digitala-granser/
- Accessed: 2027-01-01
- File: b-scb-geografi.txt

**Fact:** 21 counties and 290 municipalities.

> Det finns 21 län och 290 kommuner i Sverige.

Atlas translation: There are 21 counties and 290 municipalities in Sweden.

### D3. Prop. 2025/26:292: what the government said about profit

- Type: bill
- Issuing body: Government
- Date: 2026-06-25
- URL: https://regeringen.se/contentassets/3a7707b558fb49479976a3a8bf8ff985/skarpta-villkor-for-friskolesektorn-prop.-202526292.pdf
- Accessed: 2027-01-01
- Pinpoint: p. 39, section 4.1
- File: c-prop-2025-26-292.txt

**Fact:** Public money can be paid out as profit.

> Trots detta förekommer det att enskilda huvudmän använder offentliga medel som är avsedda för skolverksamhet till annat, t.ex. till att dela ut vinst till sina ägare, samtidigt som det finns stora brister i huvudmannens skol- verksamhet.

Atlas translation: Despite this, private providers sometimes use public money meant for schooling for other things, such as paying profit to their owners, while there are serious shortcomings in the provider's schools.

**Fact:** Examples of ways to transfer value (section 6).

> Det kan utöver vinstutdelning t.ex. handla om att förvärva egendom till överpris eller att betala ut löner som inte motsvaras av utfört arbete.

Atlas translation: Besides paying out profit, it can for example be a matter of buying property at too high a price or paying wages that do not correspond to work done.

### D4. Statistics Sweden: what equalization is for

- Type: agency document (preliminary edition for 2027)
- Issuing body: Statistics Sweden (SCB)
- URL: https://www.scb.se/contentassets/d93ddb5be2504691ba3912701fc1e32a/beskrivning-av-kommunalekonomisk-utjamning-2027_prel.pdf
- Accessed: 2027-01-01
- Pinpoint: sections 1.1 and 1.2
- File: a-scb-beskrivning-2027-prel.txt

**Fact:** Income equalization is financed mainly by the state.

> Inkomstutjämningen syftar till att utjämna för skillnader i skatteintäkter mellan kommuner och mellan regioner. Inkomstutjämningen finansieras i huvudsak av staten.

Atlas translation: Income equalization aims to even out differences in tax revenue between municipalities and between regions. It is financed mainly by the state.

**Fact:** Cost equalization covers structural differences, not choices.

> Kostnadsutjämningen syftar till att utjämna för strukturella behovs– och kostnadsskillnader, till exempel skillnader i andelen barn eller andelen äldre. Systemet ska däremot inte utjämna för kostnader som beror på skillnader i vald servicenivå, avgiftssättning och effektivitet.

Atlas translation: Cost equalization aims to even out structural differences in need and cost, such as the share of children or older people. It is not meant to even out costs that come from differences in chosen service level, fees or efficiency.

**Fact:** The fees and grants in cost equalization roughly balance.

> Summan av avgifterna skall i stort motsvara summan av bidragen.

Atlas translation: The sum of the fees should roughly equal the sum of the grants.

### D5. Statistics Sweden: cost equalization 2027, table 3

- Type: agency document (spreadsheet)
- Issuing body: Statistics Sweden (SCB)
- Date: December 2026
- URL: https://www.scb.se/contentassets/776d4664115d48e9882526a79297d0c0/kommun-2027_utfall_publicering.xlsx
- Accessed: 2027-01-01
- Pinpoint: table 3, kronor per resident
- File: a-scb-kommun-2027.txt

**Fact:** Structural cost (column K) and cost equalization (column L). C is preschool class and compulsory school.

> A=Vägt genomsnitt: | B=9977 | C=15172 | D=5138 | E=758 | F=5929 | G=14048 | H=116 | I=244 | J=1598 | K=52980

> A=Danderyd | B=10812 | C=18394 | D=6254 | E=443 | F=3080 | G=16638 | H=99 | I=168 | J=2298 | K=58186 | L=5206

> A=Flen | B=8346 | C=15166 | D=5649 | E=945 | F=7136 | G=20276 | H=1225 | I=59 | J=990 | K=59792 | L=6812

> A=Stockholm | B=10145 | C=13304 | D=4235 | E=824 | F=8602 | G=11379 | H=99 | I=843 | J=2298 | K=51729 | L=-1251

Atlas translation: Weighted national average, then municipalities, with columns as keyed above.

Atlas count, from all 290 rows of table 1 in the saved workbook (dl/a/kommun-2027.xlsx): net amount (column I) is negative for 11 municipalities (Danderyd, Lidingö, Nacka, Sollentuna, Solna, Stockholm, Sundbyberg, Täby, Vaxholm, Lomma, Mölndal) and positive for 279. Income equalization is a fee for 16, cost equalization a fee for 60.
