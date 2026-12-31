# France source packet

Country: France
Packet compiled: 2026-12-19 (all sources accessed that day)
Compiled by: three researcher runs under the `source-researcher` instructions (Parts A, B and C) and additions by the main session (Part D). No page text is drafted here.

Quotes are in the original French. Every English version marked "Atlas translation" is the Atlas's own.

## Contents

- **Part A:** Constitution, codes, statutes, decrees, finance act for 2026 (A1 to A98)
- **Part B:** official statistics, budget documents, audit and parliamentary reports (B1 to B29), with the revenue-share candidates
- **Part C:** decisions of the Conseil constitutionnel and the Conseil d'État (C1 to C14), with the candidate key cases
- **Part D:** two additions (D1, D2)
- **Part E:** additions at stage (d): local taxes, the consumption unit and popular names of laws, and DEPP 2026 funding shares (E1 to E10)

Each part ends with what was not found and where sources conflict.

## How these sources were retrieved

- **Codes, statutes and decrees.** legifrance.gouv.fr refuses plain requests (HTTP 403). It was not worked around. The text comes from the LEGI open data of the Direction de l'information légale et administrative (DILA), https://echanges.dila.gouv.fr/OPENDATA/LEGI/ : `Freemium_legi_global_20261108-140000.tar.gz` and the 44 daily updates from `LEGI_20261108-210452` to `LEGI_20261218-213518`. The URL given is the public Légifrance page, which was not opened.
- **Decisions.** The official pages of conseil-constitutionnel.fr and conseil-etat.fr (ArianeWeb).
- **Reports and statistics.** insee.fr, ccomptes.fr, senat.fr, assemblee-nationale.fr, collectivites-locales.gouv.fr.
- **Not used because they refuse automated requests:** legifrance.gouv.fr, education.gouv.fr (403) and vie-publique.fr (bot check).
- **File lines.** `File:` names the saved text that each quote was checked against, relative to the session's temporary folder. Those files are not in the repository.

## Verification

Each blockquote was compared by script, twice, after collapsing whitespace:

1. Against the saved text of its source: 363 quotes checked, 0 missing (Part A 165, Part B 134, Part C 58, Part D 6).
2. Against the original material, without using the researchers' saved text: the LEGI database records for Part A, and a fresh text extraction of the downloaded pages and PDFs for the rest. 363 checked, 0 missing.

Two quotes were added to C8 at stage (c) (2026-12-19) and checked by script against the ArianeWeb page, for a total of 365.

The check covers the French quotes only. The translations were read against the quotes by the main session and corrected in places; no script can confirm them. A few PDF quotes keep stray spaces from the text extraction (for example "réflexi on"); remove them if the French is ever shown.

## Points from claims.md to confirm

- *Compulsory from age 3:* confirmed (A7).
- *Maternelle is part of primary school:* the Code treats écoles maternelles and élémentaires together (A8, A17, A25, A62), but no article opened says so in those words.
- *Several allocation mechanisms, not one formula:* supported. Posts, hours and local authority budgets are set by different bodies (A15, A34, A37, B2, B3, B5, D1). The ministry does use a national model with a theoretical allocation per académie for each level, described in B5, but no source opened publishes its weights.

---

# Part A: constitution, codes, statutes, decrees and the finance act (France)

Accessed 2026-12-19. Quotes are verbatim French from the saved text files in `src/A/`; every translation is the Atlas's own. Source: the government's official LEGI open data (DILA; full file of 8 November 2026 plus daily updates to 18 December 2026), read from a local database; the Légifrance pages were not opened, and the URLs are the pages a reader can open. Exception: the 1946 Preamble (A5) comes from the Conseil constitutionnel's page, fetched with plain curl. Code articles are quoted in the version in force on 2026-12-19; history entries quote the earliest version in the file and say so. In the Code, a decree-made article is marked 'decree' in Type (R and D articles).

Scope reminders: public maternelle to lycée; one section on private schools under contract (A60, A61, A62, A64, A65, A66, A67, A68, A69, A70, A71, A72, A73); a brief note on Alsace-Moselle (A92, A93) and overseas (A94, A95, A96, A97, A98).

Reading guide for claims confirmed by this part:
- Compulsory from age three: A7. Free public teaching: A8, A9.
- State pays teaching staff; commune, département, région pay premises and operation of écoles, collèges, lycées: A17, A23, A28, A31.
- Several allocation mechanisms, not one formula: posts per primary school fixed by the DASEN (A15); hours in secondary schools used by each EPLE (A36, A37, A39); EPLE budget from the collectivité's contribution (A34); State grants to local authorities (A50, A51, A52, A49); priority-education indemnities (A42, A44, A45, A46); finance act (A57, A58, A56, A59).
- 'Maternelle is part of primary school': the Code treats écoles maternelles and élémentaires together in A8, A25, A17 and applies the 'premier degré' rules to both (A13, A62), but I found no article that says in so many words that maternelle is part of the premier degré (see Conflicts).

### A1. Constitution du 4 octobre 1958, article 1 (the Republic is laïque and its organisation is decentralised)
- Type: constitution
- Issuer: Constitution of 4 October 1958
- Date: version in force from 2008-07-25
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/const_1.txt

**Fact:** Alinéa 1, first sentence: the Republic is indivisible, laïque, democratic and social.

> La France est une République indivisible, laïque, démocratique et sociale.

Atlas translation: France is an indivisible, secular, democratic and social Republic.

**Fact:** Alinéa 1, last sentence: its organisation is decentralised.

> Son organisation est décentralisée.

Atlas translation: Its organisation is decentralised.

### A2. Constitution du 4 octobre 1958, article 34 (statute sets the fundamental principles of teaching and of local authorities' resources)
- Type: constitution
- Issuer: Constitution of 4 October 1958
- Date: version in force from 2024-03-10
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/const_34.txt
- Note: The article is a list of matters, so the pinpoint is the alinéa beginning 'La loi détermine les principes fondamentaux' (third list) and the alinéa on lois de finances.

**Fact:** Alinéa 'La loi détermine les principes fondamentaux': among the matters whose fundamental principles statute lays down are the free administration of the collectivités territoriales, their competences and resources, and teaching (enseignement).

> La loi détermine les principes fondamentaux : -de l'organisation générale de la Défense nationale ; -de la libre administration des collectivités territoriales, de leurs compétences et de leurs ressources ; -de l'enseignement ;

Atlas translation: Statute determines the fundamental principles: of the general organisation of national defence; of the free administration of the collectivités territoriales, of their competences and of their resources; of teaching;

**Fact:** Finance acts determine the State's resources and charges.

> Les lois de finances déterminent les ressources et les charges de l'Etat dans les conditions et sous les réserves prévues par une loi organique.

Atlas translation: Finance acts determine the resources and charges of the State under the conditions and subject to the reservations laid down by an organic law.

### A3. Constitution du 4 octobre 1958, article 72 (the collectivités territoriales are communes, départements, régions; free administration; the State representative)
- Type: constitution
- Issuer: Constitution of 4 October 1958
- Date: version in force from 2003-03-29
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/const_72.txt

**Fact:** Alinéa 1: the collectivités territoriales of the Republic are the communes, départements, régions, collectivités à statut particulier and overseas collectivities under article 74.

> Les collectivités territoriales de la République sont les communes, les départements, les régions, les collectivités à statut particulier et les collectivités d'outre-mer régies par l'article 74.

Atlas translation: The collectivités territoriales of the Republic are the communes, the départements, the régions, the collectivités à statut particulier and the overseas collectivities governed by article 74.

**Fact:** Alinéa 3: local authorities administer themselves freely through elected councils and have regulatory power for their competences.

> Dans les conditions prévues par la loi, ces collectivités s'administrent librement par des conseils élus et disposent d'un pouvoir réglementaire pour l'exercice de leurs compétences.

Atlas translation: Under the conditions laid down by statute, these collectivities administer themselves freely through elected councils and have regulatory power for the exercise of their competences.

**Fact:** Alinéa 6: the State's representative in the collectivités is in charge of national interests, administrative supervision and compliance with the laws.

> Dans les collectivités territoriales de la République, le représentant de l'Etat, représentant de chacun des membres du Gouvernement, a la charge des intérêts nationaux, du contrôle administratif et du respect des lois.

Atlas translation: In the collectivités territoriales of the Republic, the representative of the State, representing each member of the Government, is in charge of national interests, administrative supervision and compliance with the laws.

### A4. Constitution du 4 octobre 1958, article 72-2 (compensation for transferred or extended competences; equalisation)
- Type: constitution
- Issuer: Constitution of 4 October 1958
- Date: version in force from 2003-03-29
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/const_72-2.txt

**Fact:** Alinéa 4: every transfer of competences from the State to the collectivités carries equivalent resources; every creation or extension of competences that raises their spending carries resources determined by statute.

> Tout transfert de compétences entre l'Etat et les collectivités territoriales s'accompagne de l'attribution de ressources équivalentes à celles qui étaient consacrées à leur exercice. Toute création ou extension de compétences ayant pour conséquence d'augmenter les dépenses des collectivités territoriales est accompagnée de ressources déterminées par la loi.

Atlas translation: Every transfer of competences between the State and the collectivités territoriales is accompanied by the allocation of resources equivalent to those that were devoted to their exercise. Every creation or extension of competences that has the effect of increasing the spending of the collectivités territoriales is accompanied by resources determined by statute.

**Fact:** Alinéa 5: statute provides for équalisation (péréquation) between collectivités.

> La loi prévoit des dispositifs de péréquation destinés à favoriser l'égalité entre les collectivités territoriales.

Atlas translation: Statute provides for equalisation mechanisms (péréquation) intended to promote equality between the collectivités territoriales.

### A5. Préambule de la Constitution du 27 octobre 1946, alinéa 13 (free, secular public education at all levels is a duty of the State)
- Type: constitution
- Issuer: Preamble of the Constitution of 27 October 1946 (incorporated by the Constitution of 1958); page of the Conseil constitutionnel
- Date: text of the Preamble as published on the Conseil constitutionnel page (no version date printed)
- URL: https://www.conseil-constitutionnel.fr/le-bloc-de-constitutionnalite/preambule-de-la-constitution-du-27-octobre-1946
- Accessed: 2026-12-19 (page fetched with plain curl from conseil-constitutionnel.fr; HTML converted to text)
- File: A/preamble1946.txt
- Note: Not in the LEGI file. The text file is the converted page; the quotation is in its line numbered 13.

**Fact:** Alinéa 13: the Nation guarantees equal access to instruction; free and secular public education at all degrees is a duty of the State.

> La Nation garantit l'égal accès de l'enfant et de l'adulte à l'instruction, à la formation professionnelle et à la culture. L'organisation de l'enseignement public gratuit et laïque à tous les degrés est un devoir de l'Etat.

Atlas translation: The Nation guarantees the equal access of the child and the adult to instruction, to vocational training and to culture. The organisation of free and secular public education at all levels is a duty of the State.

### A6. Code de l'éducation, article L. 111-1 (education is the first national priority; distribution of means takes account of differences of situation)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2021-08-26
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043982767
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L111-1.txt
- Note: Version in force from 2021-08-26 (the file prints the 2021 version of the loi 2019-791 text; NOTA: in force from the 2019 school year start).

**Fact:** Alinéa 1: education is the first national priority.

> L'éducation est la première priorité nationale.

Atlas translation: Education is the first national priority.

**Fact:** Alinéa 1: the public education service contributes to equality of opportunity and to fighting social and territorial inequalities in educational success.

> Il contribue à l'égalité des chances et à lutter contre les inégalités sociales et territoriales en matière de réussite scolaire et éducative.

Atlas translation: It contributes to equality of opportunity and to fighting social and territorial inequalities in school and educational success.

**Fact:** Alinéas 5-6: the distribution of means takes account of differences of situation (economic, territorial, social); its aim is to strengthen supervision of pupils in schools in disadvantaged social environments and in dispersed-housing zones.

> La répartition des moyens du service public de l'éducation tient compte des différences de situation, notamment en matière économique, territoriale et sociale. Elle a pour but de renforcer l'encadrement des élèves dans les écoles et établissements d'enseignement situés dans des zones d'environnement social défavorisé et des zones d'habitat dispersé, et de permettre de façon générale aux élèves en difficulté, quelle qu'en soit l'origine, en particulier de santé, de bénéficier d'actions de soutien individualisé.

Atlas translation: The distribution of the means of the public education service takes account of differences of situation, notably economic, territorial and social. Its aim is to strengthen the supervision of pupils in schools and educational establishments located in disadvantaged social environments and in dispersed-housing zones, and, in general, to allow pupils in difficulty, whatever the origin, in particular health, to benefit from individualised support.

**Fact:** Last alinéa: the State education authority works on social mix with public and private-under-contract establishments, in consultation with the collectivités territoriales.

> L'autorité de l'Etat compétente en matière d'éducation veille, en lien avec les établissements scolaires publics et privés sous contrat et en concertation avec les collectivités territoriales, à l'amélioration de la mixité sociale au sein de ces établissements.

Atlas translation: The State authority responsible for education sees to it, in liaison with public and private establishments under contract and in consultation with the collectivités territoriales, that social mix improves within these establishments.

### A7. Code de l'éducation, article L. 131-1 (compulsory instruction from age three to sixteen)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038901859
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L131-1.txt
- Note: Confirms the claims-table item that instruction is compulsory from age 3. Law 2019-791 art. 11, which made the change, is a modifying article whose text is not preserved in LEGI (see A-Not found); the NOTA in the file says it applies from the 2019 school-year start.

**Fact:** Alinéa 1: instruction is compulsory for each child from age three to age sixteen.

> L'instruction est obligatoire pour chaque enfant dès l'âge de trois ans et jusqu'à l'âge de seize ans.

Atlas translation: Instruction is compulsory for every child from the age of three until the age of sixteen.

### A8. Code de l'éducation, article L. 132-1 (public teaching in écoles maternelles and élémentaires is free)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038901897
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L132-1.txt

**Fact:** Public teaching in écoles maternelles and élémentaires is free.

> L'enseignement public dispensé dans les écoles maternelles et élémentaires est gratuit.

Atlas translation: Public teaching provided in nursery and elementary schools (écoles maternelles and élémentaires) is free of charge.

### A9. Code de l'éducation, article L. 132-2 (public teaching in collèges and lycées is free)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524449
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L132-2.txt

**Fact:** Teaching is free for pupils of public lycées and collèges giving second-degré teaching.

> L'enseignement est gratuit pour les élèves des lycées et collèges publics qui donnent l'enseignement du second degré, ainsi que pour les élèves des classes préparatoires aux grandes écoles et à l'enseignement supérieur des établissements d'enseignement public du second degré.

Atlas translation: Teaching is free of charge for pupils of public lycées and collèges that provide second-degré teaching, as well as for pupils of the preparatory classes for the grandes écoles and for higher education in public second-degré establishments.

### A10. Code de l'éducation, article L. 113-1 (écoles maternelles: reception from age two, priority to disadvantaged areas)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2021-05-21
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043520202
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L113-1.txt
- Note: The text before 'dans les régions d'outre-mer' includes 'dans des conditions éducatives et pédagogiques adaptées ...'; the quote is verbatim as one contiguous passage.

**Fact:** Alinéa 1: children may be received in classes enfantines or écoles maternelles from age two; reception is organised as a priority in schools in a disadvantaged social environment.

> Dans les classes enfantines ou les écoles maternelles, les enfants peuvent être accueillis dès l'âge de deux ans révolus dans des conditions éducatives et pédagogiques adaptées à leur âge visant leur développement moteur, sensoriel et cognitif, précisées par le ministre chargé de l'éducation nationale. Cet accueil donne lieu à un dialogue avec les familles. Il est organisé en priorité dans les écoles situées dans un environnement social défavorisé, que ce soit dans les zones urbaines, rurales ou de montagne et dans les régions d'outre-mer.

Atlas translation: In classes enfantines or écoles maternelles, children may be received from the age of two completed, in educational and pedagogical conditions suited to their age aiming at their motor, sensory and cognitive development, specified by the minister in charge of national education. This reception gives rise to a dialogue with families. It is organised as a priority in schools located in a disadvantaged social environment, whether in urban, rural or mountain areas and in the overseas régions.

**Fact:** Alinéa 2: children under three are counted in the pupil forecasts for the start of the school year.

> Dans ces classes et ces écoles, les enfants de moins de trois ans sont comptabilisés dans les prévisions d'effectifs d'élèves pour la rentrée.

Atlas translation: In these classes and schools, children under three are counted in the forecasts of pupil numbers for the start of the school year.

### A11. Code de l'éducation, article D. 113-1 (children aged two admitted subject to places; priority in zones of priority education)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038895262
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_D113-1.txt

**Fact:** Alinéa 2: reception of children under three is assured as a priority in écoles and classes maternelles in a disadvantaged social environment, in particular in a zone d'éducation prioritaire.

> L'accueil des enfants de moins de trois ans est assuré en priorité dans les écoles et classes maternelles situées dans un environnement social défavorisé, que ce soit dans les zones urbaines, rurales ou de montagne et dans les régions d'outre-mer, et particulièrement en zone d'éducation prioritaire.

Atlas translation: The reception of children under three is assured as a priority in écoles and classes maternelles located in a disadvantaged social environment, whether in urban, rural or mountain areas and in the overseas régions, and particularly in a priority education zone.

### A12. Code de l'éducation, article L. 211-1 (education is a national public service run by the State; its missions include distributing its means)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2005-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524494
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L211-1.txt
- Note: Version in force from 2005-01-01. Corsica: not covered here (see L442-9 below, which names the collectivité territoriale for Corsica).

**Fact:** Alinéa 1: education is a national public service whose organisation and functioning are ensured by the State, subject to the competences the Code gives to the collectivités territoriales.

> L'éducation est un service public national, dont l'organisation et le fonctionnement sont assurés par l'Etat, sous réserve des compétences attribuées par le présent code aux collectivités territoriales pour les associer au développement de ce service public.

Atlas translation: Education is a national public service, whose organisation and functioning are ensured by the State, subject to the competences attributed by this Code to the collectivités territoriales in order to associate them with the development of this public service.

**Fact:** 3°: the State's missions include the recruitment and management of the personnel under its responsibility.

> 3° Le recrutement et la gestion des personnels qui relèvent de sa responsabilité ;

Atlas translation: 3° The recruitment and management of the personnel under its responsibility;

**Fact:** 4°: the State's missions include the distribution of the means it devotes to education, in order to ensure equal access to the public service in particular.

> 4° La répartition des moyens qu'il consacre à l'éducation, afin d'assurer en particulier l'égalité d'accès au service public ;

Atlas translation: 4° The distribution of the means it devotes to education, in order to ensure in particular equality of access to the public service;

### A13. Code de l'éducation, article L. 211-1-1 (premier degré: State informs communes of pupil forecasts; DASEN consults them before the CDEN)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2026-08-20
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054715023
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L211-1-1.txt
- Note: Version in force from 2026-08-20. Changed by law no. 2026-797 of 18 August 2026 (see D2).

**Fact:** Alinéa 1: the State informs the competent collectivités each year of forecast changes in pupil numbers in the premier degré and possible effects on opening and closing of classes over three to five years.

> L'Etat informe chaque année les collectivités territoriales compétentes des prévisions de variation des effectifs scolaires dans le premier degré et des conséquences possibles sur les ouvertures et les fermetures de classes sur une période de trois à cinq ans.

Atlas translation: Each year the State informs the competent collectivités territoriales of the forecast changes in pupil numbers in the premier degré and of the possible consequences for the opening and closing of classes over a period of three to five years.

**Fact:** Alinéa 2: the directeurs académiques start a concertation with the collectivités competent for schooling in the premier degré; it is organised before the meetings of the conseils départementaux de l'éducation nationale.

> Les directeurs académiques des services de l'éducation nationale engagent une concertation avec les collectivités territoriales compétentes en matière de scolarisation des élèves dans le premier degré.

Atlas translation: The directeurs académiques des services de l'éducation nationale (DASEN) start a concertation with the collectivités territoriales competent for the schooling of pupils in the premier degré.

**Fact:** Alinéa 2: that concertation is organised before the conseils départementaux de l'éducation nationale meet, and those councils take its results into account.

> Elle est organisée avant la réunion des conseils départementaux de l'éducation nationale. Ces derniers se prononcent en tenant compte des résultats de la concertation avec les collectivités territoriales concernées.

Atlas translation: It is organised before the meeting of the conseils départementaux de l'éducation nationale. These give their opinion taking into account the results of the concertation with the collectivités territoriales concerned.

### A14. Code de l'éducation, article L. 211-2 (second degré: opening and closing of classes; State fixes the pedagogical structure and the posts it pledges)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2026-08-20
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054715085
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L211-2.txt
- Note: Version in force from 2026-08-20. Changed by law no. 2026-797 of 18 August 2026 (see D2).

**Fact:** Alinéa 2: decisions to open and close classes in the second degré are taken after concertation with the collectivités and take account of teaching conditions, distance, local demography and the overall school offer.

> Les décisions d'ouverture et de fermeture de classes dans le second degré, prises après concertation avec les collectivités territoriales compétentes, tiennent compte des conditions d'enseignement, de l'éloignement, de l'évolution démographique locale et des projets d'aménagement engagés sur le territoire des collectivités territoriales concernées ainsi que de l'offre scolaire globale.

Atlas translation: The decisions to open and close classes in the second degré, taken after concertation with the competent collectivités territoriales, take account of teaching conditions, of distance, of local demographic change and of the development projects under way on the territory of the collectivités territoriales concerned, as well as of the overall school offer.

**Fact:** Alinéa 3: each year the competent State authorities fix the general pedagogical structure of second-degré establishments; the order is taken after concertation with the région and its opinion.

> Chaque année, les autorités compétentes de l'Etat arrêtent la structure pédagogique générale des établissements d'enseignement du second degré en tenant compte du schéma prévisionnel des formations mentionné à l'article L. 214-1 et de la carte des formations professionnelles initiales définie à l'article L. 214-13-1. Cet arrêté est pris après concertation avec la région et recueil de son avis.

Atlas translation: Each year, the competent State authorities fix the general pedagogical structure of second-degré teaching establishments, taking into account the forecast scheme of training provision mentioned in article L. 214-1 and the map of initial vocational training defined in article L. 214-13-1. This arrêté is taken after concertation with the région and the collection of its opinion.

**Fact:** Alinéa 3: the State's representative fixes the annual list of construction or extension projects for which the State undertakes to provide the posts it judges indispensable.

> Le représentant de l'Etat arrête la liste annuelle des opérations de construction ou d'extension des établissements que l'Etat s'engage à doter des postes qu'il juge indispensables à leur fonctionnement administratif et pédagogique.

Atlas translation: The representative of the State fixes the annual list of the construction or extension operations of establishments that the State undertakes to provide with the posts it judges indispensable for their administrative and pedagogical functioning.

### A15. Code de l'éducation, article D. 211-9 (premier degré: average class size and number of posts per school fixed annually by the DASEN)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2025-08-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052016411
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_D211-9.txt
- Note: Version in force from 2025-08-01. This is the code text on posts per primary school; the ministry's internal allocation model from ministry to académie is not in the Code (see Not found).

**Fact:** Alinéa 1: the DASEN, acting on delegation of the recteur, defines each year the average number of pupils per class and the number of posts per school, from the budget posts delegated to him, after opinion of the comité social d'administration spécial départemental.

> Le nombre moyen d'élèves accueillis par classe et le nombre des emplois par école sont définis annuellement par le directeur académique des services de l'éducation nationale agissant sur délégation du recteur d'académie, compte tenu des orientations générales fixées par le ministre chargé de l'éducation, en fonction des caractéristiques des classes, des effectifs et des postes budgétaires qui lui sont délégués, et après avis du comité social d'administration spécial départemental.

Atlas translation: The average number of pupils received per class and the number of posts per school are defined annually by the directeur académique des services de l'éducation nationale acting on delegation of the recteur d'académie, taking into account the general orientations fixed by the minister in charge of education, according to the characteristics of the classes, the numbers of pupils and the budget posts delegated to him, and after the opinion of the comité social d'administration spécial départemental.

**Fact:** Alinéa 2: the préfet de département receives the DASEN's proposal at the latest fifteen days before the CDEN and gives his opinion within eight days after it; silence counts as favourable.

> Le préfet de département est saisi de la proposition du directeur académique des services de l'éducation nationale au plus tard quinze jours avant le conseil départemental de l'éducation nationale prévue par l'article R. 235-11. Il rend son avis dans un délai de huit jours maximum suivant la réunion de ce conseil. En l'absence de réponse à l'issue de ce délai, cet avis est réputé favorable.

Atlas translation: The préfet de département receives the proposal of the directeur académique des services de l'éducation nationale at the latest fifteen days before the conseil départemental de l'éducation nationale provided for by article R. 235-11. He gives his opinion within a maximum period of eight days following the meeting of this council. In the absence of an answer at the end of this period, this opinion is deemed favourable.

### A16. Code de l'éducation, article D. 211-10 (carte scolaire: sectors for collèges and districts for lycées)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2014-07-18
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000029255402
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_D211-10.txt

**Fact:** Alinéa 1: each académie's territory is divided into sectors and districts; alinéa 2: recruitment sectors correspond to the catchment areas of collèges.

> Le territoire de chaque académie est divisé en secteurs et en districts. Les secteurs de recrutement correspondent aux zones de desserte des collèges.

Atlas translation: The territory of each académie is divided into sectors and districts. The recruitment sectors correspond to the catchment areas of the collèges.

### A17. Code de l'éducation, article L. 211-8 (the State pays the teaching staff and certain pedagogical costs)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2024-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000049603716
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L211-8.txt
- Note: Version in force from 2024-09-02.

**Fact:** 1° to 4°: the State pays the teaching staff of the public écoles élémentaires and maternelles, administration and inspection staff, staff working in collèges (subject to L213-2-1 and L216-1) and in lycées (subject to L214-6-1 and L216-1).

> L'Etat a la charge : 1° De la rémunération du personnel enseignant des écoles élémentaires et des écoles maternelles créées conformément à l'article L. 212-1, sous réserve des dispositions prévues à l'article L. 216-1 ; 2° De la rémunération du personnel de l'administration et de l'inspection ; 3° De la rémunération du personnel exerçant dans les collèges, sous réserve des dispositions des articles L. 213-2-1 et L. 216-1 ; 4° De la rémunération du personnel exerçant dans les lycées, sous réserve des dispositions des articles L. 214-6-1 et L. 216-1 ;

Atlas translation: The State bears: 1° The pay of the teaching staff of the écoles élémentaires and écoles maternelles created in accordance with article L. 212-1, subject to the provisions of article L. 216-1; 2° The pay of the administration and inspection staff; 3° The pay of the staff working in the collèges, subject to the provisions of articles L. 213-2-1 and L. 216-1; 4° The pay of the staff working in the lycées, subject to the provisions of articles L. 214-6-1 and L. 216-1;

**Fact:** 5°: the State bears directly pedagogical operating costs in collèges, lycées and special-education establishments, including digital resources and the textbooks for collèges.

> 5° Des dépenses de fonctionnement à caractère directement pédagogique dans les collèges, les lycées et les établissements d'éducation spéciale, dont celles afférentes aux ressources numériques, incluant les contenus et les services, spécifiquement conçues pour un usage pédagogique, ainsi que de la fourniture des manuels scolaires dans les collèges, les établissements publics locaux d'enseignement et de formation professionnelle agricole mentionnés à l'article L. 811-8 du code rural et de la pêche maritime et les établissements d'éducation spéciale et des documents à caractère pédagogique à usage collectif dans les lycées professionnels ;

Atlas translation: 5° The operating costs of a directly pedagogical nature in the collèges, the lycées and the special education establishments, including those relating to digital resources, including contents and services, specifically designed for pedagogical use, together with the supply of textbooks in the collèges, the local public establishments for agricultural teaching and vocational training mentioned in article L. 811-8 of the rural and maritime fishing code (code rural et de la pêche maritime) and the special education establishments, and of pedagogical documents for collective use in the vocational lycées;

**Fact:** 8°: the State pays the staff assigned to accompanying pupils with disabilities during school time and the midday break.

> 8° De la rémunération du personnel affecté à l'accompagnement des élèves en situation de handicap durant le temps scolaire et le temps de pause méridienne.

Atlas translation: 8° The pay of the staff assigned to accompanying pupils with disabilities during school time and the midday break.

### A18. Code de l'éducation, article L. 211-4 (decree lists establishments wholly under the State)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524500
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L211-4.txt

**Fact:** A decree lists the establishments whose responsibility and cost fall entirely on the State, as a derogation from L212-4, L213-2 and L214-6.

> Par dérogation aux dispositions des articles L. 212-4, L. 213-2 et L. 214-6, un décret fixe la liste des établissements dont la responsabilité et la charge incombent entièrement à l'Etat.

Atlas translation: By derogation from the provisions of articles L. 212-4, L. 213-2 and L. 214-6, a decree fixes the list of the establishments whose responsibility and cost fall entirely on the State.

### A19. Code de l'éducation, article L. 211-5 (State responsible for establishments of the defence, justice and foreign affairs ministries)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524501
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L211-5.txt

**Fact:** The State is responsible for teaching establishments under the ministries of defence, justice and foreign affairs.

> L'Etat exerce la responsabilité des établissements d'enseignement relevant du ministère de la défense, du ministère de la justice et du ministère des affaires étrangères.

Atlas translation: The State exercises responsibility for the teaching establishments under the ministry of defence, the ministry of justice and the ministry of foreign affairs.

### A20. Code de l'éducation, article L. 212-1 (creation and siting of public écoles: council of the commune decides)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524507
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L212-1.txt
- Note: The quotation includes the reproduced CGCT article inside the Code article, in the file's own wording. The CGCT article itself follows (A below).

**Fact:** The creation and siting of public écoles and classes are governed by article L. 2121-30 of the CGCT, reproduced: the conseil municipal decides after the opinion of the State's representative in the département.

> La création et l'implantation des écoles et classes élémentaires et maternelles d'enseignement public sont régies par les dispositions de l'article L. 2121-30 du code général des collectivités territoriales, ci-après reproduites : " Art. L. 2121-30. - Le conseil municipal décide de la création et de l'implantation des écoles et classes élémentaires et maternelles d'enseignement public après avis du représentant de l'Etat dans le département.

Atlas translation: The creation and siting of public elementary and nursery schools and classes are governed by the provisions of article L. 2121-30 of the general code of local authorities, reproduced below: Art. L. 2121-30. - The municipal council decides on the creation and siting of public elementary and nursery schools and classes after the opinion of the representative of the State in the département.

### A21. Code général des collectivités territoriales, article L. 2121-30 (conseil municipal decides on creation and siting of public écoles)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2022-02-23
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045213424
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L2121-30.txt

**Fact:** I.: the conseil municipal decides on the creation and siting of public écoles and classes élémentaires and maternelles after the opinion of the State's representative in the département.

> I.- Le conseil municipal décide de la création et de l'implantation des écoles et classes élémentaires et maternelles d'enseignement public après avis du représentant de l'Etat dans le département.

Atlas translation: I. - The municipal council decides on the creation and siting of public elementary and nursery schools and classes after the opinion of the representative of the State in the département.

### A22. Code général des collectivités territoriales, article L. 2321-2 (compulsory spending of a commune includes what it bears for national education)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2026-02-21
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053550550
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L2321-2.txt

**Fact:** 9°: among a commune's compulsory expenditure are the expenses it bears in matters of national education.

> 9° Les dépenses dont elle a la charge en matière d'éducation nationale ;

Atlas translation: 9° The expenses it bears in matters of national education;

### A23. Code de l'éducation, article L. 212-4 (the commune bears the public écoles)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2022-03-04
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045293752
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L212-4.txt
- Note: Version in force from 2022-03-04.

**Fact:** Alinéa 1: the commune is in charge of the public écoles, owns the premises and ensures their construction, rebuilding, extension, major repairs, equipment and operation (except the reprography rights).

> La commune a la charge des écoles publiques. Elle est propriétaire des locaux et en assure la construction, la reconstruction, l'extension, les grosses réparations, l'équipement et le fonctionnement, à l'exception des droits dus en contrepartie de la reproduction par reprographie à usage pédagogique d'oeuvres protégées.

Atlas translation: The commune is in charge of the public schools. It owns the premises and ensures their construction, reconstruction, extension, major repairs, equipment and operation, with the exception of the rights due in return for the reproduction by reprography for pedagogical use of protected works.

### A24. Code de l'éducation, article L. 212-5 (compulsory communal expenses for écoles, including housing of instituteurs)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038901935
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L212-5.txt
- Note: Version in force from 2019-09-02.

**Fact:** Alinéa 1: the establishment of public écoles created under L212-1 is a compulsory expense for the communes.

> L'établissement des écoles publiques, créées par application de l'article L. 212-1, est une dépense obligatoire pour les communes.

Atlas translation: The establishment of the public schools created by application of article L. 212-1 is a compulsory expense for the communes.

**Fact:** Alinéa 2, 1° to 5°: also compulsory in every school regularly created: the L212-4 expenses, housing of instituteurs or the indemnity in lieu, upkeep or rental of buildings, furniture, heating, lighting and service staff.

> Sont également des dépenses obligatoires, dans toute école régulièrement créée : 1° Les dépenses résultant de l'article L. 212-4 ; 2° Le logement de chacun des instituteurs attachés à ces écoles ou l'indemnité représentative de celui-ci ; 3° L'entretien ou la location des bâtiments et de leurs dépendances ; 4° L'acquisition et l'entretien du mobilier scolaire ; 5° Le chauffage et l'éclairage des classes et la rémunération des personnels de service, s'il y a lieu.

Atlas translation: The following are also compulsory expenses, in every school regularly created: 1° The expenses resulting from article L. 212-4; 2° The housing of each of the instituteurs attached to these schools or the indemnity representing it; 3° The upkeep or rental of the buildings and their outbuildings; 4° The acquisition and upkeep of school furniture; 5° The heating and lighting of the classrooms and the pay of service staff, where applicable.

### A25. Code de l'éducation, article L. 212-8 (pupils from another commune: agreement, or the préfet decides)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038901931
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L212-8.txt
- Note: Version in force from 2019-09-02. A décret en Conseil d'Etat sets the expenses counted and the measure of resources (same alinéa 3).

**Fact:** Alinéa 1: when a commune's public schools receive pupils whose family lives in another commune, the sharing of operating expenses is by agreement between the host commune and the commune of residence.

> Lorsque les écoles maternelles ou les écoles élémentaires publiques d'une commune reçoivent des élèves dont la famille est domiciliée dans une autre commune, la répartition des dépenses de fonctionnement se fait par accord entre la commune d'accueil et la commune de résidence.

Atlas translation: When the public nursery schools or public elementary schools of a commune receive pupils whose family is domiciled in another commune, the sharing of operating expenses is made by agreement between the host commune and the commune of residence.

**Fact:** Alinéa 2: failing agreement, the contribution of each commune is fixed by the State's representative in the département after the opinion of the conseil départemental de l'éducation nationale.

> A défaut d'accord entre les communes intéressées sur la répartition des dépenses, la contribution de chaque commune est fixée par le représentant de l'Etat dans le département après avis du conseil départemental de l'éducation nationale.

Atlas translation: Failing agreement between the communes concerned on the sharing of expenses, the contribution of each commune is fixed by the representative of the State in the département after the opinion of the conseil départemental de l'éducation nationale.

**Fact:** Alinéa 3: the factors for the commune of residence's contribution: its resources, the number of its pupils in the host commune, and the average cost per pupil in the host commune's public schools; operating charges only, excluding périscolaire.

> Pour le calcul de la contribution de la commune de résidence, il est tenu compte des ressources de cette commune, du nombre d'élèves de cette commune scolarisés dans la commune d'accueil et du coût moyen par élève calculé sur la base des dépenses de l'ensemble des écoles publiques de la commune d'accueil. Les dépenses à prendre en compte à ce titre sont les charges de fonctionnement, à l'exclusion de celles relatives aux activités périscolaires.

Atlas translation: For the calculation of the contribution of the commune of residence, account is taken of the resources of this commune, of the number of pupils of this commune schooled in the host commune and of the average cost per pupil calculated on the basis of the expenses of all the public schools of the host commune. The expenses to be taken into account for this purpose are the operating charges, excluding those relating to extracurricular activities.

### A26. Code de l'éducation, article L. 216-1 (communes, départements, régions bear the cost of complementary activities in school)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2013-07-10
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027682737
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L216-1.txt
- Note: Version in force from 2013-07-10. The quoted sentences are the last two of alinéa 1; the 'leur' in the second sentence refers to the collectivités.

**Fact:** Alinéa 1: communes, départements or régions may organise complementary educational, sports and cultural activities in schools; they bear their financial cost; State agents may be placed at their disposal and their pay remains a State charge.

> Les communes, départements et régions en supportent la charge financière. Des agents de l'Etat, dont la rémunération leur incombe, peuvent être mis à leur disposition.

Atlas translation: The communes, départements and régions bear their financial cost. State agents, whose pay is their responsibility, may be placed at their disposal.

### A27. Code de l'éducation, article L. 213-1 (département: investment programme and sectors for collèges; the State assigns pupils)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2015-08-09
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031104883
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L213-1.txt
- Note: Version in force from 2015-08-09. The first quote ends at the words 'relatifs aux collèges' because the sentence continues with a clause on the schema mentioned in L214-1, not needed here.

**Fact:** Alinéa 1: the conseil départemental draws up, after agreement of each commune or intercommunal body concerned, the forecast investment programme for collèges.

> Le conseil départemental établit, après accord de chacune des communes concernées ou, le cas échéant, de chacun des établissements publics de coopération intercommunale concernés par les projets situés sur leur territoire, le programme prévisionnel des investissements relatifs aux collèges

Atlas translation: The conseil départemental draws up, after agreement of each of the communes concerned or, where applicable, of each of the intercommunal cooperation public bodies concerned by the projects on their territory, the forecast programme of investments relating to the collèges

**Fact:** Alinéa 2: the département decides, after the opinion of the CDEN, the location, capacity, recruitment sector and boarding mode of collèges.

> le conseil départemental arrête après avis du conseil départemental de l'éducation nationale, en tenant compte de critères d'équilibre démographique, économique et social, la localisation des établissements, leur capacité d'accueil, leur secteur de recrutement et le mode d'hébergement des élèves.

Atlas translation: the conseil départemental decides, after the opinion of the conseil départemental de l'éducation nationale, taking into account criteria of demographic, economic and social balance, the location of the establishments, their capacity, their recruitment sector and the boarding arrangements for pupils.

**Fact:** Last alinéa: the competent State authorities assign pupils to public collèges.

> Toutefois, les autorités compétentes de l'Etat affectent les élèves dans les collèges publics.

Atlas translation: However, the competent State authorities assign pupils to the public collèges.

### A28. Code de l'éducation, article L. 213-2 (the département bears the collèges)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2022-03-04
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045293747
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L213-2.txt
- Note: Version in force from 2022-03-04.

**Fact:** Alinéa 1: the département is in charge of collèges: construction, rebuilding, extension, major repairs, equipment and operation.

> Le département a la charge des collèges. Il en assure la construction, la reconstruction, l'extension, les grosses réparations, l'équipement et le fonctionnement.

Atlas translation: The département is in charge of the collèges. It ensures their construction, reconstruction, extension, major repairs, equipment and operation.

**Fact:** Alinéa 2: it provides reception, catering, boarding and general and technical maintenance, except supervision duties.

> Le département assure l'accueil, la restauration, l'hébergement ainsi que l'entretien général et technique, à l'exception des missions d'encadrement et de surveillance des élèves

Atlas translation: The département provides reception, catering, boarding and general and technical maintenance, with the exception of the duties of supervising and monitoring pupils

**Fact:** Alinéa 5: the département benefits from the fonds de compensation pour la taxe sur la valeur ajoutée (FCTVA) for investment it pays to the établissements publics locaux d'enseignement attached to it.

> Le département bénéficie également du fonds de compensation pour la taxe sur la valeur ajoutée au titre des dépenses d'investissement qu'il verse aux établissements publics locaux d'enseignement qui lui sont rattachés, en vue de la construction, la reconstruction et les grosses réparations de ces établissements.

Atlas translation: The département also benefits from the fund for compensation of value-added tax (FCTVA) for the investment spending it pays to the local public teaching establishments attached to it, for the construction, reconstruction and major repairs of these establishments.

### A29. Code de l'éducation, article L. 213-2-1 (the département recruits and manages technical, manual and service staff of collèges)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2005-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524535
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L213-2-1.txt
- Note: Version in force from 2005-01-01.

**Fact:** The département ensures the recruitment and management of the technical, manual and service staff (techniciens, ouvriers et de service) working in collèges.

> Le département assure le recrutement et la gestion des personnels techniciens, ouvriers et de service exerçant leurs missions dans les collèges.

Atlas translation: The département ensures the recruitment and management of the technical, manual and service staff (techniciens, ouvriers et de service) carrying out their duties in the collèges.

### A30. Code de l'éducation, article L. 214-5 (région: investment programme for lycées; districts set with the académie authority)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2020-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038902806
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L214-5.txt
- Note: Version in force from 2020-01-01.

**Fact:** Alinéa 1: the conseil régional draws up, after agreement of each collectivité concerned, the forecast investment programme for lycées and special-education establishments.

> Le conseil régional établit, après accord de chacune des collectivités concernées par les projets situés sur leur territoire, le programme prévisionnel des investissements relatifs aux lycées, aux établissements d'éducation spéciale

Atlas translation: The conseil régional draws up, after agreement of each of the collectivités concerned by the projects on their territory, the forecast programme of investments relating to the lycées, the special education establishments

**Fact:** Alinéa 3: the recruitment districts for lycées are defined jointly by the academic authority and the conseil régional; in case of disagreement the academic authority fixes them.

> Les districts de recrutement des élèves pour les lycées de l'académie sont définis conjointement par l'autorité académique et le conseil régional, en tenant compte des critères d'équilibre démographique, économique et social et en veillant à la mixité sociale. Toutefois, en cas de désaccord, la délimitation des districts est arrêtée par l'autorité académique.

Atlas translation: The pupil recruitment districts for the lycées of the académie are defined jointly by the academic authority and the conseil régional, taking into account the criteria of demographic, economic and social balance and ensuring social mix. However, in case of disagreement, the delimitation of the districts is decided by the academic authority.

### A31. Code de l'éducation, article L. 214-6 (the région bears the lycées)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038902139
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L214-6.txt
- Note: Version in force from 2019-09-02.

**Fact:** Alinéa 1: the région is in charge of lycées, special-education establishments and maritime vocational lycées: construction, rebuilding, extension, major repairs, equipment and operation.

> La région a la charge des lycées, des établissements d'éducation spéciale et des lycées professionnels maritimes. Elle en assure la construction, la reconstruction, l'extension, les grosses réparations, l'équipement et le fonctionnement.

Atlas translation: The région is in charge of the lycées, of the special education establishments and of the maritime vocational lycées. It ensures their construction, reconstruction, extension, major repairs, equipment and operation.

**Fact:** Alinéa 2: it provides reception, catering, boarding and general and technical maintenance, except supervision duties.

> La région assure l'accueil, la restauration, l'hébergement ainsi que l'entretien général et technique, à l'exception des missions d'encadrement et de surveillance des élèves

Atlas translation: The région provides reception, catering, boarding and general and technical maintenance, with the exception of the duties of supervising and monitoring pupils

### A32. Code de l'éducation, article L. 214-6-1 (the région recruits and manages technical, manual and service staff of lycées)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2005-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524573
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L214-6-1.txt
- Note: Version in force from 2005-01-01.

**Fact:** The région ensures the recruitment and management of the technical, manual and service staff working in lycées.

> La région assure le recrutement et la gestion des personnels techniciens, ouvriers et de service exerçant leurs missions dans les lycées.

Atlas translation: The région ensures the recruitment and management of the technical, manual and service staff (techniciens, ouvriers et de service) carrying out their duties in the lycées.

### A33. Code de l'éducation, article L. 421-1 (collèges, lycées and special-education schools are établissements publics locaux d'enseignement (EPLE))
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524921
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L421-1.txt

**Fact:** Alinéa 1: collèges, lycées and special-education establishments are établissements publics locaux d'enseignement (EPLE).

> Les collèges, les lycées et les établissements d'éducation spéciale sont des établissements publics locaux d'enseignement.

Atlas translation: The collèges, the lycées and the special education establishments are local public teaching establishments (établissements publics locaux d'enseignement, EPLE).

**Fact:** Alinéa 2: they are created by arrêté of the State's representative on the proposal of the département or the région (or, in the cases of L216-5 and L216-6, the commune or the EPCI).

> Ces établissements sont créés par arrêté du représentant de l'Etat sur proposition, selon le cas, du département, de la région ou, dans le cas prévu aux articles L. 216-5 et L. 216-6 du présent code, de la commune ou de l'établissement public de coopération intercommunale intéressé.

Atlas translation: These establishments are created by arrêté of the representative of the State on the proposal, as the case may be, of the département, of the région or, in the case provided for in articles L. 216-5 and L. 216-6 of this Code, of the commune or of the public body for intercommunal cooperation concerned.

### A34. Code de l'éducation, article L. 421-11 (EPLE budget: local authority notifies its contribution by 1 November; allocation criteria; disagreement settled jointly)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2015-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000030254402
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L421-11.txt
- Note: Version in force from 2015-01-01. 'Collectivité de rattachement' = the département for a collège, the région for a lycée (L213-2, L214-6).

**Fact:** Point a, alinéa 1: before 1 November of the year before, the attached collectivité notifies the head of the establishment of its forecast contribution to equipment and operating spending and its orientations.

> Avant le 1er novembre de l'année précédant l'exercice, le montant prévisionnel de la participation aux dépenses d'équipement et de fonctionnement incombant à la collectivité territoriale dont dépend l'établissement et les orientations relatives à l'équipement et au fonctionnement matériel de l'établissement, arrêtés par l'assemblée délibérante de cette collectivité, sont notifiés au chef d'établissement.

Atlas translation: Before 1 November of the year preceding the financial year, the forecast amount of the participation in equipment and operating expenses falling to the collectivité territoriale on which the establishment depends and the orientations relating to the equipment and material operation of the establishment, decided by the deliberative assembly of this collectivité, are notified to the head of the establishment.

**Fact:** Point a, alinéa 1, last sentence: this participation cannot be reduced when the collectivité adopts or amends its budget.

> Cette participation ne peut être réduite lors de l'adoption ou de la modification du budget de cette collectivité.

Atlas translation: This participation cannot be reduced when the budget of this collectivité is adopted or modified.

**Fact:** Point a, alinéa 2: allocation of appropriations to establishments by the attached collectivités is based notably on criteria such as pupil numbers, size, type of teaching, school populations concerned and qualitative indicators of schooling.

> La répartition des crédits aux établissements par les collectivités de rattachement se fonde notamment sur des critères tels que le nombre d'élèves, l'importance de l'établissement, le type d'enseignement, les populations scolaires concernées, les indicateurs qualitatifs de la scolarisation ;

Atlas translation: The allocation of appropriations to establishments by the attached collectivités is based notably on criteria such as the number of pupils, the size of the establishment, the type of teaching, the school populations concerned, the qualitative indicators of schooling;

**Fact:** Point e, alinéa 1: in case of disagreement the budget is settled jointly by the attached collectivité and the academic authority.

> En cas de désaccord, le budget est réglé conjointement par la collectivité de rattachement et l'autorité académique.

Atlas translation: In case of disagreement, the budget is settled jointly by the attached collectivité and the academic authority.

### A35. Code de l'éducation, article L. 421-23 (staff in EPLE keep their status; the collectivité tells the head of the establishment the means it allocates)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2021-08-25
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043978745
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L421-23.txt
- Note: Version in force from 2021-08-25. The first quote begins mid-sentence after 'I.-Par dérogation aux dispositions des lois ...'.

**Fact:** I: State or collectivité staff assigned to an EPLE keep their status, are administered by the collectivité on which they depend by status, and are placed under the authority of the head of the establishment.

> les agents de l'Etat ou des collectivités territoriales affectés dans un établissement public local d'enseignement conservent leur statut, sont administrés par la collectivité dont ils dépendent statutairement et sont placés sous l'autorité du chef d'établissement.

Atlas translation: the staff of the State or of the collectivités territoriales assigned to a local public teaching establishment keep their status, are administered by the collectivité on which they depend by status and are placed under the authority of the head of the establishment.

**Fact:** II, alinéas 1-2: the president of the conseil départemental or régional addresses the head of the establishment directly and tells him the objectives set by the attached collectivité and the means it allocates to the establishment for them.

> II.-Pour l'exercice des compétences incombant à la collectivité de rattachement, le président du conseil départemental ou régional s'adresse directement au chef d'établissement. Il lui fait connaître les objectifs fixés par la collectivité de rattachement et les moyens que celle-ci alloue à cet effet à l'établissement.

Atlas translation: II.- For the exercise of the competences falling to the attached collectivité, the president of the conseil départemental or régional addresses the head of the establishment directly. He makes known to him the objectives set by the attached collectivité and the means which it allocates to the establishment for this purpose.

### A36. Code de l'éducation, article R. 421-2 (EPLE pedagogical autonomy covers the use of the hours allocations)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2016-09-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000032973703
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R421-2.txt
- Note: Version in force from 2016-09-01. The quotation ends at the point '...horaires réglementaires ;'.

**Fact:** Alinéa 1 and 2°: collèges and lycées have pedagogical and educational autonomy over the organisation into classes and groups and the use of the allocations of teaching hours (and, in lycées, personalised support) made available to the establishment, within the regulatory timetables.

> Les collèges, les lycées, les écoles régionales du premier degré et les établissements régionaux d'enseignement adapté disposent, en matière pédagogique et éducative, d'une autonomie qui porte sur : 1° L'organisation de l'établissement en classes et en groupes d'élèves ainsi que les modalités de répartition des élèves ; 2° L'emploi des dotations en heures d'enseignement et, dans les lycées, d'accompagnement personnalisé mises à la disposition de l'établissement dans le respect des obligations résultant des horaires réglementaires ;

Atlas translation: The collèges, the lycées, the regional écoles of the premier degré and the regional establishments for adapted teaching have, in pedagogical and educational matters, an autonomy which covers: 1° The organisation of the establishment into classes and groups of pupils and the arrangements for distributing pupils; 2° The use of the allocations of teaching hours and, in the lycées, of personalised support made available to the establishment, in compliance with the obligations resulting from the regulatory timetables;

### A37. Code de l'éducation, article R. 421-9 (head of establishment submits the use of hours to the conseil d'administration; if rejected twice he decides as State representative)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2022-09-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045581008
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R421-9.txt
- Note: Version in force from 2022-09-01.

**Fact:** 7°: the head of the establishment submits to the conseil d'administration the measures to be taken in the fields of R421-2; if the proposal on the use of the hour allocations is rejected, a new proposal is submitted; the second vote must come within ten days; if the second is rejected the head, as State representative, fixes the use of the hour allocations.

> 7° Soumet au conseil d'administration les mesures à prendre dans les domaines définis à l'article R. 421-2 et exécute les décisions adoptées par le conseil. Dans l'hypothèse où la proposition relative à l'emploi des dotations en heures est rejetée par le conseil d'administration, une nouvelle proposition lui est soumise. Le second vote du conseil doit intervenir dans un délai de dix jours suivant son premier vote. En cas de rejet de cette seconde proposition, le chef d'établissement en qualité de représentant de l'Etat arrête l'emploi des dotations en heures ;

Atlas translation: 7° Submits to the conseil d'administration the measures to be taken in the fields defined in article R. 421-2 and carries out the decisions adopted by the council. In the event that the proposal relating to the use of the hour allocations is rejected by the conseil d'administration, a new proposal is submitted to it. The council's second vote must take place within ten days of its first vote. In the event of rejection of this second proposal, the head of the establishment, in his capacity as representative of the State, fixes the use of the hour allocations;

### A38. Code de l'éducation, article R. 421-20 (conseil d'administration adopts the EPLE budget and financial account)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2022-09-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045581016
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R421-20.txt
- Note: Version in force from 2022-09-01.

**Fact:** 4° a): as the deliberative body, the conseil d'administration adopts the budget and the financial account of the establishment.

> 4° Il adopte : a) Le budget et le compte financier de l'établissement ;

Atlas translation: 4° It adopts: a) The budget and the financial account of the establishment;

### A39. Code de l'éducation, article R. 421-55 (deliberations on the use of the hours allocation are transmitted to the recteur)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2020-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041435254
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R421-55.txt
- Note: Version in force from 2020-01-01.

**Fact:** 1° to 5°: deliberations on content or organisation of educational action that become enforceable on transmission to the recteur include those on the use of the dotation horaire globalisée; they become enforceable fifteen days after transmission.

> Les délibérations du conseil d'administration portant sur le contenu ou l'organisation de l'action éducatrice dont le caractère exécutoire est, en application du II de l'article L. 421-14, subordonné à leur transmission au recteur d'académie sont celles relatives : 1° Au règlement intérieur de l'établissement ; 2° A l'organisation de la structure pédagogique ; 3° A l'emploi de la dotation horaire globalisée ; 4° A l'organisation du temps scolaire ; 5° Au projet d'établissement. Ces délibérations deviennent exécutoires quinze jours après leur transmission.

Atlas translation: The deliberations of the conseil d'administration bearing on the content or organisation of the educational action, whose enforceable character is, under II of article L. 421-14, subject to their transmission to the recteur d'académie, are those relating to: 1° The internal rules of the establishment; 2° The organisation of the pedagogical structure; 3° The use of the globalised hours allocation (dotation horaire globalisée); 4° The organisation of school time; 5° The establishment project. These deliberations become enforceable fifteen days after their transmission.

### A40. Code de l'éducation, article R. 235-11 (CDEN consulted on teaching posts in primary schools and on means for collèges)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2022-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045008906
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R235-11.txt
- Note: Version in force from 2022-01-01. The article's heading in the Code is 'conseil départemental de l'éducation'; D211-9 calls the same body 'conseil départemental de l'éducation nationale' (CDEN).

**Fact:** 1° b): the conseil départemental de l'éducation is consulted, under State competences, on the distribution of teaching posts of the public écoles maternelles and élémentaires.

> b) Sur la répartition des emplois d'enseignants des écoles maternelles et élémentaires publiques ;

Atlas translation: b) On the distribution of the teaching posts of the public nursery and elementary schools;

**Fact:** 1° e): likewise on the general rules for allocating posts and financial or in-kind appropriations for pedagogical expenditure of the collèges of the département.

> e) Sur les modalités générales d'attribution des moyens en emplois et des dotations financières, ou en nature, pour les dépenses pédagogiques des collèges du département ;

Atlas translation: e) On the general arrangements for allocating means in posts and financial or in-kind appropriations for the pedagogical expenditure of the collèges of the département;

### A41. Code de l'éducation, article R. 234-10 (conseil académique de l'éducation nationale consulted on rules for allocating posts and appropriations)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2022-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045008915
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R234-10.txt
- Note: Version in force from 2022-01-01. The phrase quoted is part of a list inside 1° (the article begins 'Le conseil académique de l'éducation nationale est notamment consulté : 1° Au titre des compétences de l'Etat sur ...').

**Fact:** 1°: the conseil académique is consulted, under State competences, on the general rules for allocating means in posts and in appropriations or in kind for pedagogical expenditure.

> les modalités générales d'attribution des moyens en emplois et des dotations en crédits ou en nature au titre des dépenses pédagogiques

Atlas translation: the general arrangements for allocating means in posts and appropriations, in cash or in kind, for pedagogical expenditure

### A42. Décret n° 2015-1087 du 28 août 2015, article 1 (indemnity for staff in REP+ (réseau d'éducation prioritaire renforcé) schools)
- Type: decree
- Issuer: Government: décret n° 2015-1087 du 28 août 2015
- Date: version in force from 2023-01-01
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000031113279
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/dec2015-1087_1.txt
- Note: Version in force from 2023-01-01. The decree's title names both programmes: 'Réseau d'éducation prioritaire renforcé' (REP+, art. 1) and 'Réseau d'éducation prioritaire' (REP, art. 6).

**Fact:** Alinéa 1: an indemnité de sujétions goes to staff in schools or establishments under the REP+ programme, whose list is fixed by arrêté of the education minister.

> Une indemnité de sujétions est allouée aux personnels enseignants, aux conseillers principaux d'éducation, aux personnels de direction, aux personnels administratifs et techniques, sociaux et de santé, et aux psychologues de l'éducation nationale exerçant dans les écoles ou établissements relevant du programme "Réseau d'éducation prioritaire renforcé", dont la liste est fixée par arrêté du ministre chargé de l'éducation nationale.

Atlas translation: A hardship indemnity (indemnité de sujétions) is allocated to teaching staff, conseillers principaux d'éducation, management staff, administrative, technical, social and health staff, and psychologists of national education working in schools or establishments under the "Réseau d'éducation prioritaire renforcé" programme, whose list is fixed by arrêté of the minister in charge of national education.

**Fact:** Alinéa 3: the indemnity has a fixed part and a modulable part.

> Cette indemnité comporte une part fixe et une part modulable.

Atlas translation: This indemnity comprises a fixed part and a modulable part.

### A43. Décret n° 2015-1087 du 28 août 2015, article 1-1 (the modulable part of the REP+ indemnity is fixed by the recteur)
- Type: decree
- Issuer: Government: décret n° 2015-1087 du 28 août 2015
- Date: version in force from 2021-07-01
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000031113279
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/dec2015-1087_1-1.txt
- Note: Version in force from 2021-07-01. The quote covers both bullet lines.

**Fact:** The modulable part rests on collective professional-commitment objectives set nationally; its amount is fixed at the end of each school year by the recteur d'académie, school by school and establishment by establishment.

> La part modulable est attribuée sur la base d'objectifs collectifs d'engagement professionnel fixés au niveau national. Son montant est déterminé à l'issue de chaque année scolaire : -par école par le recteur d'académie pour chaque agent mentionné à l'article 1er du présent décret ; -par établissement par le recteur d'académie pour chaque agent mentionné à l'article 1er du présent décret.

Atlas translation: The modulable part is attributed on the basis of collective professional-commitment objectives set at national level. Its amount is determined at the end of each school year: by school, by the recteur d'académie, for each agent mentioned in article 1 of this decree; by establishment, by the recteur d'académie, for each agent mentioned in article 1 of this decree.

### A44. Décret n° 2015-1087 du 28 août 2015, article 6 (indemnity for staff in REP schools; who fixes the lists)
- Type: decree
- Issuer: Government: décret n° 2015-1087 du 28 août 2015
- Date: version in force from 2023-01-01
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000031113279
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/dec2015-1087_6.txt
- Note: Version in force from 2023-01-01. The current REP and REP+ lists are not in the LEGI file (see Not found).

**Fact:** Alinéa 1: the indemnity de sujétions goes also to staff in schools and establishments under the REP programme.

> Une indemnité de sujétions est allouée aux personnels enseignants, aux conseillers principaux d'éducation, aux personnels de direction, aux personnels administratifs et techniques, sociaux et de santé et aux psychologues de l'éducation nationale exerçant dans les écoles ou établissements relevant du programme "Réseau d'éducation prioritaire".

Atlas translation: A hardship indemnity is allocated to teaching staff, conseillers principaux d'éducation, management staff, administrative, technical, social and health staff, and psychologists of national education working in schools or establishments under the "Réseau d'éducation prioritaire" programme.

**Fact:** Alinéas 3-4: the list of REP establishments is fixed by arrêté of the education minister; the list of REP schools is fixed by the recteurs d'académie.

> La liste des établissements relevant du programme Réseau d'éducation prioritaire est fixée par arrêté du ministre chargé de l'éducation nationale. La liste des écoles relevant du programme "Réseau d'éducation prioritaire" est arrêtée par les recteurs d'académie.

Atlas translation: The list of establishments under the Réseau d'éducation prioritaire programme is fixed by arrêté of the minister in charge of national education. The list of schools under the "Réseau d'éducation prioritaire" programme is fixed by the recteurs d'académie.

### A45. Arrêté du 28 août 2015 fixant les taux annuels (REP+), article 1 (annual amounts of the REP+ indemnity)
- Type: arrêté
- Issuer: Ministers: arrêté du 28 août 2015 (taux annuels), as amended
- Date: version in force from 2023-01-01
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000031113410
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/arr2015-08-28_1.txt
- Note: Version in force from 2023-01-01. Euros per year. Alinéa 1 of art. 1 of the decree covers teaching and other staff; alinéa 2 covers assistants d'éducation and accompagnants des élèves en situation de handicap.

**Fact:** Alinéa 1: annual fixed part of the REP+ indemnity: 5 114 euros for the staff of alinéa 1 of art. 1 of the decree, 3 263 euros for those of alinéa 2.

> Le taux annuel de la part fixe de l'indemnité prévue à l'article 1er du décret du 28 août 2015 susvisé est fixé à 5 114 € pour les personnels mentionnés au premier alinéa de ce même article et à 3 263 € pour les personnels mentionnés au deuxième alinéa de ce même article.

Atlas translation: The annual rate of the fixed part of the indemnity provided for in article 1 of the decree of 28 August 2015 referred to above is fixed at 5 114 € for the staff mentioned in the first alinéa of the same article and at 3 263 € for the staff mentioned in the second alinéa of the same article.

**Fact:** Alinéa 2: maximum modulable part: 702 euros for the first group and 448 euros for the second.

> Le montant maximal de la part modulable de l'indemnité de sujétions prévue à l'article 1-1 du décret du 28 août 2015 susvisé est fixé à 702 € pour les personnels mentionnés au premier alinéa de l'article 1er du même décret et à 448 € pour les personnels mentionnés au deuxième alinéa de ce même article.

Atlas translation: The maximum amount of the modulable part of the hardship indemnity provided for in article 1-1 of the decree of 28 August 2015 referred to above is fixed at 702 € for the staff mentioned in the first alinéa of article 1 of the same decree and at 448 € for the staff mentioned in the second alinéa of the same article.

### A46. Arrêté du 28 août 2015 fixant les taux annuels (REP), article 2 (annual amounts of the REP indemnity)
- Type: arrêté
- Issuer: Ministers: arrêté du 28 août 2015 (taux annuels), as amended
- Date: version in force from 2023-01-01
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000031113410
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/arr2015-08-28_2.txt
- Note: Version in force from 2023-01-01. Euros per year.

**Fact:** Annual rate of the REP indemnity (art. 6 of the decree): 1 734 euros for the staff of its alinéa 1 and 1 106 euros for those of alinéa 2.

> Le taux annuel de l'indemnité prévue à l'article 6 du décret du 28 août 2015 susvisé est fixé à 1 734 € pour les personnels mentionnés au premier alinéa de ce même article et à 1 106 € pour les personnels mentionnés au deuxième alinéa de ce même article.

Atlas translation: The annual rate of the indemnity provided for in article 6 of the decree of 28 August 2015 referred to above is fixed at 1 734 € for the staff mentioned in the first alinéa of the same article and at 1 106 € for the staff mentioned in the second alinéa of the same article.

### A47. Code général des collectivités territoriales, article L. 1613-1 (amount of the DGF is fixed each year by the finance act)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2026-02-21
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053547226
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L1613-1.txt
- Note: Version in force from 2026-02-21. The article states no school component of the DGF; the Code does not break out a school share (see Not found).

**Fact:** Alinéa 1: the amount of the dotation globale de fonctionnement (DGF) is fixed each year by the finance act.

> Le montant de la dotation globale de fonctionnement est fixé chaque année par la loi de finances.

Atlas translation: The amount of the dotation globale de fonctionnement is fixed each year by the finance act.

**Fact:** Alinéa 5: the amount for 2026.

> En 2026, ce montant est égal à 27 405 973 591 €.

Atlas translation: In 2026, this amount is equal to 27 405 973 591 €.

### A48. Code général des collectivités territoriales, article L. 2334-1 (DGF is instituted for communes and certain groupings)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2026-02-21
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053549312
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L2334-1.txt
- Note: Version in force from 2026-02-21. The text states no purpose tied to schools. The lead 'DGF statement of purpose' is dropped: no such statement in this article.

**Fact:** A dotation globale de fonctionnement is instituted for the communes and certain of their groupings; it has a dotation forfaitaire and a dotation d'aménagement.

> Une dotation globale de fonctionnement est instituée en faveur des communes et de certains de leurs groupements. Elle se compose d'une dotation forfaitaire et d'une dotation d'aménagement.

Atlas translation: A dotation globale de fonctionnement is instituted for the communes and certain of their groupings. It comprises a dotation forfaitaire and a dotation d'aménagement.

### A49. Code général des collectivités territoriales, article L. 2334-26 (special grant (DSI) to communes for housing of instituteurs)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2011-12-30
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000025074143
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L2334-26.txt
- Note: Version in force from 2011-12-30. Reproduced in Code de l'éducation L212-6. The amount for 2026 is in the finance act (art. 134, below).

**Fact:** Alinéa 1: from 1986 the communes receive a special grant, taken from State revenue, for the charges they bear for housing instituteurs.

> A compter de l'exercice 1986, les communes reçoivent une dotation spéciale, prélevée sur les recettes de l'Etat, au titre des charges qu'elles supportent pour le logement des instituteurs.

Atlas translation: From the 1986 financial year, the communes receive a special grant, taken from State revenue, in respect of the charges they bear for the housing of instituteurs.

**Fact:** Alinéa 3: the comité des finances locales distributes it in proportion to the number of instituteurs in public schools housed by each commune or receiving a housing indemnity from it.

> Cette dotation est répartie par le comité des finances locales proportionnellement au nombre des instituteurs, exerçant dans les écoles publiques, qui sont logés par chaque commune ou qui reçoivent d'elle une indemnité de logement.

Atlas translation: This grant is distributed by the comité des finances locales in proportion to the number of instituteurs, working in public schools, who are housed by each commune or who receive a housing indemnity from it.

### A50. Code général des collectivités territoriales, article L. 2334-42 (dotation de soutien à l'investissement local (DSIL): covers school buildings)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2026-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052092282
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L2334-42.txt
- Note: Version in force from 2026-01-01 (NOTA: in force at a date set by decree, no later than 1 January 2026). The lead 'DETR (L2334-32 and after)' is dropped: L2334-32 to L2334-39 contain no mention of schools.

**Fact:** A, 1° to 5°: the DSIL is intended to support projects including, at 5°, the creation, transformation and renovation of school buildings.

> A.-La dotation de soutien à l'investissement local est destinée au soutien de projets de : 1° Rénovation thermique, transition énergétique, développement des énergies renouvelables ; 2° Mise aux normes et de sécurisation des équipements publics ; 3° Développement d'infrastructures en faveur de la mobilité ou de la construction de logements ; 4° Développement du numérique et de la téléphonie mobile ; 5° Création, transformation et rénovation des bâtiments scolaires ;

Atlas translation: A.- The local investment support grant (dotation de soutien à l'investissement local) is intended to support projects of: 1° Thermal renovation, energy transition, development of renewable energy; 2° Bringing public equipment up to standard and making it secure; 3° Development of infrastructure for mobility or the building of housing; 4° Development of digital technology and mobile telephony; 5° Creation, transformation and renovation of school buildings;

**Fact:** C, alinéa 2: the subsidies are awarded by the State's representative in the région.

> Ces subventions sont attribuées par le représentant de l'Etat dans la région ou dans la collectivité régie par l'article 73 de la Constitution.

Atlas translation: These subsidies are awarded by the representative of the State in the région or in the collectivité governed by article 73 of the Constitution.

### A51. Code général des collectivités territoriales, article L. 3334-16 (dotation départementale d'équipement des collèges (DDEC))
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2011-12-30
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000025074128
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L3334-16.txt
- Note: Version in force from 2011-12-30. The 2026 amount of the prélèvement is in the finance act art. 134 (below); the two figures differ (see Conflicts).

**Fact:** Alinéa 1: in 2008 the DDEC amount is fixed at 328 666 225 euros.

> En 2008, le montant de la dotation départementale d'équipement des collèges est fixé à 328 666 225 euros.

Atlas translation: In 2008, the amount of the départemental equipment grant for collèges (dotation départementale d'équipement des collèges) is fixed at 328 666 225 euros.

**Fact:** Alinéa 3: from 2009 the amount allocated to each département is equal to that of 2008.

> A compter de 2009, le montant alloué à chaque département est égal à celui de 2008.

Atlas translation: From 2009, the amount allocated to each département is equal to that of 2008.

**Fact:** Alinéa 5: the grant is entered in each département's budget and used for rebuilding, major repairs and equipment and, if the operations are on the L211-2 list, for extension and construction of collèges.

> La dotation est inscrite au budget de chaque département, qui l'affecte à la reconstruction, aux grosses réparations, à l'équipement et, si ces opérations figurent sur la liste établie en application de l'article L. 211-2 du code de l'éducation, à l'extension et la construction des collèges.

Atlas translation: The grant is entered in the budget of each département, which uses it for the reconstruction, major repairs and equipment and, if these operations appear on the list drawn up under article L. 211-2 of the Code de l'éducation, for the extension and construction of the collèges.

### A52. Code général des collectivités territoriales, article L. 4332-3 (dotation régionale d'équipement scolaire (DRES))
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2015-12-31
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031780493
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L4332-3.txt
- Note: Version in force from 2015-12-31. 2026 amount of the prélèvement: finance act art. 134.

**Fact:** Alinéa 1: in 2008 the DRES amount is fixed at 661 841 207 euros.

> En 2008, le montant de la dotation régionale d'équipement scolaire est fixé à 661 841 207 euros.

Atlas translation: In 2008, the amount of the regional school equipment grant (dotation régionale d'équipement scolaire) is fixed at 661 841 207 euros.

**Fact:** Alinéa 3: from 2009 each région's allocation equals its 2008 one.

> A compter de 2009, le montant alloué à chaque région est égal à celui de 2008.

Atlas translation: From 2009, the amount allocated to each région is equal to that of 2008.

**Fact:** Last alinéa: entered in each région's budget; used for rebuilding, major repairs, equipment and, if on the L211-2 list, extension and construction of lycées and other listed establishments.

> La dotation est inscrite au budget de chaque région, qui l'affecte à la reconstruction, aux grosses réparations, à l'équipement et, si ces opérations figurent sur la liste établie en application de l'article L. 211-2 du code de l'éducation, à l'extension et à la construction des lycées, des établissements d'éducation spéciale, des écoles de formation maritime et aquacole et des établissements d'enseignement agricole visés à l'article L. 811-8 du code rural et de la pêche maritime.

Atlas translation: The grant is entered in the budget of each région, which uses it for the reconstruction, major repairs and equipment and, if these operations appear on the list drawn up under article L. 211-2 of the Code de l'éducation, for the extension and construction of the lycées, the special education establishments, the maritime and aquaculture training schools and the agricultural teaching establishments mentioned in article L. 811-8 of the rural and maritime fishing code.

### A53. Code général des collectivités territoriales, article L. 1614-1 (transfers of competence carry equivalent resources)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2011-12-30
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000025074146
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L1614-1.txt
- Note: Version in force from 2011-12-30.

**Fact:** Alinéa 1: any net increase of charges from transfers of competence between the State and the collectivités comes with transfer of the necessary resources, equivalent to the State's spending at the date of transfer, evolving like the DGF; full compensation.

> Tout accroissement net de charges résultant des transferts de compétences effectués entre l'Etat et les collectivités territoriales est accompagné du transfert concomitant par l'Etat aux collectivités territoriales ou à leurs groupements des ressources nécessaires à l'exercice normal de ces compétences. Ces ressources sont équivalentes aux dépenses effectuées, à la date du transfert, par l'Etat au titre des compétences transférées et évoluent chaque année, dès la première année, comme la dotation globale de fonctionnement. Elles assurent la compensation intégrale des charges transférées.

Atlas translation: Any net increase in charges resulting from transfers of competences carried out between the State and the collectivités territoriales is accompanied by the concomitant transfer by the State to the collectivités territoriales or to their groupings of the resources necessary for the normal exercise of these competences. These resources are equivalent to the expenditure incurred, at the date of the transfer, by the State for the transferred competences and evolve each year, from the first year, like the dotation globale de fonctionnement. They ensure the full compensation of the transferred charges.

**Fact:** Alinéa 2: the DGD and the credits of 1° and 2° of L4332-1 do not evolve from 2009.

> La dotation générale de décentralisation mentionnée à l'article L. 1614-4 et les crédits prévus aux 1° et 2° de l'article L. 4332-1 n'évoluent pas à compter de 2009.

Atlas translation: The dotation générale de décentralisation mentioned in article L. 1614-4 and the credits provided for in 1° and 2° of article L. 4332-1 do not evolve from 2009.

### A54. Code général des collectivités territoriales, article L. 1614-4 (transferred charges are compensated by State taxes and the DGD)
- Type: statute (code)
- Issuer: Code général des collectivités territoriales
- Date: version in force from 2015-12-31
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031780525
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/cgct_L1614-4.txt
- Note: Version in force from 2015-12-31.

**Fact:** Alinéa 1: the charges of L1614-1 are compensated by transfer of State taxes, by the resources of the Fonds de compensation de la fiscalité transférée and, for the balance, by a dotation générale de décentralisation (DGD).

> Les charges visées à l'article L. 1614-1 sont compensées par le transfert d'impôts d'Etat, par les ressources du Fonds de compensation de la fiscalité transférée et, pour le solde, par l'attribution d'une dotation générale de décentralisation.

Atlas translation: The charges referred to in article L. 1614-1 are compensated by the transfer of State taxes, by the resources of the Fund for compensation of transferred taxation and, for the balance, by the allocation of a dotation générale de décentralisation.

### A55. Loi n° 2019-791 du 26 juillet 2019, article 17 (State compensates communes for the cost of compulsory instruction from age three)
- Type: statute (session law)
- Issuer: Parliament: loi n° 2019-791 du 26 juillet 2019 pour une école de la confiance
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000038829065
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi2019-791_17.txt
- Note: Version in force from 2019-09-02. Art. 11 (which lowered the age; modifying article) is not preserved in LEGI body text, and decree 2019-1555 is not in the LEGI file: see Not found. Compulsory age three itself: L131-1 (A-entry above).

**Fact:** Alinéa 1: the State attributes to each commune, on a lasting basis, resources matching the increase in compulsory expenses it bore (L212-4, L212-5, L442-5) in 2019-2020 compared with 2018-2019, within the part directly resulting from lowering the compulsory age to three.

> L'Etat attribue de manière pérenne à chaque commune les ressources correspondant à l'augmentation des dépenses obligatoires qu'elle a prises en charge en application des articles L. 212-4, L. 212-5 et L. 442-5 du code de l'éducation au titre de l'année scolaire 2019-2020 par rapport à l'année scolaire 2018-2019 dans la limite de la part d'augmentation résultant directement de l'abaissement à trois ans de l'âge de l'instruction obligatoire.

Atlas translation: The State attributes on a lasting basis to each commune the resources corresponding to the increase in the compulsory expenses it bore under articles L. 212-4, L. 212-5 and L. 442-5 of the Code de l'éducation for the 2019-2020 school year compared with the 2018-2019 school year, within the limit of the part of the increase resulting directly from the lowering to three years of the age of compulsory instruction.

**Fact:** Alinéa 2: a commune may ask for these resources to be reassessed for 2020-2021 and 2021-2022.

> La réévaluation de ces ressources peut être demandée par une commune au titre des années scolaires 2020-2021 et 2021-2022.

Atlas translation: The reassessment of these resources may be requested by a commune for the school years 2020-2021 and 2021-2022.

**Fact:** Alinéa 3: a Conseil d'Etat decree fixes the arrangements.

> Un décret en Conseil d'Etat fixe les modalités d'application du présent article.

Atlas translation: A decree in the Conseil d'Etat fixes the arrangements for applying this article.

### A56. Loi n° 2026-103 du 19 février 2026 de finances pour 2026, article 134 (levies on State revenue for local authorities in 2026 (DGF, DSI, DDEC, DRES))
- Type: finance act
- Issuer: Parliament: LOI n° 2026-103 du 19 février 2026 de finances pour 2026
- Date: version in force from 2026-02-21
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000053508155
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/fin2026_134.txt
- Note: Version in force from 2026-02-21. The finance act's table does not break out a school component of the DGF. Euros.

**Fact:** Alinéa I: for 2026 the levies on State revenue for the collectivités are estimated at 45 117 651 404 euros at current scope.

> I. - Pour 2026, les prélèvements opérés sur les recettes de l'Etat au profit des collectivités territoriales sont évalués à 45 117 651 404 €, à périmètre courant, et se répartissent comme suit :

Atlas translation: I. - For 2026, the levies made on State revenue for the benefit of the collectivités territoriales are estimated at 45 117 651 404 €, at current scope, and are distributed as follows:

**Fact:** Table: the levy for the DGF in 2026.

> Prélèvement sur les recettes de l'Etat au titre de la dotation globale de fonctionnement | 27 405 973 591

Atlas translation: Levy on State revenue for the dotation globale de fonctionnement | 27 405 973 591

**Fact:** Table: the levy for the dotation spéciale pour le logement des instituteurs in 2026.

> Prélèvement sur les recettes de l'Etat au titre de la dotation spéciale pour le logement des instituteurs | 3 575 438

Atlas translation: Levy on State revenue for the special grant for the housing of instituteurs | 3 575 438

**Fact:** Table: the levies for the DDEC, the DRES and the dotation globale de construction et d'équipement scolaire in 2026.

> Dotation départementale d'équipement des collèges | 326 317 000 | Dotation régionale d'équipement scolaire | 661 186 000 | Dotation globale de construction et d'équipement scolaire | 2 686 000

Atlas translation: Départemental equipment grant for collèges | 326 317 000 | Regional school equipment grant | 661 186 000 | Overall grant for school construction and equipment (dotation globale de construction et d'équipement scolaire) | 2 686 000

### A57. Loi n° 2026-103 du 19 février 2026 de finances pour 2026, article 148 (opening of AE and CP for the general budget, by mission in état B)
- Type: finance act
- Issuer: Parliament: LOI n° 2026-103 du 19 février 2026 de finances pour 2026
- Date: version in force from 2026-02-21
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000053508155
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/fin2026_148.txt
- Note: Version in force from 2026-02-21. AE = autorisations d'engagement; CP = crédits de paiement.

**Fact:** Article 148: the finance act opens appropriations for 2026 for the general budget, distributed by mission as in état B.

> Il est ouvert aux ministres, pour 2026, au titre du budget général, des autorisations d'engagement et des crédits de paiement s'élevant respectivement aux montants de 620 249 232 626 € et de 593 890 071 649 €, conformément à la répartition par mission donnée à l'état B annexé à la présente loi.

Atlas translation: Appropriations are opened to the ministers, for 2026, under the general budget: commitment authorisations and payment appropriations amounting respectively to 620 249 232 626 € and 593 890 071 649 €, in accordance with the distribution by mission given in état B annexed to this act.

### A58. Loi n° 2026-103 du 19 février 2026 de finances pour 2026, états législatifs annexés (état B: mission Enseignement scolaire; état G: objectifs) (mission Enseignement scolaire AE/CP by programme (état B); objectives and indicators on priority education (état G))
- Type: finance act
- Issuer: Parliament: LOI n° 2026-103 du 19 février 2026 de finances pour 2026
- Date: version in force from 2026-02-21
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000053508155
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/fin2026_annexes.txt
- Note: Annexes of the act, one LEGI record (version in force from 2026-02-21). Column headings 'Autorisations d'engagement | Crédits de paiement' sit before the mission list; the state tables are in LEGI, so the JORF open data was not needed. The file is the full annex (about 214 000 characters); only the Enseignement scolaire parts are quoted. Programme numbers (139, 140, 141, 214, 230, 143) appear only in état G; état B gives names. Some other articles of the act (for example art. 160) carry the file's note that their provisions were declared not in conformity with the Constitution by decision n° 2026-901 DC of 19 February 2026; no such note appears on these annexes or on arts. 134, 148 and 153.

**Fact:** État B (article 148): mission Enseignement scolaire, total of autorisations d'engagement then crédits de paiement, in euros.

> Enseignement scolaire | 89 600 182 989 | 89 621 003 132 |

Atlas translation: School education (mission Enseignement scolaire) | 89 600 182 989 | 89 621 003 132 |

**Fact:** État B: the programmes of the mission, AE then CP in euros, with 'dont titre 2' (personnel spending) beneath each.

> Enseignement scolaire public du premier degré | 27 909 698 125 | 27 912 141 280 | Dont titre 2 | 27 854 974 129 | 27 854 974 129 | Enseignement scolaire public du second degré | 40 001 674 964 | 40 001 618 399 | Dont titre 2 | 39 646 484 228 | 39 646 484 228 | Vie de l'élève | 8 056 791 414 | 8 060 719 293 | Dont titre 2 | 5 631 528 394 | 5 631 528 394 | Enseignement privé du premier et du second degrés | 8 870 663 738 | 8 870 628 702 | Dont titre 2 | 7 974 120 679 | 7 974 120 679 | Soutien de la politique de l'éducation nationale | 3 012 678 543 | 3 045 962 854 | Dont titre 2 | 2 199 743 616 | 2 199 743 616 | Enseignement technique agricole | 1 748 676 205 | 1 729 932 604 | Dont titre 2 | 1 149 864 516 | 1 149 864 516 |

Atlas translation: Public school education in the premier degré | 27 909 698 125 | 27 912 141 280 | of which title 2 | 27 854 974 129 | 27 854 974 129 | Public school education in the second degré | 40 001 674 964 | 40 001 618 399 | of which title 2 | 39 646 484 228 | 39 646 484 228 | Pupil life (Vie de l'élève) | 8 056 791 414 | 8 060 719 293 | of which title 2 | 5 631 528 394 | 5 631 528 394 | Private education in the premier and second degrés | 8 870 663 738 | 8 870 628 702 | of which title 2 | 7 974 120 679 | 7 974 120 679 | Support for the education ministry's policy (Soutien de la politique de l'éducation nationale) | 3 012 678 543 | 3 045 962 854 | of which title 2 | 2 199 743 616 | 2 199 743 616 | Agricultural technical education | 1 748 676 205 | 1 729 932 604 | of which title 2 | 1 149 864 516 | 1 149 864 516 |

**Fact:** État G (article 151), programme 140 (public school education, premier degré): objective 'promote a balanced layout of the educational territory by optimising the means allocated', with an indicator on the gap in primary supervision rates between priority education (EP) and non-EP.

> Promouvoir un aménagement équilibré du territoire éducatif en optimisant les moyens alloués Écarts de taux d'encadrement à l'école primaire entre éducation prioritaire (EP) et hors EP et proportion d'enseignants avec 5 ans et plus d'ancienneté en EP

Atlas translation: Promote a balanced layout of the educational territory by optimising the means allocated. Gaps in supervision rates in primary school between priority education (EP) and non-EP, and proportion of teachers with five years or more of seniority in EP

**Fact:** État G (article 151), programme 141 (public school education, second degré): same objective, with an indicator on the gap in supervision rates in collèges between priority education and non-EP.

> Promouvoir un aménagement équilibré du territoire éducatif en optimisant les moyens alloués Écart de taux d'encadrement au collège entre éducation prioritaire (EP) et hors EP et proportion des enseignants avec 5 ans d'ancienneté et plus en EP

Atlas translation: Promote a balanced layout of the educational territory by optimising the means allocated. Gap in supervision rate in collège between priority education (EP) and non-EP and proportion of teachers with five years of seniority or more in EP

### A59. Loi n° 2026-103 du 19 février 2026 de finances pour 2026, article 153 (ceiling on State job authorisations (plafond d'emplois) by ministry, 2026)
- Type: finance act
- Issuer: Parliament: LOI n° 2026-103 du 19 février 2026 de finances pour 2026
- Date: version in force from 2026-02-21
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000053508155
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/fin2026_153.txt
- Note: Version in force from 2026-02-21. The act gives a ceiling by ministry, not by programme; whether the Éducation nationale line includes the teachers paid for private schools under contract: the act does not say.

**Fact:** Alinéa 1: the 2026 ceiling of State job authorisations, in full-time equivalents worked (ETPT), is distributed as follows.

> Le plafond des autorisations d'emplois de l'Etat, pour 2026, exprimé en équivalents temps plein travaillé, est réparti comme suit :

Atlas translation: The ceiling of the State's job authorisations, for 2026, expressed in full-time equivalents worked, is distributed as follows:

**Fact:** Table: ceiling for the ministry Éducation nationale, 1 085 258.

> Éducation nationale | 1 085 258

Atlas translation: National education (Éducation nationale) | 1 085 258

### A60. Code de l'éducation, article L. 442-1 (private schools under contract: State control of the contracted teaching; open to all)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006525003
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-1.txt

**Fact:** In private establishments that have signed a contract, the teaching under contract is under State control; the establishment keeps its caractère propre but gives that teaching with full respect for freedom of conscience; all children have access.

> Dans les établissements privés qui ont passé un des contrats prévus aux articles L. 442-5 et L. 442-12, l'enseignement placé sous le régime du contrat est soumis au contrôle de l'Etat. L'établissement, tout en conservant son caractère propre, doit donner cet enseignement dans le respect total de la liberté de conscience. Tous les enfants sans distinction d'origine, d'opinion ou de croyances, y ont accès.

Atlas translation: In private establishments that have entered into one of the contracts provided for in articles L. 442-5 and L. 442-12, the teaching placed under the contract is subject to State control. The establishment, while keeping its distinctive character (caractère propre), must give this teaching with full respect for freedom of conscience. All children, without distinction of origin, opinion or belief, have access to it.

### A61. Code de l'éducation, article L. 442-5 (contrat d'association: State-paid teachers; operating costs of contracted classes borne as for public classes)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2021-08-26
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043982740
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-5.txt
- Note: Version in force from 2021-08-26. The first quote stops at 'un besoin scolaire reconnu'; the sentence goes on 'qui doit être apprécié en fonction des principes énoncés aux articles L. 141-2, L. 151-1 et L. 442-1'.

**Fact:** Alinéa 1: private establishments of the premier and second degré may ask to conclude with the State a contrat d'association with public education if they meet a recognised school need.

> Les établissements d'enseignement privés du premier et du second degré peuvent demander à passer avec l'Etat un contrat d'association à l'enseignement public, s'ils répondent à un besoin scolaire reconnu

Atlas translation: Private teaching establishments of the premier and second degré may ask to conclude with the State a contract of association with public education (contrat d'association), if they meet a recognised school need

**Fact:** Alinéa 2: in contracted classes teaching follows the rules and programmes of public education and is entrusted to teachers of public education or teachers bound to the State by contract.

> Dans les classes faisant l'objet du contrat, l'enseignement est dispensé selon les règles et programmes de l'enseignement public. Il est confié, en accord avec la direction de l'établissement, soit à des maîtres de l'enseignement public, soit à des maîtres liés à l'Etat par contrat.

Atlas translation: In the classes covered by the contract, teaching is given according to the rules and programmes of public education. It is entrusted, in agreement with the management of the establishment, either to teachers of public education or to teachers bound to the State by contract.

**Fact:** Alinéa 4: the operating expenses of contracted classes are borne under the same conditions as those of the corresponding public classes.

> Les dépenses de fonctionnement des classes sous contrat sont prises en charge dans les mêmes conditions que celles des classes correspondantes de l'enseignement public.

Atlas translation: The operating expenses of the classes under contract are borne under the same conditions as those of the corresponding classes of public education.

### A62. Code de l'éducation, article L. 442-5-1 (commune of residence must contribute for a pupil in a private premier-degré school under contract if it would have owed for a public school)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2021-05-24
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043530098
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-5-1.txt
- Note: Version in force from 2021-05-24.

**Fact:** Alinéa 1: the commune of residence's contribution for a pupil in a private premier-degré school under contrat d'association in another commune is a compulsory expense when it would also have been due had the pupil attended one of the host commune's public schools.

> La contribution de la commune de résidence pour un élève scolarisé dans une autre commune dans une classe d'un établissement privé du premier degré sous contrat d'association constitue une dépense obligatoire lorsque cette contribution aurait également été due si cet élève avait été scolarisé dans une des écoles publiques de la commune d'accueil.

Atlas translation: The contribution of the commune of residence for a pupil schooled in another commune in a class of a private establishment of the premier degré under contrat d'association is a compulsory expense when this contribution would also have been due if this pupil had been schooled in one of the public schools of the host commune.

**Fact:** Last alinéa: the calculation takes account of the commune's resources, its pupils in the host commune and the average cost per pupil of the host commune's public schools' operating expenses, without exceeding what the pupil would have cost the commune in its own public school.

> Pour le calcul de la contribution de la commune de résidence, il est tenu compte des ressources de cette commune, du nombre d'élèves de cette commune scolarisés dans la commune d'accueil et du coût moyen par élève calculé sur la base des dépenses de fonctionnement de l'ensemble des écoles publiques de la commune d'accueil, sans que le montant de la contribution par élève puisse être supérieur au coût qu'aurait représenté pour la commune de résidence l'élève s'il avait été scolarisé dans une de ses écoles publiques.

Atlas translation: For the calculation of the contribution of the commune of residence, account is taken of the resources of this commune, of the number of pupils of this commune schooled in the host commune and of the average cost per pupil calculated on the basis of the operating expenses of all the public schools of the host commune, without the amount of the contribution per pupil being able to exceed the cost that the pupil would have represented for the commune of residence had he been schooled in one of its public schools.

### A63. Code de l'éducation, article L. 442-5-1 (Carle law, original text: contribution for a pupil in a private élémentaire class)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2009-10-30 to 2019-07-29 (state in the file: MODIFIE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000021210642
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-5-1_2009.txt
- Note: This is the earliest version of L442-5-1 in the file (2009-10-30). The text of the loi n° 2009-1312 (Carle law) itself is only a modifying article, 'A créé ... L442-5-1', so this Code version is the Atlas's stand-in for what that law added. Only 'classe élémentaire' is covered here; the current version covers any class of a premier-degré school.

**Fact:** Alinéa 1 (original wording, in force 2009-10-30 to 2019-07-29): the contribution of the commune of residence for a pupil schooled in another commune in an élémentaire class of a private premier-degré establishment under contrat d'association is a compulsory expense when it would also have been due for a public school of the host commune.

> La contribution de la commune de résidence pour un élève scolarisé dans une autre commune dans une classe élémentaire d'un établissement privé du premier degré sous contrat d'association constitue une dépense obligatoire lorsque cette contribution aurait également été due si cet élève avait été scolarisé dans une des écoles publiques de la commune d'accueil.

Atlas translation: The contribution of the commune of residence for a pupil schooled in another commune in an elementary class of a private establishment of the premier degré under contrat d'association is a compulsory expense when this contribution would also have been due if this pupil had been schooled in one of the public schools of the host commune.

### A64. Code de l'éducation, article L. 442-5-2 (disputes on the compulsory contribution are settled by the State's representative in the département)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2019-09-02
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038901893
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-5-2.txt
- Note: Version in force from 2019-09-02.

**Fact:** When compulsory, the contribution to the operating expenses of maternelle and élémentaire classes under contrat d'association is, in case of dispute, fixed by the State's representative in the département, who rules within three months.

> Lorsqu'elle est obligatoire, la contribution aux dépenses de fonctionnement des classes maternelles et élémentaires sous contrat d'association des établissements d'enseignement privés est, en cas de litige, fixée par le représentant de l'Etat dans le département qui statue dans un délai de trois mois à compter de la date à laquelle il a été saisi par la plus diligente des parties.

Atlas translation: When it is compulsory, the contribution to the operating expenses of the nursery and elementary classes under contrat d'association of the private teaching establishments is, in case of dispute, fixed by the representative of the State in the département, who rules within a period of three months from the date on which the matter was referred to him by the most diligent of the parties.

### A65. Code de l'éducation, article L. 442-8 (the contrat d'association gives the commune a seat on the body that deliberates on the budget of contracted classes)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006525013
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-8.txt

**Fact:** The contrat d'association provides for a representative to attend the meetings of the establishment's body that deliberates on the budget of the contracted classes: for écoles, of the commune of the seat and of each commune where at least 10 % of pupils live and which contributes; for second-degré establishments, of the competent collectivité.

> Le contrat d'association prévoit la participation aux réunions de l'organe de l'établissement compétent pour délibérer sur le budget des classes sous contrat : 1° En ce qui concerne les classes des écoles, d'un représentant de la commune siège de l'établissement et de chacune des communes où résident au moins 10 % des élèves et qui contribue aux dépenses de fonctionnement des classes fréquentées ; 2° En ce qui concerne les classes des établissements du second degré, d'un représentant de la collectivité compétente.

Atlas translation: The contrat d'association provides for the participation in the meetings of the body of the establishment competent to deliberate on the budget of the classes under contract: 1° As regards the classes of the schools, of a representative of the commune where the establishment has its seat and of each of the communes where at least 10 % of the pupils live and which contributes to the operating expenses of the classes attended; 2° As regards the classes of second-degré establishments, of a representative of the competent collectivité.

### A66. Code de l'éducation, article L. 442-9 (second-degré classes under contrat d'association: State and département/région contributions per pupil)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2013-07-10
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027682660
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-9.txt
- Note: Version in force from 2013-07-10. The quote for alinéa 2 is only its last sentence; the earlier sentences of the alinéa are in the file.

**Fact:** Alinéa 1: operating expenses of second-degré classes under contrat d'association are borne through per-pupil lump-sum contributions calculated by the same criteria as for corresponding public classes.

> Les dépenses de fonctionnement des classes sous contrat d'association des établissements d'enseignement privés du second degré sont prises en charge sous la forme de contributions forfaitaires versées par élève et par an et calculées selon les mêmes critères que pour les classes correspondantes de l'enseignement public.

Atlas translation: The operating expenses of the classes under contrat d'association of private second-degré teaching establishments are borne in the form of lump-sum contributions paid per pupil and per year and calculated according to the same criteria as for the corresponding classes of public education.

**Fact:** Alinéa 2: the State's contribution is calculated by reference to the pay of non-teaching staff of the externat borne by the State; its overall amount is determined each year in the finance act.

> Le montant global de cette contribution est déterminé annuellement dans la loi de finances.

Atlas translation: The overall amount of this contribution is determined each year in the finance act.

**Fact:** Alinéa 3: the départements (collèges), régions (lycées) and, in Corsica, the collectivité territoriale each pay two contributions, compensated under the CGCT articles L1614-1, L1614-3 and L1614-4.

> Les départements pour les classes des collèges, les régions pour les classes des lycées et, en Corse, la collectivité territoriale pour les classes des collèges et des lycées versent chacun deux contributions.

Atlas translation: The départements for the classes of the collèges, the régions for the classes of the lycées and, in Corsica, the collectivité territoriale for the classes of the collèges and the lycées each pay two contributions.

**Fact:** Alinéa 3 end: the contributions are compensated under articles L1614-1, L1614-3 and L1614-4 CGCT.

> Elles font l'objet d'une compensation dans les conditions prévues par les articles L. 1614-1, L. 1614-3 et L. 1614-4 du code général des collectivités territoriales.

Atlas translation: They are the subject of a compensation under the conditions provided for by articles L. 1614-1, L. 1614-3 and L. 1614-4 of the general code of local authorities.

### A67. Code de l'éducation, article L. 442-12 (contrat simple: State pays the agreed teachers' salaries; communes may contribute under a decree)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2021-08-26
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043982733
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-12.txt
- Note: Version in force from 2021-08-26.

**Fact:** Alinéa 1: private premier-degré establishments may conclude a contrat simple under which approved teachers (maîtres agréés) receive their pay from the State.

> Les établissements d'enseignement privés du premier degré peuvent passer avec l'Etat un contrat simple suivant lequel les maîtres agréés reçoivent de l'Etat leur rémunération qui est déterminée compte tenu notamment de leurs diplômes et des rémunérations en vigueur dans l'enseignement public.

Atlas translation: Private teaching establishments of the premier degré may conclude with the State a simple contract (contrat simple) under which the approved teachers receive their pay from the State, determined taking into account in particular their diplomas and the pay in force in public education.

**Fact:** Alinéa 4: the communes may take part, under conditions fixed by decree, in the expenses of private establishments with a contrat simple.

> Les communes peuvent participer dans les conditions qui sont déterminées par décret aux dépenses des établissements privés qui bénéficient d'un contrat simple.

Atlas translation: The communes may take part, under the conditions determined by decree, in the expenses of the private establishments which benefit from a contrat simple.

### A68. Code de l'éducation, article L. 442-14 (the finance act sets each year the credits for pay of teachers in contract classes)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006525023
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L442-14.txt

**Fact:** The amount of credits for the pay of the teaching staff of classes under contract is determined each year by the finance act, fixed by reference to pupil numbers and types of training in public establishments and contracted classes; no new contract may be concluded beyond the credits.

> Le montant des crédits affectés à la rémunération des personnels enseignants des classes, faisant l'objet d'un des contrats prévus aux articles L. 442-5 et L. 442-12, au titre de leurs tâches d'enseignement, est déterminé chaque année par la loi de finances. Il est fixé en fonction des effectifs d'élèves accueillis et des types de formation dispensés dans les établissements d'enseignement publics et dans les classes sous contrat des établissements d'enseignement privés, et compte tenu des contraintes spécifiques auxquelles sont soumis les établissements d'enseignement publics du fait de conditions démographiques, sociales ou linguistiques particulières. Aucun nouveau contrat ne peut être conclu que dans la limite des crédits mentionnés au présent article.

Atlas translation: The amount of the credits allocated to the pay of the teaching staff of the classes covered by one of the contracts provided for in articles L. 442-5 and L. 442-12, in respect of their teaching tasks, is determined each year by the finance act. It is fixed according to the numbers of pupils received and the types of training given in the public teaching establishments and in the classes under contract of the private teaching establishments, and taking into account the specific constraints to which the public teaching establishments are subject because of particular demographic, social or linguistic conditions. No new contract may be concluded except within the limit of the credits mentioned in this article.

### A69. Code de l'éducation, article L. 151-4 (private general second-degré establishments: local and State subsidy capped at one tenth of annual expenses)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2000-06-22
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006524461
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L151-4.txt
- Note: Version in force from 2000-06-22. The lead names it 'Falloux' in the brief; the file does not say so, so the label is not used here.

**Fact:** Private general second-degré establishments may obtain from communes, départements, régions or the State premises and a subsidy not exceeding one tenth of the establishment's annual expenses; the conseil académique de l'éducation nationale gives its prior opinion.

> Les établissements d'enseignement général du second degré privés peuvent obtenir des communes, des départements, des régions ou de l'Etat des locaux et une subvention, sans que cette subvention puisse excéder le dixième des dépenses annuelles de l'établissement. Le conseil académique de l'éducation nationale donne son avis préalable sur l'opportunité de ces subventions.

Atlas translation: Private general-education establishments of the second degré may obtain from the communes, the départements, the régions or the State premises and a subsidy, without this subsidy being able to exceed one tenth of the establishment's annual expenses. The conseil académique de l'éducation nationale gives its prior opinion on the advisability of these subsidies.

### A70. Code de l'éducation, article L. 914-1 (teachers under contract: same general service rules and training funded by the State as public teachers)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2019-08-23
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038952153
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L914-1.txt
- Note: Version in force from 2019-08-23. The closing words of the second quote ('des maîtres de l'enseignement public') end the sentence in the file.

**Fact:** Alinéa 1: the general rules on service conditions of tenured public-school teachers also apply to teachers of equal qualification authorised by approval (agrément) or contract in private establishments bound to the State by contract.

> Les règles générales qui déterminent les conditions de service et de cessation d'activité des maîtres titulaires de l'enseignement public, ainsi que les mesures sociales et les possibilités de formation dont ils bénéficient, sont applicables également et simultanément aux maîtres justifiant du même niveau de qualification, habilités par agrément ou par contrat à exercer leur fonction dans des établissements d'enseignement privés liés à l'Etat par contrat.

Atlas translation: The general rules which determine the conditions of service and of cessation of activity of tenured teachers of public education, as well as the social measures and training possibilities from which they benefit, apply also and simultaneously to teachers justifying the same level of qualification, authorised by approval or by contract to carry out their function in private teaching establishments bound to the State by contract.

**Fact:** Alinéa 5: the charges of the initial and continuing training of these teachers are financed by the State at the same levels and within the same limits as for public teachers.

> Les charges afférentes à la formation initiale et continue des maîtres susvisés sont financées par l'Etat aux mêmes niveaux et dans les mêmes limites que ceux qui sont retenus pour la formation initiale et continue des maîtres de l'enseignement public.

Atlas translation: The charges relating to the initial and continuing training of the above-mentioned teachers are financed by the State at the same levels and within the same limits as those retained for the initial and continuing training of the teachers of public education.

### A71. Code de l'éducation, article R. 442-44 (communes of residence must bear operating costs of contracted élémentaire and préélémentaire classes as for public classes)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2020-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041405215
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R442-44.txt
- Note: Version in force from 2020-01-01.

**Fact:** Alinéa 1: for élémentaires and préélémentaires, communes of residence must bear, for pupils living on their territory and under the same conditions as for the corresponding public classes, the operating expenses of contracted classes, except for the teaching staff paid directly by the State.

> En ce qui concerne les classes élémentaires et préélémentaires, les communes de résidence sont tenues de prendre en charge, pour les élèves domiciliés sur leur territoire et dans les mêmes conditions que pour les classes correspondantes de l'enseignement public, les dépenses de fonctionnement des classes sous contrat, sous réserve des charges afférentes aux personnels enseignants rémunérés directement par l'Etat.

Atlas translation: As regards the elementary and pre-elementary classes, the communes of residence are required to bear, for the pupils domiciled on their territory and under the same conditions as for the corresponding classes of public education, the operating expenses of the classes under contract, subject to the charges relating to the teaching staff paid directly by the State.

### A72. Code de l'éducation, article R. 442-45 (départements and régions bear the externat operating costs of contracted classes in private collèges and lycées)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2018-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036502485
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R442-45.txt
- Note: Version in force from 2018-01-01. The second sentence (alinéa 2) is quoted in full from 'Les départements' to the end; the first alinéa is not quoted.

**Fact:** Alinéa 2: the départements (collèges), régions (lycées) and, in Corsica, the collectivité de Corse bear, for private establishments, the operating expenses (equipment) of the externat, calculated as in L442-9.

> Les départements, pour les classes sous contrat des collèges, les régions, pour les classes sous contrat des lycées, et la collectivité de Corse, pour les classes sous contrat des collèges et lycées de Corse, assument, en ce qui concerne les établissements privés, les dépenses de fonctionnement (matériel) afférentes à l'externat, calculées dans les conditions prévues à l'article L. 442-9.

Atlas translation: The départements, for the classes under contract of the collèges, the régions, for the classes under contract of the lycées, and the collectivité de Corse, for the classes under contract of the collèges and lycées of Corsica, bear, as regards private establishments, the operating expenses (equipment) relating to the externat, calculated under the conditions provided for in article L. 442-9.

### A73. Code de l'éducation, article R. 442-47 (advantages granted to contracted classes cannot exceed in proportion those granted to public classes)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2008-03-19
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018379824
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_R442-47.txt
- Note: Version in force from 2008-03-19.

**Fact:** In no case may the advantages granted by public bodies for the operation of contracted classes be proportionally greater than those granted by the same collectivités in the same field to the corresponding public-establishment classes of the same territorial area.

> En aucun cas, les avantages consentis par les collectivités publiques pour le fonctionnement des classes sous contrat d'association ne peuvent être proportionnellement supérieurs à ceux consentis par les mêmes collectivités et dans le même domaine aux classes des établissements d'enseignement public correspondants du même ressort territorial.

Atlas translation: In no case may the advantages granted by public authorities for the operation of classes under contrat d'association be proportionally greater than those granted by the same authorities and in the same field to the classes of the corresponding public teaching establishments of the same territorial jurisdiction.

### A74. Loi du 30 octobre 1886 (Goblet), article 11 (every commune must have a public primary school)
- Type: statute (session law)
- Issuer: Parliament: loi du 30 octobre 1886 sur l'organisation de l'enseignement primaire
- Date: version in force from 1886-10-31 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000501737
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1886_11.txt
- Note: Earliest version in the file; repealed 2000-06-22 (replaced by the Code de l'éducation). The text is quoted as LEGI prints it (the source reads 'au mois', a misprint for 'au moins'), not from the Journal officiel of 1886.

**Fact:** Alinéa 1, first sentence: every commune must have at least one public primary school (the text reads 'au mois').

> Toute commune doit être pourvue au mois d'une école primaire publique.

Atlas translation: Every commune must be provided with at least one public primary school.

### A75. Loi du 30 octobre 1886 (Goblet), article 12 (communes concerned share the cost of construction and upkeep; the préfet decides on disagreement)
- Type: statute (session law)
- Issuer: Parliament: loi du 30 octobre 1886 sur l'organisation de l'enseignement primaire
- Date: version in force from 1886-10-31 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000501737
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1886_12.txt
- Note: Earliest version in the file (from 1886-10-31); repealed 2000-06-22. The 'preceding article' is art. 11 (a commune or hamlet school, or an intercommunal school).

**Fact:** Alinéa 2: in the cases of this article and the preceding, the communes concerned contribute to the construction and upkeep costs in proportions fixed by the municipal councils and, failing agreement, by the préfet after the opinion of the conseil départemental.

> Dans le cas du présent article comme dans le cas de l'article précédent, les communes intéressées contribuent aux frais de construction et d'entretien de ces écoles dans les proportions déterminées par les conseils municipaux, et, en cas de désaccord, par le préfet, après avis du conseil départemental.

Atlas translation: In the case of this article as in the case of the preceding article, the communes concerned contribute to the costs of construction and upkeep of these schools in the proportions determined by the municipal councils, and, in case of disagreement, by the préfet, after the opinion of the conseil départemental.

### A76. Loi du 30 octobre 1886, article 14 (version 1990-07-11) (establishment of public primary schools is a compulsory expense for communes)
- Type: statute (session law)
- Issuer: Parliament: loi du 30 octobre 1886 sur l'organisation de l'enseignement primaire
- Date: version in force from 1990-07-11 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000501737
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1886_14.txt
- Note: The earliest version of article 14 in the LEGI file is dated 1990-07-11, not 1886 (the original 1886 wording is not in the file). Repealed 2000-06-22.

**Fact:** Alinéa 1: the establishment of public primary schools created under arts. 11, 12 and 13 is a compulsory expense for the communes.

> L'établissement des écoles primaires élémentaires publiques créées par application des articles 11, 12 et 13 de la présente loi est une dépense obligatoire pour les communes.

Atlas translation: The establishment of the public elementary primary schools created by application of articles 11, 12 and 13 of this law is a compulsory expense for the communes.

### A77. Loi n° 59-1557 du 31 décembre 1959 (Debré), article 1 (the State proclaims freedom of teaching; contract classes under State control)
- Type: statute (session law)
- Issuer: Parliament: loi n° 59-1557 du 31 décembre 1959 (loi Debré)
- Date: version in force from 1960-01-03 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000693420
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1959_1.txt
- Note: Earliest version in the file (from 1960-01-03); repealed 2000-06-22 (now L442-1 etc.).

**Fact:** Alinéa 2: the State proclaims and respects freedom of teaching and guarantees its exercise to regularly opened private establishments.

> L'Etat proclame et respecte la liberté de l'enseignement et en garantit l'exercice aux établissements privés régulièrement ouverts.

Atlas translation: The State proclaims and respects freedom of teaching and guarantees its exercise to regularly opened private establishments.

### A78. Loi n° 59-1557 du 31 décembre 1959 (Debré), article 4 (version 1985-01-16) (contrat d'association; operating costs of contracted classes)
- Type: statute (session law)
- Issuer: Parliament: loi n° 59-1557 du 31 décembre 1959 (loi Debré)
- Date: version in force from 1985-01-16 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000693420
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1959_4.txt
- Note: The earliest version of art. 4 in the file is dated 1985-01-16, not 1959; so the text may differ from the 1959 original. Repealed 2000-06-22 (now L442-5).

**Fact:** Alinéa 1: private establishments may ask for a contrat d'association with public education if they meet a recognised school need.

> Les établissements d'enseignement privés du premier et du second degré peuvent demander à passer avec l'Etat un contrat d'association à l'enseignement public, s'ils répondent à un besoin scolaire reconnu

Atlas translation: Private teaching establishments of the premier and second degré may ask to conclude with the State a contract of association with public education, if they meet a recognised school need

**Fact:** Operating expenses of contract classes are borne as for corresponding public classes.

> Les dépenses de fonctionnement des classes sous contrat sont prises en charge dans les mêmes conditions que celles des classes correspondantes de l'enseignement public.

Atlas translation: The operating expenses of the classes under contract are borne under the same conditions as those of the corresponding classes of public education.

### A79. Loi n° 59-1557 du 31 décembre 1959 (Debré), article 5 (version 1971-06-03) (contrat simple: the State pays the approved teachers)
- Type: statute (session law)
- Issuer: Parliament: loi n° 59-1557 du 31 décembre 1959 (loi Debré)
- Date: version in force from 1971-06-03 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000693420
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1959_5.txt
- Note: The earliest version of art. 5 in the file is dated 1971-06-03. Repealed 2000-06-22 (now L442-12).

**Fact:** Alinéa 1: private premier-degré establishments may conclude a contrat simple under which approved teachers are paid by the State.

> Les établissements d'enseignement privés du premier degré peuvent passer avec l'Etat un contrat simple suivant lequel les maîtres agréés reçoivent de l'Etat leur rémunération qui est déterminée compte tenu notamment de leurs diplômes et des rémunérations en vigueur dans l'enseignement public.

Atlas translation: Private teaching establishments of the premier degré may conclude with the State a simple contract under which the approved teachers receive their pay from the State, determined taking into account in particular their diplomas and the pay in force in public education.

### A80. Loi n° 75-620 du 11 juillet 1975 (Haby), article 1 (compulsory schooling six to sixteen; free during compulsory period)
- Type: statute (session law)
- Issuer: Parliament: loi n° 75-620 du 11 juillet 1975 (loi Haby)
- Date: version in force from 1975-07-12 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000334174
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1975_1.txt
- Note: Version of 1975-07-12; repealed 2000-06-22. The compulsory age in the 1975 text was six; it is three today (L131-1).

**Fact:** Alinéa 2: schooling is compulsory between six and sixteen.

> Cette formation scolaire est obligatoire entre six et seize ans.

Atlas translation: This schooling is compulsory between six and sixteen years.

**Fact:** Alinéa 5: these provisions ensure free teaching during the compulsory school period.

> Ces dispositions assurent la gratuité de l'enseignement durant la période scolaire obligatoire.

Atlas translation: These provisions ensure that teaching is free of charge during the compulsory school period.

### A81. Loi n° 89-486 du 10 juillet 1989 (Jospin), article 2 (every child able to be received at age three; two-year-olds as priority in disadvantaged areas)
- Type: statute (session law)
- Issuer: Parliament: loi n° 89-486 du 10 juillet 1989 (loi Jospin)
- Date: version in force from 1989-07-14 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000509314
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi89-486_2.txt
- Note: Version of 1989-07-14; repealed 2000-06-22 (now L113-1).

**Fact:** Alinéa 2: reception of two-year-olds is extended as a priority in schools in a disadvantaged social environment.

> L'accueil des enfants de deux ans est étendu en priorité dans les écoles situées dans un environnement social défavorisé, que ce soit dans les zones urbaines, rurales ou de montagne.

Atlas translation: The reception of two-year-old children is extended as a priority in schools located in a disadvantaged social environment, whether in urban, rural or mountain areas.

### A82. Loi n° 89-486 du 10 juillet 1989 (Jospin), article 21 (distribution of posts: reduce inequalities between académies and départements)
- Type: statute (session law)
- Issuer: Parliament: loi n° 89-486 du 10 juillet 1989 (loi Jospin)
- Date: version in force from 1989-07-14 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000509314
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi89-486_21.txt
- Note: Version of 1989-07-14; repealed 2000-06-22. The first sentence is quoted through 'zones d'habitat dispersé.'; later sentences on overseas départements are in the file.

**Fact:** For the distribution of posts, a policy to reduce the inequalities found between académies and between départements aims to reduce the gaps in schooling rates by improving pupil supervision, taking into account disadvantaged social-environment zones and dispersed-housing zones.

> Pour la répartition des emplois, une politique de réduction des inégalités constatées entre les académies et entre les départements vise à résorber les écarts de taux de scolarisation en améliorant les conditions d'encadrement des élèves et des étudiants. Elle tient compte des contraintes spécifiques des zones d'environnement social défavorisé et des zones d'habitat dispersé.

Atlas translation: For the distribution of posts, a policy of reducing the inequalities found between the académies and between the départements aims to absorb the gaps in schooling rates by improving the conditions of supervision of pupils and students. It takes account of the specific constraints of the zones of disadvantaged social environment and of the zones of dispersed housing.

### A83. Loi n° 82-213 du 2 mars 1982, article 102 (compensation of transfers: equivalent resources)
- Type: statute (session law)
- Issuer: Parliament: loi n° 82-213 du 2 mars 1982 (loi Defferre)
- Date: version in force from 1982-03-03 to 1996-02-24 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000880039
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi82-213_102.txt
- Note: Version of 1982-03-03; repealed 1996-02-24 (the rule is now in CGCT L1614-1).

**Fact:** Any net increase of charges from transfers of competences between the State and the collectivités will be compensated by a transfer of resources equivalent to the charges existing at the transfer date, evolving like the DGF.

> Tout accroissement net de charges résultant des transferts de compétences effectués entre l'Etat et les collectivités territoriales ou la région sera compensé par un transfert de ressources. Ces ressources seront équivalentes aux charges existantes à la date du transfert et devront évoluer comme la dotation globale de fonctionnement.

Atlas translation: Any net increase in charges resulting from transfers of competences carried out between the State and the collectivités territoriales or the région will be compensated by a transfer of resources. These resources will be equivalent to the charges existing at the date of the transfer and will have to evolve like the dotation globale de fonctionnement.

### A84. Loi n° 83-8 du 7 janvier 1983, article 94 (resources of equivalent amount for transferred competences)
- Type: statute (session law)
- Issuer: Parliament: loi n° 83-8 du 7 janvier 1983
- Date: version in force from 1983-01-09 to 1995-02-05 (state in the file: MODIFIE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000320197
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi83-8_94.txt
- Note: Version of 1983-01-09; repealed 1995-02-05 for this wording.

**Fact:** Alinéa 1: the financial charges for each commune, département and région from the transfers of competences are the object of an attribution by the State of resources of equivalent amount.

> Les charges financières résultant pour chaque commune, département et région des transferts de compétences définis par le titre II de la présente loi et par la loi mentionnée au deuxième alinéa de l'article 4 font l'objet d'une attribution par l'Etat de ressources d'un montant équivalent.

Atlas translation: The financial charges resulting for each commune, département and région from the transfers of competences defined by title II of this law and by the law mentioned in the second alinéa of article 4 are the object of an attribution by the State of resources of an equivalent amount.

**Fact:** Alinéa 2: resources attributed are equivalent to the State's spending at the transfer date and ensure full compensation of the transferred charges.

> Conformément à l'article 102 de la loi n° 82-213 du 2 mars 1982 précitée, les ressources attribuées sont équivalentes aux dépenses effectuées, à la date du transfert, par l'Etat au titre des compétences transférées. Ces ressources assurent la compensation intégrale des charges transférées.

Atlas translation: In accordance with article 102 of law n° 82-213 of 2 March 1982 referred to above, the resources attributed are equivalent to the expenditure incurred, at the date of the transfer, by the State for the transferred competences. These resources ensure the full compensation of the transferred charges.

### A85. Loi n° 83-663 du 22 juillet 1983, article 13 (version 1983-07-23) (forecast investment programmes and the State's annual list of posts)
- Type: statute (session law)
- Issuer: Parliament: loi n° 83-663 du 22 juillet 1983
- Date: version in force from 1983-07-23 to 1985-01-26 (state in the file: MODIFIE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000320195
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi83-663_13.txt
- Note: Earliest version in the file (1983-07-23 to 1985-01-26); repealed in later versions; now L211-2 and L212-1.

**Fact:** Part I: the municipal council decides the creation and siting of écoles and classes élémentaires and maternelles, after the opinion of the State's representative.

> I - Le conseil municipal décide de la création et de l'implantation des écoles et des classes élémentaires et maternelles après avis du représentant de l'Etat.

Atlas translation: I - The municipal council decides on the creation and siting of the nursery and elementary schools and classes after the opinion of the representative of the State.

**Fact:** Part IV: each year the State fixes the pedagogical structure; the State's representative fixes the annual list of operations for which the State undertakes to provide the posts it judges indispensable, after agreement of the collectivités concerned.

> IV - Chaque année, les autorités compétentes de l'Etat arrêtent la structure pédagogique générale des établissements en tenant compte du schéma prévisionnel mentionné ci-dessus. Le représentant de l'Etat arrête la liste annuelle des opérations de construction ou d'extension des établissements que l'Etat s'engage à pourvoir des postes qu'il juge indispensables à leur fonctionnement administratif et pédagogique. Cette liste est arrêtée, compte tenu du programme prévisionnel des investissements et après accord des collectivités concernées.

Atlas translation: IV - Each year, the competent State authorities fix the general pedagogical structure of the establishments, taking into account the forecast scheme mentioned above. The representative of the State fixes the annual list of the construction or extension operations of establishments to which the State undertakes to provide the posts it judges indispensable for their administrative and pedagogical functioning. This list is fixed, taking into account the forecast investment programme and after agreement of the collectivités concerned.

### A86. Loi n° 83-663 du 22 juillet 1983, article 14 (version 1983-07-23) (commune bears écoles, département collèges, région lycées; the State pays teaching staff)
- Type: statute (session law)
- Issuer: Parliament: loi n° 83-663 du 22 juillet 1983
- Date: version in force from 1983-07-23 to 1985-01-26 (state in the file: MODIFIE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000320195
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi83-663_14.txt
- Note: Earliest version in the file (1983-07-23 to 1985-01-26); the article is repealed since 2000-06-22 (now L212-4, L213-2, L214-6, L211-8). The Atlas has not translated 'sous réserve des dispositions prévues à l'article 26' differently from the later wording: both are 'subject to the provisions of article 26'. Art. 26 is not quoted.

**Fact:** Part I: the commune is in charge of the écoles, owns the premises and provides construction, equipment, upkeep and operation; the State pays the teaching staff, subject to art. 26. Part II: the département is in charge of the collèges, excluding the State's pedagogical expenses and personnel expenses.

> I - La commune a la charge des écoles. Elle est propriétaire des locaux et en assure la construction, l'équipement, l'entretien et le fonctionnement. L'Etat a la charge de la rémunération du personnel enseignant sous réserve des dispositions prévues à l'article 26. II - Le département a la charge des collèges. A ce titre, il en assure la construction, l'équipement, les dépenses d'entretien et de fonctionnement, à l'exception d'une part, des dépenses pédagogiques à la charge de l'Etat dont la liste est arrêtée par décret et, d'autre part, des dépenses de personnels sous réserve des dispositions de l'article 26.

Atlas translation: I - The commune is in charge of the schools. It owns the premises and ensures their construction, equipment, upkeep and operation. The State is in charge of the pay of the teaching staff, subject to the provisions provided for in article 26. II - The département is in charge of the collèges. As such, it ensures their construction, equipment, upkeep and operating expenses, with the exception, on the one hand, of the pedagogical expenses borne by the State, the list of which is fixed by decree, and, on the other hand, of personnel expenses, subject to the provisions of article 26.

**Fact:** Part III: the région is in charge of the lycées and special-education establishments, on the same terms.

> III - La région a la charge des lycées et des établissements d'éducation spéciale. Elle en assure la construction, l'équipement, les dépenses d'entretien et de fonctionnement, à l'exception d'une part, des dépenses pédagogiques à la charge de l'Etat dont la liste est arrêtée par décret et, d'autre part, des dépenses de personnels sous réserve des dispositions de l'article 26.

Atlas translation: III - The région is in charge of the lycées and the special education establishments. It ensures their construction, equipment, upkeep and operating expenses, with the exception, on the one hand, of the pedagogical expenses borne by the State, the list of which is fixed by decree, and, on the other hand, of personnel expenses, subject to the provisions of article 26.

### A87. Loi n° 85-97 du 25 janvier 1985, article 20, II (Corsica: the 1983 law's rules on existing establishments and communes' compulsory participation apply to the région de Corse)
- Type: statute (session law)
- Issuer: Parliament: loi n° 85-97 du 25 janvier 1985 (Chevènement)
- Date: version in force from 1985-01-26
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000693684
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi85-97_20.txt
- Note: Version of 1985-01-26. This is the only article of the 85-97 text that LEGI keeps in full; its other articles (which amended law 83-663) appear only as 'a modifié les dispositions suivantes'. Paragraph I is 'Paragraphe modificateur'.

**Fact:** II, alinéa 1: by derogation from the law of 30 July 1982 on Corsica, the provisions on the competence of the collectivité receiving the transfer for existing establishments and on the compulsory participation of the communes apply to the région de Corse.

> Par dérogation aux dispositions de la loi n° 82-659 du 30 juillet 1982 précitée, s'appliquent à la région de Corse les dispositions de la présente loi relatives à la compétence de la collectivité bénéficiaire du transfert de compétences pour les établissements existants et à la participation obligatoire des communes.

Atlas translation: By derogation from the provisions of law n° 82-659 of 30 July 1982 referred to above, there apply to the région de Corse the provisions of this law relating to the competence of the collectivité benefiting from the transfer of competences for the existing establishments and to the compulsory participation of the communes.

### A88. Loi n° 2004-809 du 13 août 2004, article 82, XIII (version 2005-01-01) (report to Parliament on technical, manual and service staff before their definitive transfer)
- Type: statute (session law)
- Issuer: Parliament: loi n° 2004-809 du 13 août 2004 relative aux libertés et responsabilités locales
- Date: version in force from 2005-01-01 to 2009-05-14 (state in the file: MODIFIE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000804607
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi2004-809_82.txt
- Note: Earliest version (2005-01-01 to 2009-05-14). Articles 75 to 81 of the law, and paragraphs I to XII of art. 82, are modifying text and appear in LEGI only as 'a modifié les dispositions suivantes' or 'Paragraphes modificateurs', so the transfer itself is shown by the code (L213-2-1, L214-6-1), not by this law.

**Fact:** XIII, alinéa 1: before publication of the model convention, the Government sends Parliament a report on the distribution and yearly change over the last five years of technician, manual and service staff by académie, département and establishment.

> Avant la publication de la convention type mentionnée à l'article 104, le Gouvernement adresse au Parlement un rapport retraçant la répartition et l'évolution annuelle des effectifs sur les cinq dernières années des personnels techniciens, ouvriers et de service par académie, par département et par établissement.

Atlas translation: Before the publication of the model convention mentioned in article 104, the Government sends to Parliament a report setting out the distribution and annual evolution, over the last five years, of the numbers of technical, manual and service staff, by académie, by département and by establishment.

**Fact:** XIII, alinéa 2: before the Conseil d'Etat decree fixing the arrangements for the definitive transfer of those staff, the Government sends a report on the rebalancing efforts.

> Avant la publication du décret en Conseil d'Etat fixant les modalités de transfert définitif des personnels techniciens, ouvriers et de service, le Gouvernement adresse au Parlement un rapport retraçant, par académie, par département et par établissement, les efforts de rééquilibrage des effectifs entrepris depuis la date de publication du rapport mentionné à l'alinéa précédent.

Atlas translation: Before the publication of the decree in the Conseil d'Etat fixing the arrangements for the definitive transfer of the technical, manual and service staff, the Government sends to Parliament a report setting out, by académie, by département and by establishment, the rebalancing efforts undertaken since the date of publication of the report mentioned in the preceding alinéa.

### A89. Loi n° 2013-595 du 8 juillet 2013, article 1 (the annexed report setting the programme of means is approved)
- Type: statute (session law)
- Issuer: Parliament: loi n° 2013-595 du 8 juillet 2013 d'orientation et de programmation pour la refondation de l'école de la République
- Date: version in force from 2013-07-10
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000027677984
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi2013-595_1.txt
- Note: The annexed report itself, which carries the priority-education provisions of this law, is not in the LEGI text (see Not found).

**Fact:** Article 1: the report defining the programming of means and the orientations of the refondation de l'école de la République, annexed to the law, is approved.

> Le rapport définissant la programmation des moyens et les orientations de la refondation de l'école de la République, annexé à la présente loi, est approuvé.

Atlas translation: The report defining the programming of means and the orientations of the refoundation of the school of the Republic (refondation de l'école de la République), annexed to this law, is approved.

### A90. Loi n° 2013-595 du 8 juillet 2013, article 67 (version 2013-07-10) (fund supporting communes that spread teaching over nine half-days)
- Type: statute (session law)
- Issuer: Parliament: loi n° 2013-595 du 8 juillet 2013
- Date: version in force from 2013-07-10 to 2014-01-01 (state in the file: MODIFIE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000027677984
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi2013-595_67.txt
- Note: Earliest version (2013-07-10 to 2014-01-01); the article was later amended several times and the file's last version (from 2017-12-30) is marked 'ABROGE'.

**Fact:** Alinéa 1: for 2013-2014 and 2014-2015 a fund for communes (and EPCI that took over school operating costs) to develop a périscolaire offer for pupils of public or private-under-contract maternelles and élémentaires whose teaching is spread over nine half-days a week.

> Il est institué, pour les années scolaires 2013-2014 et 2014-2015, un fonds en faveur des communes et, lorsque les dépenses de fonctionnement des écoles leur ont été transférées, des établissements publics de coopération intercommunale, afin de contribuer au développement d'une offre d'activités périscolaires au bénéfice des élèves des écoles maternelles et élémentaires publiques ou privées sous contrat dont les enseignements sont répartis sur neuf demi-journées par semaine.

Atlas translation: A fund is instituted, for the school years 2013-2014 and 2014-2015, in favour of the communes and, when school operating expenses have been transferred to them, of the public bodies for intercommunal cooperation, in order to contribute to the development of a supply of extracurricular (périscolaire) activities for the benefit of pupils of the public or private nursery and elementary schools under contract whose teaching is distributed over nine half-days per week.

### A91. Loi du 15 mars 1850, article 69 (free establishments may obtain premises and a subsidy of up to one tenth of annual expenses)
- Type: statute (session law)
- Issuer: Parliament: loi du 15 mars 1850 sur l'enseignement
- Date: version in force from 1850-03-15 to 2000-06-22 (state in the file: ABROGE; this is the earliest or the dated version quoted, not the text in force today)
- URL: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000332156
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/loi1850_69.txt
- Note: Version of 1850-03-15 (repealed 2000-06-22); the rule is now in L151-4. The LEGI title is 'Loi du 15 mars 1850 sur l'enseignement'; the name 'Falloux' does not appear in the file. The article sits in the part of the law on secondary teaching (the file's article 68 and 78 also speak of 'enseignement secondaire') but the article itself says only 'établissements libres'.

**Fact:** Alinéa 1: free (private) establishments may obtain from communes, départements or the State premises and a subsidy not exceeding one tenth of the establishment's annual expenses.

> Les établissements libres peuvent obtenir des communes, des départements ou de l'Etat un local et une subvention, sans que cette subvention puisse excéder le dixième des dépenses annuelles de l'établissement.

Atlas translation: Free establishments may obtain from the communes, the départements or the State premises and a subsidy, without this subsidy being able to exceed one tenth of the annual expenses of the establishment.

### A92. Code de l'éducation, article L. 481-1 (Bas-Rhin, Haut-Rhin and Moselle: particular teaching provisions remain in force)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2021-08-26
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043983842
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L481-1.txt
- Note: Version in force from 2021-08-26. The article states no funding rule.

**Fact:** Alinéa 1: the particular provisions governing teaching applicable in the départements of Bas-Rhin, Haut-Rhin and Moselle remain in force there.

> Les dispositions particulières régissant l'enseignement applicables dans les départements du Bas-Rhin, du Haut-Rhin et de la Moselle y demeurent en vigueur.

Atlas translation: The particular provisions governing teaching applicable in the départements of the Bas-Rhin, the Haut-Rhin and the Moselle remain in force there.

### A93. Code de l'éducation, article D. 481-4 (hours of religious teaching beyond service time are paid by an hourly indemnity)
- Type: decree
- Issuer: Code de l'éducation (regulatory part: decree)
- Date: version in force from 2008-03-19
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018379260
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_D481-4.txt
- Note: Version in force from 2008-03-19. Applies in the Bas-Rhin, Haut-Rhin and Moselle (D481-x). The Code states no other funding rule specific to those départements; see Not found.

**Fact:** Hours of religious teaching given by premier-degré teachers beyond their weekly service time, or by the persons of D481-3, are paid by an hourly indemnity whose rate is fixed by arrêté.

> Les heures d'enseignement religieux assurées par les personnels enseignants du premier degré au-delà du temps de service hebdomadaire défini aux articles 1er et 2 du décret n° 91-41 du 14 janvier 1991 relatif au service hebdomadaire des enseignants du premier degré, ou par les personnes désignées à l'article D. 481-3, sont rétribuées par une indemnité horaire dont le taux est fixé par arrêté du ministre chargé de l'éducation et des ministres chargés du budget et de la fonction publique.

Atlas translation: The hours of religious teaching given by the teaching staff of the premier degré beyond the weekly service time defined in articles 1 and 2 of decree n° 91-41 of 14 January 1991 on the weekly service of premier-degré teachers, or by the persons designated in article D. 481-3, are paid by an hourly indemnity whose rate is fixed by arrêté of the minister in charge of education and the ministers in charge of the budget and the civil service.

### A94. Code de l'éducation, article L. 251-21 (Mayotte: the articles on the département/région duties for collèges and lycées do not apply)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2022-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043479886
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L251-21.txt
- Note: Version in force from 2022-01-01. The list includes L213-2 (the département's duty for collèges) and L214-6 (the région's duty for lycées). L212-4 (commune) and L211-8 (State pay) are not in the list. The article does not say who bears collège and lycée costs in Mayotte; this packet does not infer it.

**Fact:** L211-3, L212-9, L213-1 to L213-10 and L214-1 to L214-11, L214-12-1, L214-13-1 and others are not applicable to Mayotte.

> Les articles L. 211-3,212-9, L. 213-1 à L. 213-10, L. 214-1 à L. 214-11, L. 214-12-1, L. 214-13-1, L. 216-4 à L. 216-9, et L. 216-12 ne sont pas applicables à Mayotte.

Atlas translation: Articles L. 211-3, 212-9, L. 213-1 to L. 213-10, L. 214-1 to L. 214-11, L. 214-12-1, L. 214-13-1, L. 216-4 to L. 216-9, and L. 216-12 are not applicable to Mayotte.

### A95. Code de l'éducation, article L. 251-14 (Mayotte: special construction and equipment grant for the communes)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2022-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043479856
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L251-14.txt
- Note: Version in force from 2022-01-01. CGCT L2564-27 itself was not opened.

**Fact:** The special grant for construction and equipment of schools allocated to the communes of Mayotte is governed by article L2564-27 of the CGCT.

> La dotation spéciale de construction et d'équipement des établissements scolaires allouée aux communes de Mayotte est régie par les dispositions de l'article L. 2564-27 du code général des collectivités territoriales.

Atlas translation: The special grant for the construction and equipment of school establishments allocated to the communes of Mayotte is governed by the provisions of article L. 2564-27 of the general code of local authorities.

### A96. Code de l'éducation, article L. 251-9 (Guyane: eligible to DDEC, DRES and the regional apprenticeship fund)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2022-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043479834
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L251-9.txt
- Note: Version in force from 2022-01-01.

**Fact:** The collectivité territoriale de Guyane is eligible for the DDEC, the DRES and the fonds régional de l'apprentissage et de la formation professionnelle continue (CGCT L3334-16, L4332-3, L4332-1).

> la collectivité territoriale de Guyane est éligible à la dotation départementale d'équipement des collèges, à la dotation régionale d'équipement scolaire et au fonds régional de l'apprentissage et de la formation professionnelle continue régis respectivement par les dispositions des articles L. 3334-16, L. 4332-3 et L. 4332-1 du même code.

Atlas translation: the collectivité territoriale de Guyane is eligible for the departmental equipment grant for collèges, the regional school equipment grant and the regional fund for apprenticeship and continuing vocational training governed respectively by the provisions of articles L. 3334-16, L. 4332-3 and L. 4332-1 of the same code.

### A97. Code de l'éducation, article L. 254-6 (Saint-Pierre-et-Miquelon: L213-1 to L213-10 and L214-1 to L214-11 not applicable)
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2022-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043480112
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L254-6.txt
- Note: Version in force from 2022-01-01.

**Fact:** Articles L212-9, L213-1 to L213-10, L214-1 to L214-11, L214-13-1, L215-1, L216-4 to L216-9, L216-11, L216-12, L217-1, L222-1, L222-2, L234-1 to L235-1 and L242-1 do not apply to Saint-Pierre-et-Miquelon.

> Les articles L. 212-9, L. 213-1 à L. 213-10, L. 214-1 à L. 214-11, L. 214-13-1, L. 215-1, L. 216-4 à L. 216-9, L. 216-11, L. 216-12, L. 217-1, L. 222-1, L. 222-2, L. 234-1 à L. 235-1 et L. 242-1 ne sont pas applicables à Saint-Pierre-et-Miquelon.

Atlas translation: Articles L. 212-9, L. 213-1 to L. 213-10, L. 214-1 to L. 214-11, L. 214-13-1, L. 215-1, L. 216-4 to L. 216-9, L. 216-11, L. 216-12, L. 217-1, L. 222-1, L. 222-2, L. 234-1 to L. 235-1 and L. 242-1 are not applicable to Saint-Pierre-et-Miquelon.

### A98. Code de l'éducation, article L. 164-2 (Saint-Pierre-et-Miquelon: public establishments are founded and maintained by the State or the communes (L151-3 as rewritten))
- Type: statute (code)
- Issuer: Code de l'éducation
- Date: version in force from 2022-01-01
- URL: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043484467
- Accessed: 2026-12-19 (LEGI open data; Légifrance page not opened)
- File: A/edu_L164-2.txt
- Note: Version in force from 2022-01-01. The sentence is inside the rewriting of L151-3 in 8° of the article.

**Fact:** 8°: for Saint-Pierre-et-Miquelon, the second alinéa of L151-3 reads: public establishments are founded and maintained by the State or the communes.

> Les établissements publics sont fondés et entretenus par l'Etat ou les communes.

Atlas translation: The public establishments are founded and maintained by the State or the communes.


## Not found (Part A)

- Décret n° 2019-1555 (compensation of communes for compulsory instruction from age three): no decree with that number is in the LEGI file, and no decree in the file mentions article 17 of the 2019-791 law. Only the law's art. 17 (A55) is quoted. Law 2019-791 art. 11 (the change of age) is a modifying article whose text is not preserved in LEGI; the result is quoted in L131-1 (A7).
- Texts of modifying articles in LEGI are replaced by 'a modifié les dispositions suivantes', so these were not available as law text: art. 1 and 2 of the 2009-1312 law (stand-in: the earliest Code version of L442-5-1, A63); art. 75 to 81 and 82 I-XII of 2004-809 (only 82 XIII survives, A88); arts. 1-19 and 22 ff. of 85-97 (only art. 20 survives, A87); 2005-380 art. 7 and 12 (partly declared unconstitutional). The 2005 law (Fillon) contains no funding provision I could quote; its surviving articles concern experiments and overseas application.
- Annexed report of the 2013-595 law (where its priority-education programme sits): not in the LEGI text (article 1 only approves it, A89).
- National lists of REP and REP+ schools and establishments (arrêtés of the minister) and the lists of schools (set by the recteurs): no such arrêté in the LEGI file under the titles I searched. Current amounts are in A45 and A46 (in force from 2023-01-01).
- The ministry's allocation of posts and hours from the ministry to the académies and from the recteur to the départements and schools (the 'DGH', dotation globale horaire): no Code article sets a formula or weights. The Code gives who decides and who is consulted (A15, A41, A40, A37). The ministry's circulars are on education.gouv.fr (403): not used.
- Amount of the DGF attributable to schools: none in the Code or the finance act (A47, A56).
- Who bears the costs of collèges and lycées in Mayotte: L251-21 (A94) disapplies L213-1 to L213-10 and L214-1 to L214-11 there; L251-13 (the Département-Région de Mayotte replaces département and région) was not quoted; I found no article that states in terms who pays. Overseas coverage is partial: Polynésie française (L256-1) and Nouvelle-Calédonie (L257-1) are tables of applicable Code articles; none of L211-8, L212-4, L213-2, L214-6 or L442-x appears in them, but the Code does not describe those territories' own rules; I did not look beyond the Code. Guadeloupe, Martinique and La Réunion (L251-x): not opened for funding derogations beyond the entries above. Corsica: only A66, A72 and A87; the Corsican chapter of the Code was not opened.
- Alsace-Moselle funding (who pays teachers or schools there): the Code articles I opened (L481-1, R481-1, D481-2 to D481-6) state no funding rule except the hourly indemnity for religious teaching (A93); the local school law itself is not in this packet.
- CGCT L2564-27 (Mayotte's special grant) and the 'dotation globale de construction et d'équipement scolaire' (named only in A56): texts not opened.
- Preamble of the 1958 Constitution (its reference to the 1946 Preamble): not opened.
- The 1881-82 Ferry laws: not in the DB list and left to Part B, as instructed.
- Dropped leads (the text did not support them): 'DGH' as a Code term (the Code says 'dotations en heures' in R421-2 and R421-9, and 'dotation horaire globalisée' in R421-55 and D422-21; the words 'dotation globale horaire' appear in no Code article in force); DETR (CGCT L2334-32 to L2334-39 never mention schools; not quoted); a DGF 'statement of purpose' (L2334-1 states none, A48); 'L211-1 5°' on priority education (5° concerns control and evaluation of policies); 'Falloux' as a label for L151-4 and the 1850 law (the name is not in the file); a 2005 law funding provision; a CGCT 'DGD' amount for schools (the DGD is general, A54).
- Not read: the full text of the many L/R articles on school transport, school meals and canteens, périscolaire, and school social funds, which were outside the topic list.

## Conflicts (Part A)

1. DDEC and DRES amounts. CGCT L3334-16 (A51) fixes the 2008 total at 328 666 225 euros and says each département's amount stays equal to 2008 from 2009; CGCT L4332-3 (A52) gives 661 841 207 euros for the régions. The 2026 finance act, art. 134 (A56), lists 326 317 000 euros for the DDEC and 661 186 000 euros for the DRES. The texts do not explain the differences; do not add or compare them without a source. The DGF 2026 amount agrees in CGCT L1613-1 and the finance act (27 405 973 591 euros).
2. Name of the departmental council. R235-11 (A40) names the 'conseil départemental de l'éducation'; L211-1-1 and D211-9 (A13, A15) say 'conseil départemental de l'éducation nationale' (CDEN). R235-11 (D211-9 cites it) is the same body; both names are in the Code.
3. Whether maternelle is 'premier degré' in so many words: not stated in an article; practice in the Code treats it that way (A17, A62). Part B sources and Part C decisions may use 'premier degré' for both.
4. History text versions. For 1886 art. 14, the Debré law arts. 4 and 5, only later versions are in the file; their wording is not guaranteed to be the 1886 or 1959 original (A76, A78, A79). Do not describe them as the original.
5. Compulsory age: 6 to 16 in 1975 (A80); 3 to 16 today (A7). A change over time, not a conflict.


---

# Part B: official reports, statistics and budget documents (France)

Accessed 2026-12-19. Quotes are verbatim French from the saved text files in `src/B/`; every translation is the Atlas's own. Part B covers the money (who pays, how posts are allocated, budget, private schools under contract, history and 'what to watch'). PDF page numbers equal the printed page numbers unless noted.

### B1. Dépenses d’éducation (France, portrait social 2025)  (Education spending, France social portrait 2025)
- Type: statistics
- Issuer: Insee, from DEPP (ministry statistics service), Compte de l’éducation
- Date: 2025-11-18
- URL: https://www.insee.fr/fr/statistiques/8612572
- Accessed: 2026-12-19
- File: B/insee_8612572.txt
- Note: CANDIDATE 1 for revenue shares. Year 2024 (provisional, 'p'). Definition: FINANCEMENT INITIAL (before transfers such as scholarships paid to households). Scope: the whole DIE, so it includes higher education, continuing training and apprenticeship, not only schools (the table is across all levels; the same page gives per-pupil spending 'dans le premier degré' to 'dans le supérieur'). Private schools: the DIE is national (France), the page does not break out private vs public. Pensions: the page does not say whether the State's employer pension contribution is counted; do not state it.
- Note: The by-level split (premier degré / second degré) and the final-funding split are in DEPP Note d'information n° 25.52 and RERS, which this page cites under 'Pour en savoir plus'; those are hosted on education.gouv.fr (blocked) and were not opened. The DEPP Compte de l'éducation figures can be revised between editions.

**Fact:** DIE defined: all spending on education activities in France by every economic agent (central and local government, firms, households). Section 'Définitions'.

> La dépense intérieure d'éducation (DIE) rassemble toutes les dépenses effectuées, sur le territoire national, par l'ensemble des agents économiques, administrations publiques centrales et locales, entreprises et ménages, pour les activités d'éducation.

Atlas translation: The domestic education expenditure (DIE) brings together all the spending carried out on national territory by all economic agents, central and local public administrations, firms and households, for education activities.

**Fact:** Initial funding defined: funding before transfers between agents, so scholarships paid by the State to households count as State spending. Section 'Définitions'.

> Le financement initial de la DIE représente le financement avant prise en compte des transferts entre les différents agents économiques. C’est donc ce qui est à la charge effective de chacun des agents. Par exemple, les bourses versées par l’État aux ménages sont comptées comme dépenses de l’État, financeur initial, tandis que les dépenses réalisées par les ménages avec les bourses reçues ne sont pas comptées.

Atlas translation: The initial funding of the DIE is the funding before transfers between the different economic agents are taken into account. It is therefore what each agent actually bears. For example, scholarships paid by the State to households are counted as State spending, whereas the spending households make with the scholarships they receive is not counted.

**Fact:** Column years of Figure 1 (1980 to 2024p, 'p' = provisional). Figure 1 table header.

> Dépenses d'éducation et structure du financement | 1980 | 1990 | 2000 | 2010 | 2020 | 2023 | 2024p |

Atlas translation: Education spending and structure of funding | 1980 | 1990 | 2000 | 2010 | 2020 | 2023 | 2024p |

**Fact:** Shares of initial funding of the DIE, in percent, 1980 to 2024p (State 55.2, of which MEN-MESRE 51.6; local authorities 23.0; other public administrations and family allowance funds 3.8; firms 10.3; households 7.7 in 2024p). Figure 1.

> Structure du financement initial de la DIE (en %) | | | | | | | | État, dont : | 67,9 | 62,4 | 64,0 | 57,9 | 58,6 | 55,0 | 55,2 | MEN-MESRE2 | 60,3 | 55,8 | 56,7 | 52,9 | 55,0 | 51,2 | 51,6 | Collectivités territoriales | 14,3 | 18,6 | 19,9 | 23,9 | 22,6 | 23,0 | 23,0 | Autres administrations publiques et caisses d’allocations familiales | 0,4 | 0,8 | 2,2 | 2,3 | 3,5 | 3,8 | 3,8 | Entreprises | 6,7 | 7,2 | 6,6 | 8,3 | 8,7 | 10,4 | 10,3 | Ménages | 10,7 | 11,1 | 7,3 | 7,6 | 6,6 | 7,9 | 7,7 |

Atlas translation: Structure of the initial funding of the DIE (in %) | State, of which: | 67.9 | 62.4 | 64.0 | 57.9 | 58.6 | 55.0 | 55.2 | MEN-MESRE | 60.3 | 55.8 | 56.7 | 52.9 | 55.0 | 51.2 | 51.6 | Local authorities | 14.3 | 18.6 | 19.9 | 23.9 | 22.6 | 23.0 | 23.0 | Other public administrations and family allowance funds | 0.4 | 0.8 | 2.2 | 2.3 | 3.5 | 3.8 | 3.8 | Firms | 6.7 | 7.2 | 6.6 | 8.3 | 8.7 | 10.4 | 10.3 | Households | 10.7 | 11.1 | 7.3 | 7.6 | 6.6 | 7.9 | 7.7 |

**Fact:** Total DIE 2024: 197.1 billion euros (6.8 % of GDP). Text under Figure 1.

> En 2024, la dépense intérieure d’éducation (DIE) est estimée à 197,1 milliards d’euros, après 190,3 milliards en 2023, soit une hausse de 3,6 % en euros courants

Atlas translation: In 2024, the domestic education expenditure (DIE) is estimated at 197.1 billion euros, after 190.3 billion in 2023, an increase of 3.6% in current euros

**Fact:** Why the State is the main initial funder (teacher pay, scholarships). Text after Figure 2.

> Le financement initial de la DIE est majoritairement assuré par l’État (55,2 %) du fait de sa prépondérance dans la rémunération des enseignants et du versement des bourses d’études.

Atlas translation: The initial funding of the DIE is mainly provided by the State (55.2%) because of its preponderance in teachers' pay and in the payment of study scholarships.

**Fact:** Local authorities' share and what raises it (technical staff, ATSEM, school building renovation). Text after Figure 2.

> En 2024, les collectivités territoriales participent à hauteur de 23,0 % à la DIE dont elles sont le deuxième contributeur. Entre 2023 et 2024, leurs dépenses progressent de 3,9 % en euros courants. Cette augmentation est portée par la hausse des rémunérations des personnels techniques des établissements scolaires et des agents territoriaux spécialisés des écoles maternelles (Atsem), ainsi que par des investissements plus importants dans la rénovation du bâti scolaire.

Atlas translation: In 2024, local authorities contribute 23.0% of the DIE, of which they are the second contributor. Between 2023 and 2024 their spending rises by 3.9% in current euros. This increase is driven by higher pay for the technical staff of schools and for the specialised territorial agents of nursery schools (Atsem), as well as by larger investments in renovating school buildings.

**Fact:** The DIE covers all levels, higher education included: average spending per pupil or student runs from the premier degré to higher education. Text after Figure 2.

> La dépense moyenne par élève ou étudiant (y compris apprenti) atteint 10 920 euros en 2024. Elle croît avec le niveau de formation, de 9 080 euros dans le premier degré à 13 300 euros pour un étudiant dans le supérieur

Atlas translation: The average spending per pupil or student (apprentices included) reaches 10,920 euros in 2024. It rises with the level of training, from 9,080 euros in the premier degré to 13,300 euros for a student in higher education

### B2. L’éducation prioritaire, une politique publique à repenser (Priority education, a public policy to rethink)
- Type: audit report
- Issuer: Cour des comptes (communication to the Senate finance committee)
- Date: 2025-05-06
- URL: https://www.ccomptes.fr/fr/publications/leducation-prioritaire-une-politique-publique-repenser
- Accessed: 2026-12-19
- File: B/cc_ep2025.txt
- Note: PDF: https://www.ccomptes.fr/sites/default/files/2025-03/20250506-Leducation-prioritaire-une-politique-publique-a-repenser.pdf
- Note: Also CANDIDATE 2 for revenue shares, as a passage quoting the DEPP DIE for 2021 (the Cour calls the figures 'approximatifs'; an older vintage than INSEE's 2024 table).
- Note: PDF page numbers equal printed page numbers in this document.

**Fact:** Mechanism: what priority education is, how the 2015 'refondation' set the map by a national social index, and the two types of network. Intro, p.7.

> Cette refondation a consisté à revoir la carte de l’éducation prioritaire sur la base d’un indice social national 5, aboutissant à labelliser 1 093 réseaux de deux types : les réseaux d’éducation prioritaire (REP) composent un second cercle autour d’un premier cercle de réseaux d’éducation prioritaire renforcée (REP+) qui, présentant davantage de difficultés sociales et scolaires, concentrent les moyens.

Atlas translation: This refoundation consisted in revising the priority education map on the basis of a national social index, leading to the labelling of 1,093 networks of two types: the priority education networks (REP) form a second circle around a first circle of reinforced priority education networks (REP+) which, having more social and educational difficulties, concentrate the resources.

**Fact:** History: created by regulation, given statutory footing in 2013; perimeter from 10 % of lower-secondary pupils in 1981 to 21 % of pupils. Intro, p.7.

> Le disp ositif, créé par voie réglementaire avant d’être consacré par la loi en 2013 3, est ciblé sur certaines « zones » du territoire national et conçu comme transitoire4. Le périmètre, initialement défini par les académies, a plus que doublé au gré des relances de cette politique : en 1981, 10 % des collégiens relevaient de l’éducation prioritaire, c’est désormais le cas de 21 % des élèves.

Atlas translation: The scheme, created by regulation before being given statutory footing in 2013 (note 3), is aimed at certain 'zones' of the national territory and designed as transitional. The perimeter, initially defined by the académies, has more than doubled with each relaunch of this policy: in 1981, 10% of lower-secondary pupils came under priority education; today it is the case for 21% of pupils.

**Fact:** How the 2014 map was drawn: a single social index built by the DEPP at collège level (disadvantaged social categories, scholarship holders, residence in or near a sensitive urban zone, pupils behind on entering the classe de sixième, the first year of collège), with recteurs running the local dialogue. Section on the 2015 map, p.24.

> Un « indice social unique », construit par la direction de l’évaluation, de la prospective et de la performance (DEPP), a été utilisé. Celui- ci agrégeait, au niveau du collège, les taux d’élèves appartenant aux catégories sociales défavorisées, de boursiers (taux 3), d’élèves résidant dans ou à moins de 300 mètres d’une « zone urbaine sensible » (rebaptisé depuis « quartier prioritaire de la politique de la ville » – QPV), confirmant ainsi le critère urbain de cette politique, et d’élèves en retard à l’entrée en classe de sixième.

Atlas translation: A 'single social index', built by the direction of evaluation, forecasting and performance (DEPP), was used. It aggregated, at collège level, the rates of pupils belonging to disadvantaged social categories, of scholarship holders (rate 3), of pupils living in or within 300 metres of a 'sensitive urban zone' (since renamed 'priority neighbourhood of urban policy' - QPV), thereby confirming the urban criterion of this policy, and of pupils behind their age group on entering the classe de sixième (the first year of collège).

**Fact:** What the extra resources are, and their cost to the ministry: specific cost put at 2.5 billion euros in 2022 and 2.6 billion in 2023 (a ministry estimate). Section on cost, p.21.

> il est estimé par le ministère à 2,5 Md€ en 2022 et à 2,6 Md€ en 2023 (cf. graphique n°1). Il a donc été multiplié par 2,5 en moins de dix ans pour l’État.

Atlas translation: it is estimated by the ministry at 2.5 billion euros in 2022 and 2.6 billion euros in 2023 (see graph no. 1). It has therefore been multiplied by 2.5 in less than ten years for the State.

**Fact:** Composition of the cost: salary measures, mainly extra teaching staff ('surencadrement', class-splitting) and attractiveness measures (time for teamwork, bonuses). Section on cost, p.21.

> En 2023, le coût spécifique de l’éducation prioritaire résulte à 99,3 % des coûts salariaux des mesures propres à cette politique, qui constituent, pour l’essentiel, des dépenses rigides et qui se répartissent en deux catégories :

Atlas translation: In 2023, the specific cost of priority education results for 99.3% from the salary costs of the measures specific to this policy, which constitute, for the most part, rigid expenditure and which divide into two categories:

**Fact:** Teacher bonuses in priority education: annual gross sums in REP and REP+. Section on human resources, p.18.

> l’indemnité de sujétion s’élève à 1 734 € bruts par an, soit 114,5 € bruts par mois, pour les enseignants en REP.

Atlas translation: the hardship allowance amounts to 1,734 euros gross per year, that is 114.5 euros gross per month, for teachers in REP.

**Fact:** The REP+ figure: 5,114 euros gross per year plus a modulable part.

> Pour les enseignants qui travaillent en REP+, c’est 5 114 € bruts par an, soit 426,17 € bruts par mois, plus une part modulable en fonction de l’investissement des équipes éducatives (234 €, 421 € ou 702 € bruts versés en juillet)

Atlas translation: For teachers who work in REP+, it is 5,114 euros gross per year, that is 426.17 euros gross per month, plus a part that varies with the commitment of the educational teams (234, 421 or 702 euros gross paid in July)

**Fact:** Allocation in second-degré schools: weighting of REP+ hours by 1.1. Annex 4, p.89.

> les heures réalisés dans un établissement situé en REP+ sont pondérées d’un coefficient 1,1.

Atlas translation: the hours carried out in an establishment located in REP+ are weighted by a coefficient of 1.1.

**Fact:** The Cour's criticism of how resources follow the label: the allocation is binary, so it cannot give resources progressively. Part III, p.55.

> De plus, la logique d’allocation des moyens propre à l’éducation prioritaire, conditionnée au fait d’être labellisé, apparait comme binaire et ne permet d’offrir une réelle progressivité

Atlas translation: Moreover, the logic of allocating resources specific to priority education, conditional on being labelled, appears binary and does not allow a real progressivity

**Fact:** The IPS defined: an indicator calculated by the DEPP summarising the socio-economic and cultural conditions of pupils' families, from parents' occupational categories. Box on the IPS, p.60.

> L’indice de position sociale (IPS) d’un établissement scolaire est un indicateur calculé par la DEPP. Ce dernier résume les conditions socio -économiques et culturelles des familles des élèves accueillis dans l'établissement. L’IPS permet ainsi de rendre compte des disparités sociales existantes entre établissements, mais aussi à l’intérieur de ces mêmes établissements.

Atlas translation: The social position index (IPS) of a school is an indicator calculated by the DEPP. It summarises the socio-economic and cultural conditions of the families of the pupils taken in by the school. The IPS thus reports the social disparities that exist between schools, but also within those same schools.

**Fact:** How the State's money for second-degré schools reaches schools: global envelope to recteurs, set using IPS, scholarship share, territorial characteristics, training offer. Annex 4, p.89.

> Les crédits d’État destinés aux EPLE sont attribués aux recteurs d’académie sous la forme d’une enveloppe globale au sein de laquelle la fongibilité est possible. Cette enveloppe est déterminée en fonction des priorités ministérielles et des effectifs d’élèves, des emplois d’enseignants et de critères prenant en compte l’indice de positionnement social (IPS), la part de boursiers, les caractéristiques territoriales, l’offre de formation et tient compte des besoins éducatifs particuliers tels que les unités localisées pour l’inclusion scolaire (ULIS) ou les unités pédagogiques pour élèves allophones nouvellement arrivés (UPE2A).

Atlas translation: The State credits intended for the EPLE (local public teaching establishments) are allocated to the académie recteurs in the form of a global envelope within which fungibility is possible. This envelope is determined according to ministerial priorities and the number of pupils, teaching posts and criteria taking into account the social position index (IPS), the share of scholarship holders, territorial characteristics, the training offer, and takes account of special educational needs such as the localised units for school inclusion (ULIS) or the teaching units for newly arrived non-French-speaking pupils (UPE2A).

**Fact:** The recteurs split the envelope, so the keys of the dotation horaire globale (DHG) vary from one académie to another. Annex 4, p.89.

> Il appartient aux recteurs de répartir ces moyens en fonction des besoins de l’ensemble des structures scolaires de leur académie, ce qui explique que le mode de calcul et que les clés de répartition de la dotation horaire globale peuvent varier d’une académie à une autre.

Atlas translation: It is for the recteurs to distribute these resources according to the needs of all the school structures of their académie, which explains why the method of calculation and the distribution keys of the global hourly allocation may vary from one académie to another.

**Fact:** What a DHG contains: teaching posts hours (heures postes) plus overtime hours, set by the number of classes and the regulatory timetables, plus a 'marge d'autonomie'. Annex 4, p.89.

> Les moyens en personnels d’enseignement sont attribués aux établissements sous la forme d’une « dotation horaire globale » dite « DHG », composée d’heures postes (HP) qui correspondent aux emplois définitifs ou provisoires d’enseignants , ainsi que d’heures supplémentaires année susceptibles d’être assurées tout au long de l’année par ces mêmes enseignants. Le volume des heures d’enseignement de la DHG est défini en tenant compte du nombre de divisions (classes) par niveau d’enseignement et des grilles horaires réglementaires qui constituent le socle d’heures à dispenser à chaque élève : 26 heures hebdomadaires d’enseignement en collège ou 28 heures en classe de seconde. À ce socle d’heures réglementaires s’ajoutent des heures dont l’utilisation est laissée à la libre appréciation du chef d’établissement et qui constituent la « marge d’autonomie ».

Atlas translation: Teaching staff resources are allocated to schools in the form of a 'global hourly allocation' called 'DHG', made up of post hours (HP) which correspond to the definitive or provisional teaching jobs, as well as annual overtime hours that may be worked throughout the year by the same teachers. The volume of teaching hours in the DHG is defined by taking account of the number of divisions (classes) per level of teaching and of the regulatory timetables, which form the base of hours to be taught to each pupil: 26 weekly teaching hours in collège or 28 hours in the seconde class. To this base of regulatory hours are added hours whose use is left to the free judgement of the head of the school and which make up the 'margin of autonomy'.

**Fact:** Local authorities' participation in the DIE for 2021: estimated at 22.8 % (38.4 billion euros) against 54.8 % (92.5 billion) for the State; the Cour says the figures remain approximate. Part on collectivités' spending, p.23.

> Leur participation globale à la dépense intérieure d’éducation (168,8 Md€ en 2021) est estimée à 22,8 % (38,4 Md€) contre 54,8 % (92,5 Md€) pour l’État, chiffres qui restent approximatifs.

Atlas translation: Their overall participation in the domestic education expenditure (168.8 billion euros in 2021) is estimated at 22.8% (38.4 billion euros) against 54.8% (92.5 billion euros) for the State, figures which remain approximate.

### B3. L’éducation prioritaire (Priority education)
- Type: audit report
- Issuer: Cour des comptes
- Date: 2018-10-17
- URL: https://www.ccomptes.fr/fr/publications/leducation-prioritaire
- Accessed: 2026-12-19
- File: B/cc_ep2018.txt
- Note: PDF: https://www.ccomptes.fr/system/files/2018-10/20181017-rapport-education-prioritaire.pdf
- Note: Older (2018) than the 2025 report. Used only for annex 26, the Cour's description of how teaching posts are allocated to académies and to schools (in force since 2015 for the premier degré, per the report). Check against the PAP 2027 text for the current model.

**Fact:** Premier degré: allocation of posts to académies since the 2015 rule: expected pupil numbers and target teacher-per-pupil ratios (P/E) modulated by a social criterion (mean taxable income per consumption unit) and a territorial criterion (INSEE urban classification), at commune level. Annex 26, p.164.

> Dans le premier degré, la procédure d’affectation des moyens vers les académies a été modifiée à la rentrée 2015. Elle repose sur la prise en compte de l’évolution démographique anticipée pour la rentrée N+1, à partir du constat de rentrée établi en octobre de l’année N, et de l’utilisation de ratios cibles d’encadrement exprimés en professeur par élève (P/E). Ces ratios sont modulés en fonction de caractéristiques identifiées au niveau communal : un critère social (le revenu fiscal moyen par unité de consommation) et un critère territorial (la classification des zones urbaines de l’INSEE).

Atlas translation: In the premier degré, the procedure for allocating resources to the académies was changed at the 2015 start of the school year. It rests on taking account of the demographic change expected for the start of year N+1, from the count made at the start of year in October of year N, and on the use of target staffing ratios expressed in teacher per pupil (P/E). These ratios are modulated according to characteristics identified at commune level: a social criterion (the mean taxable income per consumption unit) and a territorial criterion (the INSEE classification of urban zones).

**Fact:** Locally: recteurs distribute to the DASEN (departmental education directors) by locally defined models built on the P/E ratio. Annex 26, p.164.

> Au niveau local, les moyens sont ensuite répartis par les recteurs aux DASEN en fonction de modèles d’allocation définis localement, dans chaque académie mais qui reposent tous sur le ratio d’encadrement P/E et intègrent, de manière plus ou moins intensive, des modalités de pondération permettant de tenir compte des effets de structures, des différences de caractéristiques territoriales ou sociales.

Atlas translation: At local level, the resources are then distributed by the recteurs to the DASEN according to allocation models defined locally in each académie but which all rest on the P/E staffing ratio and include, more or less intensively, weighting methods to take account of structural effects and of differences in territorial or social characteristics.

**Fact:** Second degré: target hours-per-pupil ratios (H/E) by type of school, weighted; for collèges the model distinguishes rural, priority education and others. Annex 26, p.164.

> Dans le second degré, la procédure d’allocation est restée inchangée. Elle repose sur les anticipations d’évolution de la démographie scolaire à la rentrée N+1 à partir du constat de rentrée de l’année N et de l’application de ratios d’encadrement cibles en heures par élèves (H/E) différents en fonction du type d’établissement (collèges, LEGT, LP …). Ces ratios cibles sont pondérés en fonction des caractéristiques spécifiques de ces établissements (pour les collèges, le modèle distingue trois catégories : ruraux, en éducation prioritaire, autres).

Atlas translation: In the second degré, the allocation procedure has remained unchanged. It rests on anticipations of the change in school demography at the start of year N+1 from the count at the start of year N and on the application of target staffing ratios in hours per pupil (H/E) that differ according to the type of school (collèges, LEGT, LP...). These target ratios are weighted according to the specific characteristics of these schools (for collèges, the model distinguishes three categories: rural, in priority education, others).

**Fact:** Class-opening thresholds are lower in priority education, which raises the DHG for a given enrolment (worked example in the report). Annex 26, p.165.

> D’une part, les seuils de création de classe sont plus faibles en éducati on prioritaire (pour 500 élèves, si le seuil de création est par exemple de 23 en éducation prioritaire renforcée et de 27 hors éducation prioritaire, 22 classes seront ouvertes en REP+ et seulement 19 hors éducation prioritaire, et la DHG sera allouée sur cette base).

Atlas translation: On the one hand, the thresholds for creating a class are lower in priority education (for 500 pupils, if the creation threshold is for example 23 in reinforced priority education and 27 outside priority education, 22 classes will be opened in REP+ and only 19 outside priority education, and the DHG will be allocated on this basis).

### B4. Privilégier l’approche territoriale et l’autonomie dans la gestion des dépenses d’éducation (Favour the territorial approach and autonomy in managing education spending)
- Type: audit report
- Issuer: Cour des comptes (thematic note, contribution to the spending review)
- Date: 2023-07-06
- URL: https://www.ccomptes.fr/sites/default/files/2023-10/20230707-note-thematique-Gestion-depenses-education.pdf
- Accessed: 2026-12-19
- File: B/cc_note2023.txt
- Note: Useful for the caution that the DIE exceeds the school system. Two-column PDF: the quoted passages were checked to read in order.

**Fact:** The Cour's caution on the DIE: it includes higher education, continuing training and work-study, so it is awkward to use for school spending. Box 'Dépense intérieure d'éducation', p.10.

> Certes, la dépense intérieure d’éducation (DIE) est l’agrégat de référence. Établi annuellement par les services statistiques du ministère chargé de l’éducation nationale, il se révèle d’un maniement incommode puisqu’il intègre, en sus du système scolaire, l’enseignement supérieur, la formation continue et l’alternance.

Atlas translation: True, the domestic education expenditure (DIE) is the reference aggregate. Established each year by the statistical services of the ministry in charge of national education, it proves awkward to handle since it includes, on top of the school system, higher education, continuing training and work-study.

**Fact:** Variation of commune school spending: from 4,500 euros per pupil per year in communes with high tax revenue to 250 euros in small towns or villages. Section B, p.20.

> Le soutien à l’école peut varier de 4 500 € par an et par élève dans les communes à fortes rentrées fiscales à 250 € pour les petites villes ou villages.

Atlas translation: Support for the school can vary from 4,500 euros per year and per pupil in communes with high tax revenue to 250 euros for small towns or villages.

**Fact:** The collèges and lycées allocation 'uniform' except REP+: main criterion is pupils per class; the Cour recommends weighing pupils' initial level and location. Section B, p.22.

> Actuellement, la logique d’allocation des moyens éducatifs est globalement uniforme (à l’exception des réseaux d’éducation prioritaire - REP+) : le critère principal est le nombre d’élèves rapporté au nombre de classes.

Atlas translation: At present, the logic of allocating educational resources is on the whole uniform (apart from the REP+ priority education networks): the main criterion is the number of pupils relative to the number of classes.

**Fact:** The départements' collège investment grant (DDEC) is a fixed sum since 2008, not linked to pupil numbers or floor area. 'Données' section, p.8.

> la dotation départementale d’équipement des collèges (DDEC), mise en place pour financer l’investissement dans les collèges, mais dont le montant, forfaitisé depuis 2008, est par conséquent décorrélé de l’évolution des effectifs de collégiens et de la superficie des bâtiments scolaires, au détriment des départements en augmentation

Atlas translation: the departmental collège equipment grant (DDEC), set up to finance investment in collèges, but whose amount, fixed as a lump sum since 2008, is consequently decoupled from the change in the number of collège pupils and the floor area of school buildings, to the detriment of the départements with rising population

### B5. Projet annuel de performances 2027, mission « Enseignement scolaire » (Annual performance plan 2027, school education mission)
- Type: budget document
- Issuer: Government (annex to the draft finance bill for 2027, tabled 1 October 2026); copy on assemblee-nationale.fr
- Date: 2026-10-01
- URL: https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128234/file/PAP%202027%20-%20Enseignement%20scolaire.pdf
- Accessed: 2026-12-19
- File: B/pap2027_es.txt
- Note: BILL, NOT ACT: this is an annex to the projet de loi de finances (PLF) for 2027, not an adopted act. The 'LFI 2026' columns are the adopted 2026 initial finance act, restated ('retraitées') by the document for comparison. Status of the 2027 bill as of 2026-12-19: see the separate entry on the legislative record.
- Note: Pensions: the programme amounts below INCLUDE the State's employer contribution to the civil-service pension account (CAS Pensions). The PAP states it per programme (see the pension facts). The Senate rapporteur gives the mission total both with and without it (see the Senate entry).
- Note: Columns of the récapitulation table (p.22): AE LFI 2026 | AE PLF 2027 | annual change | fonds de concours and produits attendus (2026, 2027) | CP LFI 2026 | CP PLF 2027 | change | FdC. Amounts in euros. Programme 143 is under the agriculture ministry; programme 214 is shared support functions.
- Note: PDF page numbers equal printed page numbers.

**Fact:** Status of the document: an annex to the draft finance law for 2027. Cover page, p.1.

> Annexe au projet de loi de finances pour 2027

Atlas translation: Annex to the finance bill for 2027

**Fact:** The LFI 2026 data are restated for comparison. Explanatory note, p.3.

> il a été décidé de retraiter, lorsque cela était pertinent, les données de la loi de finances pour 2026 dans les documents budgétaires annexés au projet de loi de finances pour 2027.

Atlas translation: it was decided to restate, where relevant, the data of the finance act for 2026 in the budget documents annexed to the finance bill for 2027.

**Fact:** Programme 140 (public premier degré), AE and CP, LFI 2026 and PLF 2027, euros. Récapitulation, p.22.

> 140 – Enseignement scolaire public du premier degré 27 909 698 125 28 524 973 930 +2,20 % 590 000 640 000 27 912 141 280 28 524 973 930

Atlas translation: 140 - Public school education, premier degré 27,909,698,125 28,524,973,930 +2.20% 590,000 640,000 27,912,141,280 28,524,973,930

**Fact:** Programme 141 (public second degré), AE and CP. Récapitulation, p.22.

> 141 – Enseignement scolaire public du second degré 40 001 674 964 40 283 734 388 +0,71 % 4 865 000 6 350 000 40 001 618 399 40 283 677 823

Atlas translation: 141 - Public school education, second degré 40,001,674,964 40,283,734,388 +0.71% 4,865,000 6,350,000 40,001,618,399 40,283,677,823

**Fact:** Programme 230 (Vie de l'élève: school life, health, social aid, inclusion), AE and CP. Récapitulation, p.22.

> 230 – Vie de l'élève 8 056 791 414 8 245 177 340 +2,34 % 1 000 000 990 000 8 060 719 293 8 252 517 134

Atlas translation: 230 - Pupil life 8,056,791,414 8,245,177,340 +2.34% 1,000,000 990,000 8,060,719,293 8,252,517,134

**Fact:** Programme 139 (private premier and second degré, under contract), AE LFI 2026, AE PLF 2027 and change (CP in the same row). Récapitulation, p.23.

> 139 – Enseignement privé du premier et du second degrés 8 870 663 738 8 939 683 705 +0,78 %

Atlas translation: 139 - Private education, premier and second degré 8,870,663,738 8,939,683,705 +0.78%

**Fact:** Programme 214 (support functions of the education, higher education and sports ministries), AE LFI 2026, AE PLF 2027 and change (CP in the same row). Récapitulation, p.23.

> 214 – Conduite et soutien des politiques de l’enseignement, de la recherche, de la jeunesse, de la vie associative et des sports 3 012 678 543 2 984 463 261 -0,94 %

Atlas translation: 214 - Steering and support of the policies of education, research, youth, community life and sport 3,012,678,543 2,984,463,261 -0.94%

**Fact:** Programme 143 (agricultural technical education, under the agriculture ministry), AE LFI 2026, AE PLF 2027 and change (CP in the same row). Récapitulation, p.24.

> 143 – Enseignement technique agricole 1 748 676 205 1 772 643 788 +1,37 %

Atlas translation: 143 - Agricultural technical education 1,748,676,205 1,772,643,788 +1.37%

**Fact:** Purpose of programme 141: public collèges and lycées, essentially personnel credits. Strategic presentation, p.72.

> Le programme 141 porte les actions et moyens de l’enseignement public du second degré, couvrant les enseignements dans les collèges et les lycées publics. Il comprend essentiellement des crédits en personnel.

Atlas translation: Programme 141 carries the actions and resources of public second-degré education, covering teaching in public collèges and lycées. It essentially comprises personnel credits.

**Fact:** Purpose of programme 139: since the Debré law, private schools meeting conditions may contract with the State; the contract opens a right to public funding covering teacher pay and the running costs of the classes under contract. Strategic presentation, p.164.

> Ce contrat ouvre à ces établissements le droit à un financement public qui couvre la rémunération des enseignants et les dépenses de fonctionnement des classes sous contrat.

Atlas translation: This contract opens to these schools the right to public funding that covers the pay of teachers and the running expenses of the classes under contract.

**Fact:** Purpose of programme 230: respect, school climate and citizenship; pupil health and quality of life. Strategic presentation, p.118.

> Le programme 230 « Vie de l’élève » retrace les actions et les moyens dédiés, d’une part, au respect de l’École, à l’égalité des chances, à l’amélioration du climat scolaire et à l’apprentissage de la responsabilité et de la citoyenneté (1er objectif de performance), et, d’autre part, à la promotion de la santé des élèves et à l’amélioration de leur qualité de vie (2d objectif).

Atlas translation: Programme 230 'Pupil life' traces the actions and resources devoted, on the one hand, to respect for the School, equality of opportunity, improvement of school climate and learning of responsibility and citizenship (1st performance objective), and, on the other hand, to promoting pupils' health and improving their quality of life (2nd objective).

**Fact:** Purpose of programme 214: support functions of the three ministries. Strategic presentation, p.218.

> porte les ressources nécessaires aux fonctions support des ministères de l’Éducation nationale (MEN), de l’Enseignement supérieur, de la Recherche et de l’Espace (MESRE), et des Sports, de la Jeunesse et de la Vie Associative (MSJVA).

Atlas translation: carries the resources needed for the support functions of the ministries of National Education (MEN), of Higher Education, Research and Space (MESRE), and of Sports, Youth and Community Life (MSJVA).

**Fact:** Purpose of programme 143: agricultural technical education, run by the agriculture ministry, 'second education system in France'. Strategic presentation, p.296.

> est une composante essentielle du service public national d’éducation et de formation en tant que deuxième système éducatif en France.

Atlas translation: is an essential component of the national public service of education and training as the second education system in France.

**Fact:** The 2019 law made instruction compulsory from age three. Action 01, p.56.

> dont l’article 11 dispose que « l’instruction est obligatoire pour chaque enfant dès l’âge de trois ans et jusqu’à l’âge de seize ans »

Atlas translation: of which article 11 provides that 'instruction is compulsory for every child from the age of three until the age of sixteen'

**Fact:** Pensions included, programme 140: the State's pension contributions inside personnel spending (title 2). Table by category, p.51.

> Contributions d'équilibre au CAS Pensions : 10 211 500 624 10 360 718 366

Atlas translation: Balancing contributions to the CAS Pensions: 10,211,500,624 10,360,718,366 (LFI 2026; PLF 2027)

**Fact:** Pensions included, programme 140: total personnel spending 28,469.7 million euros 'CAS Pensions compris'. Breakdown of personnel spending, p.51.

> Le montant des dépenses de personnel de ce programme s’élève à 28 469,7 M€ (CAS Pensions compris)

Atlas translation: The amount of personnel spending of this programme comes to 28,469.7 million euros (CAS Pensions included)

**Fact:** Pensions included, programme 141: balancing contributions to the CAS Pensions. Table by category, p.101.

> Contributions d'équilibre au CAS Pensions : 13 336 950 442 13 346 586 339

Atlas translation: Balancing contributions to the CAS Pensions: 13,336,950,442 13,346,586,339 (LFI 2026; PLF 2027)

**Fact:** MECHANISM, premier degré, national level: the programme's budget, notably posts, is split among académie operational budgets to equalise académie allocations, taking account of demography and geographic and social disparities. Indicator 2.1, p.40.

> La répartition du budget du programme, notamment des moyens en personnels, entre les budgets opérationnels de programmes académiques vise donc à assurer l’équité des dotations entre les académies, mesurée par l’indicateur 2.1 « nombre d’académies bénéficiant d’une dotation globale équilibrée parmi les 30 académies », en tenant compte à la fois de la démographie et des disparités des situations géographiques et sociales.

Atlas translation: The distribution of the programme's budget, notably of staffing resources, among the académie operational programme budgets therefore aims to ensure fairness of allocations between académies, measured by indicator 2.1 'number of académies with a balanced global allocation among the 30 académies', taking account both of demography and of the disparities of geographic and social situations.

**Fact:** MECHANISM, premier degré: the allocation model used since the 2015 start of year relies on indicators external to the school system (median taxable income per consumption unit, INSEE indicators). Indicator 2.1, p.40.

> Au niveau national, le modèle de répartition des moyens d’enseignement utilisé depuis la rentrée 2015 a pour finalité de mieux prendre en compte les inégalités sociales et territoriales, à partir d’indicateurs externes au système scolaire : revenu fiscal médian par unité de consommation, indicateurs INSEE,

Atlas translation: At national level, the model for distributing teaching resources used since the start of the 2015 school year aims to take better account of social and territorial inequalities, from indicators external to the school system: median taxable income per consumption unit, INSEE indicators,

**Fact:** MECHANISM: the premier-degré model, built by the DEPP, compares each académie's actual teacher-per-pupil ratio (P/E) with a theoretical one using a territorial criterion (INSEE urban classification) and a social criterion (median income). Indicator 2.1 method, p.41.

> Le P/E constaté de chaque académie est confronté à un P/E théorique, calculé par un modèle de répartition élaboré par la DEPP et utilisant des critères externes au système éducatif : – un critère territorial, à partir de la nouvelle classification urbaine de l’INSEE, qui permet de tenir compte de l’importance relative des territoires urbains et ruraux dans chaque académie ; – un critère social, le revenu fiscal médian par unité de consommation, pour prendre en compte la difficulté des publics scolaires propres à chaque académie.

Atlas translation: The observed P/E of each académie is compared with a theoretical P/E, calculated by a distribution model drawn up by the DEPP and using criteria external to the school system: - a territorial criterion, from the new INSEE urban classification, which makes it possible to take account of the relative importance of urban and rural territories in each académie; - a social criterion, the median taxable income per consumption unit, to take account of the difficulty of the school populations specific to each académie.

**Fact:** MECHANISM: an académie's allocation is 'balanced' when within plus or minus 3 per cent of the model's figure (premier degré). Indicator 2.1 method, p.41.

> La dotation en moyens d’enseignement d’une académie est dite équilibrée lorsque cet écart est compris entre -3 % et +3 %.

Atlas translation: An académie's allocation of teaching resources is said to be balanced when this gap lies between -3% and +3%.

**Fact:** Result: the number of académies with a balanced allocation moved from 22 in 2024 to 21 in 2025, of the 30. Indicator 2.1, p.41.

> Le « nombre d’académies bénéficiant d’une dotation globale équilibrée parmi les 30 académies » passe de 22 en 2024 à 21 en 2025.

Atlas translation: The 'number of académies with a balanced global allocation among the 30 académies' goes from 22 in 2024 to 21 in 2025.

**Fact:** Priority-education schools get extra resources on top of the general framework. Indicator 2.2, p.41.

> Ce cadre général est affiné pour des territoires spécifiques : ainsi, les écoles en éducation prioritaire bénéficient de moyens supplémentaires qui contribuent à faciliter la mise en œuvre de pratiques pédagogiques adaptées aux élèves.

Atlas translation: This general framework is refined for specific territories: thus the schools in priority education receive additional resources which help to implement teaching practices adapted to the pupils.

**Fact:** MECHANISM, second degré (programme 141): the annual distribution is meant to bring académies within plus or minus 2 per cent of over- or under-allocation; collèges and lycées allocations take account of the structure of the collège network, rural schools. Indicator, p.86.

> Les dotations académiques tiennent compte de la structure du réseau des collèges, avec une attention particulière pour les établissements implantés en zone rurale souvent avec de faibles effectifs, et des lycées. L’exercice annuel de répartition des moyens entre les académies doit permettre de faire converger celles -ci dans la fourchette de + ou -2 % de sur ou de sous-dotation et donc de prévoir une trajectoire d’augmentation progressive de cet indicateur pour atteindre en 2027 la cible de 28 académies dont la dotation serait à l’équilibre.

Atlas translation: The académie allocations take account of the structure of the collège network, with particular attention to schools located in rural areas, often with small numbers, and of the lycées. The annual exercise of distributing resources among the académies must make them converge within the range of plus or minus 2% of over- or under-allocation and thus provide for a trajectory of gradual increase of this indicator so as to reach in 2027 the target of 28 académies whose allocation would be balanced.

**Fact:** MECHANISM, second degré: the theoretical need is calculated by level of training and takes account of the cost of each type of training and of the académie's territorial and social characteristics. Indicator method, p.86.

> Le calcul théorique des besoins d’enseignement est effectué par niveau de formation (collège, lycée pré -bac, formations professionnelles, post-bac) et prend en compte le coût différencié des formations. Il prend en compte les caractéristiques territoriales et sociales de l’académie et tient compte de la fluidité des parcours des élèves.

Atlas translation: The theoretical calculation of teaching needs is made by level of training (collège, pre-bac lycée, vocational training, post-bac) and takes into account the differing cost of the training programmes. It takes into account the territorial and social characteristics of the académie and allows for the fluidity of pupils' paths.

**Fact:** MECHANISM, second degré: gaps of more than 2 per cent from the theoretical allocation mark an académie as relatively better or less well resourced. Indicator method, p.86.

> Les académies pour lesquelles l’écart à la dotation théorique est supérieur à 2 % sont considérées comme relativement :

Atlas translation: The académies for which the gap from the theoretical allocation is greater than 2% are considered as relatively: [the better resourced or the less well resourced, in the list that follows]

**Fact:** IPS in allocation (programme 139, private sector, section on social mixing): the ministry has for several years included the social position index among the indicators used to distribute resources between académies and between schools, alongside staffing ratio and demographic change. Strategic presentation of programme 139, p.164.

> La prise en compte de l’enjeu de mixité sociale et scolaire a conduit le ministère, depuis plusieurs années, à intégrer l’indice de position sociale (IPS) parmi les indicateurs utilisés pour la répartition des moyens entre les académies et entre les établissements, au même titre que le taux d’encadrement et les évolutions démographiques des effectifs d’élèves.

Atlas translation: Taking account of the stake of social and school mixing has led the ministry, for several years, to include the social position index (IPS) among the indicators used for the distribution of resources between académies and between schools, in the same way as the staffing ratio and the demographic changes in pupil numbers.

**Fact:** Falling pupil numbers: 1.7 million fewer pupils by 2035; the ministry began an experiment in 18 départements with multi-year demographic projection, and local work on the school map (carte scolaire). Mission presentation, p.33.

> Alors que le système éducatif devrait compter 1,7 million d’élèves en moins d’ici 2035, le ministère de l’Éducation nationale a ainsi engagé une expérimentation dans 18 départements reposant sur une projection démographique pluriannuelle et sur une réflexi on sur l’accessibilité scolaire. Les acteurs de ces territoires travaillent ensemble la carte scolaire au regard de différents critères, notamment les effectifs attendus et les contraintes de transport.

Atlas translation: While the education system is expected to have 1.7 million fewer pupils by 2035, the ministry of National Education has thus launched an experiment in 18 départements based on a multi-year demographic projection and on a reflection on school accessibility. The actors of these territories work together on the school map in the light of various criteria, notably the expected numbers and transport constraints.

**Fact:** Compulsory schooling at age 3: State resources to communes whose compulsory running costs for schools rose. Programme 230, action 07, p.160.

> L’article 17 de la loi n° 2019-791 du 26 juillet 2019 a prévu que l’État attribue des ressources aux communes dont les dépenses obligatoires de fonctionnement relatives aux écoles préélémentaires et élémentaires ont augmenté par rapport à l’année scolaire 2018-2019, en raison de l’extension de l’instruction obligatoire.

Atlas translation: Article 17 of law no. 2019-791 of 26 July 2019 provided that the State allocates resources to the communes whose compulsory running expenses relating to nursery and elementary schools have increased compared with the 2018-2019 school year, because of the extension of compulsory instruction.

**Fact:** MECHANISM, carte scolaire in the premier degré: prepared and executed in each circonscription by the IEN (inspecteur de l'Éducation nationale), who works under the DASEN. Section on IEN, p.68.

> Les IEN préparent et exécutent les actes d’administration et de gestion de leur circonscription, en particulier la carte scolaire et la gestion des personnels.

Atlas translation: The IEN prepare and carry out the administrative and management acts of their circonscription, in particular the school map and the management of staff.

**Fact:** Overseas: the académies of Guyane and Mayotte, strongly under-allocated, are not expected to return to balanced allocation by 2029. Indicator, p.86.

> Les académies de Guyane et de Mayotte, fortement déficitaires, ne pourront probablement pas, à horizon 2029, retourner à l’équilibre

Atlas translation: The académies of Guyane and Mayotte, strongly under-allocated, will probably not be able to return to balance by 2029

### B6. Projet de loi de finances pour 2027 : Enseignement scolaire (rapport spécial, commission des finances)  (Finance bill for 2027: School education, special report of the Senate finance committee)
- Type: parliamentary report
- Issuer: Sénat, commission des finances (rapporteur spécial)
- Date: 2026-10-28 (committee meeting; report published on the Senate site)
- URL: https://www.senat.fr/rap/l26-156-314/l26-156-314.html
- Accessed: 2026-12-19
- File: B/senat_rap_es2027.txt
- Note: Commentary by a Senate rapporteur on the BILL as tabled; it contains the rapporteur's views (for example that more posts could be cut). Quote only the figures and descriptions, not the recommendations, as fact. HTML page: no page numbers, so pinpoints are by section heading.
- Note: Gives mission totals WITH and WITHOUT the employer pension contribution (CAS 'Pensions'), which the PAP table does not total.

**Fact:** Mission total in the bill (PLF 2027), excluding pension contribution: AE and CP, against LFI 2026. Section I.A.

> Les crédits de la mission « Enseignement scolaire » s'élèvent en PLF 2027, à structure courante, à 65,422 milliards d'euros en autorisations d'engagement (AE) et à 65,532 milliards d'euros en crédits de paiement (CP) hors contribution au compte d'affectation spéciale (CAS) « Pensions », contre respectivement 64,44 milliards d'euros et 64,46 milliards d'euros en loi de finances initiale (LFI) pour 2026.

Atlas translation: The credits of the 'School education' mission amount in the 2027 bill, on a current-structure basis, to 65.422 billion euros in commitment authorisations (AE) and 65.532 billion euros in payment appropriations (CP), excluding the contribution to the 'Pensions' special account (CAS), against respectively 64.44 billion euros and 64.46 billion euros in the initial finance act (LFI) for 2026.

**Fact:** Mission total in the bill, pension contribution included. Section I.A.

> En y incluant la contribution au CAS « Pensions », la mission atteint 90,75 milliards d'euros en AE et 90,86 milliards d'euros en CP

Atlas translation: Including the contribution to the CAS 'Pensions', the mission reaches 90.75 billion euros in AE and 90.86 billion euros in CP

**Fact:** Amount the education ministry pays into the civil-service pension account for its staff: 25.3 billion euros. Section I.A.

> C'est le montant versé par l'éducation nationale au CAS « Pensions » au titre des retraites de ses fonctionnaires.

Atlas translation: This is the amount paid by national education to the CAS 'Pensions' on account of the pensions of its civil servants.

**Fact:** The mission is mostly personnel spending: 92.3 per cent of mission spending excluding pensions. Section I.B.

> La mission « Enseignement scolaire » a la particularité d'être essentiellement constituée de dépenses de personnel (titre 2), qui correspondent à 92,3 % des dépenses de la mission, hors CAS « Pensions ».

Atlas translation: The 'School education' mission has the particularity of being essentially made up of personnel spending (title 2), which corresponds to 92.3% of the mission's spending, excluding the CAS 'Pensions'.

**Fact:** Post creations and cuts in the bill: 3,303 jobs created (3,341 trainee-teacher posts) offset in part by 1,588 teacher posts cut (596 premier degré, 992 second degré). Section I.D.

> Toutefois, la création des postes de stagiaires est partiellement compensée par la suppression de 596 ETP d'enseignants du premier degré et de 992 ETP d'enseignants du second degré, soit un total de 1 588 ETP d'enseignants supprimés

Atlas translation: However, the creation of trainee posts is partly offset by the elimination of 596 FTE teachers in the premier degré and 992 FTE teachers in the second degré, that is, a total of 1,588 FTE teachers eliminated

**Fact:** Falling pupil numbers, the 'strict' demographic cut the rapporteur computed, versus the cut proposed (computation by the rapporteur, not a legal figure). Section I.D.

> La baisse proposée par le présent PLF de 3 644 ETP d'enseignants est quatre fois plus faible que la reprise démographique prévue

Atlas translation: The reduction proposed by this bill of 3,644 FTE teachers is four times smaller than the demographic recovery planned

**Fact:** Experiment since 2026 in 18 départements: a five-year school map built with the territories. Section I.D.

> Le ministère de l'éducation nationale a engagé en 2026 une méthode de concertation avec les territoires dans 18 départements

Atlas translation: The ministry of national education launched in 2026 a method of consultation with the territories in 18 départements

**Fact:** Priority education map not updated since 2015; about 2.6 billion euros a year (rapporteur's view that the map must be revised). Section D.

> L'éducation prioritaire représente un enjeu financier majeur pour les finances publiques, puisque près de 2,6 milliards d'euros y sont consacrés chaque année.

Atlas translation: Priority education represents a major financial stake for public finances, since nearly 2.6 billion euros are devoted to it each year.

### B7. L’enseignement privé sous contrat (Private education under contract)
- Type: audit report
- Issuer: Cour des comptes (rapport public thématique)
- Date: 2023-06-01
- URL: https://www.ccomptes.fr/fr/publications/lenseignement-prive-sous-contrat
- Accessed: 2026-12-19
- File: B/cc_prive2023.txt
- Note: PDF: https://www.ccomptes.fr/system/files/2023-05/20230601-enseignement-prive-sous-contrat.pdf
- Note: Data are 2020-2022 (2021 for pupil shares, 2022 for the 8 billion euros). Also CANDIDATE 3 for revenue shares, but only for the funding of establishments by sector and level (State share 59 % premier degré and 74 % second degré for public establishments; 55 % and 68 % for private under contract), taken by the Cour from DEPP RERS 2022 for 2020. Definition of 'financement' is the Cour's graph 'répartition du financement des établissements publics et privés subventionnés selon l'origine en 2020'; the figures are in the text of the synthesis, the graph itself is an image.
- Note: PDF page numbers equal printed page numbers.

**Fact:** State funds to under-contract private schools: 8 billion euros in 2022, in programme 139, paying teachers and the forfait d'externat. Synthesis, p.10.

> Les moyens consacrés par l’État à ces établissements sont regroupés, au sein du budget de l’État, dans le programme 139 – Enseignement privé sous contrat de la mission interministérielle Enseignement scolaire (MIES). S’élevant à 8 Md€ en 2022, ces crédits financent à la fois la rémunération des enseignants et le forfait d’externat versé aux établissements du second degré , destiné à couvrir leurs charges de personnels de vie scolaire.

Atlas translation: The resources devoted by the State to these establishments are grouped, within the State budget, in programme 139 - Private education under contract of the interministerial mission School Education (MIES). Amounting to 8 billion euros in 2022, these credits finance both the pay of teachers and the forfait d'externat paid to second-degré establishments, intended to cover their school-life staff costs.

**Fact:** Share of funding from the State: 55 % (premier degré) and 68 % (second degré) for private under-contract establishments; 59 % and 74 % for public ones; families 22 % and 23 % (private). Synthesis, p.10.

> De manière globale, le financement apporté par l’État aux établissements privés sous contrat est prépondérant dans leur mo dèle économique : 55 % pour le 1 er degré et 68 % pour le 2 nd degré. Cette part de financement est peu différente de celle observée pour les établissements publics, dont l’État assure respectivement 59 % et 74 % du financement. La part revenant aux familles s’élève à 22 % dans le 1 er degré et à 23 % dans le 2nd degré.

Atlas translation: Overall, the funding provided by the State to private establishments under contract is predominant in their economic model: 55% for the 1st degré and 68% for the 2nd degré. This share of funding is little different from that observed for public establishments, for which the State provides 59% and 74% respectively. The share coming from families is 22% in the 1st degré and 23% in the 2nd degré.

**Fact:** Pupil share of private under contract: from 16.55 % in 2011 to 16.97 % in 2021; 13.39 % in the premier degré and 21.3 % in collège in 2021. Synthesis, p.11.

> La proportion des élèves de l’enseignement privé sous contrat connaît une relative stabilité depuis plusieurs décennies, avec une part des effectifs totaux qui augmente toutefois de 16,55 % en 2011 à 16,97 % en 2021. Traditionnellement, cette part est plus faible dans le 1 er degré (13,39 % en 2021) et plus forte dans le 2 nd degré (21,3 % pour le collège, 21,2 % pour les lycées d’enseignement général et technologique et 19,3 % pour les lycées professionnels en 2021).

Atlas translation: The proportion of pupils in private education under contract has shown relative stability for several decades, with a share of total enrolments that nevertheless rose from 16.55% in 2011 to 16.97% in 2021. Traditionally, this share is lower in the 1st degré (13.39% in 2021) and higher in the 2nd degré (21.3% for the collège, 21.2% for general and technological lycées and 19.3% for vocational lycées in 2021).

**Fact:** The 'ratio of 20 %' is an unwritten rule: ratio of pupils in private under-contract schools to pupils in public ones, used to set budget resources under the parity principle. Section on ratio, p.47.

> Le « ratio de 20 % », règle non écrite, s’entend donc comme le rapport entre les élèves scolarisés dans les établissem ents d’enseignement privés sous contrat et les effectifs d’élèves des établissements publics. Il ne s’agit donc pas de 20 % de l’ensemble des élèves de l’enseignement scolaire. Ce taux est utilisé pour la communication autour du calcul des moyens votés en loi de finances pour les établissements d’enseignement privés dans le cadre de l’application du principe de parité (article L. 442– 14).

Atlas translation: The '20% ratio', an unwritten rule, thus means the ratio between pupils enrolled in private establishments under contract and the number of pupils in public establishments. It is therefore not 20% of all school pupils. This rate is used in communication about the calculation of the resources voted in the finance act for private teaching establishments in applying the principle of parity (article L. 442-14).

**Fact:** Forfait d'externat defined (article L. 442-9 of the Education Code): a lump-sum contribution to the pay of non-teaching staff, equal to what the State pays its own non-teaching staff in public collèges and lycées. Synthesis box, p.35.

> Le forfait d’externat (art. L. 442-9 du code de l’éducation) est une participation forfaitaire aux dépenses de personnels non enseignants rémunérés par les établissements d’enseignement privés, versée au titre de chacun de leurs élèves inscrits dans une classe sous contrat d’association avec l’État. Le montant de cette participation correspond à la rémunération que l’État verse à ses personnels non enseignants affectés dans les collèges et les lycées publics, au seul titre de leurs activités liées à l’externat des collégiens et lycéens qui y sont scolarisés (personnels de direction, administratifs, de vie scolaire, de laboratoire, sociaux et santé).

Atlas translation: The forfait d'externat (art. L. 442-9 of the Education Code) is a lump-sum contribution to the costs of non-teaching staff paid by private teaching establishments, paid for each of their pupils enrolled in a class under association contract with the State. The amount of this contribution corresponds to the pay that the State gives to its non-teaching staff assigned to public collèges and lycées, solely for their activities linked to the day-school side of the collégiens and lycéens enrolled there (management, administrative, school life, laboratory, social and health staff).

**Fact:** Division with local authorities: the collectivités pay the part for the staff transferred by decentralisation and the 'matériel' part, except in three overseas territories where the State pays. p.35.

> Les collectivités territoriales prennent en charge la part des personnels qui leur ont été transférés dans le cadre de la décentralisation (personnels techniques et ouvriers) et la part matérielle du forfait, à l’exceptio n de Saint -Pierre et Miquelon, de la Polynésie française et de Mayotte, restées à la charge de l’État.

Atlas translation: The local authorities bear the share for the staff who were transferred to them under decentralisation (technical and manual staff) and the materials share of the forfait, with the exception of Saint-Pierre-et-Miquelon, French Polynesia and Mayotte, which have remained the State's charge.

**Fact:** Programme 139 spending in 2022: intervention spending 812.72 million euros, mostly the forfait d'externat (685.4 million euros). Description of programme, p.34.

> Les dépenses d’intervention constituent le second poste de dépenses (812,72 M€). Elles sont essentiellement destinées à financer le forfait d’externat (685,4 M€), les bourses des élèves du second degré (77,8 M€) et les fonds sociaux (4,7 M€).

Atlas translation: Intervention spending is the second item of expenditure (812.72 million euros). It is essentially intended to finance the forfait d'externat (685.4 million euros), second-degré pupils' scholarships (77.8 million euros) and social funds (4.7 million euros).

**Fact:** Average forfait d'externat paid by the State per pupil: collège 528 euros in 2020-2021 (table 24; note the table header lists years 2014-2015 to 2020-2021). Annex, p.123.

> Tableau n° 24 : le forfait d’externat moyen par élève, en € 2014-2015 2015-2016 2016-2017 2017-2018 2018-2019 2019-2020 2020-2021 Collège 513 517 522 522 527 530 528

Atlas translation: Table no. 24: the average forfait d'externat per pupil, in euros: 2014-2015 2015-2016 2016-2017 2017-2018 2018-2019 2019-2020 2020-2021 Collège 513 517 522 522 527 530 528

**Fact:** The Goblet law (1886), in the Cour's account of public aid to PRIVATE schools: primary schools (private) cannot receive aid from communes or other authorities beyond the forfait communal. Section on the aid regime, p.22.

> En application de la loi du 30 octobre 1886, dite loi Goblet, les écoles primaires ne peuvent recevoir aucune aide de la part des communes ni des autres collectivités, en dehors du forfait communal.

Atlas translation: Under the law of 30 October 1886, known as the Goblet law, primary schools may receive no aid from the communes or from the other authorities, apart from the forfait communal.

**Fact:** IPS in allocation to private schools between académies since 2023. Section on mixing, p.100.

> Depuis 2023, la moyenne des IPS des établissements privés sous contrat est prise en compte pour chaque académie.

Atlas translation: Since 2023, the average IPS of the private establishments under contract is taken into account for each académie.

### B8. Rapport sur la proposition de loi visant à garantir la transparence du calcul des contributions des collectivités territoriales au financement des établissements d’enseignement privés sous contrat d’association, n° 2925 (Report on the bill to make transparent how local authorities' contributions to private schools under association contract are calculated)
- Type: parliamentary report
- Issuer: Assemblée nationale, commission des affaires culturelles et de l’éducation (rapporteur Maxime Michelet; bill tabled by members of the UDR group)
- Date: 2026-06-16
- URL: https://www.assemblee-nationale.fr/dyn/17/rapports/cion-cedu/l17b2925_rapport-fond.pdf
- Accessed: 2026-12-19
- File: B/an_rapport2925.txt
- Note: A committee report on a PRIVATE MEMBER'S BILL (n° 2786, tabled 12 May 2026), adopted by the committee on 16 June 2026 with modifications. It is advocacy for the bill; the figures on under-funding come from the Catholic school management federation (Fnogec), an interested party, not from the State. The dossier page on assemblee-nationale.fr (fetched 2026-12-19) shows only the committee stage; the plenary debate announced for 25 June 2026 is not recorded there, so its outcome is NOT established.
- Note: PDF page numbers equal printed page numbers.

**Fact:** MECHANISM, parity: from the Debré law, public funding of under-contract private schools is set 'à parité': operating costs of the classes are financed on the same terms as public classes (article L. 442-5 of the Education Code). Avant-propos, p.5.

> En effet, l’obligation de « parité du financement » entre l’école publique et les écoles privées est inscrite dans le droit depuis 1959.

Atlas translation: Indeed, the obligation of 'parity of funding' between the public school and the private schools has been written into law since 1959.

**Fact:** MECHANISM, premier degré: the common rule in article L. 442-5 makes communes bear the operating costs of the classes not already financed by the State. Section I.A, p.10.

> Ainsi, pour les classes du premier degré, le droit c ommun posé par l’article L. 442-5 du code de l’éducation s’appliqu e, amenant les communes à prendre en charge « les dépenses de fonctionnement » des classes qui ne sont pas déjà financées par l’État.

Atlas translation: Thus, for premier-degré classes, the common law laid down by article L. 442-5 of the Education Code applies, leading the communes to bear the 'operating expenses' of the classes that are not already financed by the State.

**Fact:** State-paid part: nearly 90 per cent of programme 139 credits go to teaching staff pay. Section I.A, p.10.

> Il convient de relever que près de 90 % des crédits de ce programme sont consacrés à la rémunération des personnels chargés d’une mission d’enseignement

Atlas translation: It should be noted that nearly 90% of the credits of this programme are devoted to the pay of the staff in charge of a teaching mission

**Fact:** State-paid part, amount: 7.9 billion euros in 2025 for these teacher pay costs (note 1, citing the ministry's financial affairs directorate). Section I.A, p.10, note 1.

> En 2025 le montant de ces dépenses représentait 7,9 milliards d’euros d’après la direction des affaires financières du ministère de l’Éducation .

Atlas translation: In 2025 the amount of this spending represented 7.9 billion euros according to the financial affairs directorate of the Ministry of Education.

**Fact:** Fnogec's (Catholic school management federation) estimate of annual shortfall: more than 900 million euros, of which 609 million linked to the forfait d'externat alone. Section I.C, p.19. An interested party's estimate.

> Ainsi la Fédération nationale des organismes de gestion de l’enseignement catholique (Fnogec) a estimé à plus de 900 millions d’euros le manque à gagner annuel pour ses établissements, soit environ 450 euros par élève, dont 609 millions sont liés à la seule question du montant du forfait d’externat.

Atlas translation: Thus the National Federation of Catholic Education Management Bodies (Fnogec) estimated at more than 900 million euros the annual shortfall for its establishments, about 450 euros per pupil, of which 609 million are linked to the sole question of the amount of the forfait d'externat.

**Fact:** Gap between collectivités in the forfait: 'estimated from one to thirty times' for the communal block (rapporteur's comment on article 1). Section on article 1, p.20.

> Cette publication annuelle rendrait notamment compt e des écarts de financement entre les collectivités – estimés de un à trente fois le montant du forfait s’agissant du bloc communal

Atlas translation: This annual publication would in particular give an account of the funding gaps between local authorities - estimated at from one to thirty times the amount of the forfait for the communal block

**Fact:** What the bill proposes: an annual public disclosure by local authorities of the amounts and the calculation of their contributions for private schools under association contract (committee text, 16 June 2026). Avant-propos, p.6.

> Dans ce contexte, la présente proposition de loi cré e une obligation de publicité des montants et des modalités de calcul des financements forfaitaires versés par les collectivités territoriales au bénéfi ce de l’enseignement privé sous contrat.

Atlas translation: In this context, the present bill creates an obligation of publicity of the amounts and of the methods of calculation of the lump-sum funding paid by the local authorities for the benefit of private education under contract.

### B9. Question écrite n° 11712 : Forfait d’externat aux établissements privés sous contrat (Written question 11712: forfait d’externat to private schools under contract) - ministry answer
- Type: agency document
- Issuer: Assemblée nationale (question by Maxime Michelet; answer by the education ministry, JO of 21 July 2026, p. 6904)
- Date: 2026-07-21 (answer); question 2025-12-16
- URL: https://questions.assemblee-nationale.fr/q17/17-11712QE.htm
- Accessed: 2026-12-19
- File: B/an_qe11712.txt
- Note: An official ministry answer, which gives the State's position on who pays the forfait: the question itself quotes Fnogec figures (interested party).

**Fact:** Who pays the forfaits: communes or intercommunal bodies for schools, départements for collèges, régions for lycées, based on actual spending on the corresponding public classes. Answer.

> Le versement des forfaits qui découlent des dispositions du code de l'éducation incombe aux collectivités territoriales concernées : commune ou établissement public de coopération intercommunale pour les écoles, département pour les collèges et région pour les lycées, en fonction des dépenses effectivement réalisées pour le fonctionnement de ces classes dans l'enseignement public.

Atlas translation: The payment of the forfaits that arise from the provisions of the Education Code falls to the local authorities concerned: commune or intercommunal public body for schools, département for collèges and region for lycées, according to the expenses actually incurred for the running of these classes in public education.

**Fact:** The ministry says it has no data to check the Fnogec estimate of 900 million euros. Answer.

> Le ministère de l'éducation nationale ne dispose pas de données permettant de vérifier cette estimation.

Atlas translation: The ministry of national education does not have data that would allow this estimate to be verified.

**Fact:** Why forfaits differ between places: they follow what each authority spends on its own public schools (free administration of local authorities); a national floor would imply a floor for public schools too. Answer.

> Si des différences peuvent exister dans le montant des forfaits versés entre territoires, elles découlent en premier lieu de différences de financement des établissements d'enseignement publics par les collectivités concernées. Ces dernières décident en effet, en application du principe de la libre administration des collectivités territoriales, des dépenses qu'elles souhaitent engager au titre des dotations de fonctionnement des établissements scolaires.

Atlas translation: If differences may exist in the amount of the forfaits paid between territories, they arise in the first place from differences in the funding of public establishments by the local authorities concerned. The latter decide in fact, in application of the principle of the free administration of local authorities, on the spending they wish to commit as operating grants of school establishments.

### B10. Question écrite n° 14258 : Refonte de la carte d’éducation prioritaire - réponse du ministère (Written question 14258: Overhaul of the priority education map - ministry answer)
- Type: agency document
- Issuer: Assemblée nationale (question by Christelle Minard; answer by the education ministry, JO of 30 June 2026, p. 5963)
- Date: 2026-06-30 (answer); question 2026-04-14
- URL: https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE14258
- Accessed: 2026-12-19
- File: B/an_qe14258.txt
- Note: Official ministry statement on the state of the priority education map and the 2026 targeted measures. CONFLICT with the Cour des comptes on which index built the 2014 map: see Conflicts.

**Fact:** The ministry's description of the basis of the map (reform of 2014, circular 2014-077 of 4 June 2014): objective social indicators such as the IPS, priority-neighbourhood characteristics and number of scholarship pupils. Answer.

> La carte de l'éducation prioritaire repose sur la réforme engagée en 2014 et explicitée dans la circulaire n° 2014-077 du 4 juin 2014, qui a structuré les réseaux d'éducation prioritaire (REP) et les réseaux d'éducation prioritaire renforcés (REP+) autour d'indicateurs sociaux objectivés tels que l'indice de position sociale (IPS), les caractéristiques des quartiers prioritaires de la politique de la ville (QPV) et le nombre d'élèves boursiers.

Atlas translation: The priority education map rests on the reform begun in 2014 and set out in circular no. 2014-077 of 4 June 2014, which structured the priority education networks (REP) and the reinforced priority education networks (REP+) around objectified social indicators such as the social position index (IPS), the characteristics of the priority neighbourhoods of urban policy (QPV) and the number of scholarship pupils.

**Fact:** Map not revised since 2014; the 2026-2027 electoral calendar does not allow the 15 to 18 months of work; targeted measures from the 2026 school year for 21 collèges and 69 schools in 11 académies. Answer.

> La carte de l'éducation prioritaire n'ayant pas été révisée depuis 2014, et le calendrier électoral de 2026-2027 ne permettant pas d'engager ce chantier (15 à 18 mois de travail), le ministère a choisi d'apporter dès la rentrée 2026 des réponses ciblées aux situations les plus urgentes : 21 collèges et 69 écoles dans 11 académies bénéficieront d'une attention particulière

Atlas translation: The priority education map not having been revised since 2014, and the 2026-2027 electoral calendar not allowing this project to be started (15 to 18 months of work), the ministry chose to provide, from the 2026 school year, targeted responses to the most urgent situations: 21 collèges and 69 schools in 11 académies will receive particular attention

**Fact:** The 'contrats locaux d'accompagnement' (CLA): three-year contracts set by académie authorities for schools socially close to priority education, now in 14 académies. Answer.

> Parmi ceux-ci, les contrats locaux d'accompagnement (CLA), expérimentés à la rentrée 2021, apportent une réponse proportionnée et différenciée aux écoles socialement proches de l'éducation prioritaire ou ayant des besoins particuliers. Établis pour trois ans par les autorités académiques, ils visent à intensifier la prise en charge éducative des élèves. Initialement lancés dans trois académies, ils couvrent désormais 14 académies, dont les cinq académies ultramarines.

Atlas translation: Among these, the local support contracts (CLA), trialled at the 2021 start of the school year, provide a proportionate and differentiated response to schools socially close to priority education or having particular needs. Established for three years by the académie authorities, they aim to intensify the educational support given to pupils. Initially launched in three académies, they now cover 14 académies, including the five overseas académies.

### B11. Question écrite : Nécessaire mise à jour de la carte de l’éducation prioritaire (Written question: necessary update of the priority education map) - ministry answer
- Type: agency document
- Issuer: Sénat (question by Hervé Maurey; answer by the education ministry published 10 December 2026)
- Date: 2026-12-10
- URL: https://www.senat.fr/questions/base/2026/qSEQ260308171.html
- Accessed: 2026-12-19
- File: B/sen_q_carteEP.txt
- Note: The most recent official statement found (nine days before today) on when the priority education map may be revised.

**Fact:** No complete update of the map has been published since the 2014 reform. Answer, 10 December 2026.

> Depuis cette réforme, aucune actualisation complète n'a été publiée.

Atlas translation: Since this reform, no complete update has been published.

**Fact:** Timing: the regulatory operations for staff require a delay that will not allow an effective revision of the map before the 2027 school year. Answer, 10 December 2026.

> S'agissant du calendrier, les différentes opérations réglementaires pour les personnels enseignants et non enseignants nécessitent un délai qui ne permettra pas une révision effective de la carte de l'éducation prioritaire avant la rentrée scolaire 2027.

Atlas translation: As for the calendar, the various regulatory operations for teaching and non-teaching staff require a delay that will not allow an effective revision of the priority education map before the 2027 school year.

### B12. Projet de loi de finances pour 2027 : dossier législatif du Sénat (Finance bill for 2027: Senate legislative file)
- Type: parliamentary report
- Issuer: Sénat
- Date: Page as fetched 2026-12-19 (stages to 2026-12-18)
- URL: https://www.senat.fr/dossier-legislatif/pjlf2027.html
- Accessed: 2026-12-19
- File: B/sen_dossier_pjlf2027.txt
- Note: STATUS OF THE 2027 BILL as of 2026-12-19, per the Senate and Assemblée nationale files: the bill is NOT YET a law in any source I opened. Its text was considered adopted by the Assemblée nationale in final reading (Senate file: 18 December 2026); the Assemblée's own file lists the final-reading stage on 16 December. I found no promulgation and could not check for a referral to the Constitutional Council (not on the pages fetched).
- Note: CONFLICT on the final-reading date (16 vs 18 December): see Conflicts.

**Fact:** The Senate rejected the new-reading text by a preliminary question on 16 December 2026. Stage 'Nouvelle lecture au Sénat'.

> Texte n° 48 (2026-2027) rejeté par l'adoption d'une question préalable le 16 décembre 2026

Atlas translation: Text no. 48 (2026-2027) rejected by the adoption of a preliminary question on 16 December 2026

**Fact:** Final reading: the text 'considered adopted definitively' by the Assemblée nationale on 18 December 2026. Stage 'Lecture définitive'.

> Texte n° 413 considéré comme adopté définitivement par l'Assemblée nationale le 18 décembre 2026

Atlas translation: Text no. 413 considered adopted definitively by the Assemblée nationale on 18 December 2026

### B13. Projet de loi de finances pour 2027 : « La loi en clair » (Finance bill for 2027: 'The law in plain terms', Senate)
- Type: parliamentary report
- Issuer: Sénat
- Date: Page as fetched 2026-12-19 (covers to 9 December 2026)
- URL: https://www.senat.fr/travaux-parlementaires/textes-legislatifs/la-loi-en-clair/projet-de-loi-de-finances-pour-2027.html
- Accessed: 2026-12-19
- File: B/senat_plf2027.txt
- Note: What the Senate changed on the school mission in first reading (before the joint committee failed); the final content depends on the final reading. Not a final text.

**Fact:** The Senate's first-reading changes to the school education mission: 867 second-degré posts to create 10,000 BTS places and cap seconde classes at 28; 920 replacement-teacher posts. Section on missions.

> Mission Enseignement scolaire : crédits adoptés - création de 867 emplois équivalents temps plein dans le second degré, afin de créer 10 000 places de BTS et de plafonner le nombre d'élèves par classe de seconde à 28 - création de 920 emplois équivalents temps plein d'enseignants remplaçants

Atlas translation: School education mission: credits adopted - creation of 867 full-time-equivalent posts in the second degré, in order to create 10,000 BTS places and to cap the number of pupils per seconde class at 28 - creation of 920 full-time-equivalent replacement teacher posts

**Fact:** The joint committee on the bill failed to reach agreement on 9 December 2026. Introduction.

> n'est pas parvenue à un accord sur les dispositions du texte restant en discussion.

Atlas translation: did not reach an agreement on the provisions of the text still under discussion.

### B14. Projet de loi de finances pour 2027 : dossier législatif de l’Assemblée nationale (Finance bill for 2027: Assemblée nationale file)
- Type: parliamentary report
- Issuer: Assemblée nationale
- Date: Page as fetched 2026-12-19
- URL: https://www.assemblee-nationale.fr/dyn/17/dossiers/PLF_2027
- Accessed: 2026-12-19
- File: B/an_plf2027.txt
- Note: Lists the 'Projets annuels de performances' per mission among the annexes (the PAP used in the budget entry). Shows the final-reading stage dated 16 December 2026 (compare the Senate file, 18 December).

**Fact:** New reading: the bill was considered adopted by the Assemblée nationale under article 49, paragraph 3 of the Constitution (no vote) on 16 December 2026 (text no. 410). Dossier, stage 'Nouvelle lecture'.

> Projet de loi de finances pour 2027, considéré comme adopté par l'Assemblée nationale en application de l'article 49, alinéa 3 de la Constitution, en nouvelle lecture le 16 décembre 2026, T.A. n° 410

Atlas translation: Finance bill for 2027, considered adopted by the Assemblée nationale under article 49, paragraph 3 of the Constitution, in new reading on 16 December 2026, adopted text no. 410

### B15. Adoption en nouvelle lecture du projet de loi de finances pour 2027, après engagements de la responsabilité du Gouvernement et rejets des motions de censure (49.3) (Adoption in new reading of the 2027 finance bill)
- Type: parliamentary report
- Issuer: Assemblée nationale (news item)
- Date: 2026-12-16
- URL: https://www.assemblee-nationale.fr/dyn/actualites-accueil-hub/adoption-en-nouvelle-lecture-du-projet-de-loi-de-finances-pour-2027-apres-engagements-de-la-responsabilite-du-gouvernement-et-rejets-des-motions-d
- Accessed: 2026-12-19
- File: B/an_nouvelle_lecture.txt
- Note: News item on the Assemblée's site, not a legislative text.

**Fact:** The Assemblée's own account of the vote: the bill is 'considered adopted in new reading' after two no-confidence motions were rejected. News item of 16 December 2026.

> ce dernier est considéré comme adopté en nouvelle lecture.

Atlas translation: the latter is considered adopted in new reading.

### B16. Rapport sur la situation des finances publiques locales, annexe au projet de loi de finances pour 2027 (Report on the situation of local public finances, annex to the 2027 finance bill)
- Type: budget document
- Issuer: Government (annex to the PLF 2027; copy on assemblee-nationale.fr)
- Date: 2026-10-01 (file dated 2026-09-30)
- URL: https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128183/file/PLF%202027%20-%20Rapport%20sur%20la%20situation%20des%20finances%20publiques%20locales.pdf
- Accessed: 2026-12-19
- File: B/an_jaune_fpl2027.txt
- Note: Bill documents: PLF 2027 columns are proposals, LFI columns are adopted acts. Amounts for the school-related State transfers are in millions of euros, as printed (AE=CP). The DGF is the general-purpose grant; this document does not say what share of it relates to schools.
- Note: PDF page numbers equal printed page numbers.

**Fact:** MECHANISM: State levies on revenue (PSR) are mostly operating grants (DGF) but some go to local investment sections, including the regional school equipment grant (DRES) and the départements' collège equipment grant (DDEC). Section on PSR, p.49.

> La majeure partie des PSR au profit des collectivités territoriales a pour objet de concourir aux dépenses de fonctionnement des collectivités territoriales bénéficiaires ; tel est en particulier le cas de la dotation globale de fonctionnement. Toutefois, certains PSR sont versés dans la section d’investissement des collectivités, notamment le FCTVA, la dotation régionale d’équipement scolaire (DRES) ou encore la dotation départementale d’équipement des collèges (DDEC).

Atlas translation: Most of the PSR for the benefit of local authorities are intended to contribute to the operating spending of the beneficiary local authorities; this is in particular the case of the global operating grant (DGF). However, some PSR are paid into the investment section of the local authorities, notably the FCTVA, the regional school equipment grant (DRES) or the departmental collège equipment grant (DDEC).

**Fact:** Header of the table of levies on State revenue, LFI 2018 to PLF 2027, in millions of euros (AE=CP). Figure 34, p.52.

> AE=CP ; en M€ LFI 2018 LFI 2019 LFI 2020 LFI 2021 LFI 2022 LFI 2023 LFI 2024 LFI 2025 LFI 2026 PLF 2027

Atlas translation: AE=CP; in millions of euros LFI 2018 LFI 2019 LFI 2020 LFI 2021 LFI 2022 LFI 2023 LFI 2024 LFI 2025 LFI 2026 PLF 2027

**Fact:** DGF (general-purpose grant, all uses): 27,406 million euros in LFI 2026 and 27,543 in the PLF 2027. Figure 34, p.52.

> Dotation globale de fonctionnement (DGF) 26960 26948 26847 26758 26 798 26 931 27 245 27 395 27 406 27 543

Atlas translation: Global operating grant (DGF) 26960 26948 26847 26758 26 798 26 931 27 245 27 395 27 406 27 543

**Fact:** Teachers' housing special grant (DSI): 4 million euros in LFI 2026, 3 in the PLF 2027, falling every year since 2018 (13). Figure 34, p.52.

> Dotation spéciale instituteur (DSI) 13 11 8 7 6 5 5 4 4 3

Atlas translation: Special teachers' grant (DSI) 13 11 8 7 6 5 5 4 4 3

**Fact:** Départements' collège equipment grant (DDEC): 326 million euros every year, LFI 2018 to PLF 2027. Figure 34, p.52.

> Dotation départementale d'équipement des collèges (DDEC) 326 326 326 326 326 326 326 326 326 326

Atlas translation: Departmental collège equipment grant (DDEC) 326 326 326 326 326 326 326 326 326 326

**Fact:** Regions' school equipment grant (DRES): 661 million euros every year, LFI 2018 to PLF 2027. Figure 34, p.52.

> Dotation régionale d'équipement scolaire (DRES) 661 661 661 661 661 661 661 661 661 661

Atlas translation: Regional school equipment grant (DRES) 661 661 661 661 661 661 661 661 661 661

**Fact:** DETR (rural equipment grant, general local investment, not schools-specific in this document): raised from 615 million euros in the LFI 2016 to 1,046 million euros a year since the LFI 2018. Section on investment grants.

> La montée en charge de la DETR, passée de 615 M€ en LFI 2016 à 1 046 M€ par an depuis la LFI 2018.

Atlas translation: The build-up of the DETR, from 615 million euros in the LFI 2016 to 1,046 million euros a year since the LFI 2018.

**Fact:** DSI: the PLF figure is 3.1 million euros, 0.5 million less than the LFI 2026, because the number of beneficiaries is falling mechanically. Notes on levies on revenue.

> Le montant de la dotation spéciale pour le logement des instituteurs en PLF est évalué à 3,1 M€, soit -0,5 M€ par rapport à la LFI pour 2026, tenant compte de la décroissance de cette dépense liée à la baisse mécanique du nombre de bénéficiaires.

Atlas translation: The amount of the special grant for teachers' housing in the bill is estimated at 3.1 million euros, that is -0.5 million euros against the LFI for 2026, taking account of the decline in this spending linked to the mechanical fall in the number of beneficiaries.

### B17. L’éducation (Education) - rubrique « compétences » des collectivités locales
- Type: agency document
- Issuer: Ministère de l’Intérieur / DGCL, collectivites-locales.gouv.fr
- Date: undated page (fetched 2026-12-19)
- URL: https://www.collectivites-locales.gouv.fr/competences/leducation
- Accessed: 2026-12-19
- File: B/cl_education.txt
- Note: Official description of who pays for what at each local level, with article references to the Education Code (Part A covers the code itself). Undated page; check each point against Part A's code text.

**Fact:** Division: education is a national public service run by the State, with local authorities in charge essentially of material conditions (buildings, equipment, running costs); regions also plan and fund training programmes.

> L'éducation est un service public national, dont l'organisation et le fonctionnement sont assurés par l'État, sous réserve des compétences attribuées aux collectivités territoriales pour les associer au développement de ce service public. Depuis les années 1980, l'État a engagé une opération de décentralisation des compétences qui renforce le poids des collectivités territoriales. La commune, le département et la région participent au fonctionnement de l'éducation nationale. Les compétences des collectivités territoriales visent, pour l'essentiel, la prise en charge de conditions matérielles de l'enseignement (bâtiments, équipements, dépenses de fonctionnement), ainsi que, pour la région, la programmation et le financement des formations.

Atlas translation: Education is a national public service, whose organisation and operation are ensured by the State, subject to the powers attributed to local authorities to associate them with the development of this public service. Since the 1980s, the State has undertaken an operation of decentralisation of powers that reinforces the weight of local authorities. The commune, the département and the region take part in the operation of national education. The powers of local authorities are aimed, in the main, at taking charge of the material conditions of teaching (buildings, equipment, running costs), as well as, for the region, the planning and financing of training programmes.

**Fact:** Communes: public premier-degré schools are a commune competence; the commune owns the premises and bears construction, major repairs, equipment, upkeep and running; it does not pay teachers.

> La commune est propriétaire des locaux scolaires et doit en assurer la construction, la reconstruction, l’extension, les grosses réparations, l’équipement, l’entretien et le fonctionnement, à l’exception des droits dus en contrepartie de la reproduction par reprographie à usage pédagogique d’œuvres protégées. Elle n’assure pas la rémunération du personnel enseignant, sauf quand elle organise des activités éducatives, sportives et culturelles complémentaires facultatives et que le personnel est mis à sa disposition.

Atlas translation: The commune owns the school premises and must ensure their construction, reconstruction, extension, major repairs, equipment, upkeep and operation, with the exception of the fees owed in return for the reprographic reproduction for teaching purposes of protected works. It does not pay the teaching staff, except when it organises optional complementary educational, sporting and cultural activities and the staff is placed at its disposal.

**Fact:** Départements: the département is in charge of collèges (construction, equipment, running).

> Le département a la charge des collèges. Il en assure la construction, la reconstruction, l'extension, les grosses réparations, l'équipement et le fonctionnement

Atlas translation: The département is in charge of the collèges. It ensures their construction, reconstruction, extension, major repairs, equipment and operation

**Fact:** Regions: the region is in charge of lycées, special education establishments and maritime vocational lycées (construction, equipment, running).

> La région a la charge des lycées, des établissements d'éducation spéciale et des lycées professionnels maritimes. Elle en assure la construction, la reconstruction, l'extension, les grosses réparations, l'équipement et le fonctionnement

Atlas translation: The region is in charge of the lycées, the special education establishments and the maritime vocational lycées. It ensures their construction, reconstruction, extension, major repairs, equipment and operation

**Fact:** Private premier degré under contract: communes pay the operating costs of classes under association contract on the same terms as the equivalent public classes; the commune forfait must equal the cost of the equivalent public classes without exceeding it ('principe de parité').

> Le montant du forfait doit être équivalent au coût des classes correspondantes de l'enseignement public, sans pouvoir le dépasser : c'est le principe dit « de parité ».

Atlas translation: The amount of the forfait must be equivalent to the cost of the corresponding classes of public education, without being able to exceed it: this is the so-called 'principle of parity'.

**Fact:** Private collèges and lycées under contract: the département (collèges) and region (lycées) each pay two contributions, the first computed on the pay of non-teaching staff of public collèges or lycées, the second on operating costs of public schools.

> Les départements pour les classes des collèges, les régions pour les classes des lycées et, en Corse, la collectivité territoriale pour les classes des collèges et des lycées versent chacun deux contributions. La première contribution est calculée par rapport aux dépenses correspondantes de rémunération des personnels non enseignants afférentes à l'externat des collèges ou des lycées de l'enseignement public assurés par le département ou la région et en Corse par la collectivité territoriale, en application des dispositions des articles L. 213-2-1 et L. 214-6-1. Elle est majorée d'un pourcentage permettant de couvrir les charges sociales et fiscales afférentes à la rémunération de ces personnels, qui demeurent de droit privé, et les charges diverses dont les établissements publics sont dégrevés. La seconde contribution est calculée par rapport aux dépenses correspondantes de fonctionnement de matériel afférentes à l'externat des établissements de l'enseignement public

Atlas translation: The départements for collège classes, the regions for lycée classes and, in Corsica, the territorial authority for collège and lycée classes each pay two contributions. The first contribution is calculated by reference to the corresponding expenditure on the pay of non-teaching staff relating to the day-school side of the public-education collèges or lycées run by the département or region and, in Corsica, by the territorial authority, in application of articles L. 213-2-1 and L. 214-6-1. It is increased by a percentage covering the social and tax charges relating to the pay of those staff, who remain under private law, and the various charges from which public establishments are relieved. The second contribution is calculated by reference to the corresponding operating expenses for materials relating to the day-school side of the public-education establishments

**Fact:** DSI: the cost to communes of housing instituteurs (or the indemnity) is compensated by the State through the special grant, adjusted yearly for retirements and integration of instituteurs into the professeur des écoles corps.

> Le coût que représente le logement des instituteurs (ou les indemnités représentatives) pour les communes (ou leurs groupements) est compensée par l'Etat dans le cadre de la « dotation spéciale pour le logement des instituteurs » (DSI), dont le montant est ajusté chaque année afin de tenir compte des départs en retraite et de l’intégration progressive des instituteurs dans le corps des professeurs des écoles

Atlas translation: The cost represented for the communes (or their groupings) by the housing of instituteurs (or the representative indemnities) is compensated by the State within the framework of the 'special grant for the housing of instituteurs' (DSI), the amount of which is adjusted each year to take account of retirements and of the gradual integration of instituteurs into the corps of professeurs des écoles

**Fact:** Cost-sharing between communes when a public school takes pupils from another commune: the host and home communes agree; failing agreement the préfet sets each commune's share.

> En cas de désaccord la répartition des dépenses, le préfet fixe la participation de chaque commune

Atlas translation: In case of disagreement over the distribution of expenses, the préfet sets the participation of each commune

### B18. Question écrite : Compensation des subventions des collectivités aux écoles privées sous contrat (Written question: compensation of local-authority subsidies to private schools under contract) - ministry answer
- Type: agency document
- Issuer: Sénat (answer by the education ministry published 3 July 2025)
- Date: 2025-07-03
- URL: https://www.senat.fr/questions/base/2024/qSEQ241001157.html
- Accessed: 2026-12-19
- File: B/sen_q_3ans.txt
- Note: Official account of the State compensation for the extension of compulsory schooling to age 3 (law of 26 July 2019, article 17). No amount is printed in this answer.

**Fact:** Compulsory instruction from age 3 means every commune of residence must fund the operating costs of private premier-degré classes under contract for its resident pupils, on the same terms as public classes; the State owes communes a lasting allocation of resources for the increase.

> toute commune de résidence est désormais tenue de prendre en charge, pour les élèves domiciliés sur son territoire et dans les mêmes conditions que pour les classes correspondantes de l'enseignement public, les dépenses de fonctionnement des classes élémentaires et préélémentaires privées sous contrat d'association avec l'État. En application de l'article 72-2 de la Constitution, cette mesure constitue une extension de compétences pour les communes qui doit donner lieu à un accompagnement financier de la part de l'État. Aussi, l'article 17 de ladite loi prévoit à cette fin une attribution pérenne de ressources aux communes et établissements publics de coopération intercommunale (EPCI) qui auraient enregistré une augmentation de leurs dépenses obligatoires du fait de l'extension de l'instruction obligatoire à trois ans.

Atlas translation: every commune of residence is now required to bear, for pupils living in its territory and on the same terms as for the corresponding classes of public education, the operating expenses of elementary and pre-elementary classes in private establishments under association contract with the State. Under article 72-2 of the Constitution, this measure is an extension of powers for the communes which must give rise to financial support from the State. Thus, article 17 of the said law provides for this purpose a lasting allocation of resources to the communes and the intercommunal cooperation bodies (EPCI) which would have recorded an increase in their compulsory spending because of the extension of compulsory instruction to three years.

**Fact:** Handling of the compensation passes from the education ministry's academic services to the interior ministry (during 2025). Answer of 3 July 2025.

> relèvera désormais non plus des services académiques de l'éducation nationale mais du ministère de l'intérieur.

Atlas translation: will now fall no longer to the academic services of national education but to the ministry of the interior.

### B19. Les lois scolaires de Jules Ferry (The school laws of Jules Ferry) - dossier d’histoire du Sénat
- Type: secondary
- Issuer: Sénat (history dossiers)
- Date: undated page (fetched 2026-12-19)
- URL: https://www.senat.fr/connaitre-le-senat/lhistoire-du-senat/dossiers-dhistoire/les-lois-scolaires-de-jules-ferry/dossier-dhistoire-les-lois-scolaires-de-jules-ferry.html
- Accessed: 2026-12-19
- File: B/sen_ferry_main.txt
- Note: The Senate's own historical account (an institutional history page, not the law text, which is in Part A). Labelled 'secondary' because it is a narrative about the laws.

**Fact:** The sequence of the Ferry laws as the Senate presents it: free public primary school (16 June 1881), teaching certificate (16 June 1881), compulsory primary instruction for children of both sexes aged 6 to 13 (28 March 1882).

> Ils commencent par prononcer la gratuité de l'école publique (loi du 16 juin 1881 établissant la gratuité absolue de l'enseignement primaire dans les écoles publiques) et exigent que les instituteurs obtiennent un brevet de capacité pour pouvoir enseigner dans les écoles élémentaires (loi du 16 juin 1881 relative aux titres de capacité de l'enseignement primaire). Ils affirment ensuite l'obligation de l'enseignement primaire, pour les enfants des deux sexes, de 6 à 13 ans (loi du 28 mars 1882 sur l'enseignement primaire obligatoire).

Atlas translation: They begin by pronouncing the free character of the public school (law of 16 June 1881 establishing absolutely free primary education in public schools) and require that instituteurs obtain a certificate of competence in order to teach in elementary schools (law of 16 June 1881 on the qualifications for primary teaching). They then assert the compulsory character of primary education, for children of both sexes, from 6 to 13 years (law of 28 March 1882 on compulsory primary education).

**Fact:** The 1886 law ordered the progressive laicisation of the staff of public schools (the 1881-82 laws changed little in the short term).

> C'est la loi du 30 octobre 1886 sur l'organisation de l'enseignement primaire qui les en écarte en ordonnant la laïcisation progressive du personnel des écoles publiques.

Atlas translation: It is the law of 30 October 1886 on the organisation of primary education that removes them from these posts by ordering the progressive laicisation of the staff of public schools.

### B20. Loi du 16 juin 1881 établissant la gratuité absolue de l’enseignement primaire dans les écoles publiques (Law of 16 June 1881 establishing free public primary education) - dossier d’histoire du Sénat
- Type: secondary
- Issuer: Sénat (history dossiers)
- Date: undated page (fetched 2026-12-19)
- URL: https://www.senat.fr/connaitre-le-senat/lhistoire-du-senat/dossiers-dhistoire/les-lois-scolaires-de-jules-ferry/les-lois-scolaires-de-jules-ferry-loi-du-16-juin-1881-etablissant-la-gratuite-absolue-de-lenseignement-primaire-dans-les-ecoles-publiques.html
- Accessed: 2026-12-19
- File: B/sen_ferry_1881.txt
- Note: Describes the original financing mechanism: communes and départements required to levy special 'centimes', the State covering any shortfall.

**Fact:** How free schooling was financed in 1881: mandatory special local tax centimes for communes and départements, deductions on ordinary commune revenue, and the State covering any shortfall; the law also set a compulsory commune expense for public primary schools.

> L'article 2 rend obligatoire pour toutes les communes l'imposition des 4 centimes spéciaux créés par les lois de 1850 et de 1875 tout en déterminant les conditions d'exonération. L'article 4 fait la même obligation, avec la même réserve, aux départements pour le vote des 4 centimes que les lois de 1850, 1867 et 1875 les autorisaient à émettre. Au produit de ces centimes communaux et départementaux s'ajoutent les ressources des prélèvements à opérer sur les revenus communaux ordinaires. C'est l'article 3 qui régularise et détermine les prélèvements. Il vise à mettre fin aux abus commis par les communes qui ne prélevaient pas toujours sur leurs ressources ordinaires toute la part revenant à l'enseignement primaire. L'article 5 prévoit que les dépenses seront couvertes par l'Etat en cas d'insuffisance des ressources définies précédemment.

Atlas translation: Article 2 makes it compulsory for all communes to levy the 4 special centimes created by the laws of 1850 and 1875 while determining the conditions of exemption. Article 4 imposes the same obligation, with the same reservation, on the départements for voting the 4 centimes that the laws of 1850, 1867 and 1875 authorised them to issue. To the yield of these communal and departmental centimes are added the resources from deductions to be made on ordinary communal revenue. It is article 3 that regularises and determines the deductions. It aims to put an end to the abuses committed by communes which did not always take from their ordinary resources the whole share going to primary education. Article 5 provides that expenses will be covered by the State if the resources defined above are insufficient.

### B21. Loi du 28 mars 1882 sur l’enseignement primaire obligatoire (Law of 28 March 1882 on compulsory primary education) - dossier d’histoire du Sénat
- Type: secondary
- Issuer: Sénat (history dossiers)
- Date: undated page (fetched 2026-12-19)
- URL: https://www.senat.fr/connaitre-le-senat/lhistoire-du-senat/dossiers-dhistoire/les-lois-scolaires-de-jules-ferry/les-lois-scolaires-de-jules-ferry-loi-du-28-mars-1882-sur-lenseignement-primaire-obligatoire.html
- Accessed: 2026-12-19
- File: B/sen_ferry_1882.txt

**Fact:** The 1882 law: compulsory (children of both sexes, 6 to 13) and secular (religious teaching replaced by 'instruction morale et civique').

> La loi sur l'enseignement primaire obligatoire vise deux objectifs : rendre l'instruction obligatoire, bien sûr, mais aussi laïque. En ce qui concerne l'obligation, le texte ne fait que consacrer une série d'efforts qui ont déjà largement porté leurs fruits, même s'il reste encore, en 1878, environ 600 000 enfants non scolarisés. La loi vise les enfants des deux sexes, de six à treize ans.

Atlas translation: The law on compulsory primary education has two objectives: to make instruction compulsory, of course, but also secular. As regards the obligation, the text merely enshrines a series of efforts that have already largely borne fruit, even though in 1878 about 600,000 children are still not in school. The law covers children of both sexes, from six to thirteen years.

### B22. La loi n° 2004-809 du 13 août 2004 relative aux libertés et responsabilités locales (Law 2004-809 on local freedoms and responsibilities) - commentaire du Sénat
- Type: parliamentary report
- Issuer: Sénat (service des études législatives)
- Date: 2004
- URL: https://www.senat.fr/ct/ct04-03/ct04-03_mono.html
- Accessed: 2026-12-19
- File: B/sen_ct04_03.txt
- Note: Contemporary Senate commentary on the 2004 law (the law itself is in Part A). Gives the 2004 transfers: ownership of collèges and lycées and their technical staff.

**Fact:** 2004 law clarifies levels: regions for lycées, départements for collèges, communes and groupings for schools; and transfers recruitment and management of technical and manual/service staff of collèges and lycées to départements and regions.

> La loi clarifie les responsabilités respectives de l'Etat et des collectivités territoriales en matière d'éducation en approfondissant les rôles respectifs de chaque niveau (Régions : lycées, Départements : collèges, Communes et intercommunalités : écoles articles 75 à 77 ), en organisant le dialogue entre les élus et l'État ( articles 77, 90 et 91 ), en transférant aux départements et aux régions le recrutement et la gestion des personnels techniciens et ouvriers et de service des collèges et lycées ( article 82 )

Atlas translation: The law clarifies the respective responsibilities of the State and of the local authorities in education by deepening the respective roles of each level (Regions: lycées, Départements: collèges, Communes and intercommunal bodies: schools, articles 75 to 77), by organising the dialogue between elected officials and the State (articles 77, 90 and 91), by transferring to the départements and the regions the recruitment and management of the technicians, manual and service staff of collèges and lycées (article 82)

**Fact:** Staff transfer: nearly 130,000 State staff to local authorities in all fields, 95,000 of them technicians, manual and service staff of national education.

> entraînera en outre le transfert de près de 130.000 agents de l'Etat vers les collectivités territoriales (dont 95.000 agents, techniciens, ouvriers et de service de l'Education nationale et 35.000 agents de l'Equipement).

Atlas translation: will in addition bring about the transfer of nearly 130,000 State agents to local authorities (of whom 95,000 agents, technicians, manual and service staff of National Education and 35,000 agents of the Equipment ministry).

### B23. Avis n° 2549 sur le projet de loi portant nouvelle organisation territoriale de la République (Opinion 2549 on the NOTRe bill) - historique des compétences scolaires
- Type: parliamentary report
- Issuer: Assemblée nationale, commission des affaires culturelles et de l’éducation (avis de M. Stéphane Travert)
- Date: 2015-02-04
- URL: https://www.assemblee-nationale.fr/14/rapports/r2549.asp
- Accessed: 2026-12-19
- File: B/an_r2549.txt
- Note: A 2015 committee opinion that recaps the history of school competences (1880s communes; 1983 Defferre laws; 2004 law). Account by a parliamentary committee, not the laws themselves.

**Fact:** 1983 Defferre laws (83-8 of 7 January 1983 and 83-663 of 22 July 1983): from 1 January 1986 the départements and regions took over the material tasks for collèges and lycées.

> Reprenant ce mouvement un siècle plus tard, les lois « Defferre » n° 83-8 du 7 janvier 1983 et n° 83-663 du 22 juillet 1983 relatives à la répartition des compétences entre les communes, les départements, les régions et l’État ont étendu, à partir du 1er janvier 1986, ces missions matérielles aux départements et aux régions, auxquels ont été rattachés respectivement les collèges et les lycées. Ces collectivités établissent ainsi, pour chaque étape du second degré d’enseignement, le programme prévisionnel des investissements. Elles déterminent la localisation, la capacité et le mode d’hébergement des élèves des établissements. Elles prennent en charge « la construction, la reconstruction, l’extension, les grosses réparations, l’équipement et le fonctionnement » des collèges et des lycées.

Atlas translation: Taking up this movement a century later, the 'Defferre' laws no. 83-8 of 7 January 1983 and no. 83-663 of 22 July 1983 on the distribution of powers between the communes, the départements, the regions and the State extended, from 1 January 1986, these material missions to the départements and the regions, to which the collèges and the lycées were attached respectively. These authorities thus establish, for each stage of second-degré education, the forecast investment programme. They determine the location, capacity and boarding arrangements of pupils in the schools. They take charge of 'the construction, reconstruction, extension, major repairs, equipment and operation' of the collèges and lycées.

**Fact:** 2004 law: transfer to regions and départements of ownership, reception/catering/upkeep tasks and recruitment, pay and management of about 93,000 technical and manual staff; extends to the whole schooling the model forged for communes in the 1880s (communes recruit and pay ATSEM).

> Cette dévolution a permis d’étendre à toute la scolarité le modèle forgé par les lois républicaines des années 1880 pour les communes, qui, au titre de la « charge des écoles publiques » qu’elles assument sur le fondement de l’article L. 212-4, recrutent, rémunèrent et gèrent les agents territoriaux spécialisés des écoles maternelles (ATSEM).

Atlas translation: This devolution made it possible to extend to the whole of schooling the model forged by the republican laws of the 1880s for the communes, which, under the 'charge of public schools' that they assume on the basis of article L. 212-4, recruit, pay and manage the specialised territorial agents of nursery schools (ATSEM).

### B24. L’enseignement libre : liberté de l’enseignement - liberté d’enseigner (Free education: freedom of education - freedom to teach), Titre VII
- Type: agency document
- Issuer: Conseil constitutionnel (Titre VII, review of the Council)
- Date: undated page (fetched 2026-12-19)
- URL: https://www.conseil-constitutionnel.fr/publications/titre-vii/l-enseignement-libre-liberte-de-l-enseignement-liberte-d-enseigner
- Accessed: 2026-12-19
- File: B/cc_const_enseignement_libre.txt
- Note: The Council's own commentary tracing the history of the school laws. The decisions of 1977 (freedom of education) and 1994 (aid to private schools by local authorities) are Part A's; this page gives the official historical chain. Note: this is a commentary, not a decision.

**Fact:** History as the Council tells it: Guizot law (28 June 1833) obliges each commune of more than 500 inhabitants to maintain a primary school; Falloux law (1850), 1867 law, 1881 maternelle law, 1886 Goblet law.

> La loi Guizot sur l'instruction primaire du 28 juin 1833 a ainsi prévu, pour permettre la scolarisation des garçons, l'obligation pour chaque commune de plus de cinq cents habitants d'entretenir une école primaire et l'institution dans chaque département d'une école normale pour la formation des instituteurs.

Atlas translation: The Guizot law on primary instruction of 28 June 1833 thus provided, to allow the schooling of boys, for the obligation for each commune of more than five hundred inhabitants to maintain a primary school and for the establishment in each département of a teacher-training college (école normale) for the training of instituteurs.

**Fact:** The law of 2 August 1881 set up a maternelle school that is not compulsory but free and secular.

> La loi du 2 août 1881, complétée par un décret du même jour, institue une école maternelle non obligatoire mais gratuite et laïque

Atlas translation: The law of 2 August 1881, supplemented by a decree of the same day, institutes a nursery school that is not compulsory but free and secular

### B25. La décentralisation et l’enseignement du second degré (Decentralisation and second-degré education)
- Type: audit report
- Issuer: Cour des comptes (rapport public thématique)
- Date: 2008-03-11
- URL: https://www.ccomptes.fr/sites/default/files/EzPublish/La-decentralisation-et-l-enseignement-du-second-degre.pdf
- Accessed: 2026-12-19
- File: B/cc_decentralisation2008.txt
- Note: 2008 report; used for the division of competences set in 1983, before the 2004 staff transfers.

**Fact:** Division since 1983: communes for schools, départements for collèges, regions for lycées and equivalent. Report text on law of 22 July 1983 art. 14.

> La répartition des compétences est organisée selon un principe en apparence simple qui confie aux communes la responsabilité des éco les, aux départements celle des collèges et aux régions celle des lycées et des établissement s de même niveau.

Atlas translation: The distribution of powers is organised according to an apparently simple principle which entrusts to the communes responsibility for the schools, to the départements that for the collèges and to the regions that for the lycées and establishments of the same level.

### B26. Question écrite n° 15470 : La réhabilitation des établissements scolaires vétustes en outre-mer (Written question 15470: rehabilitation of dilapidated schools overseas) - ministry answer
- Type: agency document
- Issuer: Assemblée nationale (answer by the education ministry published 14 May 2024)
- Date: 2024-05-14
- URL: https://questions.assemblee-nationale.fr/q16/16-15470QE.htm
- Accessed: 2026-12-19
- File: B/an_qe16_15470.txt
- Note: Overseas note. In Mayotte the State is the funder of second-degré school buildings by derogation; elsewhere local authorities carry the competence. An answer from 2024, so check amounts against current documents.

**Fact:** Overseas: the same division as on the mainland (communes for schools, départements for collèges, regions for lycées), but the State's ministry participates through programme 214, as main funder where competent by derogation, as in Mayotte for the second degré, or by subsidy, as in French Polynesia.

> Les collectivités territoriales de rattachement sont responsables de la construction, des travaux de rénovation et de l'entretien des sites scolaires. Les communes ont la charge des écoles, les départements celle des collèges et les régions celle des lycées. Le ministère de l'éducation nationale au travers du programme 214 « soutien de la politique de l'éducation nationale » participe également significativement à l'amélioration du bâti scolaire en outre-mer : soit à titre principal lorsqu'il est compétent par dérogation, comme c'est le cas à Mayotte pour le second degré, soit à titre de soutien par le biais de subventions, comme c'est le cas en Polynésie française par exemple.

Atlas translation: The local authorities to which they are attached are responsible for the construction, renovation work and upkeep of school sites. The communes are in charge of the schools, the départements of the collèges and the regions of the lycées. The ministry of national education, through programme 214 'support for national education policy', also takes a significant part in improving school buildings overseas: either as the principal funder where it is competent by derogation, as is the case in Mayotte for the second degré, or as support by means of subsidies, as is the case in French Polynesia for example.

**Fact:** Mayotte: second-degré school building contract of 417 million euros for 2019-2023.

> le montant de l'enveloppe contractualisé a été porté à 417 M€ pour la période 2019-2023

Atlas translation: the amount of the contracted envelope was raised to 417 million euros for the period 2019-2023

### B27. L’école primaire : d’immenses défis pour les communes de Mayotte (Primary school: immense challenges for the communes of Mayotte)
- Type: audit report
- Issuer: Cour des comptes (rapport public thématique, with the chambre régionale des comptes)
- Date: 2025 (publication page dated 2025-06-11)
- URL: https://www.ccomptes.fr/fr/publications/lecole-primaire-dimmenses-defis-pour-les-communes-de-mayotte
- Accessed: 2026-12-19
- File: B/cc_mayotte_pub.txt
- Note: Only the publication summary page was used (the PDF is hosted on another Cour domain and was not fetched).

**Fact:** Mayotte primary school buildings: despite almost complete State funding, communes spend 38 per cent less per pupil than mainland communes (the Cour's finding).

> Ainsi, malgré un financement presque intégral de l’État, et des besoins sans commune mesure avec ceux de la France hexagonale, les communes ont consacré, par élève, 38 % de moins que les communes de l’hexagone.

Atlas translation: Thus, despite an almost complete funding by the State, and needs out of all proportion to those of mainland France, the communes devoted, per pupil, 38% less than the communes of the mainland.

### B28. Question écrite n° 4739 : L’islam dans l’enseignement public religieux des départements d’Alsace-Moselle (Written question 4739: Islam in public religious teaching in the Alsace-Moselle départements) - ministry answer
- Type: agency document
- Issuer: Assemblée nationale (answer by the justice/education ministry published 1 May 2018)
- Date: 2018-05-01
- URL: https://questions.assemblee-nationale.fr/q15/15-4739QE.htm
- Accessed: 2026-12-19
- File: B/an_qe15_4739.txt
- Note: Alsace-Moselle: the only official source found that bears on school law there; it concerns the legal duty to organise religious teaching in public schools, not the funding mechanism. I found no official source on teachers' status or pay in Alsace-Moselle. Answer dated 2018.

**Fact:** Alsace-Moselle: school teaching in the Moselle, Bas-Rhin and Haut-Rhin is governed by local-law provisions; among them is the obligation to provide religious teaching in all public schools there.

> L'enseignement dans les départements de la Moselle, du Bas-Rhin et du Haut-Rhin est régi par des dispositions particulières constituant la base d'un droit local, dont l'existence est qualifiée de principe fondamental reconnu par les lois de la République par le Conseil constitutionnel (décision no 2011-157 QPC du 5 août 2011, Société Somodia). Parmi ces règles particulières figure l'obligation d'assurer un enseignement religieux dans tous les établissements scolaires publics de ces départements.

Atlas translation: Teaching in the départements of Moselle, Bas-Rhin and Haut-Rhin is governed by particular provisions forming the basis of a local law, whose existence the Constitutional Council has described as a fundamental principle recognised by the laws of the Republic (decision no. 2011-157 QPC of 5 August 2011, Société Somodia). Among these particular rules is the obligation to provide religious teaching in all public schools of these départements.

### B29. L’enseignement privé sous contrat - page de présentation de la publication (Private education under contract - publication page)
- Type: audit report
- Issuer: Cour des comptes
- Date: 2023-06-01
- URL: https://www.ccomptes.fr/fr/publications/lenseignement-prive-sous-contrat
- Accessed: 2026-12-19
- File: B/cc_prive2023_pub.txt
- Note: Summary page of the same 2023 report. Its pupil share (17.6 % at the 2022 start of year) differs in year and basis from the report body (16.97 % in 2021): see Conflicts.

**Fact:** Size of the sector at the 2022 start of the school year: more than 2 million pupils, 17.6 per cent of pupils, in a little over 7,500 establishments.

> L’enseignement privé sous contrat regroupait à la rentrée 2022 plus de 2 millions d’élèves, soit 17,6 % des effectifs scolarisés, dans un peu plus de 7 500 établissements.

Atlas translation: Private education under contract brought together at the start of the 2022 school year more than 2 million pupils, that is 17.6% of the pupils enrolled, in a little over 7,500 establishments.

## Revenue-share candidates (summary for the owner)

All three are national, all levels mixed; none is "schools only". I print no share that a source does not print.

| # | Source (entry) | Year | Funding concept | Scope | Shares printed |
|---|---|---|---|---|---|
| 1 | Insee, Portrait social, "Dépenses d'éducation" (B1), data from DEPP Compte de l'éducation | 2024 provisional (series 1980 to 2024p) | Initial funding (before transfers; scholarships count as State) | Whole DIE: schools, higher education, continuing training, apprenticeship; France; public and private not separated; pensions not stated | State 55.2 (MEN-MESRE 51.6), local authorities 23.0, other public administrations and family allowance funds 3.8, firms 10.3, households 7.7 |
| 2 | Cour des comptes, priority education (B2), quoting the DEPP DIE | 2021 | Not stated by the Cour (it says "participation globale" and calls the figures "approximatifs") | Whole DIE (168.8 billion euros) | State 54.8 (92.5 billion), local authorities 22.8 (38.4 billion) |
| 3 | Cour des comptes, private under contract (B7), from DEPP RERS 2022 | 2020 | Funding of establishments by origin (graph is an image; percentages in the synthesis text) | Establishments, by level and sector | State: public 59 (premier degré) and 74 (second degré); private under contract 55 and 68; families (private) 22 and 23 |

Not obtainable from non-blocked sites: the DEPP publications themselves (Note d'information 25.52 for 2024 and 26.42 for 2025, "Repères et références statistiques" 2026, "L'état de l'École" 2026), which carry (a) the split by level (premier degré, second degré, higher education), (b) communes, départements and regions separately, and (c) initial versus final funding (after scholarships and similar transfers). They are on education.gouv.fr, which blocks plain requests. INSEE's page (B1) cites them under "Pour en savoir plus". The owner can open them by hand; I did not quote them.

## Not found (Part B)

- DEPP primary documents on the DIE (Note d'information 25.52 and 26.42, RERS 2025 and 2026, L'état de l'École 2025 and 2026): hosted on education.gouv.fr (403). Not used. Their existence and headline figures reached me only through web-search result snippets, which I did not quote or rely on. One document on the DEPP statistics archive host (archives-statistiques-depp.education.gouv.fr) downloaded with a plain request before I saw that its home page returns 403; I deleted it unquoted and did not use it.
- Split of the DIE by level (premier degré, second degré), by commune, département and region, and "financement final": not available from a non-blocked official source (see above).
- DIE dataset on data.education.gouv.fr: none found. The only budget dataset there ("fr-en-budget-missions") stops at 2020 and is not current.
- vie-publique.fr (reform history, bill summaries): its pages answer a plain request with a script redirect (bot check). I did not work around it. History is taken from the Senate, Conseil constitutionnel, Cour des comptes and Assemblée nationale instead.
- legifrance.gouv.fr, education.gouv.fr: not used. The ministry's circulars and Bulletin officiel texts on the dotation globale horaire, the carte scolaire and the REP+ bonuses are on education.gouv.fr, so the allocation mechanism rests on the Cour des comptes (2018, 2023, 2025) and the 2027 PAP rather than the ministry's own instructions.
- An official text setting out the DEPP allocation model for the premier degré or the second degré (formula, weights): not found. The PAP and the Cour describe its criteria only in words (median income per consumption unit and INSEE urban classification for the premier degré; ratio of hours to pupils, IPS, share of scholarship holders, territorial features for the second degré). There is no single published formula.
- Amount of the DGF attributable to schools: the DGF is a general grant and no document I opened breaks out a school component. DETR and DSIL amounts are printed only as general local investment grants.
- Current REP and REP+ bonus amounts (2026): the Cour gives 2023 amounts (B2); I did not find the current decree or table.
- Promulgated text of the finance act for 2026 and of the act for 2027: not opened (Part A). The 2026 figures here come from the 2027 PAP's restated "LFI 2026" columns and the Senate rapporteur. No source I opened shows the 2027 act promulgated or referred to the Conseil constitutionnel as of 2026-12-19.
- Outcome in plenary of private member's bill n° 2786 (forfait d'externat transparency), listed for 25 June 2026: the Assemblée dossier page fetched shows only the committee stage. Bill n° 2835 (control of private schools under contract; seen only in a search snippet) was not opened and is not in this packet.
- The commission d'enquête report n° 1642 (Vannier-Spillebout) and the 2024 information report n° 2423 (Vannier-Weissberg): not opened; cited only as references inside B8.
- Alsace-Moselle: no official source found on teachers' status, pay or funding. B28 covers only the legal duty to organise religious teaching in public schools (answer of 2018).
- Overseas: the amount tables of the 2020 Cour report on the overseas académies and the Cour's Mayotte primary report PDF (hosted on a separate Cour domain) were not opened; B26 and B27 rest on a 2024 ministry answer and the Cour's publication page.
- Ratio of private to public funds by commune forfait amounts (per-pupil amounts per commune): not found from an official source; the only figures are the Fnogec's (an interested party), quoted inside the parliamentary report B8 and the question answered in B9.
- Cour des comptes Rapport public annuel 2026 (referred to in B8 as recommending regrouping rural schools): not opened.

## Conflicts (Part B)

1. Date of the final vote on the 2027 finance bill. The Senate's legislative file (B12) lists "Texte n° 413 considéré comme adopté définitivement par l'Assemblée nationale le 18 décembre 2026". The Assemblée nationale's own file (B14, with the news item B15) lists the final-reading stage ("Lecture définitive à l'Assemblée nationale") on Wednesday 16 December 2026 with a text adopted, and the new-reading 49.3 text of 16 December (n° 410). Both agree the bill is not yet shown as promulgated. Say "adopted by the Assemblée nationale in final reading in the week of 16 December 2026" or check the Journal officiel.
2. Which index built the priority education map. The ministry's answers (B10, 30 June 2026, and B11, 10 December 2026) say the 2014 reform structured REP and REP+ around "indicateurs sociaux objectivés tels que l'indice de position sociale", priority neighbourhoods and scholarship holders. The Cour des comptes (B2) says the 2014 map used a "indice social unique" built by the DEPP at collège level and suggests moving to the IPS as a more recent index. Quote both; do not say the 2014 map used the IPS.
3. Which criteria drive allocation. PAP 2027 (B5) describes the premier-degré model as using median taxable income per consumption unit and INSEE urban classification (p.40-41); the Cour (B2, annex 4) lists the IPS and the share of scholarship holders among criteria for the second-degré envelope; the PAP puts the IPS among indicators for private-school allocation (p.164) and the Cour (B7) says that since 2023 the private sector's average IPS is used by académie. They concern different levels and sectors, not a contradiction, but no source says one model for all.
4. Shares from different vintages. INSEE shows State 58.6 % and local authorities 22.6 % for 2020 and 55.0 and 23.0 for 2023; the Cour's 2021 figures (54.8 and 22.8, B2) come from an older edition of the DEPP series and are called approximate by the Cour. The DEPP series is revised between editions. Do not mix vintages; the Cour's note (B4) also warns that the DIE includes higher education and continuing training.
5. Share of pupils in private schools under contract. Cour 2023 body: 16.97 % in 2021 (B7). Cour publication page: 17.6 % at the 2022 start of year, "plus de 2 millions d'élèves" (B29). Different years and bases (the text does not state the difference).
6. Under-funding estimate for private schools. The report B8 gives "près de 600 millions" (avant-propos) and "plus de 900 millions" annually of which 609 million are tied to the forfait d'externat; the ministry's answer B9 repeats 900 million and says the ministry cannot check it. All figures originate from one party, the Catholic school management federation (Fnogec).
7. State share of school funding. The Cour gives State shares by level for establishments (59 % and 74 % public, 55 % and 68 % private under contract, 2020: B7), a different concept from the DEPP's DIE initial funding (State 55.2 % overall in 2024: B1). Not comparable.


---

# Part C: decisions of the French courts (France)

Accessed 2026-12-19. Quotes are verbatim French from the saved text files in `src/C/` (Conseil constitutionnel pages and Conseil d'État ArianeWeb pages, both official); every translation is the Atlas's own. Part C covers what the courts decided on schooling and its funding. 'Considérant' is rendered 'Whereas', the Conseil constitutionnel's formula before 2016. Pupils' school levels keep their French names: *école maternelle* (ages 3 to 5, the first years of the premier degré), *école élémentaire* (the rest of the premier degré), *collège* (second degré, first cycle) and *lycée* (second degré, second cycle). Where a page prints no numbering, the pinpoint names the passage.

### C1. Décision n° 77-87 DC du 23 novembre 1977, Loi complémentaire à la loi n° 59-1557 du 31 décembre 1959 modifiée par la loi n° 71-400 du 1er juin 1971 et relative à la liberté de l'enseignement (Decision 77-87 DC of 23 November 1977, supplementary law on freedom of education)
- Type: court decision
- Issuer: Conseil constitutionnel
- Date: 1977-11-23
- Number: 77-87 DC
- URL: https://www.conseil-constitutionnel.fr/decision/1977/7787DC.htm
- Accessed: 2026-12-19
- File: C/dc77.txt
- What it was: Review before promulgation under article 61, paragraph 2, of the Constitution of the 'loi Guermeur'. The page's link reads 'Saisine par 60 sénateurs'; the decision says it was seized on 27 October 1977 by the senators listed, 'notamment de ses articles premier et 3'. Result on the page: 'Conformité'.
- Note: The decision text is about teachers' duty to respect a private school's caractère propre and about State funding of private schools under contract; it states no sum and no change in who pays.

**Fact:** Who referred it and which law (referral paragraph).

> sénateurs, dans les conditions prévues à l'article 61, alinéa 2, de la Constitution, du texte de la loi complémentaire à la loi du 31 décembre 1959 modifiée par la loi du 1er juin 1971 et relative à la liberté de l'enseignement, telle qu'elle a été adoptée par le Parlement, et notamment de ses articles premier et 3 ;

Atlas translation: senators, under the conditions laid down in article 61, paragraph 2, of the Constitution, of the text of the supplementary law to the law of 31 December 1959, as amended by the law of 1 June 1971, and relating to freedom of education, as adopted by Parliament, and notably of its articles 1 and 3;

**Fact:** Freedom of education is a fundamental principle recognised by the laws of the Republic, and the 'caractère propre' of an establishment bound to the State by contract is its implementation (considérants 2 and 3).

> 2. Considérant, d'une part, que la sauvegarde du caractère propre d'un établissement lié à l'État par contrat, notion reprise de l'article premier, 4e alinéa, de la loi du 31 décembre 1959 sur les rapports entre l'État et les établissements d'enseignement privés, n'est que la mise en oeuvre du principe de la liberté de l'enseignement ; 3. Considérant que ce principe, qui a notamment été rappelé à l'article 91 de la loi de finances du 31 mars 1931, constitue l'un des principes fondamentaux reconnus par les lois de la République, réaffirmés par le Préambule de la Constitution de 1946 et auxquels la Constitution de 1958 a conféré valeur constitutionnelle ;

Atlas translation: 2. Whereas, first, that safeguarding the distinctive character (caractère propre) of an establishment bound to the State by contract, a notion taken from article 1, fourth paragraph, of the law of 31 December 1959 on relations between the State and private educational establishments, is only the implementation of the principle of freedom of education; 3. whereas this principle, which was notably recalled in article 91 of the finance law of 31 March 1931, is one of the fundamental principles recognised by the laws of the Republic, reaffirmed by the Preamble of the 1946 Constitution and to which the 1958 Constitution gave constitutional value;

**Fact:** The duty of the State to organise free, secular public education does not exclude private education or State aid to it on conditions set by law (considérant 4).

> 4. Considérant que l'affirmation par le même Préambule de la Constitution de 1946 que « l'organisation de l'enseignement public gratuit et laïque à tous les degrés est un devoir de l'État » ne saurait exclure l'existence de l'enseignement privé, non plus que l'octroi d'une aide de l'État à cet enseignement dans des conditions définies par la loi ; que cette disposition du Préambule de la constitution de 1946 est donc sans influence sur la conformité à la Constitution de la loi soumise à l'examen du Conseil constitutionnel ;

Atlas translation: 4. Whereas the statement in the same Preamble of the 1946 Constitution that "the organisation of free and secular public education at all levels is a duty of the State" cannot exclude the existence of private education, nor the granting of State aid to that education on conditions defined by law; whereas that provision of the Preamble of the 1946 Constitution therefore has no bearing on the conformity with the Constitution of the law submitted to the Conseil constitutionnel for review;

**Fact:** State funding of private schools' operating costs and of their teachers' training raised no constitutional objection (considérant 7).

> 7. Considérant, enfin, que si la loi prévoit la prise en charge par l'État de dépenses relatives au fonctionnement d'établissements d'enseignement privés et à la formation de leurs maîtres, elle ne contient aucune disposition contraire à la Constitution ou à l'ordonnance du 2 janvier 1959 portant loi organique relative aux lois de finances ;

Atlas translation: 7. Whereas, finally, that if the law provides for the State to bear expenditure relating to the operation of private educational establishments and to the training of their teachers, it contains no provision contrary to the Constitution or to the ordinance of 2 January 1959 laying down the organic law on finance laws;

**Fact:** Operative part, article 1.

> Article premier : La loi complémentaire à la loi n° 59-1557 du 31 décembre 1959 modifiée par la loi n° 71-400 du 1er juin 1971 et relative à la liberté de l'enseignement est déclarée conforme à la Constitution.

Atlas translation: Article 1: The supplementary law to law no. 59-1557 of 31 December 1959, as amended by law no. 71-400 of 1 June 1971, and relating to freedom of education, is declared in conformity with the Constitution.

### C2. Décision n° 84-185 DC du 18 janvier 1985, Loi modifiant et complétant la loi n° 83-663 du 22 juillet 1983 et portant dispositions diverses relatives aux rapports entre l'Etat et les collectivités territoriales (Decision 84-185 DC of 18 January 1985, law amending the 1983 decentralisation law)
- Type: court decision
- Issuer: Conseil constitutionnel
- Date: 1985-01-18
- Number: 84-185 DC
- URL: https://www.conseil-constitutionnel.fr/decision/1985/84185DC.htm
- Accessed: 2026-12-19
- File: C/dc84.txt
- What it was: Review before promulgation under article 61, paragraph 2, referred on 21 December 1984 by senators and, 'd'autre part', by deputies (the page's links read 'Saisine par 60 sénateurs' and 'Saisine par 60 députés'). The challenge was to article 18 of the law (new articles 27-1 to 27-9 of law 83-663, on private educational establishments). Result on the page: 'Non conformité partielle'.
- Note: Article 27-2 was struck. Under the decision's own recital of that article (considérant 16), secondary-level contracts needed only the 'avis' of the département or région, and primary-level contracts the 'accord' of the commune.

**Fact:** Who referred it and which law (referral paragraph, deputies' part).

> députés, dans les conditions prévues à l'article 61, alinéa 2, de la Constitution, de la conformité à celle-ci de la loi modifiant et complétant la loi n° 83-663 du 22 juillet 1983 et portant dispositions diverses relatives aux rapports entre l'Etat et les collectivités territoriales ;

Atlas translation: deputies, under the conditions laid down in article 61, paragraph 2, of the Constitution, of the conformity with it of the law amending and supplementing law no. 83-663 of 22 July 1983 and containing various provisions relating to relations between the State and the collectivités territoriales;

**Fact:** State financial aid to private schools may be made conditional on teachers being appointed by agreement between the State and the school's management (considérant 14).

> 14. Considérant, enfin, qu'aucune règle ou principe de valeur constitutionnelle et, notamment, le principe de la liberté de l'enseignement, ne s'oppose à ce que l'aide financière de l'État aux établissements d'enseignement privés soit subordonnée à la condition que les maîtres soient nommés en accord entre l'État et la direction de l'établissement ; que, de même, rien ne s'oppose à ce que la nouvelle loi soit applicable aux nominations de maîtres qui interviendront postérieurement à son entrée en vigueur alors même que ces nominations concerneront des établissements ou classes faisant l'objet d'un contrat d'association conclu antérieurement ; que, contrairement à ce que soutiennent les députés auteurs d'une saisine, les dispositions critiquées, ne remettent aucunement en cause les nominations prononcées sous l'empire de la législation antérieure ;

Atlas translation: 14. Whereas, finally, that no rule or principle of constitutional value, and notably not the principle of freedom of education, prevents the State's financial aid to private educational establishments from being made subject to the condition that teachers are appointed by agreement between the State and the management of the establishment; whereas likewise nothing prevents the new law from applying to appointments of teachers made after its entry into force even where those appointments concern establishments or classes covered by a contrat d'association concluded earlier; whereas, contrary to what the deputies who brought one of the referrals maintain, the challenged provisions in no way call into question appointments made under the earlier legislation;

**Fact:** What article 27-2 provided: who had to agree to or be consulted on a contrat d'association (considérant 16).

> 16. Considérant que l'article 27-2 prévoit que la conclusion des contrats d'association est soumise, en ce qui concerne les classes du second degré, à l'avis du département ou de la région intéressé et, en ce qui concerne les classes du premier degré, à l'accord de la commune intéressée, après avis des communes où résident au moins 10 p 100 des élèves fréquentant ces classes, la commune siège de l'école signant le contrat d'association avec l'État et l'établissement intéressé ;

Atlas translation: 16. Whereas article 27-2 provides that the conclusion of contrats d'association is subject, for second-degré classes, to the opinion (avis) of the département or région concerned and, for first-degré classes, to the agreement (accord) of the commune concerned, after the opinion of the communes where at least 10 per cent of the pupils attending those classes live, the commune where the school is located signing the contrat d'association with the State and the establishment concerned;

**Fact:** Article 27-2 held not in conformity: the free administration of collectivités territoriales cannot make the essential conditions of a law organising a public liberty depend on their decisions (considérant 18).

> 18. Considérant que, sans qu'il soit besoin de se prononcer sur le point de savoir si les dispositions de l'article 27-2 portent ou non atteinte à la liberté de l'enseignement et à l'égalité, lesdites dispositions doivent être regardées comme non conformes à la Constitution ; qu'en effet, si le principe de libre administration des collectivités territoriales a valeur constitutionnelle, il ne saurait conduire à ce que les conditions essentielles d'application d'une loi organisant l'exercice d'une liberté publique dépendent de décisions des collectivités territoriales et, ainsi, puissent ne pas être les mêmes sur l'ensemble du territoire ;

Atlas translation: 18. Whereas, without it being necessary to decide whether the provisions of article 27-2 infringe freedom of education and equality, those provisions must be regarded as not in conformity with the Constitution; for, if the principle of free administration of collectivités territoriales has constitutional value, it cannot mean that the essential conditions of application of a law organising the exercise of a public liberty depend on decisions of collectivités territoriales and thus may not be the same across the whole territory;

**Fact:** Operative part, articles 1 and 2.

> Article premier : L'article 27-2 ajouté par l'article 18 de la loi modifiant et complétant la loi n° 83-663 du 22 juillet 1983 et portant dispositions diverses relatives aux rapports entre l'Etat et les collectivités territoriales est déclaré non conforme à la Constitution. ART 2 : Les autres dispositions de la loi sont déclarées conformes à la Constitution.

Atlas translation: Article 1: Article 27-2, added by article 18 of the law amending and supplementing law no. 83-663 of 22 July 1983 and containing various provisions relating to relations between the State and the collectivités territoriales, is declared not in conformity with the Constitution. Art. 2: The other provisions of the law are declared in conformity with the Constitution.

### C3. Décision n° 93-329 DC du 13 janvier 1994, Loi relative aux conditions de l'aide aux investissements des établissements d'enseignement privés par les collectivités territoriales (Decision 93-329 DC of 13 January 1994, law on local authorities' investment aid to private schools)
- Type: court decision
- Issuer: Conseil constitutionnel
- Date: 1994-01-13
- Number: 93-329 DC
- URL: https://www.conseil-constitutionnel.fr/decision/1994/93329DC.htm
- Accessed: 2026-12-19
- File: C/dc93.txt
- What it was: Review before promulgation under article 61, paragraph 2, referred on 16 December 1993 by senators and on 17 December 1993 by deputies (the referral paragraph says 'sénateurs, et, le 17 décembre 1993 par MM ... députés'). The law would have let collectivités territoriales grant investment subsidies to private establishments under contract. Result: article 2 'contraire à la Constitution'; article 3, first paragraph, and article 4 not contrary (article 4 with reservations of interpretation).
- Note: The decision strikes the law's article 2 (local investment aid to private schools under contract) but its text states no sum and does not say what funding followed. Considérants 1 to 24 deal with procedure (article 40, amendments) and are not quoted.

**Fact:** Which law was reviewed (referral paragraph).

> de la conformité à celle-ci de la loi relative aux conditions de l'aide aux investissements des établissements d'enseignement privés par les collectivités territoriales ;

Atlas translation: of the conformity with it of the law on the conditions of aid for investments of private educational establishments by the collectivités territoriales;

**Fact:** The constitutional framework: aid to private schools by public bodies is allowed, but free administration of local authorities cannot make the essential conditions depend on their decisions; aid must follow objective criteria; the legislator must protect public establishments from breaks in equality (considérant 27).

> 27. Considérant qu'il résulte des dispositions et principes à valeur constitutionnelle ci-dessus rappelés que le législateur peut prévoir l'octroi d'une aide des collectivités publiques aux établissements d'enseignement privés selon la nature et l'importance de leur contribution à l'accomplissement de missions d'enseignement ; que si le principe de libre administration des collectivités locales a valeur constitutionnelle, les dispositions que le législateur édicte ne sauraient conduire à ce que les conditions essentielles d'application d'une loi relative à l'exercice de la liberté de l'enseignement dépendent de décisions des collectivités territoriales et, ainsi, puissent ne pas être les mêmes sur l'ensemble du territoire ; que les aides allouées doivent, pour être conformes aux principes d'égalité et de liberté, obéir à des critères objectifs ; qu'il incombe au législateur, en vertu de l'article 34 de la Constitution, de définir les conditions de mise en oeuvre de ces dispositions et principes à valeur constitutionnelle ; qu'il doit notamment prévoir les garanties nécessaires pour prémunir les établissements d'enseignement public contre des ruptures d'égalité à leur détriment au regard des obligations particulières que ces établissements assument ;

Atlas translation: 27. Whereas it follows from the provisions and principles of constitutional value recalled above that the legislator may provide for public bodies to grant aid to private educational establishments according to the nature and importance of their contribution to carrying out teaching missions; whereas, if the principle of free administration of local authorities has constitutional value, the provisions the legislator enacts cannot mean that the essential conditions of application of a law relating to the exercise of freedom of education depend on decisions of collectivités territoriales and thus may not be the same across the whole territory; whereas the aid granted must, to comply with the principles of equality and liberty, follow objective criteria; whereas it falls to the legislator, under article 34 of the Constitution, to define the conditions for implementing those provisions and principles of constitutional value; whereas it must notably provide the guarantees needed to protect public educational establishments against breaks in equality to their detriment, having regard to the particular obligations those establishments bear;

**Fact:** What article 2 of the law provided (considérant 28).

> 28. Considérant que l'article 2 de la loi pose le principe selon lequel les collectivités territoriales peuvent décider d'attribuer des subventions d'investissement aux établissements d'enseignement privés sous contrat de leur choix, selon des modalités qu'elles fixent librement, quel que soit le niveau d'enseignement scolaire concerné ; que cet article ouvre aux collectivités territoriales les mêmes possibilités qu'il s'agisse d'établissements sous contrat simple ou sous contrat d'association ; qu'il ne prévoit qu'un plafonnement global des aides susceptibles d'être allouées ; que ces aides peuvent aller dans certains cas jusqu'à une prise en charge totale des investissements concernés ;

Atlas translation: 28. Whereas article 2 of the law lays down the principle that collectivités territoriales may decide to grant investment subsidies to the private educational establishments under contract of their choice, on terms they set freely, whatever the level of schooling concerned; whereas that article opens the same possibilities to collectivités territoriales whether the establishments are under a simple contract or a contrat d'association; whereas it provides only an overall ceiling on the aid that may be granted; whereas that aid may in some cases go as far as full coverage of the investments concerned;

**Fact:** Why article 2 failed: no guarantee of equal treatment between comparable private establishments under contract, and no guarantee against private establishments being better placed than public ones (considérants 29 and 30).

> 29. Considérant que s'agissant des conditions requises pour l'octroi des aides des différentes collectivités territoriales et la fixation de leur montant, l'article 2 ne comporte pas les garanties nécessaires pour assurer le respect du principe d'égalité entre les établissements d'enseignement privés sous contrat se trouvant dans des situations comparables ; que ces différences de traitement ne sont pas justifiées par l'objet de la loi ; 30. Considérant par ailleurs que les dispositions de l'article 2 ne comportent pas non plus de garanties suffisantes pour éviter que des établissements d'enseignement privés puissent se trouver placés dans une situation plus favorable que celle des établissements d'enseignement public, compte tenu des charges et des obligations de ces derniers ;

Atlas translation: 29. Whereas, as regards the conditions required for granting the aid of the various collectivités territoriales and fixing its amount, article 2 does not contain the guarantees needed to ensure respect for the principle of equality between private establishments under contract in comparable situations; whereas those differences of treatment are not justified by the purpose of the law; 30. whereas, moreover, the provisions of article 2 likewise do not contain sufficient guarantees to prevent private educational establishments from being placed in a more favourable situation than public educational establishments, given the burdens and obligations of the latter;

**Fact:** Operative part, articles 1 and 2.

> Article premier : L'article 2 de la loi relative aux conditions de l'aide aux investissements des établissements d'enseignement privés par les collectivités territoriales est contraire à la Constitution. Article 2 : Les dispositions du premier alinéa de l'article 3 et l'article 4 de cette même loi ne sont pas contraires à la Constitution.

Atlas translation: Article 1: Article 2 of the law on the conditions of aid for investments of private educational establishments by the collectivités territoriales is contrary to the Constitution. Article 2: The provisions of the first paragraph of article 3 and article 4 of the same law are not contrary to the Constitution.

### C4. Décision n° 99-414 DC du 8 juillet 1999, Loi d'orientation agricole (Decision 99-414 DC of 8 July 1999, agricultural framework law)
- Type: court decision
- Issuer: Conseil constitutionnel
- Date: 1999-07-08
- Number: 99-414 DC
- URL: https://www.conseil-constitutionnel.fr/decision/1999/99414DC.htm
- Accessed: 2026-12-19
- File: C/dc99.txt
- What it was: Review before promulgation under article 61, paragraph 2, referred on 9 June 1999 by deputies (the referral paragraph ends 'députés'). The part about schooling concerns article 131, which defines the training that private agricultural education under contract may cover; the rest of the law is outside this packet.
- Note: Bears on State aid to private agricultural establishments only, not on local funding or public schools. The operative part (article 1) strikes only articles 58, 65 and 95, as adopted by irregular procedure; article 131 is not struck.

**Fact:** Who referred it and which law (referral paragraph).

> députés, conformément aux dispositions de l'article 61, alinéa 2, de la Constitution, de la conformité à celle-ci de la loi d'orientation agricole ;

Atlas translation: deputies, in accordance with article 61, paragraph 2, of the Constitution, of the conformity with it of the agricultural framework law;

**Fact:** Effect of article 131: private agricultural education under contract is limited to the BTS year, which excludes preparatory classes from State aid (considérant 3).

> 3. Considérant qu'aux termes de l'article L. 813-2 du code rural, tant dans son ancienne rédaction que dans la rédaction issue de la disposition contestée, les formations de l'enseignement agricole privé sous contrat peuvent s'étendre « jusqu'à la dernière année de formation de techniciens supérieurs » ; que ces dispositions ont pour effet d'exclure les classes préparatoires aux grandes écoles d'agriculture du régime contractuel spécifique dont relèvent les établissements d'enseignement agricole privés en vertu des articles L. 813-8 et L. 813-9 du code rural et, ce faisant, de les écarter du bénéfice de l'aide de l'État afférente à ce régime ; que, pour leur part, les formations de l'enseignement agricole public, conformément à l'article L. 811-2 du code rural, tant dans son ancienne rédaction que dans la rédaction issue de l'article 122 de la loi déférée, peuvent s'étendre « jusqu'à l'enseignement supérieur inclus » ;

Atlas translation: 3. Whereas, under article L. 813-2 of the rural code, in both its former wording and the wording resulting from the contested provision, training in private agricultural education under contract may extend "up to the final year of training for senior technicians" (technicien supérieur); whereas the effect of those provisions is to exclude preparatory classes for the grandes écoles of agriculture from the specific contract scheme governing private agricultural educational establishments under articles L. 813-8 and L. 813-9 of the rural code and, in doing so, to deny them the benefit of State aid attached to that scheme; whereas, for their part, training in public agricultural education, under article L. 811-2 of the rural code, in both its former wording and the wording resulting from article 122 of the contested law, may extend "up to and including higher education";

**Fact:** The legislator may tie State aid to private schools to the nature and importance of their contribution to teaching missions, using objective and rational criteria (considérant 8).

> 8. Considérant, en second lieu, qu'il est loisible au législateur de subordonner l'aide apportée par l'État aux établissements d'enseignement privés à la nature et à l'importance de leur contribution à l'accomplissement de missions d'enseignement ; que, sous réserve de fonder son appréciation sur des critères objectifs et rationnels, il lui appartient, en particulier, de déterminer celles des formations dispensées par ces établissements qui sont susceptibles de bénéficier d'une telle aide ; qu'il a pu en l'espèce, compte tenu des spécificités actuelles de l'enseignement dispensé dans les lycées agricoles privés, ne pas inclure dans le champ du régime de contractualisation prévu par les articles L. 813-8 et L. 813-9 du code rural les formations de l'enseignement supérieur agricole autres que celles conduisant au brevet de technicien supérieur ;

Atlas translation: 8. Whereas, second, the legislator is free to make the aid the State provides to private educational establishments depend on the nature and importance of their contribution to carrying out teaching missions; whereas, provided it bases its assessment on objective and rational criteria, it falls to the legislator in particular to determine which of the training courses provided by those establishments may benefit from such aid; whereas, in this case, given the present specificities of the teaching provided in private agricultural lycées, it was able not to include in the scope of the contract scheme provided for by articles L. 813-8 and L. 813-9 of the rural code agricultural higher-education training other than that leading to the brevet de technicien supérieur;

**Fact:** Equality does not require that every course in public education be provided with State aid in private education (considérant 11).

> 11. Considérant que le principe d'égalité impose qu'élèves de l'enseignement privé et public bénéficient d'un égal accès aux formations dispensées dans le cadre du service public de l'enseignement, ainsi qu'aux divers examens et concours ; qu'en revanche, il ne saurait exiger que toutes les formations dispensées dans les établissements de l'enseignement public le soient avec l'aide de l'État dans les établissements de l'enseignement privé ;

Atlas translation: 11. Whereas the principle of equality requires that pupils in private and public education have equal access to the training provided within the public education service, and to the various examinations and competitions; whereas, on the other hand, it cannot require that all the training provided in public education establishments be provided with State aid in private education establishments;

**Fact:** Operative part, article 1.

> Article premier : Les articles 58, 65 et 95 sont déclarés contraires à la Constitution.

Atlas translation: Article 1: Articles 58, 65 and 95 are declared contrary to the Constitution.

### C5. Décision n° 2009-591 DC du 22 octobre 2009, Loi tendant à garantir la parité de financement entre les écoles élémentaires publiques et privées sous contrat d'association lorsqu'elles accueillent des élèves scolarisés hors de leur commune de résidence (Decision 2009-591 DC of 22 October 2009, the 'loi Carle')
- Type: court decision
- Issuer: Conseil constitutionnel
- Date: 2009-10-22
- Number: 2009-591 DC
- URL: https://www.conseil-constitutionnel.fr/decision/2009/2009591DC.htm
- Accessed: 2026-12-19
- File: C/dc09.txt
- What it was: Review before promulgation under article 61, paragraph 2, seized on 6 October 2009 by the deputies listed in the decision (the paragraph ends 'députés'). The deputies also challenged articles 87 and 89 of law 2004-809 of 13 August 2004. Result: articles 1 and 2 not contrary to the Constitution; the challenge to article 3 was not examined.
- Note: The decision recites the text of new article L. 442-5-1 (considérant 2). It states no sums.

**Fact:** Who referred it and what they challenged (considérant 1).

> 1. Considérant que les députés requérants défèrent au Conseil constitutionnel la loi tendant à garantir la parité de financement entre les écoles élémentaires publiques et privées sous contrat d'association lorsqu'elles accueillent des élèves scolarisés hors de leur commune de résidence ; qu'ils contestent également les articles 87 et 89 de la loi n° 2004-809 du 13 août 2004 relative aux libertés et responsabilités locales ;

Atlas translation: 1. Whereas the deputies who brought the referral submit to the Conseil constitutionnel the law aiming to guarantee parity of funding between public and private elementary schools under contrat d'association when they receive pupils schooled outside their commune of residence; whereas they also challenge articles 87 and 89 of law no. 2004-809 of 13 August 2004 on local freedoms and responsibilities;

**Fact:** What the law does: a resident commune's contribution for a pupil in a private elementary class in another commune is a compulsory expenditure in set cases; the préfet fixes it in a dispute (considérant 2).

> 2. Considérant que la loi déférée a pour objet de mettre fin aux difficultés d'interprétation de l'article 89 de la loi du 13 août 2004 précitée en clarifiant les règles applicables au financement des classes élémentaires des établissements privés sous contrat d'association lorsqu'elles accueillent des élèves résidant dans une autre commune ; que son article 1er insère, dans le code de l'éducation, un article L. 442-5-1, selon lequel constitue une dépense obligatoire de la commune de résidence la contribution pour un élève scolarisé sur le territoire d'une autre commune dans une classe élémentaire d'un établissement privé du premier degré sous contrat d'association lorsque cette contribution aurait également été due si cet élève avait été scolarisé dans une des écoles publiques de la commune d'accueil ; qu'il précise que cette dépense est obligatoire si la commune de résidence ne dispose pas des capacités d'accueil suffisantes ou si, lorsqu'elle en dispose, la scolarisation de l'élève dans une autre commune est justifiée par les obligations professionnelles des parents, par l'inscription d'un frère ou d'une sœur dans un établissement de cette autre commune ou par des raisons médicales ; que l'article 2 de la loi déférée insère, dans le même code, un article L. 442-5-2 qui organise la fixation de la contribution obligatoire par le préfet en cas de litige ;

Atlas translation: 2. Whereas the purpose of the contested law is to end the difficulties of interpreting article 89 of the law of 13 August 2004 by clarifying the rules applicable to the funding of elementary classes of private establishments under contrat d'association when they receive pupils living in another commune; whereas its article 1 inserts into the education code an article L. 442-5-1, under which the contribution for a pupil schooled in another commune in an elementary class of a private first-degré establishment under contrat d'association is a compulsory expenditure of the commune of residence when that contribution would also have been owed had the pupil been schooled in one of the public schools of the host commune; whereas it specifies that this expenditure is compulsory if the commune of residence does not have sufficient capacity to take the pupil in or, where it does, if the pupil's schooling in another commune is justified by the parents' professional obligations, by the enrolment of a brother or sister in an establishment of that other commune, or by medical reasons; whereas article 2 of the contested law inserts into the same code an article L. 442-5-2 which provides for the préfet to fix the compulsory contribution in the event of a dispute;

**Fact:** Laïcité does not prevent public funding of the operation of private schools under contrat d'association, on objective and rational criteria (considérant 6).

> 6. Considérant qu'il résulte des règles ou principes à valeur constitutionnelle ci-dessus rappelés que le principe de laïcité ne fait pas obstacle à la possibilité pour le législateur de prévoir, sous réserve de fonder son appréciation sur des critères objectifs et rationnels, la participation des collectivités publiques au financement du fonctionnement des établissements d'enseignement privés sous contrat d'association selon la nature et l'importance de leur contribution à l'accomplissement de missions d'enseignement ; que les dispositions examinées ne méconnaissent pas ces exigences ; que, dès lors, le grief invoqué doit être rejeté ;

Atlas translation: 6. Whereas it follows from the rules or principles of constitutional value recalled above that the principle of laïcité does not prevent the legislator from providing, provided it bases its assessment on objective and rational criteria, for public bodies to take part in funding the operation of private educational establishments under contrat d'association according to the nature and importance of their contribution to carrying out teaching missions; whereas the provisions under review do not disregard those requirements; whereas, consequently, the objection raised must be rejected;

**Fact:** Article 72-2 of the Constitution: the law creates or extends no commune competence, so the objection that no resources were transferred fails (considérants 8 and 9).

> 8. Considérant que, si, en vertu de l'article 72 de la Constitution, « les collectivités territoriales s'administrent librement par des conseils élus », c'est « dans les conditions prévues par la loi » ; qu'en outre, aux termes du quatrième alinéa de l'article 72-2 de la Constitution : « Tout transfert de compétences entre l'État et les collectivités territoriales s'accompagne de l'attribution de ressources équivalentes à celles qui étaient consacrées à leur exercice. Toute création ou extension de compétences ayant pour conséquence d'augmenter les dépenses des collectivités territoriales est accompagnée de ressources déterminées par la loi » ; 9. Considérant que la loi déférée n'emporte ni création ni extension des compétences en matière de contributions des communes aux frais de fonctionnement des classes élémentaires des établissements du premier degré privés sous contrat d'association ; que, par suite, le grief tiré de la méconnaissance du principe de libre administration des collectivités territoriales manque en fait ;

Atlas translation: 8. Whereas, if, under article 72 of the Constitution, "collectivités territoriales are administered freely by elected councils", this is "under the conditions provided for by law"; whereas, moreover, under the fourth paragraph of article 72-2 of the Constitution: "Any transfer of competences between the State and collectivités territoriales is accompanied by the allocation of resources equivalent to those that were devoted to their exercise. Any creation or extension of competences having the consequence of increasing the expenditure of collectivités territoriales is accompanied by resources determined by law"; 9. whereas the contested law entails neither a creation nor an extension of competences as regards communes' contributions to the operating costs of elementary classes of first-degré private establishments under contrat d'association; whereas, consequently, the objection that the principle of free administration of collectivités territoriales is disregarded fails on the facts;

**Fact:** No prior agreement of the mayor is needed when the expenditure is compulsory under the law; otherwise the law imposes no mandatory financial consequence on the commune of residence (considérant 12).

> 12. Considérant que la participation de la commune de résidence aux frais de fonctionnement des écoles élémentaires publiques comme privées sous contrat d'association, situées hors de son territoire, n'est pas soumise à l'accord préalable du maire lorsque cette dépense a le caractère obligatoire dans les conditions prévues par la loi ; que, lorsque ces conditions ne sont pas remplies, l'application de la loi déférée n'entraîne aucune conséquence financière obligatoire pour la commune de résidence en cas d'inscription d'un enfant dans une école privée sous contrat située dans une autre commune ; que, par suite, le grief manque en fait ;

Atlas translation: 12. Whereas the participation of the commune of residence in the operating costs of public as well as private elementary schools under contrat d'association located outside its territory is not subject to the prior agreement of the mayor when that expenditure is compulsory under the conditions provided for by law; whereas, when those conditions are not met, the application of the contested law entails no mandatory financial consequence for the commune of residence if a child is enrolled in a private school under contract located in another commune; whereas, consequently, the objection fails on the facts;

**Fact:** Operative part, article 1.

> Article premier.- La loi tendant à garantir la parité de financement entre les écoles élémentaires publiques et privées sous contrat d'association lorsqu'elles accueillent des élèves scolarisés hors de leur commune de résidence n'est pas contraire à la Constitution.

Atlas translation: Article 1.- The law aiming to guarantee parity of funding between public and private elementary schools under contrat d'association when they receive pupils schooled outside their commune of residence is not contrary to the Constitution.

**Fact:** The challenge to article 89 of the 2004 law was not examined because the conditions for reviewing an already promulgated provision were not met (considérant 15).

> 15. Considérant que l'article 3 de la loi déférée abroge l'article 89 de la loi du 13 août 2004 précitée ; qu'en outre, l'article 87 de la même loi n'est pas modifié ; qu'il s'ensuit que les conditions pour que le Conseil constitutionnel puisse examiner, dans le cadre de l'article 61 de la Constitution, une disposition législative déjà promulguée ne sont pas remplies ;

Atlas translation: 15. Whereas article 3 of the contested law repeals article 89 of the law of 13 August 2004 referred to above; whereas, moreover, article 87 of the same law is not amended; whereas it follows that the conditions for the Conseil constitutionnel to be able to examine, under article 61 of the Constitution, a legislative provision already promulgated are not met;

### C6. Décision n° 2019-787 DC du 25 juillet 2019, Loi pour une école de la confiance (Decision 2019-787 DC of 25 July 2019, law for a school of trust)
- Type: court decision
- Issuer: Conseil constitutionnel
- Date: 2019-07-25
- Number: 2019-787 DC
- URL: https://www.conseil-constitutionnel.fr/decision/2019/2019787DC.htm
- Accessed: 2026-12-19
- File: C/dc19.txt
- What it was: Review before promulgation under article 61, paragraph 2, registered as 2019-787 DC on 5 July 2019, seized by the deputies listed (the paragraph ends 'députés'); they challenged only article 17 (State resources for communes after compulsory instruction was lowered to three). Result: article 17 in conformity; articles 33 and 53 contrary to the Constitution on procedural grounds (no link with the bill).
- Note: Directly settles the equality challenge to the State's compensation to communes (article 17 of law 2019-791). Not found: any later ruling on that article or on its implementing decree (see Not found).

**Fact:** Who referred it (referral paragraph).

> LE CONSEIL CONSTITUTIONNEL A ÉTÉ SAISI, dans les conditions prévues au deuxième alinéa de l'article 61 de la Constitution, de la loi pour une école de la confiance, sous le n° 2019-787 DC, le 5 juillet 2019,

Atlas translation: THE CONSEIL CONSTITUTIONNEL WAS SEIZED, under the conditions laid down in the second paragraph of article 61 of the Constitution, of the law for a school of trust, under no. 2019-787 DC, on 5 July 2019,

**Fact:** What they challenged (considérant 1).

> 1. Les députés requérants défèrent au Conseil constitutionnel la loi pour une école de la confiance, dont ils contestent l'article 17.

Atlas translation: 1. The deputies who brought the referral submit to the Conseil constitutionnel the law for a school of trust, of which they challenge article 17.

**Fact:** What article 17 does: the State gives communes the resources made necessary by lowering the compulsory instruction age to three, from the 2019 rentrée (considérant 2).

> 2. L'article 17 de la loi déférée détermine les conditions dans lesquelles l'État attribue aux communes les ressources rendues nécessaires par l'abaissement à trois ans, au lieu de six, de l'âge à partir duquel l'instruction est obligatoire. Cet abaissement, prévu à l'article 11, entrera en vigueur à la rentrée scolaire 2019.

Atlas translation: 2. Article 17 of the contested law determines the conditions under which the State allocates to communes the resources made necessary by lowering to three, instead of six, the age from which instruction is compulsory. That lowering, provided for in article 11, will take effect at the 2019 school rentrée.

**Fact:** The challenge: it benefits only communes that were not already voluntarily funding écoles maternelles, said to breach equality, freedom of education and equal access to instruction (considérant 3).

> 3. Les députés requérants reprochent à ces dispositions de ne bénéficier qu'aux communes qui ne finançaient pas déjà, de façon volontaire, des écoles maternelles. En effet, dans la mesure où elles limitent l'accompagnement financier de l'État à la compensation des seules charges supplémentaires créées par l'abaissement à trois ans de l'âge de l'instruction obligatoire, ces dispositions créeraient une différence de traitement entre les communes, contraire au principe d'égalité devant la loi. Pour les mêmes motifs, la liberté de l'enseignement et le principe d'égal accès à l'instruction seraient également méconnus.

Atlas translation: 3. The deputies who brought the referral object that these provisions benefit only communes that were not already voluntarily funding écoles maternelles. Indeed, since they limit the State's financial support to compensating only the additional costs created by lowering to three the age of compulsory instruction, these provisions would create a difference of treatment between communes, contrary to the principle of equality before the law. For the same reasons, freedom of education and the principle of equal access to instruction would also be disregarded.

**Fact:** What the compensation covers: the increase, against 2018-2019, of the compulsory expenditure communes bear for école maternelle classes in 2019-2020, within the part directly due to the lowering to three; it covers public schools and private establishments under contrat d'association (considérant 5).

> 5. Les dispositions contestées prévoient l'attribution par l'État à chaque commune, de manière pérenne, de ressources correspondant à l'augmentation, par rapport à l'année scolaire 2018‑2019, des dépenses obligatoires que la commune prend en charge au titre du financement des écoles et classes maternelles au cours de l'année scolaire 2019‑2020, dans la limite de la part d'augmentation résultant directement de l'abaissement à trois ans de l'âge de l'instruction obligatoire. Ces dépenses sont celles qui bénéficient aux écoles publiques et aux établissements d'enseignement privés ayant passé un contrat d'association avec l'État.

Atlas translation: 5. The contested provisions provide for the State to allocate to each commune, on a lasting basis, resources corresponding to the increase, compared with the 2018-2019 school year, in the compulsory expenditure the commune bears for the funding of écoles maternelles and maternelle classes during the 2019-2020 school year, up to the share of the increase resulting directly from lowering to three the age of compulsory instruction. That expenditure is the expenditure benefiting public schools and private educational establishments that have concluded a contrat d'association with the State.

**Fact:** The difference of treatment between communes, and what each group receives (considérant 6).

> 6. Il résulte des dispositions contestées une différence de traitement entre les communes, selon qu'elles finançaient ou non des classes maternelles avant l'abaissement à trois ans de l'âge de l'instruction obligatoire. Les communes qui n'en finançaient aucune bénéficient, de ce fait, d'une compensation financière de l'État correspondant à la totalité des charges résultant de cet abaissement. Il en va différemment des communes qui avaient financé de telles classes, soit au sein d'une école élémentaire publique, soit en créant une école maternelle publique, soit en donnant leur accord à la conclusion du contrat liant une école maternelle privée et l'État. Ces dernières communes ne bénéficient d'une compensation qu'à hauteur des charges créées par la loi déférée, résultant de l'augmentation du nombre d'élèves scolarisés ou de l'obligation de financer les écoles privées dont le contrat d'association n'avait pas été approuvé par la commune.

Atlas translation: 6. The contested provisions result in a difference of treatment between communes, depending on whether or not they funded maternelle classes before the age of compulsory instruction was lowered to three. Communes that funded none receive, as a result, financial compensation from the State corresponding to the totality of the costs resulting from that lowering. It is otherwise for communes that had funded such classes, whether within a public elementary school, by creating a public école maternelle, or by agreeing to the conclusion of the contract linking a private école maternelle and the State. The latter communes receive compensation only up to the costs created by the contested law, resulting from the increase in the number of pupils enrolled or from the obligation to fund private schools whose contrat d'association had not been approved by the commune.

**Fact:** Why the difference is justified: those communes were already exercising the competence, and the difference matches the purpose of the law, which applies article 72-2 of the Constitution (considérants 7 and 8).

> 7. Toutefois, d'une part, les communes qui, au cours de l'année scolaire 2018-2019, avaient institué des classes maternelles ou écoles maternelles publiques ou approuvé des contrats d'association d'écoles maternelles privées, ont contribué à ce titre à leur financement, dans les conditions prévues par le code de l'éducation. Ces communes ne sont, ainsi, pas placées dans une situation identique à celle des autres communes, qui n'exerçaient pas déjà les mêmes compétences et ne supportaient donc pas les charges correspondantes. 8. D'autre part, la différence de traitement contestée est en rapport direct avec l'objet de la loi qui l'établit, qui consiste, en application de la seconde phrase du quatrième alinéa de l'article 72-2 de la Constitution, à accompagner de ressources financières une extension de compétence ayant pour conséquence d'augmenter les dépenses des collectivités territoriales.

Atlas translation: 7. However, first, communes that, during the 2018-2019 school year, had set up maternelle classes or public écoles maternelles or approved contrats d'association of private écoles maternelles contributed on that basis to their funding, under the conditions laid down by the education code. Those communes are therefore not placed in a situation identical to that of the other communes, which were not already exercising the same competences and therefore did not bear the corresponding costs. 8. Second, the contested difference of treatment is directly related to the purpose of the law that establishes it, which consists, in application of the second sentence of the fourth paragraph of article 72-2 of the Constitution, in accompanying with financial resources an extension of competence having the consequence of increasing the expenditure of collectivités territoriales.

**Fact:** Result on article 17 (considérant 10).

> 10. L'article 17, qui ne méconnaît pas non plus la liberté de l'enseignement et le principe d'égal accès à l'instruction, ni aucune autre exigence constitutionnelle, est conforme à la Constitution.

Atlas translation: 10. Article 17, which does not disregard freedom of education, the principle of equal access to instruction or any other constitutional requirement either, is in conformity with the Constitution.

**Fact:** Operative part, article 2.

> Article 2. - L'article 17 de la même loi est conforme à la Constitution.

Atlas translation: Article 2. - Article 17 of the same law is in conformity with the Constitution.

### C7. Décision n° 81713 du 6 avril 1990, Département d'Ille-et-Vilaine (Conseil d'État, ArianeWeb) (Decision 81713 of 6 April 1990, Département of Ille-et-Vilaine)
- Type: court decision
- Issuer: Conseil d'État
- Date: 1990-04-06
- Number: 81713
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/1990-04-06/81713
- Accessed: 2026-12-19
- File: C/ce1990.txt
- What it was: Ruling on an administrative act: the département's appeal against the Rennes administrative tribunal's judgment annulling a conseil général deliberation (6 January 1986) that subsidised private collèges at 30 per cent for building and extension. The prefect's referral (déféré) and the demands of a teachers' union section and a parents' council committee were before the tribunal. Appeal rejected.
- Note: ArianeWeb lists the formation as 'Section du Contentieux' and 'Publié au recueil Lebon'; the coordinator's brief called it 'Assemblée' (see Conflicts). The decision gives no sum other than the 2 000 000 F credit voted.

**Fact:** What the département had decided and why it was unlawful: subsidies above the limit.

> Considérant que par sa délibération en date du 6 janvier 1986, le conseil général d'Ille-et-Vilaine a décidé de subventionner au taux de 30 % la construction et l'extension de collèges privés, a voté un crédit budgétaire de 2 000 000 F à cet effet et a accordé des subventions d'investissement aux collèges de Bruz, de Liffré et d'Argentré-du-Plessis ; qu'en accordant de telles subventions, qui excèdent les limites ci-dessus rappelées, le conseil général d'Ille-et-Vilaine a méconnu les dispositions législatives précitées ;

Atlas translation: Whereas, by its deliberation of 6 January 1986, the conseil général of Ille-et-Vilaine decided to subsidise at the rate of 30 % the construction and extension of private collèges, voted a budget credit of 2,000,000 francs for that purpose and granted investment subsidies to the collèges of Bruz, Liffré and Argentré-du-Plessis; whereas, in granting such subsidies, which exceed the limits recalled above, the conseil général of Ille-et-Vilaine disregarded the legislative provisions cited above;

**Fact:** The Falloux-law limit: for private secondary general-education establishments under contrat d'association, collectivités territoriales may subsidise within one tenth of expenditure not covered by public funds paid under the contract.

> Considérant qu'aux termes de l'article 69 de la loi du 15 mars 1850 : "Les établissements libres peuvent obtenir des communes, des départements ou de l'Etat, un local et une subvention, sans que cette subvention puisse excéder le dixième des dépenses annuelles de l'établissement" ; que cette disposition qui n'a fait l'objet d'aucune abrogation expresse ne peut pas non plus être regardée comme implicitement abrogée par une loi postérieure ; que, s'agissant des établissements secondaires privés d'enseignement général placés sous le régime du contrat d'association défini par la loi du 31 décembre 1959 modifiée sur les rapports entre l'Etat et les établissements d'enseignement privés, ladite disposition permet aux collectivités territoriales de mettre à leur disposition un local existant et de leur accorder des subventions dans la limite du dixième des dépenses autres que les catégories de dépenses couvertes par des fonds publics versés au titre du contrat d'association ;

Atlas translation: Whereas, under article 69 of the law of 15 March 1850: "Free establishments may obtain from communes, départements or the State premises and a subsidy, provided that this subsidy may not exceed one tenth of the establishment's annual expenditure"; whereas this provision, which has not been expressly repealed, cannot either be regarded as implicitly repealed by a later law; whereas, as regards private secondary general-education establishments placed under the contrat d'association regime defined by the law of 31 December 1959 as amended on relations between the State and private educational establishments, that provision allows collectivités territoriales to make an existing premises available to them and to grant them subsidies within one tenth of the expenditure other than the categories of expenditure covered by public funds paid under the contrat d'association;

**Fact:** Operative part, article 1.

> Article 1er : La requête du département d'Ille-et-Vilaine est rejetée.

Atlas translation: Article 1: The application of the département of Ille-et-Vilaine is rejected.

### C8. Décision n° 64076 du 27 janvier 1988, Ministre de l'éducation nationale (affaire de l'enfant Giraud) (Conseil d'État, ArianeWeb) (Decision 64076 of 27 January 1988, State liability for teaching not provided)
- Type: court decision
- Issuer: Conseil d'État
- Date: 1988-01-27
- Number: 64076
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/1988-01-27/64076
- Accessed: 2026-12-19
- File: C/ce1988.txt
- What it was: Ruling on a judgment: the Minister of National Education's appeal against the Lyon administrative tribunal's judgment ordering the State to pay 1,000 F for the failure of public teaching in certain subjects in a specialised section of a public collège in 1978-1979. Appeal rejected.
- Note: ArianeWeb lists it as 'Publié au recueil Lebon', Section du Contentieux; the page's text names 'l'enfant Giraud'. A companion decision n° 64077 of the same day (not published in the Lebon) is not used. This is the rule on unreplaced or missing teaching; the decision says nothing about Seine-Saint-Denis.

**Fact:** The minister's legal duty to ensure all compulsory subjects, and the fault when pupils are deprived for an appreciable period without justification.

> Considérant que la mission d'intérêt général d'enseignement qui lui est confiée impose au MINISTRE DE L'EDUCATION NATIONALE l'obligation légale d'assurer l'enseignement de toutes les matières obligatoires inscrites aux programmes d'enseignement tels qu'ils sont définis par les dispositions législatives et réglementaires en vigueur selon les horaires réglementairement prescrits ; que le manquement à cette obligation légale qui a pour effet de priver, en l'absence de toute justification tirée des nécessités de l'organisation du service, un élève de l'enseignement considéré pendant une période appréciable, est constitutif d'une faute de nature à engager la responsabilité de l'Etat ;

Atlas translation: Whereas the general-interest teaching mission entrusted to the Minister of National Education places on the minister the legal obligation to ensure the teaching of all the compulsory subjects entered in the teaching programmes as defined by the legislative and regulatory provisions in force, according to the hours prescribed by regulation; whereas a breach of that legal obligation which has the effect of depriving a pupil of the teaching in question for an appreciable period, in the absence of any justification drawn from the needs of the organisation of the service, is a fault of a kind to engage the liability of the State;

**Fact:** A shortage of budget credits does not relieve the State of liability.

> Considérant qu'il résulte de l'instruction que l'enfant Giraud a été privé de sept heures d'enseignement hebdomadaire dont il devait bénéficier au cours de l'année scolaire 1978-1979 ; que l'Etat doit être déclaré responsable des conséquences dommageables pour l'enfant X... de la carence des services d'enseignement ; que le manque de crédits budgétaires allégué par le MINISTRE DE L'EDUCATION NATIONALE ne saurait, en tout état de cause, exonérer l'Etat de la responsabilité qui lui incombe ;

Atlas translation: Whereas it emerges from the investigation that the child Giraud was deprived of seven hours of weekly teaching that he should have received during the 1978-1979 school year; whereas the State must be declared liable for the harmful consequences for the child of the failure of the teaching services; whereas the lack of budget credits alleged by the Minister of National Education cannot, in any event, relieve the State of the liability that falls on it;

**Fact:** The judgment under appeal: the Lyon administrative tribunal ordered the State to pay 1,000 francs (added at stage (c)).

> annule le jugement en date du 4 septembre 1984 par lequel le tribunal administratif de Lyon a condamné l'Etat à verser à M. X... la somme de 1 000 F, en réparation du préjudice subi par l'enfant de ce dernier du fait de la carence du service public de l'enseignement dans certaines matières ;

Atlas translation: annul the judgment of 4 September 1984 by which the Lyon administrative tribunal ordered the State to pay M. X... the sum of 1,000 francs, in compensation for the harm suffered by his child because of the failure of the public teaching service in certain subjects;

**Fact:** Operative part, article 1: the minister's appeal is rejected (added at stage (c)).

> Le recours du MINISTRE DE L'EDUCATION NATIONALE est rejeté.

Atlas translation: The appeal of the Minister of National Education is rejected.

### C9. Décision n° 428311 du 19 juillet 2022 (Conseil d'État, ArianeWeb) (Decision 428311 of 19 July 2022, State liability for failing to school a disabled child)
- Type: court decision
- Issuer: Conseil d'État
- Date: 2022-07-19
- Number: 428311
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2022-07-19/428311
- Accessed: 2026-12-19
- File: C/ce2022.txt
- What it was: Ruling on an appeal in cassation by a child's parents against a Lyon administrative court of appeal judgment; the Conseil d'État set it aside, ruled on the merits and ordered the State to pay 27,000 euros in total for a child not schooled from September 2011 to January 2013. Published in the Lebon (4ème - 1ère chambres réunies).
- Note: It concerns a child with a disability and the State's duty to make schooling effective. It is not about unreplaced teachers; a lawyer's web page cited it for that, which the decision does not support. Included only as the Conseil d'État's statement of the State's responsibility for the right to schooling.

**Fact:** The State must take the measures and use the means needed so that the right to education and the schooling obligation are effective, including for children with disabilities (point 4).

> 4. Il résulte de l'ensemble de ces dispositions, d'une part, que le droit à l'éducation étant garanti à chacun quelles que soient les différences de situation et, d'autre part, que l'obligation scolaire s'appliquant à tous, les difficultés particulières que rencontrent les enfants en situation de handicap ne sauraient avoir pour effet ni de les priver de ce droit, ni de faire obstacle au respect de cette obligation. Ainsi, il incombe à l'Etat, au titre de sa mission d'organisation générale du service public de l'éducation, et, le cas échéant, de ses responsabilités à l'égard des établissements sociaux et médico-sociaux, de prendre l'ensemble des mesures et de mettre en oeuvre les moyens nécessaires pour que ce droit et cette obligation aient, pour les enfants en situation de handicap, un caractère effectif.

Atlas translation: 4. It follows from all these provisions, first, that since the right to education is guaranteed to everyone whatever the differences in situation and, second, that the schooling obligation applies to everyone, the particular difficulties met by children with disabilities cannot have the effect either of depriving them of that right or of obstructing compliance with that obligation. Thus it falls to the State, under its mission of general organisation of the public education service and, where applicable, its responsibilities towards social and medico-social establishments, to take all measures and put in place the means necessary for that right and that obligation to be effective for children with disabilities.

**Fact:** The State's failure to ensure effectively the right to education of children under the schooling obligation is a fault engaging its liability (point 5).

> 5. Il s'ensuit que la carence de l'Etat à assurer effectivement le droit à l'éducation des enfants soumis à l'obligation scolaire est constitutive d'une faute de nature à engager sa responsabilité.

Atlas translation: 5. It follows that the State's failure to ensure effectively the right to education of children subject to the schooling obligation is a fault of a kind to engage its liability.

### C10. Décision n° 259290 du 11 février 2005, Organisme de gestion du Cours du Sacré-Cœur et autres (Conseil d'État, ArianeWeb) (Decision 259290 of 11 February 2005, département's contribution to private collèges)
- Type: court decision
- Issuer: Conseil d'État
- Date: 2005-02-11
- Number: 259290
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2005-02-11/259290
- Accessed: 2026-12-19
- File: C/ce2005.txt
- What it was: Ruling in cassation on an interim-relief (référé) order: private-school management bodies sought an expert to determine what the département of Val-de-Marne spent on its public collèges from 1996 to 2000, for the calculation of the département's contribution to private collèges under contrat d'association. The Conseil d'État annulled the order in part and ordered the expertise, excluding real-estate investment spending. Published in the Lebon (Section du Contentieux).
- Note: The decision's text reads 'COURS DU SACRE-C?UR' on the ArianeWeb page; the title above is the correct form of the name. It states no contribution amount.

**Fact:** How a département's contribution to private collèges under contract is calculated: per-pupil average of the public collèges' material operating costs.

> qu'il résulte de ces dispositions que le département doit prendre en charge les dépenses de fonctionnement des classes des collèges privés placés sous le régime du contrat d'association pour un montant déterminé par le quotient des dépenses de fonctionnement matériel des collèges publics par le nombre d'élèves de ces derniers ;

Atlas translation: that it follows from these provisions that the département must bear the operating expenses of the classes of private collèges placed under the contrat d'association regime, for an amount determined by the quotient of the material operating expenses of the public collèges divided by the number of pupils in those collèges;

**Fact:** Real-estate investment spending, including loans, is not counted in that calculation.

> Considérant toutefois que le législateur n'a pas entendu que les dépenses d'investissement immobilier correspondant notamment au coût des emprunts contractés pour cet objet soient prises en compte dans le calcul de la contribution forfaitaire due au titre des dispositions précitées de l'article 27-5 de la loi du 22 juillet 1983 modifiée ; que l'expertise sollicitée n'est, dès lors, pas utile en tant qu'elle porte sur ces dépenses ;

Atlas translation: Whereas, however, the legislator did not intend real-estate investment expenditure, corresponding notably to the cost of loans taken out for that purpose, to be taken into account in calculating the flat-rate contribution owed under the provisions cited above of article 27-5 of the law of 22 July 1983 as amended; whereas the expertise requested is, therefore, not useful insofar as it concerns that expenditure;

### C11. Décision n° 51755 54861 du 13 mars 1987, Fédération nationale des organismes de gestion des établissements de l'enseignement catholique (FNOGEC) et autre (Conseil d'État, ArianeWeb) (Decision 51755 54861 of 13 March 1987, State forfait for private classes under contract)
- Type: court decision
- Issuer: Conseil d'État
- Date: 1987-03-13
- Number: 51755 54861
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/1987-03-13/51755
- Accessed: 2026-12-19
- File: C/ce1987.txt
- What it was: Ruling on administrative acts: an application by a federation of Catholic school management bodies and an association to annul two interministerial orders (13 April and 22 September 1983) fixing the State's per-pupil contribution to the operating costs of private classes under contrat d'association for 1982-1983. Both orders annulled. Published in the Lebon (Section).
- Note: The URL ends 51755; the decision joins 51755 and 54861. It states what the State owes per pupil (the 'forfait d'externat'), not what communes owe.

**Fact:** The State's forfait d'externat is set at the average cost of keeping a day pupil (élève externe) in a corresponding public State establishment (article 14 of the 1960 decree, as quoted).

> Ce forfait d'externat, calculé par élève, est égal au coût moyen de l'entretien d'un élève externe dans un établissement public de l'Etat de catégorie correspondante.

Atlas translation: This forfait d'externat, calculated per pupil, is equal to the average cost of keeping a day pupil (élève externe) in a public State establishment of the corresponding category.

**Fact:** Why the orders were unlawful: the ministers only applied percentage increases to the previous year's amounts instead of finding the average cost.

> les ministres signataires de cet arrêté n'ont pas, ainsi qu'ils y étaient tenus par l'article 14 du décret du 28 juillet 1960, recherché, "conformément aux critères prévus par la loi de finances", quel était "le coût moyen d'entretien d'un élève externe dans les établissements publics de l'Etat de catégorie correspondante" pour l'année dont il s'agit ; qu'ils se sont bornés à appliquer des pourcentages d'augmentation aux montants fixés pour l'année scolaire précédente

Atlas translation: the ministers who signed that order did not, as they were bound to do by article 14 of the decree of 28 July 1960, seek out "in accordance with the criteria provided for by the finance law" what was "the average cost of keeping a day pupil (élève externe) in the public State establishments of the corresponding category" for the year in question; they confined themselves to applying percentage increases to the amounts fixed for the previous school year

**Fact:** Operative part, article 1.

> Les arrêtés des 13 avril 1983 et 22 septembre 1983 sont annulés.

Atlas translation: The orders of 13 April 1983 and 22 September 1983 are annulled.

### C12. Décision n° 325846 du 12 octobre 2011, Commune de Clermont-Ferrand (Conseil d'État, ArianeWeb) (Decision 325846 of 12 October 2011, commune's contribution to a private elementary school under contract)
- Type: court decision
- Issuer: Conseil d'État
- Date: 2011-10-12
- Number: 325846
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2011-10-12/325846
- Accessed: 2026-12-19
- File: C/ce2011b.txt
- What it was: Ruling in cassation: the commune of Clermont-Ferrand's appeal against a Lyon administrative court of appeal judgment upholding an award to the management body (OGEC) of the école catholique Fénelon for an insufficient communal contribution to the operating costs of its elementary classes in 1997-1998 to 2000-2001. Appeal rejected. Published in the Lebon.
- Note: The decision recites the rule as it stood then (article 4 of the 1959 law, now education code L. 442-5, and decree of 22 April 1960). It states the parity principle; it does not state the sums per pupil.

**Fact:** Communes must fund private elementary classes under contract on the average cost of a pupil in an equivalent public class, counting the costs communes actually bear.

> qu'il résulte de ces dispositions que les communes, qui ont la charge des écoles élémentaires publiques, sont tenues de prendre en charge les dépenses de fonctionnement des classes des écoles élémentaires de l'enseignement privé sous contrat d'association ; que le calcul de la contribution due par les communes à ce titre s'opère par référence au coût moyen d'un élève d'une classe équivalente dans les établissements de l'enseignement public, lequel doit prendre en compte les dépenses effectivement supportées par les communes pour assurer le fonctionnement de leurs écoles ;

Atlas translation: that it follows from these provisions that communes, which are responsible for public elementary schools, are bound to bear the operating expenses of the classes of private elementary schools under contrat d'association; that the contribution owed by communes on that basis is calculated by reference to the average cost of a pupil in an equivalent class in public education establishments, which must take into account the expenditure communes actually bear to ensure the operation of their schools;

**Fact:** Costs such as school transport, school medicine, sports instructors and classes de découverte count even if they are not compulsory communal expenditure.

> Considérant, en deuxième lieu, que la cour a pu, sans erreur de droit, juger que les dépenses de la commune relatives au transport des élèves lors d'activités scolaires, à la médecine scolaire, en plus des dépenses assumées à ce titre par l'Etat, à la rémunération d'intervenants lors des séances d'activités physiques et sportives et aux classes de découverte, ayant été exposées dans le cadre de l'activité scolaire des classes élémentaires, devaient, alors même qu'il ne s'agirait pas de dépenses obligatoires de la commune, être prises en compte pour le calcul de la participation de cette dernière au titre des dépenses de fonctionnement des classes élémentaires des établissements d'enseignement privés sous contrat d'association ;

Atlas translation: Whereas, second, the court was able, without error of law, to rule that the commune's expenditure on transporting pupils during school activities, on school medicine in addition to the expenditure borne for it by the State, on paying instructors for physical and sports sessions and on classes de découverte, having been incurred within the school activity of the elementary classes, had to be taken into account in calculating the commune's participation in the operating costs of the elementary classes of private educational establishments under contrat d'association, even though they were not compulsory expenditure of the commune;

**Fact:** The commune alone fixes the average cost used as reference; an agreement with the school cannot displace the legal calculation.

> il incombe à la commune seule de fixer, conformément aux dispositions législatives et réglementaires rappelées ci-dessus, le coût moyen d'un élève d'une classe équivalente dans les établissements de l'enseignement public servant de référence au calcul de cette contribution ; que, par suite, la seule circonstance que la commune et l'organisme gestionnaire de l'établissement seraient engagés dans des relations contractuelles ayant pour objet ou pour effet de fixer ce coût moyen ou le montant de cette contribution ne saurait ni faire obstacle à leur détermination conformément aux dispositions législatives et réglementaires applicables, ni être regardée comme constitutive d'une faute

Atlas translation: it falls to the commune alone to fix, in accordance with the legislative and regulatory provisions recalled above, the average cost of a pupil in an equivalent class in public education establishments that serves as the reference for calculating this contribution; consequently, the mere fact that the commune and the body managing the establishment are engaged in contractual relations whose object or effect is to fix that average cost or the amount of that contribution can neither prevent their determination in accordance with the applicable legislative and regulatory provisions, nor be regarded as constituting a fault

### C13. Décision n° 391876 du 2 mai 2018, Commune de Plestin-les-Grèves et OGEC Notre-Dame (Conseil d'État, ArianeWeb) (Decision 391876 of 2 May 2018, commune funding of a private école maternelle and primary classes)
- Type: court decision
- Issuer: Conseil d'État
- Date: 2018-05-02
- Number: 391876
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2018-05-02/391876
- Accessed: 2026-12-19
- File: C/ce2018.txt
- What it was: Ruling in cassation and on the merits (second cassation): cross-appeals by the commune of Plestin-les-Grèves and by the management body (OGEC) of the école Notre-Dame against a Nantes administrative court of appeal judgment on the commune's contributions to the operating costs of the school's maternelle and elementary classes, 1991-1992 to 2001-2002. The Conseil d'État annulled the judgment and fixed the commune's payment at 117,914 euros. Mentioned in the Lebon tables (3ème - 8ème chambres réunies).
- Note: The title names the parties as the decision's text gives them; ArianeWeb's own heading is only 'Décision n° 391876'. The facts date from before 2019, when maternelle became compulsory.

**Fact:** For maternelle classes, the commune where the school sits must fund them only if it agreed to the contract (point 17, decree of 22 April 1960, art. 7).

> En ce qui concerne les classes maternelles ou enfantines, la commune siège de l'établissement, si elle a donné son accord à la conclusion du contrat, est tenue d'assumer, pour les élèves domiciliés dans la commune et dans les mêmes conditions que pour les classes maternelles ou enfantines publiques, les dépenses de fonctionnement (matériel) des classes sous contrat, sous réserve des charges afférentes aux personnels enseignants rémunérés directement par l'Etat.

Atlas translation: As regards maternelle or enfantine classes, the commune where the establishment is located, if it gave its agreement to the conclusion of the contract, is bound to bear, for pupils living in the commune and on the same conditions as for public maternelle or enfantine classes, the operating expenses (materials) of the classes under contract, subject to the costs relating to teaching staff paid directly by the State.

**Fact:** A commune that wants to stop funding maternelle classes must deliberate and notify the school; it takes effect only from the next school year after notification (point 18).

> 18. Pour les écoles privées ayant conclu avec l'Etat un contrat d'association pour une durée déterminée avec tacite reconduction, les communes qui ne souhaitent pas renouveler leur accord de prise en charge des dépenses de fonctionnement des classes maternelles doivent prendre une délibération en ce sens et la notifier à la personne morale responsable de l'école avant la reconduction tacite du contrat. En cas de contrat d'association à durée indéterminée, la délibération peut être prise à tout moment. Sous réserve de sa transmission à l'Etat au titre du contrôle de légalité, elle devient exécutoire, en dépit des stipulations contraires qui seraient maintenues dans le contrat d'association, dès qu'elle a été notifiée à son destinataire. Elle ne peut, toutefois, produire d'effet au cours de l'année scolaire au cours de laquelle elle est ainsi notifiée.

Atlas translation: 18. For private schools that have concluded with the State a contrat d'association for a fixed term with tacit renewal, communes that do not wish to renew their agreement to bear the operating expenses of maternelle classes must adopt a deliberation to that effect and notify it to the legal entity responsible for the school before the tacit renewal of the contract. In the case of a contrat d'association of indefinite duration, the deliberation may be adopted at any time. Subject to its transmission to the State under legality review, it becomes enforceable, despite contrary stipulations that might remain in the contrat d'association, as soon as it has been notified to its addressee. It may not, however, have effect during the school year in which it is thus notified.

**Fact:** How the amount owed is calculated: pupils times a per-pupil forfait based on public-school operating costs, minus what the school received (point 25).

> 25. Le montant de la réparation due à l'OGEC correspond, pour chacune de ces années scolaires, à la différence entre le produit du nombre d'élèves à prendre en compte par un forfait individuel par élève calculé au regard des dépenses de fonctionnement des écoles publiques et les montants reçus par l'OGEC, telle qu'elle figure à l'annexe 12 de l'expertise ordonnée en référé.

Atlas translation: 25. The amount of the compensation owed to the OGEC corresponds, for each of those school years, to the difference between the product of the number of pupils to be taken into account and an individual per-pupil forfait calculated in light of the operating expenses of public schools, and the amounts received by the OGEC, as shown in annex 12 of the expert report ordered in interim proceedings.

**Fact:** The commune's annual deliberations fixing its participation are individual decisions of purely financial object (point 10).

> 10. Les délibérations annuelles fixant la participation d'une commune au fonctionnement des classes des écoles privées sous contrat d'association présentent le caractère de décisions individuelles dont l'objet est purement pécuniaire et non de mesures réglementaires relatives à l'organisation du service public de l'enseignement.

Atlas translation: 10. The annual deliberations fixing a commune's participation in the operation of the classes of private schools under contrat d'association are individual decisions whose object is purely financial and not regulatory measures relating to the organisation of the public education service.

### C14. Décision n° 337877 du 23 mars 2011, M. A et Syndicat national des enseignements de second degré (SNES) (Conseil d'État, ArianeWeb) (Decision 337877 of 23 March 2011, use of the dotation horaire in public collèges and lycées)
- Type: court decision
- Issuer: Conseil d'État
- Date: 2011-03-23
- Number: 337877
- URL: https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2011-03-23/337877
- Accessed: 2026-12-19
- File: C/ce2011a.txt
- What it was: Ruling on an administrative act: applications by an individual and by the SNES teachers' union to annul part of article 3 of decree 2010-99 of 27 January 2010 (article R. 421-9, 7°, education code), which lets the chef d'établissement fix the use of the dotation horaire (hours of teaching allotted to a collège or lycée) when the conseil d'administration twice rejects his proposal. Applications rejected. Mentioned in the Lebon tables.
- Note: Shows who decides the local use of the hours and that an individual and a union could challenge the decree. It does not show how the State distributes hours or posts between schools, nor whether pupils or communes can contest an allocation. The page names 'M. Igor A'; the decision's text is used as it stands.

**Fact:** The use of the hours of teaching allotted to the school ('dotations en heures') is among the matters the head puts to the school board (considérant on R. 421-9, 7°).

> qu'en vertu du 7° de l'article R. 421-9 du même code, le chef d'établissement soumet au conseil d'administration les mesures à prendre dans les domaines définis à cet article ; qu'au nombre des domaines que ces dispositions définissent figure l'emploi des dotations en heures d'enseignement dans le respect des obligations résultant des horaires réglementaires ;

Atlas translation: that, under 7° of article R. 421-9 of the same code, the chef d'établissement submits to the conseil d'administration the measures to be taken in the fields defined by that article; that among the fields those provisions define is the use of the allotments of teaching hours, in compliance with the obligations resulting from the regulatory timetables;

**Fact:** If the board twice fails to adopt a proposal, the head, as State representative, settles the use of the hours.

> qu'il résulte de l'ensemble des dispositions législatives et réglementaires rappelées ci-dessus que, dans l'hypothèse où la proposition du chef d'établissement relative à l'emploi des dotations en heures instruite par la commission permanente ne recueille pas, au besoin après amendement, une majorité des voix du conseil d'administration au terme de sa première délibération, la commission permanente procède à une nouvelle instruction ; que la nouvelle proposition du chef d'établissement instruite comme il a été dit par cette commission est soumise à la délibération et au vote du conseil d'administration ; qu'en cas de nouvelle absence de majorité au conseil d'administration pour adopter une proposition d'emploi des dotations en heures, il revient au chef d'établissement en qualité de représentant de l'Etat de l'arrêter ;

Atlas translation: that it follows from all the legislative and regulatory provisions recalled above that, where the chef d'établissement's proposal on the use of the allotments of hours, examined by the permanent commission, does not obtain, if need be after amendment, a majority of the votes of the conseil d'administration at the end of its first deliberation, the permanent commission carries out a fresh examination; that the chef d'établissement's new proposal, examined as stated by that commission, is submitted to the deliberation and vote of the conseil d'administration; that, if there is again no majority on the conseil d'administration to adopt a proposal on the use of the allotments of hours, it falls to the chef d'établissement, as State representative, to settle it;

**Fact:** Operative part, article 1.

> Les requêtes de M. A et du SYNDICAT NATIONAL DES ENSEIGNEMENTS DE SECOND DEGRE sont rejetées.

Atlas translation: The applications of M. A and of the Syndicat national des enseignements de second degré are rejected.

## Candidate key cases (Part C)

Described as what each decision was; none of these decisions states a revenue share or sum except where noted. For revenue shares (who pays what), no court decision is the right source: use Part B, candidate 1 (B1, Insee/DEPP, *Compte de l'éducation*, 2024) with B7 (Cour des comptes, private education under contract) for the State and local shares by sector and level.

| Decision | What it was | What it changed or settled for school funding | Sources in packet |
|---|---|---|---|
| 77-87 DC, 23 Nov 1977 | Review of the 'loi Guermeur' before promulgation, referred by senators | Freedom of education is a fundamental principle recognised by the laws of the Republic; State aid to private schools and State-paid costs of private operation and teacher training raised no constitutional objection | C1 |
| 84-185 DC, 18 Jan 1985 | Review of the law amending the 1983 decentralisation law (private schools), referred by senators and deputies | The commune's veto over a primary-level contrat d'association (article 27-2) was struck; State aid may be tied to teachers' appointment by agreement | C2 |
| 93-329 DC, 13 Jan 1994 | Review of the law on local investment aid to private schools under contract, referred by senators and deputies | Article 2 struck: local aid needs objective criteria, equal treatment of comparable private schools and protection of public schools from unequal treatment | C3 |
| 2009-591 DC, 22 Oct 2009 | Review of the 'loi Carle' (resident commune's contribution for a pupil in a private primary school in another commune), referred by deputies | Upheld: laïcité allows public funding of private schools under contrat d'association; no new competence, so no article 72-2 compensation was owed; the contribution is compulsory only in listed cases | C5, with C12 and C13 for how the communal contribution is calculated |
| 2019-787 DC, 25 Jul 2019 | Review of the 'école de la confiance' law, referred by deputies on article 17 | The State's compensation to communes for lowering compulsory instruction to three is constitutional although communes already funding maternelle receive less; applies article 72-2 | C6 |
| Conseil d'État, 6 Apr 1990, no. 81713 | Département's appeal against annulment of its 30 per cent subsidy to private collèges | One-tenth ceiling (Falloux law, article 69) on local subsidies to private secondary general-education schools under contract | C7 |
| Conseil d'État, 27 Jan 1988, no. 64076 | Minister's appeal against State liability for teaching hours not provided | The State must provide all compulsory teaching; lack of budget credits does not excuse it; no other source in this packet applies it to a particular département | C8 |
| (optional) Conseil d'État forfait decisions: 1987, 2005, 2011, 2018 | Challenges over what the State, départements and communes owe private schools under contract | Parity: per-pupil average cost of the public equivalent; commune consent for maternelle; département's calculation excludes real-estate investment | C10 to C13 |

Dropped from the candidate list (see Not found): 99-414 DC is kept in C4 only as a minor case (State aid to private agricultural education); it does not concern local funding or public schools.

## Not found (Part C)

- **Légifrance and education.gouv.fr copies of any decision**: not used (they refuse plain requests; instructed not to work around). Where Légifrance is the only copy, the decision is not in the packet. The Conseil d'État ArianeWeb pages (conseil-etat.fr) and the Conseil constitutionnel pages answered plain `curl`, and were used.
- **JADE open data (echanges.dila.gouv.fr/OPENDATA/JADE/)**: the global archive Freemium_jade_global_20261108-140000.tar.gz is about 1.2 GB, over the 50 MB limit; not downloaded. ArianeWeb gave the old decisions instead.
- **A QPC or later ruling on article 17 of law 2019-791 or on the compensation decree (décret 2019-1555)**: web search found none; not found in the Conseil d'État pages I could open. Absence of a result is not proof none exists.
- **A QPC on the forfait communal (education code L. 442-5)**: a web search found none.
- **The finance act for 2026 (decision 2026-901 DC of 19 February 2026)**: opened from the official page (saved as src/C/dc26.txt); a text search found no passage on schools (only a housing-aid rule for foreign students). Nothing from it is in the packet. No other 2025-2026 decision on school finance was found.
- **Conseil d'État decisions on who decides the carte scolaire or the allocation of teaching posts, or whether pupils or communes may contest it**: not found. C14 shows only who decides the local use of a school's hours.
- **A Conseil d'État decision on Seine-Saint-Denis teacher shortage or unreplaced absences (State liability)**: not found. A search surfaced only lawyers' pages and news about communes suing the State; 1988 (C8) is the only decision in the packet on the principle. The decision of 19 July 2022 (C9) concerns a disabled child, not unreplaced teachers.
- **Décision 2017-681 QPC, 2013-322 QPC and 2021-818 DC**: search results; not opened or relevant to school funding; not in the packet.
- **CE 2 June 2010, no. 309948 (circular on communal funding of private schools)**: opened but not used; the rule it applied (article 89 of the 2004 law) is repealed by article 3 of the 2009 law (see C5, considérant 15).

## Conflicts (Part C)

- **Formation of CE no. 81713**: the coordinator's brief called it 'Assemblée, 6 April 1990'. The ArianeWeb page lists 'Section du Contentieux'. The decision text is used; the label should follow the page.
- **Docket of the 'Giraud' decision**: web search results gave n° 64076 and 64077; ArianeWeb shows 64076 as published in the Lebon and 64077 as unpublished, with identical reasoning (6 hours against 7 hours). 64076 is used.
- None between the sources used, apart from the two above.


---

# Part D: additions by the main session (France)

Accessed 2026-12-19. Same format as Parts A to C.

### D1. Question écrite n° 14260 : Critères d'allocation des moyens d'enseignement dans les communes rurales (Written question 14260: criteria for allocating teaching resources in rural communes) - ministry answer
- Type: agency document
- Issuer: Ministry of National Education, answer published by the Assemblée nationale
- Date: 2026-10-20 (answer); question 2026-04-14
- URL: https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE14260
- Accessed: 2026-12-19
- File: D/an_qe14260.txt
- Note: The ministry's own short account of how the premier degré map is drawn up. Read with A13, A15 and A40 (who decides and who is consulted) and B5 (the national model).

**Fact:** MECHANISM, premier degré: the carte scolaire is drawn up each year from demographic change, within the staffing plans fixed by the finance act. Answer.

> La carte scolaire du premier degré est élaborée chaque année à partir des évolutions démographiques constatées et projetées, dans le cadre des schémas d'emploi fixés par la loi de finances.

Atlas translation: The carte scolaire of the premier degré is drawn up each year from observed and projected demographic changes, within the staffing plans (schémas d'emploi) fixed by the finance act.

**Fact:** MECHANISM, premier degré: the DASEN decides class openings and closings on pupil numbers, territorial features and distance. Answer.

> Les ouvertures et fermetures de classes sont arrêtées par les DASEN au regard des effectifs, des spécificités territoriales et des contraintes d'éloignement.

Atlas translation: Class openings and closings are decided by the DASEN in the light of pupil numbers, territorial features and constraints of distance.

**Fact:** Experiment in 18 départements, launched 23 April 2026: the staffing plan is built from local demographic projections. Answer.

> figurent parmi les 18 départements retenus pour l'expérimentation nationale lancée le 23 avril 2026. Celle-ci consiste à construire le schéma d'emploi à partir des projections démographiques locales.

Atlas translation: are among the 18 départements chosen for the national experiment launched on 23 April 2026. It consists in building the staffing plan from local demographic projections.

**Fact:** The law of 18 August 2026 strengthens consultation with local authorities. Answer.

> Enfin, la loi n° 2026-797 du 18 août 2026 pour une montagne vivante et souveraine, soutenue par le Gouvernement, renforce la concertation avec les collectivités territoriales.

Atlas translation: Finally, law no. 2026-797 of 18 August 2026 for a living and sovereign mountain, supported by the Government, strengthens consultation with the collectivités territoriales.

### D2. Proposition de loi pour une montagne vivante et souveraine, texte adopté n° 336 (Private member's bill for a living and sovereign mountain, adopted text no. 336), which became loi n° 2026-797 du 18 août 2026
- Type: statute (session law), read in the text adopted by the Assemblée nationale
- Issuer: Assemblée nationale
- Date: 2026-07-20 (adopted text); law dated 2026-08-18
- URL: https://www.assemblee-nationale.fr/dyn/17/textes/l17t0336_texte-adopte-seance.pdf
- Accessed: 2026-12-19
- File: D/an_ta336.txt
- Note: The promulgated law's page is https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054707261 (not opened). The LEGI record of article L. 211-1-1 names its source as 'LOI n°2026-797 du 18 août 2026 - art. 1'. Quote the resulting Code text from A13 and A14, which is the law in force; this entry only shows where it came from.
- Note: A web search result says the Conseil constitutionnel reviewed this law in August 2026. That decision was not opened.

**Fact:** The bill inserted article L. 211-1-1 (A13) in the Code de l'éducation. Article 1, p.2.

> 1° Après l’article L. 211-1, il est inséré un article L. 211-1-1 ainsi rédigé :

Atlas translation: 1° After article L. 211-1, an article L. 211-1-1 is inserted, worded as follows:

**Fact:** The bill also amended article L. 211-2, on the second degré (A14). Article 1 bis, p.2.

> 1° L’article L. 211-2 est ainsi modifié :

Atlas translation: 1° Article L. 211-2 is amended as follows:

## Not found (Part D)

*Update, stage (d): the sheet below was found after the owner downloaded the PDF. See E9 and E10.*

- **School funding by level and by funder (DEPP, *Repères et références statistiques 2026*, chapter 10, sheet 10.02, "Le financement de la dépense intérieure d'éducation").** Seen only in a web search result, not opened and not quoted. It is on education.gouv.fr, which refuses plain requests: https://www.education.gouv.fr/sites/default/files/document/10-budget-couts-et-financementpdf-519303.pdf . A second copy on rers.depp.education.fr did not answer. The owner can open it by hand.

---

# Part E: additions at stage (d), 2026-12-19 (France)

Owner rulings of 2026-12-19: research local taxes, add popular names with a source, define the consumption unit. Same format as Parts A to D. Each quote was cut by script from the downloaded source, with whitespace collapsed.

### E1. La fiscalité locale, chapter 5 (Local taxation)
- Type: statistics
- Issuer: DGCL (local authorities directorate), Les collectivités locales en chiffres 2026
- Date: 2026
- URL: https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/DESL/2026/CLC/Chapitre%205_2026.pdf
- Accessed: 2026-12-19
- Note: Definitions page (PDF page 2 of 3). "Bloc communal" means the communes and their groupings.

**Fact:** Built-property tax: who received it until 2020 and who receives it now; who owes it; what it is based on.

> Taxe foncière sur les propriétés bâties (TFB) : impôt direct qui était, jusqu’en 2020, perçu au profit du bloc communal, des départements et des CTU. Son produit est désormais affecté au seul bloc communal, suite à la suppression de la taxe d’habitation. Cette taxe est due par le propriétaire d’immeuble au 1er janvier de l’année d’imposition et est assise sur la valeur locative cadastrale de la propriété diminuée des éventuels abattements.

Atlas translation: Tax on built property (TFB): direct tax which was, until 2020, collected for the benefit of the bloc communal, the départements and the CTU (single territorial authorities). Its yield is now allocated to the bloc communal alone, following the abolition of the housing tax. This tax is owed by the owner of the building on 1 January of the tax year and is based on the cadastral rental value of the property less any allowances.

### E2. FAQ: abolition of the housing tax on main residences and new funding scheme for local authorities
- Type: agency page
- Issuer: DGCL / collectivites-locales.gouv.fr
- Date: undated
- URL: https://www.collectivites-locales.gouv.fr/FAQ/faq-suppression-de-la-taxe-dhabitation-sur-les-residences-principales-et-nouveau-schema-de
- Accessed: 2026-12-19
- Note: The scheme took effect January 1, 2021.

**Fact:** How the communes were compensated.

> Les communes ont perdu 15,3 milliards d’euros (Md €) de taxe d’habitation qui sont compensés, d’une part, par le transfert à leur profit de la part départementale de taxe foncière sur les propriétés bâties (TFPB) et, d’autre part, pour le solde, par une fraction de frais de gestion de fiscalité locale encore perçus par l’État.

Atlas translation: The communes lost 15.3 billion euros of housing tax, which are compensated, on the one hand, by the transfer to them of the départements' share of the tax on built property (TFPB) and, on the other hand, for the balance, by a fraction of local tax management fees still collected by the State.

**Fact:** How the départements were compensated.

> Les conseils départementaux ont perdu 14,8 Md € de TFPB qui sont compensés par une fraction de TVA.

Atlas translation: The départements' councils lost 14.8 billion euros of TFPB, which are compensated by a fraction of VAT.

### E3. Les finances publiques locales 2025, part 1 (Local public finances 2025)
- Type: audit report
- Issuer: Cour des comptes
- Date: 2025-06
- URL: https://www.ccomptes.fr/sites/default/files/2025-06/20250627-Finances-publiques-locales-2025.pdf
- Accessed: 2026-12-19
- Note: PDF page numbers equal printed page numbers. P. 103 gives 28.6% for the départements, p. 30 gives 28.7%; the page uses p. 30, which gives both levels together.

**Fact:** VAT is the first revenue of régions and départements, 2024. P. 30.

> La TVA est la première recette des régions et des départements, dont elle constitue respectivement plus de la moitié (52,6 %) et plus du quart des produits de fonctionnement (28,7 %).

Atlas translation: VAT is the first revenue of the régions and of the départements, for which it makes up respectively more than half (52.6%) and more than a quarter of operating revenue (28.7%).

### E4. Unité de consommation (Consumption unit), definition
- Type: official statistics definition
- Issuer: Insee
- Date: 2022-12-16
- URL: https://www.insee.fr/fr/metadonnees/definition/c1802
- Accessed: 2026-12-19

**Fact:** Definition and scale.

> Pour comparer les niveaux de vie de ménages de taille ou de composition différente, on divise le revenu par le nombre d’unités de consommation (UC). Celles-ci sont généralement calculées de la façon suivante : 1 UC pour le premier adulte du ménage, 0,5 UC pour les autres personnes de 14 ans ou plus, 0,3 UC pour les enfants de moins de 14 ans.

Atlas translation: To compare the living standards of households of different size or composition, income is divided by the number of consumption units (UC). These are generally calculated as follows: 1 UC for the first adult of the household, 0.5 UC for the other persons aged 14 or over, 0.3 UC for children under 14.

### E5. 15 Mars 1850, La loi Falloux (history page)
- Type: legislature history page
- Issuer: Assemblée nationale
- Date: undated
- URL: https://www.assemblee-nationale.fr/dyn/histoire-et-patrimoine/deuxieme-republique/la-loi-falloux
- Accessed: 2026-12-19
- Note: Secondary for the history.

**Fact:** The name Falloux.

> La loi du 15 mars 1850 relative à l’enseignement, dite loi Falloux, du nom du ministre de l’instruction publique et des cultes, Alfred de Falloux,

Atlas translation: The law of 15 March 1850 on education, known as the Falloux law, after the minister of public instruction and worship, Alfred de Falloux,

**Fact:** The name Guizot, 1833.

> la loi Guizot de 1833 qui rendait obligatoires une école primaire de garçons dans toute commune de plus de 500 habitants,

Atlas translation: the Guizot law of 1833, which made a boys' primary school compulsory in every commune of more than 500 inhabitants,

### E6. Press file, fact-finding mission on the public funding of private education
- Type: parliamentary document
- Issuer: Assemblée nationale, culture and education committee
- Date: 2024-04-02
- URL: https://www.assemblee-nationale.fr/dyn/content/download/824787/file/Dossier%20de%20presse%20-%20MI%20financement%20public%20enseignement%20priv%C3%A9.pdf
- Accessed: 2026-12-19
- Note: Used only for the popular names of laws.

**Fact:** The name Debré. P. 3.

> La loi n° 59-1557 du 31 décembre 1959, dite « loi Debré » sur les rapports entre l’État et les établissements d’enseignement privés

Atlas translation: Law no. 59-1557 of 31 December 1959, known as the 'Debré law', on relations between the State and private educational establishments

**Fact:** The name Guermeur. P. 4.

> la loi Guermeur du 25 novembre 1977 pour le statut des enseignants du privé.

Atlas translation: the Guermeur law of 25 November 1977 for the status of teachers in the private sector.

**Fact:** The name Carle. P. 10.

> la loi n° 2009-1312 du 28 octobre 2009 dite « loi Carle »

Atlas translation: law no. 2009-1312 of 28 October 2009, known as the 'Carle law'

### E7. Senate report no. 568 (2012-2013) on the school reform bill
- Type: parliamentary report
- Issuer: Sénat
- Date: 2013-05-14
- URL: https://www.senat.fr/rap/l12-568/l12-5689.html
- Accessed: 2026-12-19
- Note: Used only for the name of the law.

**Fact:** The name Haby.

> issu de la loi Haby du 11 juillet 1975, décrit les caractéristiques essentielles des enseignements dispensés au collège.

Atlas translation: resulting from the Haby law of 11 July 1975, describes the essential characteristics of the teaching given in collège.

### E8. Senate report no. 553 (2014-2015) on school councils
- Type: parliamentary report
- Issuer: Sénat
- Date: 2015
- URL: https://www.senat.fr/rap/r14-553/r14-5530.html
- Accessed: 2026-12-19
- Note: Used only for the name of the law.

**Fact:** The name Jospin.

> La loi n° 89-486 du 10 juillet 1989 d'orientation sur l'éducation, dite « loi Jospin »

Atlas translation: Law no. 89-486 of 10 July 1989 on the orientation of education, known as the 'Jospin law'

### E9. Sheet 10.02, Le financement de la dépense intérieure d’éducation (Funding of domestic education expenditure)
- Type: official statistics
- Issuer: DEPP (ministry statistics directorate), Repères et références statistiques 2026, chapter 10
- Date: 2026 edition; data for 2024 (provisional)
- URL: https://www.education.gouv.fr/sites/default/files/document/10-budget-couts-et-financementpdf-519303.pdf
- Accessed: 2026-12-19, from the PDF the owner downloaded by hand (education.gouv.fr refuses automated requests). The PDF is not to be committed.
- Note: Covers all education. Its initial-funding shares equal those of Insee (B1). Printed pages 410 and 411 are PDF pages 4 and 5.

**Fact:** Final funding: State 53%. P. 410.

> En assurant 53 % du financement final en 2024, l’État est le premier financeur de la dépense intérieure d’éducation (DIE) (1) (2).

Atlas translation: Providing 53% of final funding in 2024, the State is the first funder of domestic education expenditure (DIE).

**Fact:** Initial funding is funding before transfers. P. 410.

> En financement initial, avant transfert des bourses vers les ménages et de diverses subventions vers les collectivités territoriales, la part de l’État dans la DIE est encore plus importante qu’en financement final (55 %)

Atlas translation: In initial funding, before the transfer of scholarships to households and of various subsidies to local authorities, the State's share of the DIE is even larger than in final funding (55%)

**Fact:** Table: shares of initial and final funding, 2024. P. 411.

> Total État 55,2 53,1 Éducation nationale (1) 51,6 49,7 Autres ministères (2) 3,6 3,3 Collectivités territoriales 23,0 22,9

Atlas translation: State total 55.2 53.1; national education 51.6 49.7; other ministries 3.6 3.3; local authorities 23.0 22.9 (initial, then final funding, in %)

### E10. Sheet 10.04, Le financement des producteurs d’éducation (Funding of education producers)
- Type: official statistics
- Issuer: DEPP (ministry statistics directorate), Repères et références statistiques 2026, chapter 10
- Date: 2026 edition; data for 2024 (provisional)
- URL: https://www.education.gouv.fr/sites/default/files/document/10-budget-couts-et-financementpdf-519303.pdf
- Accessed: 2026-12-19, from the PDF the owner downloaded by hand (education.gouv.fr refuses automated requests). The PDF is not to be committed.
- Note: Final funding, by type of establishment; public schools are separate from private ones. The State column includes the "rest of the world" (European Union and foreign countries). Pensions: the sheet does not say. Shares not printed are computed from the table: primary 28,284 + 20,608 + 1,915 = 50,807; secondary 42,052 + 12,715 + 2,938 = 57,705. Printed pages 414 and 415 are PDF pages 8 and 9.

**Fact:** Public primary schools, 2024: amount and shares. P. 414.

> En 2024, les écoles maternelles et élémentaires du secteur public bénéficient d’un financement de 50,8 milliards d’euros (2). La participation des collectivités territoriales est importante (41 %), mais reste inférieure à celle de l’État (56 %)

Atlas translation: In 2024, the public écoles maternelles and élémentaires receive funding of 50.8 billion euros. The contribution of the local authorities is substantial (41%) but remains lower than that of the State (56%)

**Fact:** Public collèges and lycées, 2024: amount and shares. P. 414.

> Les collèges et lycées publics reçoivent 57,7 milliards d’euros, dont 73 % proviennent de l’État et correspondent en grande partie aux rémunérations des enseignants. La part des collectivités territoriales s’élève à 22 %.

Atlas translation: The public collèges and lycées receive 57.7 billion euros, of which 73% comes from the State and corresponds largely to teachers' pay. The share of the local authorities amounts to 22%.

**Fact:** The State share of public primary schools to one decimal. P. 415.

> en 2024, 55,7 % du financement des écoles maternelles et élémentaires (y compris primaires) du secteur public provient de l'État.

Atlas translation: in 2024, 55.7% of the funding of public écoles maternelles and élémentaires (including primaires) comes from the State.

**Fact:** Table rows, public schools: national education, other ministries, State total, local authorities, other public administrations, households, businesses and other private funders (secondary only), total, in millions of euros. P. 415.

> 28 137 147 28 284 20 608 9 1 906 50 807 Collèges et lycées 40 948 1 104 42 052 12 715 97 2 159 682 57 705

Atlas translation: [public écoles maternelles and élémentaires] 28,137 147 28,284 20,608 9 1,906 50,807; collèges and lycées 40,948 1,104 42,052 12,715 97 2,159 682 57,705

## Added 2026-12-30 (recheck before publication)

### Conseil constitutionnel, decision no. 2026-919 DC (primary)

- URL: https://www.conseil-constitutionnel.fr/decision/2026/2026919DC.htm
- Accessed: 2026-12-30

**Fact:** Eight provisions were struck down (art. 80 III 1° b, 95, 100, 147 second paragraph, 166, 167, 169, 180). Published December 30, 2026.

> Sont contraires à la Constitution les dispositions suivantes de la loi de finances pour 2027

Atlas translation: The following provisions of the finance act for 2027 are contrary to the Constitution

> Rendu public le 30 décembre 2026.
