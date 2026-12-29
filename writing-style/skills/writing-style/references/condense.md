# Condenseren en herschrijven

Laad dit bestand bij "herschrijf", "maak korter", "condenseer" of "verbeter mijn notes". Deze regels gaan dan vóór de standaardvolgorde van `SKILL.md`.

## Hoe ver mag je gaan?
| Ruben zegt | Wat je doet |
|---|---|
| "verbeter deze zin", een screenshot van één stuk | enkel dat stuk |
| "verbeter mijn notes" | herformuleren met behoud van zijn volgorde, labels en stem |
| "je mag stukken herschrijven", "structuur herdenken", "van nul", een fixlijst | **akkoord voor alles**: werk volgens `full-summary.md` en vraag geen nieuw akkoord per stuk |
| "maak korter" voor een hele samenvatting, zonder meer | eerst per hoofdstuk een lijst (oud, nieuw, reden, woordwinst), dan zijn akkoord |

- **"Mag" betekent hier "doe".** Zijn voorbeelden ("zoals de koppelformules") tonen het soort probleem en zijn nooit de volledige takenlijst. Zoek hetzelfde probleem in de rest van de tekst en los het daar ook op.
- **Laat staan wat al goed is.** Werkt een alinea, verander haar dan niet om te veranderen.

## Lengte bepalen
- **Reken bij een gevraagde lengte eerst het doel uit.** Tel de bron en schrijf naar dat aantal woorden toe ("de helft" van 200 woorden is 100, niet 160).
- **Maximum vs. richtlengte:** bij een maximum ("max. 180 woorden") mik je op 70 % van die grens. Bij een richtlengte ("ongeveer 150 woorden", "ongeveer de helft") mik je op die lengte zelf.
- **Kort in door woorden te schrappen, niet door feiten te schrappen:** geen inleidende zin, niets twee keer, geen kop die de eerste zin herhaalt, parallelle gevallen in één zin. Schrap in een tweede ronde bijzaken en herhaling (nooit bindwoorden of een tussenstap), en tel je woorden na met `scripts/stijlcheck.py`.
- **Niet langer zonder reden.** Een herschrijving wordt enkel langer dan de bron door woorden die volle zinnen nodig hebben of door uitleg die nodig is om het te begrijpen.
- **Geen meta-notitie onder de tekst:** zeg niets over de lengte, over wat je behield of wat je wegliet. Meld wel een maximum dat je niet haalt zonder een feit te verliezen (het feit blijft dan staan), en uitleg die je toevoegde (zie onder).

## Inhoud en redenering behouden
- **Controleer in beide richtingen:** noteer vooraf de feiten, getallen, voorwaarden en graad van zekerheid ("waarschijnlijk", "meestal") die voor het examen tellen. Achteraf staat elk feit uit de bron nog in je tekst, en staat elke bewering in je tekst in de bron. Voeg niets toe zonder het te melden, ook geen woord als "altijd" of "daarom".
- **Grenzen en contrasten blijven.** Voorwaarden ("enkel bij kleine $y_c/d$", "minstens 5 µS/cm") en het verschil tussen twee verwarbare begrippen verdwijnen het snelst bij inkorten, terwijl het examen er net naar vraagt.
- **Laat het script de getallen nakijken:** `uv run python <skill-map>/scripts/stijlcheck.py --compare <oud> <nieuw>`. Verklaar elk verloren getal, elke gewijzigde eenheid en elk verdwenen twijfelwoord, of zet het terug.
- **Mechanisme behouden, context schrappen:** zet bij het inkorten eerst de keten *oorzaak → mechanisme → gevolg* vast. Schrap enkel context, herhaling of een nevenonderwerp.
  - *Te lang:* Het is goed om te weten wat er bij belasting gebeurt. Als de belasting van de generator stijgt, dan neemt de ankerstroom toe. Door die hogere stroom wordt de spanningsval $I_a R_a$ over de ankerwikkeling groter, en dat heeft als gevolg dat de klemspanning lager wordt.
  - *Te kort:* Bij hogere belasting daalt de klemspanning.
  - *Goed:* Bij hogere belasting stijgt de ankerstroom, waardoor de spanningsval $I_a R_a$ groeit en de klemspanning daalt.
- **Twee passes bij moeilijke stof:** schrijf eerst de volledige redenering uit en schrap daarna pas. Pers in de tweede pass nooit twee oorzaak-gevolgstappen in één bijzin.
- **Korter maken is niet in bullets hakken:** mechanismen en argumenten blijven proza. Drie of meer losse eigenschappen zonder eigen *omdat*/*dus* zet je wel in bullets, net als keuzeredenen, voor- en nadelen (vette kern, dubbelepunt, enkele woorden) en teststappen (`SKILL.md`, sectie 2).

## Toevoegen en afstemmen
- **Vraagt Ruben enkel in te korten, voeg dan niets toe.**
- **Bij herschrijven of verbeteren** mag ontbrekende uitleg die het begrip helpt (een schakel, symbooldefinitie, rekenstap of figuur) erbij als ze uit de bronnen komt. Meld in één regel onder de tekst wat je toevoegde. Vindt geen bron het, schrijf dan `TODO`.
- **Voorbeelden en examenvragen:** zie `SKILL.md` sectie 3, punt 7.
- **Behoud Rubens stem:** persoonlijke notes, links en meningen blijven staan. Afkortingen en Engelse vaktermen blijven zoals in de bron. Zet dat ook in elke prompt voor een worker.
