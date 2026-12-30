# Condenseren en herschrijven

Laad dit bestand bij "herschrijf", "maak korter", "condenseer" of "verbeter mijn notes". Deze regels gaan dan vóór de standaardvolgorde van `SKILL.md`.

## Hoe ver mag je gaan?
| Ruben zegt | Wat je doet |
|---|---|
| "verbeter deze zin", een screenshot van één stuk | enkel dat stuk |
| "herschrijf deze sectie" of "hoofdstuk N" | enkel die sectie of dat hoofdstuk. Daarbuiten verander je niets |
| "verbeter mijn notes" | herformuleren met behoud van zijn volgorde, labels en stem |
| "je mag herschrijven", "herschrijf volledig", "structuur herdenken", een fixlijst | het hele document mag, maar **enkel de zwakke stukken** veranderen: triage volgens `full-summary.md` sectie 2, zonder nieuw akkoord per stuk |
| uitdrukkelijk ook het goede vervangen: "van nul", "alles opnieuw", "ook wat al goed is" | alles in dat bereik nieuw schrijven |
| "maak korter" voor een hele samenvatting, zonder meer | eerst per hoofdstuk een lijst (oud, nieuw, reden, woordwinst), dan zijn akkoord |

- **"Mag" betekent hier "doe".** Zijn voorbeelden ("zoals de koppelformules") tonen het soort probleem en zijn nooit de volledige takenlijst. Zoek hetzelfde probleem in de rest van de tekst en los het daar ook op.
- **Laat staan wat al goed is.** Werkt een alinea, verander haar dan niet om te veranderen.

## Lengte bepalen
- **Reken bij een gevraagde lengte eerst het doel uit.** Tel de bron en schrijf naar dat aantal woorden toe ("de helft" van 200 woorden is 100, niet 160).
- **Maximum vs. richtlengte:** bij een maximum ("max. 180 woorden") mik je op 70 % van die grens. Bij een richtlengte ("ongeveer 150 woorden", "ongeveer de helft") mik je op die lengte zelf.
- **Schrap eerst volledige zinnen, bijzinnen en bullets**: aankondigingen, herhaling, een kop die de eerste zin herhaalt, bijzaken. Laat de zinnen die blijven letterlijk staan, tenzij ze niet meer aansluiten of zelf omslachtig zijn. Schrap nooit bindwoorden, een tussenstap of de openingszin met het probleem. Tel na met `scripts/stijlcheck.py`.
- **Een richtlengte is ook een ondergrens.** Zit je er duidelijk onder, controleer dan elke alinea op een verloren stap.
- **"Te kort" of "te lang" geldt enkel voor de secties die Ruben bedoelt.** Noteer welke dat zijn. Vul je aan, schrap dan elders in dat hoofdstuk evenveel, en meld de groei als dat niet lukt.
- **Niet langer zonder reden.** Een herschrijving wordt enkel langer dan de bron door woorden die volle zinnen nodig hebben of door uitleg die nodig is om het te begrijpen.
- **Geen meta-notitie onder de tekst:** zeg niets over de lengte, over wat je behield of wat je wegliet. Meld wel een maximum dat je niet haalt zonder een feit te verliezen (het feit blijft dan staan), en uitleg die je toevoegde (zie onder).

## Een samenvatting inkorten: schrappen, niet samenpersen
- **Laat zinnen die blijven letterlijk staan** met hun bindwoord, werkwoord en de naam bij het symbool. Pers geen zin samen:
  - *Bron:* Door het kleine oppervlak is de lekstroom laag en de elektrische isolatie hoog.
  - *Fout (samengeperst):* met lage lekstroom en hoge isolatie.
  - *Goed:* de zin blijft staan, of verdwijnt helemaal als dezelfde info elders staat.
- **Geen doelpercentage** als Ruben er geen geeft. Stop wanneer er geen overbodige zinnen meer zijn. Een hoofdstuk dat meer dan ~15 % korter werd, lees je volledig na op verloren redenen.
- **Leestest:** lees elke alinea met een schrapping hardop door. Struikel je, mist er een *waarom* of verwijst *die* of *daardoor* naar niets, zet de zin dan terug.
- **Voor een schraplijst eerst één hoofdstuk**, dan Rubens akkoord, dan de rest gebundeld in zo weinig mogelijk opdrachten.
- **Valt er in de tekst weinig te schrappen, stel dan hele onderwerpen voor** die weg kunnen, in plaats van zinnen samen te persen.
- **Een worker schrijft niet zelf.** Hij levert een schraplijst volgens `references/schrap-opdracht.md`, en `scripts/schrap.py` past ze toe. Het script weigert halve zinnen, labels, formules en zinnen waarop de volgende steunt.

## Inhoud en redenering behouden
- **Controleer in beide richtingen:** noteer vooraf de feiten, getallen, voorwaarden en graad van zekerheid ("waarschijnlijk", "meestal") die voor het examen tellen. Achteraf staat elk feit uit de bron nog in je tekst, en staat elke bewering in je tekst in de bron. Voeg niets toe zonder het te melden, ook geen woord als "altijd" of "daarom".
- **Grenzen en contrasten blijven.** Een zin met *als, enkel* of *tenzij* mag niet algemeen worden. Voorwaarden ("enkel bij kleine $y_c/d$", "minstens 5 µS/cm") en het verschil tussen twee verwarbare begrippen verdwijnen het snelst bij inkorten, terwijl het examen er net naar vraagt.
- **Zoek een feit eerst in de examenvragen voor je het schrapt.** "Niet gevonden in de slidetekst" is geen reden, want `pdftotext` ziet geen tekst in een slidefiguur. Bekijk de figuur of meld het.
- **Namen bij symbolen blijven.** "De koperweerstand $R_1$ en de lekreactantie $X_1$" wordt nooit "$R_1$ en $X_1$", ook niet in een opsomming. De eerste alinea onder een kop noemt de term uit die kop.
- **Reeksen blijven volledig:** loop bij stappen, gevallen en een begin-tot-eindverhaal na of het eerste, het laatste en het grensgeval er nog staan.
- **Voeg je toch twee zinnen samen, controleer dan of het werkwoord bij elk onderwerp klopt.**
  - *Fout:* Spanningen $E_R$ en $X_R$ schalen met $s f_s$. ($X_R$ is een reactantie.)
  - *Goed:* De rotorspanning $E_R$ en de rotorreactantie $X_R$ zijn evenredig met de slip $s$.
  - *Fout:* een *brushless exciter* op de as (omgekeerde synchrone generator met meedraaiende diodebrug, zonder borstels)
  - *Goed:* Dat is een kleine omgekeerde synchrone generator op dezelfde as, met een meedraaiende diodebrug die gelijkstroom levert.
- **Lees na een inkortronde altijd de volledige diff.** Het script ziet geen verloren redenering, en het verslag van een worker vermeldt samengeperste zinnen niet.
- **Laat het script de getallen nakijken:** `uv run python <skill-map>/scripts/stijlcheck.py --compare <oud> <nieuw>`. Verklaar elk verloren getal, elke gewijzigde eenheid en elk verdwenen twijfelwoord, of zet het terug.
- **Mechanisme behouden, nevenonderwerpen schrappen:** zet bij het inkorten eerst de keten van oorzaak, mechanisme en gevolg vast. Schrap enkel herhaling, aankondigingen of een nevenonderwerp. De openingszin met het probleem blijft staan.
  - *Te lang:* Het is goed om te weten wat er bij belasting gebeurt. Als de belasting van de generator stijgt, dan neemt de ankerstroom toe. Door die hogere stroom wordt de spanningsval $I_a R_a$ over de ankerwikkeling groter, en dat heeft als gevolg dat de klemspanning lager wordt.
  - *Te kort:* Bij hogere belasting daalt de klemspanning.
  - *Goed:* Bij hogere belasting stijgt de ankerstroom, waardoor de spanningsval $I_a R_a$ groeit en de klemspanning daalt.
- **Twee passes bij moeilijke stof:** schrijf eerst de volledige redenering uit en schrap daarna pas. Pers in de tweede pass nooit twee oorzaak-gevolgstappen in één bijzin.
- **Korter maken is niet in bullets hakken:** mechanismen en argumenten blijven proza. Drie of meer losse eigenschappen zonder eigen *omdat*/*dus* zet je wel in bullets, net als keuzeredenen, voor- en nadelen en teststappen (`SKILL.md`, sectie 2).

## Toevoegen en afstemmen
- **Vraagt Ruben enkel in te korten, voeg dan niets toe.**
- **Bij herschrijven of verbeteren** mag ontbrekende uitleg die het begrip helpt (een schakel, symbooldefinitie, rekenstap of figuur) erbij als ze uit de bronnen komt. Meld in één regel onder de tekst wat je toevoegde. Vindt geen bron het, schrijf dan `TODO`.
- **Voorbeelden en examenvragen:** zie `SKILL.md` sectie 3, punt 7.
- **Behoud Rubens stem en rake analogieën:** persoonlijke notes, links, meningen, zinnen die al werken en sprekende beelden van de docent blijven staan. Strijk ze niet glad tot standaardproza. Afkortingen en Engelse vaktermen blijven zoals in de bron. Zet dat ook in elke prompt voor een worker.
