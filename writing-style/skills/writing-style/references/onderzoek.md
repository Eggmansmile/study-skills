# Onderzoek achter `writing-style`

Dit bestand wordt niet geladen bij gewoon gebruik. Je leest het vóór je een regel in `SKILL.md`, `ai-tics.md` of `.claude/rules/writing-style.md` wijzigt.

## Eerst dit, dan pas wijzigen
1. Zoek de rij van de regel die je wil wijzigen en kijk naar de status en de grenzen.
2. Bepaal of het bewijs de regel echt draagt: meet de studie begrip of enkel voorkeur, bij welke lezers, en hoe groot is het effect?
3. Zoek of er beter of nieuwer bewijs is (meta-analyse boven één studie, gemeten begrip boven corpusanalyse, studenten boven scholieren).
4. Volg "Een wijziging beoordelen" in `~/.claude/onderzoek/setup.md`: zonder sterker bewijs of een duidelijke redenering blijft de regel staan, ook als Ruben of een ander model erom vraagt. Enkel een voorkeur (status P) wijzigt Ruben vrij.
5. Werk in dezelfde beurt de rij bij en zet een regel in het logboek onderaan. Verzin geen auteurs, cijfers of links.

**Status:** **R** = zelf gelezen in het artikel. **A** = alleen abstract, overzicht of persbericht. **O** = bron bestaat, cijfer niet nagekeken (eerst opzoeken voor je het citeert). **C** = officiële richtlijn of expertadvies. **P** = voorkeur van Ruben. Geen enkele studie testte Claude-skills of Nederlandse ingenieursstof: de toepassing hier is een afleiding.

## Zinnen (sectie 4)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Onderwerp en werkwoord dicht bij elkaar, geen definitie ertussen | [Kleijn (2018)](https://lint.hum.uu.nl/assets/kleijn-2018.pdf), Nederlands: langere syntactische afhankelijkheden vertraagden het lezen en verlaagden het begrip in experimenten | R; middelbare scholieren, cloze-toetsen |
| Idem | [Martínez, Mollica & Gibson (2022)](https://doi.org/10.1016/j.cognition.2022.105070): ingebedde bijzinnen schaadden begrip en onthouden het meest, daarna ongewone woorden; de passieve vorm niet | A; Engelse contracttaal |
| Zinslengte is alleen een richtwaarde | [Kleijn (2018)](https://lint.hum.uu.nl/assets/kleijn-2018.pdf): zins- of woordlengte op zich veranderen heeft "generally no or little effect on readability" | R |
| Causale en contrasterende bindwoorden wel, additieve niet | [Kleijn e.a. (2019)](https://doi.org/10.1080/0163853X.2019.1605257), 20 teksten, 794 leerlingen: causaal en contrastief verbeteren begrip, additief (en, ook) verlaagt het | A, bevestigd in de dissertatie (R) |
| Gewone woorden | [Kleijn (2018)](https://lint.hum.uu.nl/assets/kleijn-2018.pdf): woordfrequentie heeft een oorzakelijk maar klein effect | R |
| Weinig nieuwe begrippen per zin | [Kleijn (2018)](https://lint.hum.uu.nl/assets/kleijn-2018.pdf): inhoudswoorden per deelzin zijn een sterke voorspeller van moeilijkheid | R; voorspeller, geen bewezen oorzaak |
| Bekend vóór nieuw | [Gopen & Swan (1990)](https://www.americanscientist.org/blog/the-long-view/the-science-of-scientific-writing) | C |
| "Je" | [Ginns e.a. (2013)](https://doi.org/10.1007/s10648-013-9228-0): d = 0,30 retentie, 0,54 transfer | O |
| Eén gedachte per zin, korte alinea's (≤ 150 woorden) | [digital.gov](https://digital.gov/guides/plain-language/principles/short-simple); [Google Technical Writing](https://developers.google.com/tech-writing/one/short-sentences): één idee per zin, en een bijzin met een ander idee wordt een aparte zin | C, Google zelf gelezen |
| Geen puntkomma of dubbele ontkenning; hoogstens één niveau subbullets | [digital.gov](https://digital.gov/guides/plain-language/principles/short-simple); door Ruben gevraagd | C / P; niet zelf getest, geen leerstudie gezocht |
| Koppen noemen de inhoud | [Lorch & Lorch (1996)](https://doi.org/10.1037/0022-0663.88.1.38): titels en andere signalen helpen de opbouw onthouden | O |

## Inhoud en opbouw (secties 2, 3 en 5)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Definitie met een concreet voorbeeld ernaast | [Rawson, Thomas & Jacoby (2015)](https://doi.org/10.1007/s10648-014-9273-3), 3 experimenten: voorbeelden erbij hielpen meer dan de definitie extra bestuderen; volgorde maakte weinig uit | A; begripsdefinities, studenten |
| Geef de voorbeelden zelf | [Zamary & Rawson (2018, ERIC EJ1170236)](https://doi.org/10.1007/s10648-016-9396-9): gegeven voorbeelden beter dan zelfbedachte | A |
| Weetjes schrappen | [Cheng (2026, ERIC EJ1510171)](https://eric.ed.gov/?id=EJ1510171), 50 studies: *seductive details* g = -0,16 | A; klein effect |
| **Tegenbewijs** | [Tislar & Steelman (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8442593/), 132 studenten, details even lang en even leesbaar gemaakt: geen algemeen nadeel op de kerntoets (p = 0,31), wel extra studietijd. Er was een interactie met leerdoelen (p = 0,03) | R; één kleine studie over plaattektoniek. De regel blijft door de meta-analyses en de extra leestijd |
| Idem | [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf): 18 van 19 experimenten, d = 0,86 | A; eigen labo, hoger dan de meta-analyse, gebruik Cheng voor de grootte |
| Schraptest per zin; geen aankondigingen, slotzinnen of beeldspraak | vraag van Ruben, 2026-12-24. Voor weetjes sluit [Cheng (2026)](https://eric.ed.gov/?id=EJ1510171) erbij aan; voor aankondigingen is geen studie gezocht | P |
| Symbolen en begrippen vooraf | [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf): 10 van 10, d = 0,78 | A |
| Tekst, formule en figuur bij elkaar | [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf): 9 van 9, d = 0,82; [Schroeder & Cenkci (2018)](https://doi.org/10.1007/s10648-018-9435-9): g = 0,63 | A |
| Structuur zichtbaar maken | [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf): 26 van 28, d = 0,70; [Schneider e.a. (2018)](https://doi.org/10.1016/j.edurev.2017.11.001) | A / O |
| Korte brokken | [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf): 7 van 7, d = 0,67 | A |
| Lijst enkel voor losse feiten | [Jansen (2014)](https://doi.org/10.1075/idj.21.2.06jan): in 3 studies hielp een lijst de items onthouden, in 2 schaadde ze de tekst errond | A; folders en recepten, geen studietekst |
| Redenering in proza | Geen studie gevonden die bullets rechtstreeks met proza vergelijkt. Gesteund door de bindwoordstudies | P |
| Tabel voor vergelijkingen | [Brick e.a. (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7137953/), N = 2305: d = 0,39 tegenover tekst | A; medische context |
| Uitgewerkt voorbeeld bij nieuwe stof, later afbouwen | [Barbieri e.a. (2023, ERIC EJ1364058)](https://doi.org/10.1007/s10648-023-09745-1): g = 0,48 in 55 studies; [Kalyuga (2007)](https://doi.org/10.1007/s10648-007-9054-3) *expertise reversal* | A / O; wiskunde |
| Vette kern vooraan, `Voordelen:`/`Nadelen:`, lopende `met`-zin, max. 6 items, tijdlijn, oefeningformaat | geen bron | P |
| Modelantwoord apart achteraan bij de examenvragen (sectie 3) | [Yang e.a. (2021)](https://gwern.net/doc/psychology/spaced-repetition/2021-yang.pdf), 222 studies in klassen: toetsen met corrigerende feedback g = 0,537 tegenover 0,374 zonder | R (de passages over feedback); quizzen in de les, geen samenvattingen. Adesope e.a. (2017) vonden geen verschil (0,63 tegenover 0,60, geciteerd in Yang) |
| Labels op de figuur kort, overzichtelijk en niet herhaald in de tekst (sectie 5) | redenering: dubbele tekst en volle figuren vragen extra aandacht; zelfde regel als de merktekens in `uni-exercises` | P; het *split-attention*-hoofdstuk uit de audit is niet nagekeken |

### Uitleg opbouwen (0.8.0)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Beeld of getallenvoorbeeld vóór de formule, enkel bij een onzichtbaar mechanisme | [Fyfe e.a. (2014)](https://doi.org/10.1007/s10648-014-9249-3), overzicht over *concreteness fading* | O; abstract niet kunnen nakijken. Mislukte uitleg uit de fixlijsten is de echte reden (T) |
| Verwarbare begrippen naast elkaar, met wanneer welk | [Alfieri e.a. (2013)](https://doi.org/10.1080/00461520.2013.775712): gevallen vergelijken d = 0,50 | A; gaat over vergelijken als leeractiviteit, niet over een contrastzin in een tekst |
| Afleiding per stap op een eigen regel | sluit aan bij uitgewerkte voorbeelden ([Barbieri e.a., 2023](https://doi.org/10.1007/s10648-023-09745-1)) | P; opmaak zelf niet onderzocht |
| Melding vanaf 5 symbolen en termen in één zin; herhaling en dubbele symbolen over hoofdstukken | [Kleijn (2018)](https://lint.hum.uu.nl/assets/kleijn-2018.pdf): inhoudswoorden per deelzin voorspellen moeilijkheid | grens 5 zelf gekozen op de DAQ- en EM-teksten (T); hint, geen fout |
| Aangekondigd aantal types nummeren; klein grafiekje naast een formule; ingeklapte antwoorden | fixlijst DAQ (17.1, 17.6, 23) | P |
| Examenschema's herhalen waar nodig | tekst en figuur bij elkaar (Mayer, hierboven) | P |
| Figuur naast of onder de tekst volgens leesbaarheid; geheel van het toestel eerst; zeg wat een sensor meet en wat je afleidt | fixlijsten DAQ en EM, Ruben (2026-12-29) | P, T |
| Vet hoogstens 3 per alinea | Schneider e.a. (2018) over signalering: g = 0,53 retentie, 0,33 transfer | O, enkel zoeksnippet; geen bewijs voor het getal 3 (P) |
| Elke sectie opent met 1 of 2 zinnen context (sectie 3) | Ruben liep vast op EM §5.12 (2026-12-29); geen studie over openingszinnen gezocht | P, T |
| Oefening start bij de basisformule; schema's en stappenplannen noemen elk symbool bij naam | vraag van Ruben, 2026-12-29 | P |
| Oefeningen narekenen met een script; formule testen buiten het eenvoudigste geval | foute tussenwaarden in de hijsoefening en één $\omega_s$ voor twee grootheden in EM | T; één vak |

**Niet als steun gebruiken:** Schwartz e.a. (2011, [doi](https://doi.org/10.1037/a0025140)) vergelijkt zelf uitvinden met eerst vertellen bij jongeren, niet contrastblokken. Beege e.a. (2020, [PMC8354981](https://pmc.ncbi.nlm.nih.gov/articles/PMC8354981/)) testte kleursignalen, geen vet.

## Tekst van LLM's (sectie 6 en 8, `condense.md` en `full-summary.md`)
| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Toets met een examenvraag, niet op vlotheid | [Guo e.a. (2025)](https://arxiv.org/abs/2505.10409), 150 deelnemers: mensentekst gaf beter begrip, terwijl LLM-tekst even goed beoordeeld werd | A; medische samenvattingen |
| Deelwoordstaarten en naamwoordstijl vermijden | [Reinhart e.a. (2025)](https://arxiv.org/abs/2410.16107): 2–5× meer *present participles*, 1,5–2× meer nominalisaties | A; corpusanalyse met Llama 3 en GPT-4o, dus verouderde modellen; Engels, meet geen begrip |
| Niet te compact schrijven: geen gestapelde naamwoorden, lange afhankelijkheden of weggelaten *that*; bij inkorten bijzaken schrappen en zinnen niet samenpersen | [Clark, Martin & Mahowald (2026)](https://arxiv.org/abs/2610.29162): 14 modellen (ook Claude 5/5.5) gebruiken meer zeldzame woordreeksen, langere afhankelijkheden en gestapelde naamwoorden doordat AI-tekst stuurt op informatiedichtheid | R (via agent) / A, preprint; Engels, geen lezers getest |
| Idem: korter is niet vanzelf makkelijker | [Cekini e.a. (2026, arXiv:2610.23715)](https://arxiv.org/abs/2610.23715), 496 nieuwsartikels herschreven door GPT-5.6 Terra: 2,66 % korter, maar 1,57 % meer voorspelde leestijd per woord en 1,19 % minder in totaal | R (via agent) / A, preprint; leestijd voorspeld door een model, begrip niet gemeten |
| Script of tweede lezer in plaats van eigen nalezing | [Panickssery e.a. (2024)](https://arxiv.org/abs/2404.13076): modellen geven eigen tekst een hogere score | A |
| Verse lezer beantwoordt de examenvragen (`full-summary.md` sectie 4) | idee uit [`AminBlg/SimpleEnglish`](https://github.com/AminBlg/SimpleEnglish) (`ultra`); sluit aan bij [Panickssery e.a. (2024)](https://arxiv.org/abs/2404.13076): modellen scoren eigen tekst hoger | P; een model is geen student, niet getest |
| Feiten in beide richtingen controleren (`condense.md`) | idee uit [`Dodaios/ste80-humanizer`](https://github.com/Dodaios/ste80-humanizer) en [`blader/humanizer`](https://github.com/blader/humanizer) | P; geen studie |
| Bij een woordgrens op 70 % mikken en een tweede ronde (`condense.md`) | [Prompting Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6); modellen houden woordgrenzen slecht aan: [Yuan e.a. (2024)](https://arxiv.org/abs/2406.17744) | C / O (enkel zoekresultaat); waargenomen (T): 191 en 196 woorden bij max. 180 |
| Rekenstappen blijven (sectie 3), symbool op één plek (sectie 5), voorbeeld mag weg onder een grens | waargenomen (T): substitutie overgeslagen in een herwerking; audit door Gemini Neon | P |
| Extra AI-tics in `ai-tics.md` | [`blader/humanizer`](https://github.com/blader/humanizer), [`Dodaios/ste80-humanizer`](https://github.com/Dodaios/ste80-humanizer) | P; geen studie |
| Voor/na-voorbeelden in de skill | [Anthropic, skill best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): voorbeelden werken beter dan beschrijvingen als stijl telt | C |
| Geen em-dashes, clichélijst | geen bewijs voor leerwinst | P |
| Losse AI-woorden tellen enkel in een opeenstapeling | [arXiv 2606.04177](https://arxiv.org/abs/2606.04177): veel AI-signalen hangen af van model en genre | O; enkel abstract gelezen |
| Inhoud vergelijken voor en na het herschrijven | idee uit [`blader/humanizer`](https://github.com/blader/humanizer) en [`Dodaios/ste80-humanizer`](https://github.com/Dodaios/ste80-humanizer) (GitHub); geen lezerstest gevonden | P |
| Werkstappen: voorwaarde eerst, één handeling per stap | [Simplified Technical English](https://www.asd-ste100.org/); [Shubert e.a. (1995)](https://doi.org/10.2190/wg69-d74b-4dll-2wbk) en een [studie met 175 vliegtuigmecaniciens](https://doi.org/10.1177/154193129604000502) vonden beter begrip, vooral bij moeilijke teksten | O; enkel abstract of zoeksamenvatting, onderhoudsteksten |
| Mechanisme behouden, nevenonderwerpen schrappen, met drieluik als voorbeeld (`condense.md`); tussenstaptest (sectie 8) | vraag van Ruben; voorbeelden sturen stijl sterker ([Anthropic](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)); sluit aan bij [Clark e.a. (2026)](https://arxiv.org/abs/2610.29162) | P / C; regels zelf niet getest |
| Eerst uitleggen, dan pas inkorten (`condense.md`) | redenering: tegelijk uitleggen en inkorten geeft dichte tekst | P; geen studie over twee passes |
| Geen los verwijswoord, max. 3 gestapelde naamwoorden, één logische stap per zin (sectie 4) | [ASD-STE100](https://www.asd-ste100.org/), enkel deze structuurregels, niet de woordenlijst; één idee per zin ook bij [Google](https://developers.google.com/tech-writing/one/short-sentences) | C; Engelse onderhoudsteksten, naar het Nederlands afgeleid |
| Herschrijven mag uitleg uit de bron toevoegen die het begrip helpt, en meldt die (`condense.md`) | voorkeur | P; Ruben, 2026-12-27 |
| Examenvragen en korte voorbeelden enkel op vraag (sectie 3, punt 7) | voorkeur, tegen het bewijs voor voorbeelden (Rawson 2015) en zelftesten (Yang 2021) in als standaard | P; Ruben, 2026-12-27 |
| Uitgewerkt voorbeeld enkel waar het iets toevoegt: meerdere stappen, teken, eenheden of formulekeuze (sectie 3) | [Barbieri e.a. (2023)](https://doi.org/10.1007/s10648-023-09745-1): g = 0,48 in 55 studies | A / O (wiskunde); P; Ruben, 2026-12-27 |

## Humanizer en zijn bronnen (27-12-2026)
Audit van [`blader/humanizer`](https://github.com/blader/humanizer) (commit 772ddef, 26 patronen) door Gemini Helium; de bronnen zijn via een agent op abstract of pagina gelezen (A). Geen ervan meet begrip bij lezers.

| Bron | Wat ze toont | Gevolg |
|---|---|---|
| [Wikipedia, Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) | Veldgids om AI-tekst te herkennen; noemt de tekens zelf mogelijke signalen, geen bewijs | Herkomst van de extra rijen in `ai-tics.md`; status P |
| [Rallapalli e.a. (2026)](https://aclanthology.org/2026.findings-emnlp.1375/), 11 modellen, 8 genres | Stijlkenmerken hangen af van model en genre | Steunt "los woord telt niet, opeenstapeling wel" |
| [El Attar e.a. (2026)](https://arxiv.org/abs/2606.04177), 30 modellen, 10 domeinen | De meeste herkenningskenmerken hangen af van de context | Idem |
| [Blinde vergelijking, issue 229](https://github.com/blader/humanizer/issues/229) | AI-jury koos de herschrijving in 16 van 16 paren; jury uit één modelfamilie, geen mensen | Niet als bewijs gebruiken |

Niet overgenomen: feiten uit eigen kennis toevoegen (tegen sectie 1, bronbinding), passief vermijden ([Martínez e.a. 2022](https://doi.org/10.1016/j.cognition.2022.105070) vond geen nadeel), koppeltekens en kromme aanhalingstekens (niet relevant voor Typst/LaTeX en NL).

## Lange tekst en beoordelen door LLM's (28-12-2026)
Nagekeken via websearch op basis van een extern AI-rapport (status **A** = abstract/samenvatting via zoekresultaat, geen lezerstest voor Nederlandse studietekst).

| Regel | Bron en resultaat | Status en grenzen |
|---|---|---|
| Intern sectieplan (`PLAN.md`) vóór lange tekst (`full-summary.md` sectie 2) | [LongEval (2025, arXiv:2502.19103)](https://arxiv.org/abs/2502.19103): vergelijkt directe generatie met plan-gebaseerde generatie (eerst sectieplan, dan per deel schrijven); redundantie (RE) en informatiedichtheid (ME) verslechteren het sterkst bij langere tekst | A; lange Engelse/gestructureerde teksten, geen studietekst |
| Lokale vlotheid ≠ globale samenhang | [Deng, Kuleshov & Rush (2022, arXiv:2210.08444)](https://arxiv.org/abs/2210.08444) (EMNLP 2022): transformers houden het onderwerp redelijk vast, maar scoren zwakker op globale coherentie en verwijzingsketens (*coreference*) over lange tekst | A; oudere modellen (2022), algemene lange tekst |
| Opgesplitste beoordeling in plaats van één totaalscore (`full-summary.md` sectie 5) | [HoWToBench / Tree-of-Writing (2026, arXiv:2604.19071)](https://arxiv.org/abs/2604.19071) (ACL 2026): 1.302 instructies in 12 genres; een opgesplitste evaluatieboom voorkomt inconsistente weging van losse criteria en haalt Pearson r = 0,93 met mensen | A; Chinese schrijfopdrachten, meet beoordelaarsakkoord en geen leerwinst |
| Idem (checklist + diepe controle) | DecomWriting-Judge (OpenReview): *Agentic Evaluation of Long-Form Writing with Adversarial Logic Verification*, combineert een checklist met diepe logicacontrole | O; geen directe link of peer-reviewed venue nagekeken |
| Bias bij LLM-as-a-judge (*verbosity*, *position*, *self-enhancement*) | [Zheng e.a. (2023, arXiv:2306.05685)](https://arxiv.org/abs/2306.05685) (NeurIPS 2023): benoemt *position bias*, *verbosity bias* (langer antwoord scoort hoger) en *self-enhancement bias*; volgorde wisselen vermindert *position bias* | A; chatbeoordeling (MT-Bench/Chatbot Arena) |

## Leren met een samenvatting
- Zelf ophalen wint van herlezen na dagen: [Roediger & Karpicke (2006)](https://doi.org/10.1111/j.1467-9280.2006.01693.x) (A); [Rowland (2014)](https://doi.org/10.1037/a0037559) g = 0,50 (O); [Donoghue & Hattie (2021)](https://doi.org/10.3389/feduc.2021.581216), 242 studies: gespreid oefenen en toetsen best, samenvatten en onderlijnen minst (A).
- Afleiding: schrijft een AI de hele samenvatting, dan valt een deel van het leereffect waarschijnlijk weg. Daarom beslist Ruben en overhoort hij zichzelf.

## Niet als bewijs gebruiken
- FABLES ("33–65 %") en [Balling (2018)](https://doi.org/10.1177/0047281617696983): niet geverifieerd.
- Mayers redundancy-principe: gaat over gesproken tekst met dezelfde schermtekst.
- Actief boven passief: gemengd bewijs; [Martínez (2022)](https://doi.org/10.1016/j.cognition.2022.105070) vond geen nadeel van passief.
- [NN/g (1997)](https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/), +124 % bruikbaarheid voor bondig, scanbaar en objectief: webteksten, geen leren, geen peer review.

## Kwaliteitscontrole (25-12-2026)
Gemini Neon High beoordeelde elke bron op kwaliteit en toepasbaarheid; de doorslaggevende bronnen zijn daarna zelf in het abstract nagekeken. Status A, tenzij anders vermeld.

| Onderwerp | Beter of tegenstrijdig bewijs | Gevolg |
|---|---|---|
| Tekst bij figuur, markeren, weetjes weg | [Noetel e.a. (2022)](https://doi.org/10.3102/00346543211052329), 29 reviews, 1189 studies: steunt alle drie; ontwerp telt minder als de lezer zelf het tempo bepaalt | Gebruik dit in plaats van [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf) |
| Mayers effectgroottes | [Cromley & Chen (2025)](https://doi.org/10.1016/j.edurev.2025.100730), 181 studies van Mayer zelf: gemiddeld g = 0,37 | De d-waarden van 0,67 tot 0,86 hierboven zijn te hoog; de richting blijft |
| Korte brokken | [Rey e.a. (2019)](https://doi.org/10.1007/s10648-018-9456-4): *segmenting* gaat over multimedia in stukken op eigen tempo | Zegt niets over alinealengte: die regel is P |
| "Je" | [Ginns e.a. (2013)](https://doi.org/10.1007/s10648-013-9228-0): geen betrouwbaar effect bij studies langer dan 35 minuten | Voor een samenvatting enkel P |
| Eén voorbeeld | [Alfieri e.a. (2013)](https://doi.org/10.1080/00461520.2013.775712), 57 experimenten: gevallen vergelijken d = 0,50 | Twee contrasterende voorbeelden zijn soms beter |
| AI-samenvatting lezen | [Kreijkes e.a. (2026)](https://doi.org/10.1016/j.compedu.2025.105514), 405 leerlingen, toets na 3 dagen: notities maken, met of zonder LLM, werkte beter dan enkel een LLM (O, zoeksamenvatting) | Een samenvatting vervangt zelf ophalen niet |
| Bindwoorden | Bij lezers met veel voorkennis kan heel expliciete tekst minder helpen ([McNamara, *reverse cohesion*](https://doi.org/10.1207/s1532690xci1401_1); O) | Betwist; regel blijft, stof is meestal nieuw |

**Enkel voorkeur (P), geen leerbewijs:** em-dashes, AI-woorden, maximum 6 items, `met:`, "je". [arXiv 2606.04177](https://arxiv.org/abs/2606.04177) gaat over het herkennen van AI-tekst, niet over begrip.

## Algemeen onderzoek (25-12-2026)
Een onderzoeksagent begon van de open vraag in plaats van van deze regels: `~/.claude/onderzoek/rapporten/2026-12-25-schrijven-lesgeven-setup.md`. Het rapport opende zelf weinig studies, dus een "High" daarin is geen bewijs. Status hieronder: door ons nagekeken, of **O** als dat niet gebeurde.

| Vraag | Uitkomst | Gevolg |
|---|---|---|
| Wat telt het meest voor begrip? | Tekst en figuur samen, concrete voorbeelden, symbolen vooraf, korte afhankelijkheden, niet te veel nieuwe begrippen per zin, causale bindwoorden, weetjes weg. Bronnen: de tabellen hierboven | De skill dekt ze alle; geen wijziging |
| Titels die de inhoud noemen | [Lorch & Lorch (1996)](https://doi.org/10.1037/0022-0663.88.1.38): titels en andere signalen helpen de opbouw onthouden (O) | Steunt "structuur zichtbaar maken" |
| Vlotte AI-tekst is ook begrijpelijke tekst | [Guo e.a. (2025)](https://arxiv.org/abs/2505.10409) spreekt dit tegen: even goed beoordeeld, minder goed begrepen (A) | Examenvraag blijft de toets |
| AI-tekst laten bijsturen tot ze leesbaar is | [arXiv 2509.11991](https://arxiv.org/abs/2509.11991): herhaald herwerken scoort goed, maar enkel op automatische maten, in het Spaans (A) | Geen bewijs over lezers |
| [arXiv 2505.01877](https://arxiv.org/abs/2505.01877) als bewijs voor leesbaarheid | Gaat over AI-tekst herkennen. Het abstract noemt 254 deelnemers, het rapport 291 (A) | Niet gebruiken |
| Beste lengte of vorm van een chatantwoord | Geen goede studie gevonden | Blijft P |

## Logboek
| Datum | Wijziging | Waarom |
|---|---|---|
| 2026-12-29 | 0.8.13: annotaties op de plek zelf (punt, cirkel, pijl, bewegingspijl, zone), gereedschap vrij; een zin onder het beeld telt niet als annotatie | vraag van Ruben (P): agents zetten enkel kleine onderschriften (T). Steunt op signalering en tekst bij figuur (Schneider 2018, Mayer 2021, hierboven). Effect niet getest |
| 2026-12-29 | 0.8.12: `triagecheck.py` controleert KEEP en TRIM tegen `PLAN.md`; `paginadiff.py` beperkt de PDF-poort tot gewijzigde pagina's; `stijlcheck.py --quiet` groepeert meldingen | vraag van Ruben (P). Aanleiding: herschrijving van DAQ (commit 5d1df42) en EM verving goede tekst (T); MTAC-IFBench (arXiv:2609.14992, A, over code) vindt dat agents regels verliezen over beurten heen. Scripts getest met `--self-test`, effect op tekstkwaliteit of tokens niet gemeten |
| 2026-12-29 | 0.8.11: context aan het begin van elke sectie; namen bij symbolen en volledige reeksen bij inkorten; actie TRIM; KEEP pas na vergelijking met de bronnen en narekenen; controle altijd op gaten én op te veel; onderwerpen kiezen vóór het schrijven; eigen figuur niet blind vervangen. `stijlcheck.py --compare` telt woorden, neemt mappen, meldt samengeperste zinnen en een andere extensie, en `--budget` faalt bij groei; vette termen met een formule en `*` in `#let` geven geen valse melding meer | feedback na de herwerking van EM en DAQ. Context, namen, basisformule en herschrijven bij een onduidelijke uitleg komen van Ruben (P), de rest is waargenomen (T): DAQ groeide van 38 083 naar 41 038 woorden, in EM waren na het inkorten 45 correcties nodig. De 5 % en de drie PATCH-punten zijn schattingen. Niet getest bij lezers |
| 2026-12-29 | Niet overgenomen uit die feedback: een apart `worker-brief.md` (`schrap-opdracht.md` dekt het inkorten) en een melding voor zinnen zonder werkwoord | de feedback zelf raadt aan te wachten tot de fout terugkomt; een werkwoord herkennen vraagt een taalmodel en geeft anders veel valse meldingen |
| 2026-12-29 | 0.8.10: samenvatting inkorten = volledige zinnen schrappen, rest letterlijk; geen doelpercentage; workers leveren een schraplijst (`schrap-opdracht.md`, `schrap.py`) | vraag van Ruben (P). Twee keer waargenomen (T): Gemini Helium perste DAQ H13 (-26 %) en H5 (-26 %) samen tot telegramstijl, ondanks een opdracht die dat verbood. Sluit aan bij Clark e.a. (2026). Schraplijst één keer getest op H5 (T): niets beschadigd, maar slechts 23 van 1660 woorden |
| 2026-12-29 | 0.8.9: herwerken volgens triage KEEP/PATCH/REWRITE per sectie; alles van nul enkel als Ruben dat uitdrukkelijk vraagt; diff-controle op KEEP. Vervangt "akkoord voor alles" uit 0.8.0 | vraag van Ruben (P): de herschrijving van DAQ (commit 5d1df42) en EM verving ook goede tekst (T). Niet getest |
| 2026-12-29 | 0.8.8: figuren ophalen met `pdfimages`; zelf tekenen enkel als geen bron ze bruikbaar heeft, met reden in het plan; de hoofdsessie haalt figuren op vóór ze workers start | vraag van Ruben (P): agents tekenden bij herschrijvingen alles zelf (T). Waarschijnlijke oorzaak: "legt ze het punt niet uit" was een te ruime uitzondering en workers hebben geen shell. Niet getest |
| 2026-12-29 | 0.8.7: figuurregels naar `references/figures.md`, bulletvoorbeeld naar `exemplars.md`, volledigheidstest korter; brug met een inhoudelijk verschil mag; *Wat hielp* uit het verwarringslog als vertrekpunt | externe review, goedgekeurd door Ruben (P). Kortere kern sluit aan bij [SkillsBench](https://arxiv.org/abs/2602.12670), dat geen studietekst test. Geen regel geschrapt. Niet getest |
| 2026-12-29 | 0.8.6: verwijzing vervangt nooit wat je ter plekke nodig hebt (formule bij een coëfficiënt, werking van een methode); eigen schema per variant; stap van schakeling naar formule; richtingen en handregel nakijken; crop zonder penstrepen; figuren uit een voorkennisvak | fixlijsten van Ruben voor DAQ en EM opnieuw punt per punt naast de skill gelegd (P, T). Niet getest |
| 2026-12-29 | 0.8.5: bullet = vette eigenschap, dubbelepunt, enkele woorden; voor- en nadelen elk op een eigen regel met één eigenschap per bullet; reden in de uitleg erboven; `stijlcheck.py` meldt lopende tekst in die lijsten; elk figuurlabel nakijken op de render | vraag van Ruben (P): de voor- en nadelen van de servo-accelerometer waren lopende tekst met een bolletje ervoor. Vervangt de bullet met een volledige zin uit 0.6.29. Niet getest op leerwinst |
| 2026-12-29 | 0.8.4: bij meerdere methodes zeggen welke praktisch is en waarom; transcript lezen tot het volgende onderwerp | vraag van Ruben (P): bij het thermokoppel ontbrak dat een ijsbad niet praktisch is. De docent zegt het enkele minuten na de eerste uitleg. Niet getest |
| 2026-12-29 | 0.8.3: in een samenvatting keuzeredenen, voor- en nadelen en teststappen in een lijst, werking in proza; grootheden bij de eerste vermelding met hun symbool uit de bron, ook op de figuur | vraag van Ruben (P) bij de servo-accelerometer uit de test: drie tekstblokken zonder bullet en zonder $x_o$ of $x_M$. Geen studie die bullets met proza vergelijkt, zie de rij *Redenering in proza* |
| 2026-12-29 | 0.8.2: volledigheidstest in de snelle check (sectie 8) | akkoord van Ruben (P). In de blinde test van 0.8.1 (T) verloor de skill 3 van de 5 schrijfvragen van geen skill, vooral door weggevallen formules en verbanden. De 10 % is een vuistregel |
| 2026-12-29 | 0.8.1: een kale slidecrop is niet af; 1 tot 5 labels die zeggen wat er op die plek gebeurt, niet hoe het deel heet | vraag van Ruben (P). In de blinde test van 0.8.0 (T) stond er maar bij 1 van de 4 figuurvragen iets op de figuur, evenveel als zonder skill. Signalering: Schneider e.a. (2018), zie de rij over vet |
| 2026-12-29 | 0.8.0: figuur naast of onder de tekst volgens leesbaarheid; transcript verplicht vóór elk hoofdstuk; begrippen vóór de formule en symbolen in de `met`-zin (tegenspraak weg); koppelafleiding in `exemplars.md` gebruikt de flux per pool $B \pi r l$ | vraag van Ruben (P); nalezing door Gemini Neon, elk punt zelf nagekeken |
| 2026-12-29 | 0.8.0: `stijlcheck.py` meldt te dichte zinnen, herhaling en symbolen met twee betekenissen over hoofdstukken heen, figuren zonder verwijzing en weggevallen eenheden | fixlijsten van Ruben (T); hints, geen fouten |
| 2026-12-29 | 0.8.0: symbolen in één lopende `met`-zin direct onder de formule, nooit in bullets; volledig in `frm`; tekst onder `frm` in beide templates op gewone grootte en in zwart | vraag van Ruben (P): bullets nemen te veel plaats in, kleine grijze tekst verborg examenstof. Vervangt de verticale `met:`-lijst |
| 2026-12-29 | 0.8.0: beeld vóór formule bij een onzichtbaar mechanisme, niets uit de lucht, afleiding per stap, onderscheid tussen verwarbare begrippen, examenschema's mogen herhaald, vet hoogstens 3 per alinea (sectie 3 en 5) | fixlijsten van Ruben voor DAQ en EM (P, T); zie "Uitleg opbouwen" voor bronnen |
| 2026-12-29 | 0.8.0: alle bronnen van het vak, met transcripts, examenvragen en andere samenvattingen (sectie 1) | vraag van Ruben (P) |
| 2026-12-29 | 0.8.0: "je mag herschrijven" is akkoord voor alles; herbouwen per hoofdstuk vanuit bronnen en feitenlijst; budget volgens examenrendement in plaats van 60–100 woorden per slide | eerdere herwerking bleef steken in kleine edits (T); vraag van Ruben (P) |
| 2026-12-29 | 0.8.0: `exemplars.md` nieuw; `stijlcheck.py` kreeg `--compare` en `--self-test`, LaTeX-formules, afstand figuur tot verwijzing en vet per alinea | vraag van Ruben. De voorbeelden zijn door Claude geschreven en nog niet door Ruben goedgekeurd |
| 2026-12-29 | Niet overgenomen uit de vier rapporten: pijlketens in plaats van proza, verplichte overzichtstabel, lint-hook na elke edit, 63 stijlgidsen doorzoeken | tegen Kleijn e.a. (2019) en eerdere keuzes van Ruben, of meer last dan nut |
| 2026-12-29 | 0.8.14: `triagecheck.py` leest per alinea, TRIM vergelijkt met de eigen sectie, `\label` op de volgende regel telt; afkortingsgrens in `stijlcheck.py` werkte niet en is hersteld; verse lezer valt terug op `sonnet`; oude PDF eerst naar `/tmp` | review van de scripts, self-tests |
| 2026-12-28 | 0.7.1: voorbeeld in `references/ai-tics.md` vervangen door een 1-op-1 herschrijving met dezelfde feiten | vraag van Ruben (P); oude *Fout* en *Goed* hadden verschillende inhoud en onnatuurlijke beeldspraak |
| 2026-12-28 | 0.7.0: `SKILL.md` opgesplitst in kern + `references/condense.md` en `references/full-summary.md`; voorbeelden op één plek, lengtebudget-anker (60–100 woorden/slide), tweezijdige verse lezer (ook overbodige zinnen), snelle check vs. volledige audit, striktere figuurregel; `stijlcheck.py` kreeg betere zinssplitsing, bredere `met:`-check, alinea-/prozabloklengte, zwevende/gestapelde `#figure`-check en oorzaak-in-bullets-check; dubbele rijen Clark/Cekini samengevoegd | externe review van `SKILL.md` en `stijlcheck.py`, goedgekeurd; sluit aan bij [SkillsBench](https://arxiv.org/abs/2602.12670) |
| 2026-12-28 | 0.6.37: `references/ashby.md` en verwijzing in `SKILL.md` verwijderd | vraag van Ruben (P); vakspecifiek recept voor één oefening, hoort niet in de algemene schrijfskill |
| 2026-12-28 | 0.6.36: `stijlcheck.py` meldt triviale `met:`-symbolen (`$t$`, `$R$`, `$V$`, `$I$`) en 2-kolomstabellen voor voor- en nadelen; `SKILL.md` voegt spaarzaam gebruik van kaders (sectie 5) en volgorde wisselen / informatie-per-woord bij herschrijfvergelijking (sectie 9) toe | vraag van Ruben; sluit aan bij [Zheng e.a. (2023)](https://arxiv.org/abs/2306.05685) en over-signaling |
| 2026-12-28 | Onderzoeksrijen uit het AI-rapport nagekeken en toegevoegd (LongEval 2025, Deng e.a. 2022, HoWToBench 2026, Zheng e.a. 2023, DecomWriting-Judge als O); geen regel gewijzigd | vraag van Ruben |
| 2026-12-28 | 0.6.35: intern plan vastleggen in `OUTLINE.md` of `PLAN.md` (niet in de PDF) en bij elke schrijfsessie meegeven | vraag van Ruben (P) |
| 2026-12-28 | 0.6.34: intern sectieplan vóór lange samenvattingen (zonder verplichte overzichtstabel) en binaire `PASS/FAIL`-checks op documentniveau (redundantie, 10s-scantest, figuur-nabijheid/PDF-check) | vraag van Ruben (P) en duidelijke redenering tegen herhaling tussen secties; niet-geverifieerde citaten uit het externe AI-rapport niet overgenomen. Bewust afgewezen: pijlketens i.p.v. proza (tegen Kleijn e.a. 2019), harde max. 2–3 regels per alinea (zie 0.6.8) en verplichte overzichtstabel per hoofdstuk (boilerplate) |
| 2026-12-28 | 0.6.33: geen `met:`-lijst voor evidente symbolen ($t$, $R$, $V$) en geen tabel voor voor- en nadelen van één enkel item (zoals één sensor) | vraag van Ruben (P); `met:` en `Voordelen:`/`Nadelen:` zijn P zonder bron, Brick e.a. (2020) geldt enkel voor vergelijkingen |
| 2026-12-27 | 0.6.32: andere vakken enkel als de bronnen van het vak het niet uitleggen | vraag van Ruben (P) |
| 2026-12-27 | 0.6.31: altijd ook notities en andere samenvattingen lezen, niet enkel bij een klacht | vraag van Ruben (P) |
| 2026-12-27 | 0.6.30: bij een uitleg verbeteren ook notities en andere samenvattingen doorzoeken, ook van andere vakken | vraag van Ruben (P); één keer in de sessie uitgeprobeerd op de fuse-uitleg (T) |
| 2026-12-27 | 0.6.29: eerst gewone zinnen met werking en gebruik, dan korte eigenschappen in bullets; een eigenschap met een reden hoort in de zin | vraag en voorbeeld van Ruben (P); causale bindwoorden: Kleijn e.a. (2019) |
| 2026-12-27 | 0.6.28: drie of meer losse eigenschappen in bullets, ook bij inkorten | vraag van Ruben (P); past bij de rij structuur zichtbaar maken (signaling) |
| 2026-12-27 | 0.6.27: vet voor het begrip van elke alinea en voor de grenswaarde die twee gevallen onderscheidt | Ruben zag in de test dat de versie met skill slechter vet zette (T). Signaling: [Mayer (2021)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf), d = 0,70, multimedia |
| 2026-12-27 | 0.6.26: bij inkorten eerst het doel in woorden uitrekenen, niets toevoegen, geen notitie over lengte of behoud onder de tekst | test op slideteksten (T): met skill ongeveer 80 % van de bron bij "de helft", zonder skill ongeveer 50 %, vaak met ongevraagde notitie. Vraag van Ruben |
| 2026-12-27 | 0.6.25: 70 % enkel bij een maximum, een richtlengte is het doel zelf; woordtelling niet in het antwoord | test skill tegen geen skill, 06.1 en 07.1 (T); extern rapport, goedgekeurd door Ruben |
| 2026-12-27 | 0.6.24: keuzevoorwaarde bij twee formules, één functionele analogie mag, bindwoorden en tussenstappen blijven bij een woordgrens | extern rapport, goedgekeurd door Ruben. Formules: [Alfieri e.a. (2013)](https://doi.org/10.1080/00461520.2013.775712) over gevallen vergelijken (afleiding). Analogie: lost de tegenspraak met `ai-tics.md` op. Bindwoorden: Kleijn e.a. (2019), Clark e.a. (2026). Regels zelf niet getest |
| 2026-12-27 | 0.6.23: humanizer-patronen in `ai-tics.md` en `stijlcheck.py`, bronnen toegevoegd | vraag van Ruben (P) |
| 2026-12-27 | 0.6.22: uitgewerkt voorbeeld niet meer automatisch, enkel als het iets toevoegt | keuze van Ruben |
| 2026-12-27 | 0.6.21: uitgewerkt voorbeeld weer standaard bij een nieuw soort berekening | keuze van Ruben: betere context, ook al wordt de tekst langer |
| 2026-12-27 | 0.6.20: mechanisme ook bij een trend uit grafiek of formule; bronvoorbeeld niet verder uitwerken; verouderde rij "voegt niets toe" geschrapt | test met 0.6.19 (één run); vraag van Ruben om te herstellen wat nodig is |
| 2026-12-27 | 0.6.19: voorbeelden en examenvragen enkel op vraag; verhelderende uitleg uit de bron mag weer, met melding | keuze van Ruben |
| 2026-12-27 | 0.6.18: herschrijven voegt niets toe, meldt gaten onder de tekst, uitzondering op "niet langer dan de bron" geschrapt | vraag van Ruben na test: skill maakte tekst langer |
| 2026-12-27 | 0.6.17: mechanisme behouden bij inkorten, voorbeeld in drie versies, twee passes, drie STE100-structuurregels, tussenstaptest | vraag van Ruben |
| 2026-12-27 | 0.6.16: onderzoeksrijen uit zelf geopende studies erbij, geen regel gewijzigd | vraag van Ruben. Kang (2014), Brummer (2024) en Kandemir (2026) niet te openen, dus niet toegevoegd |
| 2026-12-27 | 0.6.15: `stijlcheck.py` telt prozawoorden en herstelt zes parsefouten (Typst-regelnummers en -koppen, `tabularx`, regels die met `\` beginnen, afgebroken woordgroepen, ontbrekende tics) | fouten nagespeeld met een test; woordgrens twee keer overschreden (T). Niet overgenomen: verse lezer van een ander model (geen waargenomen fout, enkel Panickssery op oude modellen) |
| 2026-12-27 | 0.6.14: modelantwoorden apart achteraan (verse lezer krijgt ze niet), figuurlabels kort en niet herhaald | audit door Gemini (extern rapport); Ruben liet de keuze aan Claude. Yang (2021) voor de feedback. Niet overgenomen: `media-tools.md` in `uni-exercises` en een andere niveauverlaging in `studiecoach` |
| 2026-12-27 | 0.6.11: richtwaarde 12 tot 20 woorden geschrapt, vette kern optioneel, Ashby-recept naar `references/ashby.md` | Ruben liet de keuze aan Claude na de audit door Gemini Neon. Geen studie voor de twee geschrapte verplichtingen |
| 2026-12-27 | 0.6.10: woordgrens op 70 % met tweede ronde, rekenstappen behouden, symbool op één plek, voorbeeld mag weg onder een grens, 3 rijen in `ai-tics.md` | vraag van Ruben: makkelijker en korter; audit door Gemini Neon tegen andere schrijfskills |
| 2026-12-27 | 0.6.9: verse lezer bij volledige samenvattingen, feiten in beide richtingen controleren | vraag van Ruben na vergelijking met andere schrijfskills (P) |
| 2026-12-27 | 0.6.8: puntkomma en dubbele ontkenning, één niveau subbullets, inhoudelijke koppen, één idee per alinea | Ruben plakte een schrijfgids en vroeg die in de skill. Niet overgenomen: alinea van 2 tot 4 regels, 50 % korter, vast bulletskelet (zie Zinnen en Niet als bewijs) |
| 2026-12-27 | 0.6.12: uitgewerkt voorbeeld met vaste stappen; herschrijving niet langer dan de bron; verse lezer citeert de gebruikte zin | Gemini-web-audit en vraag van Ruben (P), geen nieuw onderzoek. Niet overgenomen: sectie 6 schrappen (voorkeur P, `stijlcheck.py` kent enkel vaste woorden), verse lezer schrappen (het citaat vangt voorkennis op), tabel vanaf 2 rijen |
| 2026-12-27 | 0.6.13: uitgewerkt voorbeeld als Gegeven, Gevraagd, Oplossing; formule eerst in symbolen, dan ingevuld | beslissing van Ruben (P), zelfde vorm als `uni-exercises` sectie 3 |
| 2026-12-26 | 0.6.7: Google Technical Writing en tegenbewijs over weetjes toegevoegd. Geen regel gewijzigd | tweede ronde van de onderzoeksagent |
| 2026-12-26 | 0.6.6: woorden tellen bij een gevraagde lengte, ook kleine toevoegingen melden, werkstappen mogen meer dan 6 items hebben | goedgekeurd door Ruben. Waargenomen (T): 105 in plaats van ±80 woorden, "altijd" en "daarom" niet gemeld, labregel met 7 stappen. Geen studie |
| 2026-12-25 | Algemeen onderzoek verwerkt, elke studie gelinkt, regel voor tegenspraak bij een gevraagde wijziging. Geen inhoudelijke regel gewijzigd | vraag van Ruben |
| 2026-12-25 | 0.6.4: 2 of 3 examenvragen na elk hoofdstuk van een samenvatting | goedgekeurd door Ruben; ophalen wint van herlezen (Roediger & Karpicke 2006), [Kreijkes (2026)](https://doi.org/10.1016/j.compedu.2025.105514) sluit erbij aan |
| 2026-12-25 | Kwaliteit van alle bronnen beoordeeld, tabel "Kwaliteitscontrole" erbij. Geen regel gewijzigd | vraag van Ruben |
| 2026-12-25 | Alle links en de belangrijkste cijfers tegen abstract of tekst nagekeken; twee studies uit oktober 2026 erbij; jaar van Jansen verbeterd. Geen regel gewijzigd | vraag van Ruben |
| 2026-12-23 | Zinslengte van hoofdregel naar richtwaarde; onderwerp-werkwoordregel nieuw; additieve bindwoorden afgeraden | [Kleijn (2018)](https://lint.hum.uu.nl/assets/kleijn-2018.pdf), [Martínez (2022)](https://doi.org/10.1016/j.cognition.2022.105070) |
| 2026-12-23 | Concreet voorbeeld naast elke abstracte definitie | [Rawson (2015)](https://doi.org/10.1007/s10648-014-9273-3) |
| 2026-12-23 | AI-tics naar apart bestand, `stijlcheck.py` toegevoegd | kortere skill; geen leerbewijs voor de lijst |
| 2026-12-25 | 0.6.0: skill ingekort (dubbele voorbeelden, uitleg waarom, woorden die al in `ai-tics.md` staan); examenvraag staat nu eerst in sectie 9. Geen regel met bewijs geschrapt | korte skills scoren beter dan uitputtende ([SkillsBench](https://arxiv.org/abs/2602.12670), [arXiv 2602.12670](https://arxiv.org/abs/2602.12670): v4: 87 taken, 18 configuraties, gemiddeld +16,6 procentpunt, skills met hoogstens 3 modules doen het beter dan grotere bundels; per stijl compact +19,0 en uitputtend +0,7, laatste groep maar 5 taken; status R). Codeertaken en andere agenttaken, geen studietekst, daarom getest met `~/.claude/eval/` |
| 2026-12-24 | Schraptest per zin in sectie 4 en 9, openingszin zonder aankondiging, `stijlcheck.py` meldt aankondigingen | Functional Safety stond vol vulzinnen terwijl het script niets meldde |
| 2026-12-25 | 0.6.1: inhoud behouden bij herschrijven, AI-woorden enkel in opeenstapeling, werkstappen in labo | goedgekeurd plan na vergelijking met schrijfskills op GitHub. Ruben koos 0.6.0 blind boven 0.5.3 in 5 of 6 van de 9 of 10 paren, dus geen duidelijk verschil |
