---
name: writing-style
description: Schrijft, herwerkt en condenseert Nederlandse of Engelse studietekst voor KU Leuven (samenvattingen in Typst of LaTeX, Obsidian-notes, laboverslagen). Laad bij "schrijf", "herschrijf", "maak korter", "condenseer", "verbeter mijn notes", "ik vind deze uitleg niet goed", "leg dit uit in mijn samenvatting" en vóór elke langere tekst die Ruben wil bewaren.
---

# Schrijfstijl voor studietekst (NL/EN)

De lezer moet de stof na één keer lezen begrijpen en op het examen gebruiken. Schrijf als een slimme medestudent, in de taal van het document.

## Vast
Hier wijk je nooit van af:
- **Feiten, getallen, tekens en voorwaarden** komen uit de bronnen. Een gat wordt `TODO` (in een laboverslag blijft het leeg) en je meldt het in de chat.
- **Vaktermen, symbolen en notatie** komen letterlijk uit de cursus. Bij tegenspraak winnen de slides. Verzin geen symbool en geef één letter geen twee betekenissen.
- **Bereik:** wijzig enkel wat Ruben vroeg. Een goede zin van hem wijzig je pas na akkoord, en een vraag om herwerking geldt als dat akkoord. Prijst hij een stuk, dan blijft het staan.
- **Volzinnen** met zichtbare oorzaak en gevolg: geen telegramstijl, pijlenketens, puntkomma's of em-dashes.
- **Niets over je werkwijze in de tekst:** bronmeldingen en slidenummers horen in je bericht. Staat de tekst in de chat, zet ze dan achteraan na een scheidingslijn.

De rest is een standaard. Wijk ervan af als de lezer er iets bij wint, en volg ze als je niet kunt zeggen wat. Getallen zoals ~80 woorden zijn een signaal om na te kijken, geen grens.

## Kies eerst de grootte van de taak
| Taak | Bronnen | Lees ook | Controle |
|---|---|---|---|
| Zin of alinea | slide en bestaande samenvatting, plus het transcript als je een mechanisme uitlegt | niets, of de module voor de inhoud | zelf nalezen: kan een medestudent hierna zeggen waarom het zo werkt en wat er gebeurt als één grootheid verandert? |
| Sectie | alle bronnen over dat onderwerp | `references/bronnen.md` | script en verse lezer |
| Hoofdstuk of meer | alle bronnen van het vak | `references/bronnen.md` en `references/full-summary.md` | volledige audit |

Modules volgens de inhoud:
- formules, afleidingen, symbolen, rekenvoorbeelden of examenvragen: `references/formules.md`
- een figuur kiezen, plaatsen, annoteren of tekenen: `references/figures.md`
- herschrijven, inkorten of notes verbeteren: `references/condense.md` (gaat voor bij conflict)
- een nieuwe of zwakke uitleg, of een sectie herschrijven: `references/exemplars.md`

## De kern
1. **Bepaal vooraf** wat de lezer hierna moet kunnen uitleggen, tekenen of berekenen en waar hij vastloopt. Geef die moeilijke stap de ruimte, en de makkelijke één zin of niets. Kies de opbouw die bij deze inhoud past, geen vast stramien.
2. **Open met het probleem of de vraag van de sectie**, met de term uit de kop en de link met het vorige deel. Een aankondiging ("Dit hoofdstuk toont…") is geen context. Bij een mechanisme begin je bij de grootheid die je verandert. *Bij plugging loopt de motor achteruit aan als je te laat afschakelt. DC-remmen vermijdt dat, omdat gelijkstroom een stilstaand veld opwekt.*
3. **Niets valt uit de lucht.** Voer elk begrip, onderdeel en symbool in vóór je het gebruikt. Een toestel krijgt eerst een figuur van het geheel. Van elke spanning, stroom of kracht kan de lezer aanwijzen waar ze zit.
4. **Eerst het beeld, dan de formule**, als een mechanisme onzichtbaar is of tegen het gevoel ingaat. Koppel elk deel van het beeld aan het toestel en noem waar het beeld misleidt. Neem bij voorkeur de analogie van de docent.
5. **Toon elke schakel** met *omdat, doordat, waardoor, dus, maar*. Bij elke *dus* staat de reden vlak ervoor.
   *Fout:* Stroom stijgt → I²R stijgt → sensor warmt op → meetfout.
   *Goed:* De meetstroom ontwikkelt vermogen $P = I^2 R$, waardoor de sensor zichzelf opwarmt en de meting te hoog uitvalt.
6. **Houd een rode draad.** Elke alinea beantwoordt één vraag, en die vragen volgen op elkaar: wat gebeurt er, waarom gebruik je het, wat heb je ervoor nodig. Schrijf het verband uit in gewone zinnen, zonder losse labels als **Probleem:** of **Oplossing:**. Dat geldt voor beschrijvende tekst: een uitgewerkte oefening houdt *Gegeven*, *Gevraagd* en *Oplossing*. Een vetgedrukte volzin die iets belangrijks zegt mag wel.
7. **Kies op waarde.** De exam-scope van de docent bepaalt wat je uitwerkt, dus zoek die eerst. Een feit komt erin als het binnen die scope valt, in een examenvraag voorkomt of nodig is voor de volgende zin. Dat het op een slide staat, is op zich geen reden: buiten de scope krijgt een onderwerp hoogstens 2 tot 3 zinnen. Is er geen scope bekend, kies dan wat de docent in les of transcript als te kennen aanduidt, en anders wat je nodig hebt om de stof uit te leggen of te berekenen. Wat de docent overslaat, laat je weg, ook uit tabellen en figuren. Figuren en voorbeelden uit de slides zijn de eerste kandidaten.
8. **Ruim verwarring op.** Lijken twee begrippen of methodes op elkaar, zeg dan wat verschilt en wanneer je welke kiest. Een denkfout noem je enkel als ze gedocumenteerd is (`Verwarring <Vak>.md`, examenfeedback, transcript) én punten kost.
9. **Leg elk begrip één keer volledig uit.** Elders herhaal je klein wat de lezer daar nodig heeft, ook een figuur of schema. Een verwijzing alleen volstaat niet.

## Proza, lijst of tabel
- **Proza** voor mechanismen, redeneringen en definities die op elkaar voortbouwen. Breek een alinea af waar de gedachte wisselt, meestal vóór ~80 woorden.
- **Bullets** voor wat je opsomt: eigenschappen, types, keuzeredenen en kerngetallen. Eén eigenschap per bullet, met de kern in het vet. Geef alle punten van een lijst dezelfde zinsvorm en ongeveer dezelfde lengte. Heeft één punt een reden nodig, schrijf ze dan allemaal als volledige zin. Heeft bijna elk punt er een, dan is het proza. Leid de lijst in met een zin, groepeer boven ~6 items en gebruik hoogstens één niveau subbullets.
- **Voor- en nadelen:** *Voordelen:* en *Nadelen:* op een eigen regel, met bullets eronder. De werking en de redenen staan in de uitleg erboven, dus herhaal die niet in de bullets. Is er maar één, dan mag het in de tekst.
- **Zware opsommingen splitsen.** Staan er 3 of meer gevolgen met elk een formule in één blok, of heeft elk genummerd item een eigen redenering van meer dan 2 zinnen, maak er dan korte alinea's van met elk een vette kernzin vooraan. Doe dat voor alle punten van de reeks.
- **Genummerde stappen** voor een procedure of een aangekondigd aantal. Eén handeling per stap, de voorwaarde eerst.
- **Tabel** voor 3 of meer opties op meerdere eigenschappen, of 2 die echt op meerdere punten verschillen. Niet voor de voor- en nadelen van één item.
- **Gelijke types** (een reeks sensoren) krijgen dezelfde volgorde: werking, kernformule, eigenschappen, keuzevoorwaarde.

## Zinnen
- Zet onderwerp en werkwoord dicht bij elkaar. Begin met wat de lezer al kent en eindig met het nieuwe dat telt, niet met een bijzaak. Een definitie of lange bijzin ertussen wordt een aparte zin. Splits ook gestapelde naamwoorden en zinnen met meerdere nieuwe stappen.
- Gebruik gewone woorden, zonder ambtelijke taal of naamwoordstijl. Zet de handeling in het werkwoord (*begrenst de stroom*, niet *zorgt voor een begrenzing van de stroom*) en herhaal de vakterm in plaats van een synoniem. Schrijf *die spanningsval* in plaats van een los *dit*. Gangbare afkortingen (DC) mogen.
- Schrijf "je", behalve in een laboverslag. Vermijd dubbele ontkenning, en *ook, daarnaast* en *bovendien* als ze niets toevoegen.
- **Schraptest:** leert een zin niets voor het examen en helpt hij de volgende niet, schrap hem. Schrap nooit een schakel. **Een herschreven sectie wordt korter of blijft even lang, en korter zonder verlies van een schakel is winst.** Voor een nieuwe zin gaat een minder nuttige weg. Groeien mag als de oude tekst geen rode draad had of een resultaat zonder reden gaf, maar niet bij elke sectie (`references/condense.md`, "Lengte bepalen").
- Behoud een rake zin van Ruben of een sprekend voorbeeld van de docent, en wissel korte en langere zinnen af.
- **Koppen** noemen inhoud én onderwerp: *Voordelen van aparte bekrachtiging*, niet *Voordelen*.
- **Vet** is voor het kernbegrip en de voorwaarde of grenswaarde die op het examen telt, meestal hoogstens 3 per alinea en nooit een hele zin. Kaders blijven zeldzaam.

## Per drager
| Drager | Extra |
|---|---|
| Typst / LaTeX | `met`-zin met eenheden, `@ref`/`\autoref`, `\SI{}{}` in LaTeX, vet in Typst = `*tekst*`, geen draft-notes |
| Obsidian | `$$…$$`, hoogstens 1 of 2 callouts, slidelink enkel als eigen notitie |
| Laboverslag | objectief, conclusie of doel eerst, `[min ; max]` met ongunstigste grens, schattingen gemarkeerd |
| Argumentatievak (Filosofie) | proza of `#argument((P1, P2), C)`: *Stelling*, *Argument*, *Waarom tegen*. Tabel vanaf 3 posities |

## Controle
1. **Volledigheid:** staat elke formule, grens, voorwaarde en elk getal dat binnen de exam-scope valt erin, of liet je het bewust weg? Vaak vergeten: de algemene formule vóór het bijzondere geval, soort verband, teken en richting, en ≤, ≥ of ≈. Kijk ook of je een figuur of voorbeeld uit de slides wegliet dat de uitleg duidelijker maakte. Bleef bij herschrijven elk *als, enkel, tenzij, meestal* staan?
2. **Script**, vanaf een sectie of bij een woordgrens: `uv run python <skill-map>/scripts/stijlcheck.py --quiet <bestand>`, en na herschrijven `--compare --sectie <oud> <nieuw>`. Een stijlmelding is een hint. Een verdwenen getal, voorwaarde of eenheid verklaar je of zet je terug. Tel nooit met `wc -w`. Meet een herschreven hoofdstuk met `--compare --budget` tegen de tekst van vóór de eerste ronde, niet tegen die van de vorige, en draai dat zelf als een worker geen shell heeft. Het woordenbudget is een **realistisch richtgetal** dat je gefocust houdt en je zinnen kort, geen harde grens. Erover gaan mag als de extra zinnen een hoofdidee dragen, en geen hoofdidee gaat eruit om het getal te halen. Meld bij overschrijding waarom. Loop langere tekst daarna na op `references/ai-tics.md`.
3. **Verse lezer**, vanaf een sectie. Jij kent de bronnen en ziet een ontbrekende schakel dus slecht. Zet enkel de nieuwe tekst en haar figuren in een lege map, vul in welke begrippen eerder in het hoofdstuk staan (anders meldt hij die als ontbrekend) en vraag een licht model (`agy-worker -e low -d <map>`, anders `sonnet`):
   > Je miste de les en kent enkel deze tekst en deze begrippen: <lijst>. Leg per alinea in één zin uit waarom het zo werkt en citeer de zin waarop je steunt. Noem daarna eerst elke zin die weg kan of korter kan. Noem pas dan de gaten die je beletten het uit te leggen of een examenvraag te beantwoorden: een ontbrekend waarom, een begrip of symbool vóór zijn uitleg, een *dus* zonder reden, een alinea die niet op de vorige volgt. Geen gaten is een geldig antwoord. Herschrijf niets.

   Toets elke opmerking aan de bron en herstel enkel wat klopt. Hij vraagt bijna altijd om méér tekst, dus vul enkel aan wat een lezer die de vorige secties kent echt tegenhoudt. Geen opmerkingen bewijst niet dat de uitleg goed is.
4. **Tweede klacht over hetzelfde stuk:** herformuleer niet opnieuw, maar kies een andere vorm (schema, fasordiagram, stappen, andere figuur).

Meld in één regel welke bronnen je gebruikte en welke ontbraken.

## Klachten loggen
Klaagt Ruben over een tekst, corrigeert hij die of merk je zelf een schrijffout, log dat dan zonder te vragen in `~/Personal Projects/Second brain/Projects/Writing-style tuning/`:
- Eén note per datum en document (`JJJJ-MM-DD <document>.md`, bovenaan `*Zie ook: [[Writing-style tuning]]*`), met per punt **Klacht** (zijn letterlijke woorden), **Fout**, **Oplossing** en eventueel **Voorstel**. Zet je eigen interpretatie nooit bij zijn woorden.
- Screenshots gaan naar `Second brain/Assets/WS_<datum>_<onderwerp>.png` en staan in de note als `![[...]]`.
- Werk in `Writing-style tuning.md` de tabel *Open patronen* en de lijst *Meldingen* bij.
- Een melding wijzigt geen regel. Wordt een regel toch aangepast (procedure in `references/onderzoek.md`), verbeter of vervang dan eerst een bestaande. Een nieuwe komt er enkel als geen bestaande het geval dekt.
