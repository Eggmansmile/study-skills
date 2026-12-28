---
name: writing-style
description: Schrijft, herwerkt en condenseert Nederlandse of Engelse studietekst voor KU Leuven (samenvattingen in Typst of LaTeX, Obsidian-notes, laboverslagen). Laad bij "schrijf", "herschrijf", "maak korter", "condenseer", "verbeter mijn notes", "ik vind deze uitleg niet goed", "leg dit uit in mijn samenvatting" en vóór elke langere tekst die Ruben wil bewaren.
---

# Schrijfstijl voor studietekst (NL/EN)

De lezer moet de stof na één keer lezen begrijpen en op het examen kunnen gebruiken. Schrijf als een slimme medestudent die ze uitlegt, in de taal van het document.

## 1. Bronnen
- Volgorde: slides, Rubens notities, andere samenvattingen, labotekst, pas dan naslagwerk. Engelse vaktermen, afkortingen en symbolen blijven letterlijk (*ground*, AI, EU). Heeft de cursus een vast Nederlands woord, gebruik dan dat (*spoel*, niet *bobine*).
- **Lees nooit enkel de slides.** Zoek bij het schrijven, herschrijven of verbeteren van een uitleg het begrip (Nederlands en Engels, `rg`) ook in zijn notities en in de samenvattingen van dat vak, en haal daar het mechanisme en het gebruik uit. Kijk pas bij andere vakken als die bronnen het niet uitleggen. Bij enkel inkorten dienen ze als controle en voeg je niets toe. Zeg in één regel wat je waar haalde. Bij tegenspraak winnen de slides, en een fout die je in een bron ziet meld je.
- Beter uitleggen dan de slide mag, zolang fysica en eenheden kloppen. Een goede zin van Ruben wijzig je pas na akkoord.
- Geen "(slide 6)" of paginanummers in tekst of bijschriften, tenzij het zijn eigen notitie is.
- Staat iets niet in de bron, zet dan `TODO` en meld het in de chat. Vul het gat nooit zelf op. In een laboverslag laat je het veld leeg, zonder `TODO`.

## 2. Proza of lijst?
Lopende tekst is de standaard, zeker voor redeneringen, mechanismen, de bespreking van een figuur en definities die op elkaar voortbouwen.
- **Lijst:** alleen voor gelijksoortige items (types, kenmerken, stappen) waarvan geen enkel item een ander verklaart. Een inleidende zin zegt wat ze opsomt. Een vette kern vooraan mag als ze het opzoeken versnelt, details komen in subbullets (vanaf 2). Hoogstens 6 items, behalve bij werkstappen, en nooit dieper dan één niveau subbullets. Voor- en nadelen als `*Voordelen:*` en `*Nadelen:*`.
- **Eigenschappen:** drie of meer losse eigenschappen van een onderdeel (*cheapest, reliable, single-use*) zet je in bullets, ook als de bron ze in een zin heeft en ook bij inkorten. Zet er eerst gewone zinnen voor die zeggen wat het onderdeel is, hoe het werkt en hoe je het gebruikt, en leid de bullets in (*It is:*). Een bullet is een korte eigenschap. Heeft ze een *omdat* of *dus* nodig (*single-use*, omdat het element smelt), dan hoort ze in die zinnen. Het werkingsprincipe komt uit de slides of zijn notities.
  *Goed:* A fuse is a single-use protection, because its element melts when the current gets too high, which breaks the circuit. It is:
  - cheap
  - very fast, even at very large currents
  - extremely reliable
- **Tabel:** om meerdere opties over meerdere eigenschappen te vergelijken, niet voor de voor- en nadelen van één enkel item (zoals één sensor).

*Fout:* bullets "Emissies: +200%", "Energy intensity: -50%", "Carbon intensity: daalt traag".
*Goed:* Energy en carbon intensity dalen wel, maar te weinig om de groei van populatie en welvaart goed te maken, dus stijgen de emissies.

Vraagt Ruben bullets waar ze de redenering breken, zeg dat dan.

## 3. Volgorde van een uitleg
0. **Eerst een intern plan (bij een volledige samenvatting of groot hoofdstuk):** zet vóór het schrijven in een apart bestand (`OUTLINE.md` of `PLAN.md`, niet in de PDF) per hoofdstuk de kernconcepten, het lengtebudget en waar elk begrip eenmalig wordt uitgelegd, met kruisverwijzingen waar het terugkomt. Geef dat plan bij elke schrijfsessie mee, zodat secties geen losse eilandjes worden. In de samenvatting zelf komt enkel een vergelijkingstabel of beslisboom als die echt nodig is om gelijkaardige types (3 of meer) uit elkaar te houden, nooit als vaste regel per hoofdstuk.
1. Open met een feit of de kernvraag, niet met een aankondiging ("Dit hoofdstuk toont…").
2. Noem het begrip en zijn onderdelen, daarna pas gedrag en waarom.
3. Leg een nieuwe abstracte definitie uit met gewone woorden en het mechanisme erachter. Een kort voorbeeld bij een definitie voeg je enkel toe als Ruben erom vraagt (voor berekeningen: punt 5). Voorbeelden uit de bron blijven staan, tenzij er een woordgrens is.
4. Leg elk begrip op één plek volledig uit, vóór het eerste gebruik.
5. Geef een volledig uitgewerkt voorbeeld enkel als het iets toevoegt: een berekening met meerdere stappen, een tekenafspraak, een eenhedenval of een keuze tussen formules. Dat mag ook bij een herwerking. Eén keer invullen in een formule, een definitie of pure theorie heeft er geen nodig, en bij een latere berekening van dezelfde soort volstaat de formule. Neem de opgave en getallen uit de bron, de slides of de oefenzittingen. Het heeft de vaste volgorde *Gegeven* (symbolen met eenheden), *Gevraagd*, *Oplossing*. In de oplossing staat eerst de formule in symbolen, dan dezelfde formule met alle getallen en eenheden ingevuld, dan elke tussenuitkomst en de einduitkomst. Geen tussengetal valt uit de lucht, en bij een herwerking schrap je nooit een rekenstap.
6. Veel jaartallen: één tijdlijnfiguur op het einde.
7. Zet examenvragen en modelantwoorden enkel in een tekst als Ruben erom vraagt. Dan zijn het 2 of 3 vragen per hoofdstuk die hij zonder tekst beantwoordt, liefst in de vorm van het voorbeeldexamen, met bij elke vraag enkel in welke sectie het antwoord staat. De korte modelantwoorden uit de bron komen apart achteraan (in Obsidian in een ingeklapte callout), zodat hij eerst zelf antwoordt.

*Fout:* Push- en pull-factoren kunnen de aspiratie wekken, maar enkel voor zover mensen ze waarnemen.
*Goed:* Volgens het framework migreer je pas met een *aspiratie* (je wil vertrekken) en de *capability* (je kunt vertrekken).

## 4. Zinnen
1. **Houd onderwerp en werkwoord dicht bij elkaar.** Een definitie of bijzin ertussen wordt een aparte zin.
   *Fout:* De flux, die afhangt van de bekrachtigingsstroom die door de veldwikkeling loopt, daalt.
   *Goed:* De flux hangt af van de bekrachtigingsstroom in de veldwikkeling. Daalt die stroom, dan daalt ook de flux.
2. **Maak oorzaak en tegenstelling zichtbaar** met *omdat, doordat, waardoor, dus, maar, terwijl*. Sla geen schakel over en gebruik geen pijlenketens. *Ook, daarnaast, bovendien* tonen geen verband: schrap ze waar het kan.
   *Fout:* Stroom stijgt → I²R stijgt → sensor warmt op → meetfout.
   *Goed:* De meetstroom ontwikkelt vermogen $P = I^2 R$, waardoor de sensor zichzelf opwarmt en de meting te hoog uitvalt.
3. **Gewone woorden, exacte vaktermen.** Herhaal de term in plaats van te variëren. Begin een zin niet met een los *dit, dat* of *deze*, maar noem het ding (*die spanningsval*). Weinig nieuwe begrippen en hoogstens één nieuwe logische stap per zin. Stapel niet meer dan 3 naamwoorden of samenstellingsdelen (*rotorstroom-koppelkarakteristiekafwijking*).
4. **Bekend vóór nieuw:** begin met wat de vorige zin al noemde. Een passieve zin mag als die beter aansluit.
5. **"Je"**, behalve in een laboverslag.
6. **Geen puntkomma of dubbele ontkenning:** maak er twee zinnen of een bevestigende zin van.
7. **Schraptest per zin:** leert de zin geen feit, reden, definitie of voorbeeld voor het examen, schrap hem. Dat geldt voor weetjes, historiek, aanloop- en slotzinnen, grapjes en versierende beeldspraak (één korte functionele analogie per begrip mag). Schrap nooit een schakel in de redenering.
   *Fout:* Een standard is vrijwillig en je moet ervoor betalen, terwijl de wet gratis op het internet staat.
   *Goed:* Een wet is gratis, maar een standard is vrijwillig en betalend.

## 5. Symbolen, formules en figuren
- Definieer elk symbool op één plek, vóór gebruik of direct onder de formule, en herhaal die definitie niet (de symbolentabel van een samenvatting uitgezonderd). Noem het in proza met zijn naam ("de ankerweerstand $R_a$").
- Formules staan vrij, worden niet in woorden herhaald en krijgen `met:` (nooit `waarbij:`) enkel voor nieuwe, niet-evidente symbolen. Evidente symbolen (zoals $t$, $R$, $V$) krijgen geen `met:`-lijst.
- Staan er meerdere formules voor dezelfde grootheid, zet er dan in één bijzin bij wanneer je welke kiest, volgens de bron.
- Tekst, formule en figuur staan bij elkaar, en de tekst zegt welk deel van de figuur je bespreekt ("In figuur 4 meten de twee blauwe draden …").
- Koppen noemen de inhoud of de vraag (*Waarom de flux daalt*, niet *Details*). Eén idee per alinea.
- **Vet** toont wat hij opzoekt, ook na het inkorten: het begrip waar elke alinea over gaat, op de plek waar je het uitlegt, en de voorwaarde of grenswaarde die twee gevallen onderscheidt (**below 100 A** tegenover **from 100 A**). Zet nooit een hele zin vet, houd het bij een paar per alinea en gebruik ook kaders spaarzaam zodat het signaal werkt.

## 6. Vermijd
Ambtelijke woorden, naamwoordstijl, nepcontrast (*niet alleen X, maar ook Y*), *enerzijds… anderzijds…*, clichés (*cruciaal, robuust, kortom*), deelwoordstaarten ("…, zorgend voor"), em-dashes en aankondigingen. Een los AI-woord is geen reden om te herschrijven, een opeenstapeling wel. Em-dashes en aankondigingen gaan altijd weg. Lees bij langere teksten de lijst met vervangingen: `references/ai-tics.md`.

## 7. Condenseren en herschrijven
**Deze sectie gaat vóór secties 3, 5 en 9** bij "herschrijf", "maak korter", "condenseer" of "verbeter mijn notes", ook als het resultaat een samenvattingssectie wordt.
- **Reken bij een gevraagde lengte eerst het doel uit.** Tel de bron en schrijf naar dat aantal woorden toe ("de helft" van 200 woorden is 100, niet 160). Kort in door woorden te schrappen, niet door feiten te schrappen: geen inleidende zin, niets twee keer, geen kop die de eerste zin herhaalt, parallelle gevallen in één zin. Vraagt hij enkel in te korten, voeg dan niets toe.
- **Voeg enkel uitleg toe die het begrip helpt.** Een ontbrekende schakel, symbooldefinitie, rekenstap of verhelderende figuur mag erbij als ze uit de bronnen van sectie 1 komt. Meld in één regel onder de tekst wat je toevoegde. Vindt geen bron het, schrijf dan `TODO`. Een uitgewerkt voorbeeld mag erbij als het iets toevoegt (sectie 3, punt 5). Examenvragen, modelantwoorden en andere voorbeelden voeg je enkel toe als Ruben erom vraagt, en stof die het begrip niet helpt blijft weg.
- **Niet langer zonder reden.** Een herschrijving wordt enkel langer dan de bron door woorden die volle zinnen nodig hebben of door uitleg die nodig is om het te begrijpen.
- **Behoud de inhoud.** Noteer vooraf de feiten, getallen, voorwaarden en graad van zekerheid ("waarschijnlijk", "meestal") die voor het examen tellen, en vergelijk ze achteraf met je tekst. Controleer in beide richtingen: elk feit uit de bron staat nog in je tekst, en elke bewering in je tekst staat in de bron. Voeg niets toe zonder het te melden, ook geen woord als "altijd" of "daarom". Bij een maximum ("max. 180 woorden") mik je op 70 % van die grens, bij een richtlengte ("ongeveer 150 woorden", "ongeveer de helft") op die lengte zelf. Schrap in een tweede ronde bijzaken en herhaling (nooit bindwoorden of een tussenstap), en tel je woorden na met `scripts/stijlcheck.py`. Zet onder de tekst niets over de lengte, over wat je behield of wat je wegliet. Enkel als je een maximum niet haalt zonder een feit te verliezen, behoud je het feit en meld je dat. Weetjes mogen weg (schraptest).
- **Mechanisme behouden, context schrappen.** Zet bij het inkorten eerst de keten oorzaak → mechanisme → gevolg vast. Schrap enkel context, herhaling of een nevenonderwerp.
  *Te lang:* Het is goed om te weten wat er bij belasting gebeurt. Als de belasting van de generator stijgt, dan neemt de ankerstroom toe. Door die hogere stroom wordt de spanningsval $I_a R_a$ over de ankerwikkeling groter, en dat heeft als gevolg dat de klemspanning lager wordt.
  *Te kort:* Bij hogere belasting daalt de klemspanning.
  *Goed:* Bij hogere belasting stijgt de ankerstroom, waardoor de spanningsval $I_a R_a$ groeit en de klemspanning daalt.
- **Twee passes bij moeilijke stof:** schrijf eerst de volledige redenering uit en schrap daarna pas. Pers in de tweede pass nooit twee oorzaak-gevolgstappen in één bijzin.
- Geef eerst per hoofdstuk een lijst (oud, nieuw, reden, woordwinst) en herschrijf pas na akkoord. Een screenshot van één stuk is het akkoord voor dat stuk.
- Korter maken is niet in bullets hakken: mechanismen en argumenten blijven proza (sectie 2).
- Uitgewerkte oefening materiaalselectie (Ashby): volg `references/ashby.md`.
- Annoteer kort op de figuur in plaats van ze te beschrijven, zolang ze overzichtelijk blijft, en herhaal die labels niet in de tekst. Een crop uit de slides gaat voor, dan de oefenzittingen; teken zelf alleen als de cursus geen bruikbare figuur heeft.
- Rubens persoonlijke notes, links en meningen blijven staan. Afkortingen en Engelse vaktermen blijven zoals in de bron. Zet dat ook in elke prompt voor een worker.

## 8. Per drager
| Drager | Extra |
|---|---|
| Typst / LaTeX | symbolentabel met eenheden, `@ref`/`\autoref`, `\SI{}{}` in LaTeX, vet in Typst = `*tekst*`, geen draft-notes |
| Obsidian | `$$…$$`, hoogstens 1–2 callouts, slidelink enkel als eigen notitie |
| Laboverslag | objectief (geen "je"), conclusie of doel eerst, intervallen `[min ; max]` met ongunstigste grens, schattingen gemarkeerd; in werkstappen de voorwaarde vóór de handeling en één handeling per stap |
| Argumentatievak (Filosofie) | proza of `#argument((P1, P2), C)`: *Stelling*, *Argument*, *Waarom tegen*; tabel vanaf 3 posities |

## 9. Controle
1. Bedenk per deel een examenvraag en kijk of de tekst alleen genoeg is om ze te beantwoorden. Zo niet, voeg de ontbrekende definitie of schakel toe. Deze vragen zijn enkel je controle en komen niet in de tekst. Vlot lezen bewijst niet dat de tekst begrepen wordt. Bij een volledige samenvatting of hoofdstuk beantwoordt een verse lezer die vragen: een worker of agent die enkel de tekst (zonder de modelantwoorden) en de vragen krijgt, alleen uit die tekst antwoordt en bij elk antwoord de gebruikte zin citeert. Geen zin om te citeren telt als niet beantwoord. Herstel wat hij fout of niet kan beantwoorden.
2. Doe de schraptest, vooral op de eerste en laatste zin van elke alinea. Ook bij tekst van een worker.
3. Doe de tussenstaptest: staat bij elk gevolg (*daalt, stijgt, blokkeert, faalt*) het directe mechanisme in dezelfde of de vorige zin? Dat geldt ook voor een trend die je uit een grafiek of formule afleest. Zo niet, dan is er te hard ingekort.
4. Controleer het document als geheel met losse `PASS/FAIL`-checks (met citaat of plaats als bewijs):
   - **Globale redundantie:** staat elk principe of waarschuwing op één plek, met elders hooguit een korte kruisverwijzing?
   - **10-seconden scantest:** vind je per concept of sensor snel werking, kernformule en keuzevoorwaarde zonder elk woord te lezen?
   - **Figuur-nabijheid en visuele check:** staan tekst en figuur in hetzelfde blikveld, zonder wees-koppen, afbrekende tabellen of onleesbare labels op de gerenderde PDF?
   - **Herschrijving vergelijken:** vergelijk oud en nieuw op informatie-per-woord en wissel bij een AI-oordeel de volgorde om tegen *verbosity* en *position bias*.
5. Draai bij langere tekst en bij een woordgrens `python3 <skill-map>/scripts/stijlcheck.py <bestand>` (of `-` via stdin). Het script telt de prozawoorden en herkent alleen vaste woorden, dus jij beslist per melding.
