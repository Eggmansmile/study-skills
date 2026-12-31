# Condenseren en herschrijven

Laad dit bestand bij "herschrijf", "maak korter", "condenseer" of "verbeter mijn notes". Bij een conflict gaan ze voor op `SKILL.md`.

## Eerst een oordeel
Geef vóór je een sectie of alinea herschrijft in één regel in de chat het oordeel, met de labels uit `full-summary.md` sectie 2:
- **KEEP:** de uitleg klopt en is te volgen. Zeg dat en verander niets, ook al vroeg Ruben om te herschrijven.
- **TRIM:** ze klopt, maar kan korter. Schrap enkel en voeg niets toe.
- **PATCH** of **REWRITE:** noem in die regel het concrete gat (fout, ontbrekende schakel of verkeerde volgorde). Zonder concreet gat is het KEEP of TRIM.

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
- **Maximum vs. richtlengte:** bij een maximum ("max. 180 woorden") mik je op 70 % van die grens. Bij een richtlengte ("ongeveer 150 woorden", "ongeveer de helft") mik je op die lengte zelf. Tot 10 % boven een richtlengte mag, boven een maximum niet.
- **Schrap eerst volledige zinnen, bijzinnen en bullets**: aankondigingen, herhaling, een kop die de eerste zin herhaalt, bijzaken. Laat de zinnen die blijven letterlijk staan, tenzij ze niet meer aansluiten of zelf omslachtig zijn. Schrap nooit bindwoorden, een tussenstap of de openingszin met het probleem. Tel na met `scripts/stijlcheck.py`.
- **Een richtlengte is ook een ondergrens.** Zit je er duidelijk onder, controleer dan elke alinea op een verloren stap.
- **"Te kort" of "te lang" geldt enkel voor de secties die Ruben bedoelt.** Noteer welke dat zijn. Vul je aan, schrap dan elders in dat hoofdstuk evenveel, en meld de groei als dat niet lukt.
- **Een herschreven sectie wordt korter of blijft even lang.** Korter zonder verlies van een schakel is winst. Komt er een ontbrekende reden bij, dan gaat iets minder nuttigs in dezelfde sectie weg.
  - *Groeien mag* als de oude tekst slecht uitlegde en dat binnen de lengte niet te herstellen is: geen rode draad, een resultaat zonder reden, een samengeperste redenering of een fout. Zeg Ruben per gegroeide sectie in één zin wat er mis was. "Duidelijker" of "vollediger" is geen reden.
  - *Schrap eerst, vul dan pas aan.* Lijst vóór je schrijft op welke zinnen weg mogen: herhaling van een tabel, figuur of kader, aankondigingen en een begrip dat elders al uitgelegd is (verwijs dan), nooit bindwoorden of een schakel. Die woorden zijn je ruimte. Is er te weinig, vul dan minder gaten of noem de reden om te groeien. Pers niets samen om het passend te krijgen.
  - *Kies dan de gaten.* Noteer hoogstens drie plaatsen waar een student zonder de les vastloopt of een examenvraag niet kan beantwoorden. Elk gat krijgt één bijzin of één zin. Een extra detail uit het transcript is geen gat, want bij elk detail is wel een reden te bedenken.
  - *Niet elke sectie mag groeien.* Herschrijf je er meerdere, dan blijft het totaal ongeveer gelijk. Groeien de meeste, dan ligt het aan je schrijven of je keuze van secties: schrap opnieuw, of zoek ook secties die te lang zijn of elkaar herhalen.
  - *Vertrek van de oude tekst* als haar opbouw klopt (een REWRITE uit `full-summary.md` schrijf je wel nieuw), niet van een nieuwe versie die je daarna inkort: laat goede zinnen staan en vervang enkel wat fout, onduidelijk of zonder reden is. Laat een worker daarom geen nieuwe versie schrijven, maar een lijst "oude zin → nieuwe zin" leveren volgens `herschrijf-opdracht.md`. Vraag nooit enkel "verbeter" of "maak duidelijker", want dan voegt hij vooral toe. Jij kiest en plaatst.
- **Doe na het schrijven altijd een schrapronde:**
  1. Zet per sectie de oude en de nieuwe tekst in een eigen bestand en draai `scripts/stijlcheck.py --compare --sectie <map oud> <map nieuw>`. Bij elke `SECTIE GROEIDE` noem je de reden of schrap je. Werk met het exacte verschil uit het script ("nog 14 woorden te veel") en doe hoogstens twee rondes. Bewaar de beste versie, want verder bijschaven herhaalt vooral eerdere tekst.
  2. Is de sectie langer, noem dan voor elke extra zin de vraag die zonder hem open blijft (een ontbrekende oorzaak, definitie of voorwaarde). Heb je er geen, schrap hem.
  3. Leg de nieuwe zinnen naast de oude. Zei een oude zin hetzelfde korter en even duidelijk, zet dan de oude terug.
  4. Geef Ruben de woorden oud en nieuw per sectie en verdedig je eigen tekst niet.
  - *Vaak overbodig:* een zin die de volgende aankondigt, een gevolg dat uit de formule of figuur ernaast al blijkt, een kleurlegende die in de figuur staat, een tweede formulering van hetzelfde, een zin die de tekst in het formulekader herhaalt, en een tussenkop voor één alinea.
  - **Dezelfde gevallen niet twee keer aflopen.** Bespreek je nullast, generator en motor eerst voor de velden en dan voor de fasoren, geef dan de tweede keer enkel wat nieuw is, in twee of drie zinnen in plaats van een tweede lijst.
- **Condenseer je eigen nieuwe tekst van groot naar klein.** Dit geldt voor zinnen die jij schreef. Bestaande goede zinnen volgen de sectie hieronder.
  1. *Alinea:* noem het ene punt van de alinea. Een zin die dat punt niet draagt, gaat weg of naar zijn eigen plaats.
  2. *Dubbel met figuur of formule:* wat de lezer daar afleest (kleuren, assen, ligging van een oppervlak), herhaal je niet. Zeg enkel wat het betekent.
  3. *Zin:* zet de actie in het werkwoord en de dader in het onderwerp. Schrap aanloopjes en dubbele woorden.
  4. *Twee zinnen samen:* enkel als ze over hetzelfde onderwerp gaan en samen hoogstens één oorzaak-gevolgstap bevatten.
  - **Stop** zodra de volgende schrapping een bindwoord, een oorzaak, een voorwaarde of het naamwoord achter *die* of *dit* kost. Vanaf daar wint de tekst woorden en verliest de lezer tijd. Je mist dat zelf makkelijk omdat je de reden al kent, dus laat na de schrapronde een verse lezer zeggen waar hij een stap moet raden, en zet enkel de schakel terug die jij schrapte.
  - *Te lang (41 woorden):* In de figuur is geel de kromme vóór de storing, rood die tijdens de storing en blauw die erna. De oppervlakken stellen energie voor. $A_1$, tussen $P_m$ en de rode kromme, is de energie die de rotor opneemt terwijl hij versnelt.
  - *Te kort:* $A_1$ = opname, $A_2$ = afgifte.
  - *Goed:* De oppervlakken stellen energie voor: $A_1$ neemt de rotor op terwijl hij versnelt, $A_2$ kan hij afgeven terwijl hij remt.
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
- **Namen bij symbolen blijven.** "De koperweerstand $R_1$ en de lekreactantie $X_1$" wordt nooit "$R_1$ en $X_1$", ook niet in een opsomming.
- **Reeksen blijven volledig:** loop bij stappen, gevallen en een begin-tot-eindverhaal na of het eerste, het laatste en het grensgeval er nog staan.
- **Voeg je toch twee zinnen samen, controleer dan of het werkwoord bij elk onderwerp klopt.**
  - *Fout:* Spanningen $E_R$ en $X_R$ schalen met $s f_s$. ($X_R$ is een reactantie.)
  - *Goed:* De rotorspanning $E_R$ en de rotorreactantie $X_R$ zijn evenredig met de slip $s$.
  - *Fout:* een *brushless exciter* op de as (omgekeerde synchrone generator met meedraaiende diodebrug, zonder borstels)
  - *Goed:* Dat is een kleine omgekeerde synchrone generator op dezelfde as, met een meedraaiende diodebrug die gelijkstroom levert.
- **Lees na een inkortronde altijd de volledige diff**, want het script ziet geen verloren redenering en een worker-verslag meldt samengeperste zinnen niet. Controleer getallen, eenheden, voorwaarden en twijfelwoorden met `stijlcheck.py --compare` (`SKILL.md`, Controle).
- **Mechanisme behouden, nevenonderwerpen schrappen:** zet bij het inkorten eerst de keten van oorzaak, mechanisme en gevolg vast. Schrap enkel herhaling, aankondigingen of een nevenonderwerp. Het voorbeeld hieronder herschrijft een zin en geldt dus enkel voor omslachtige tekst (notes, een ruwe versie). In een samenvatting schrap je volledige zinnen, zoals hierboven.
  - *Te lang:* Het is goed om te weten wat er bij belasting gebeurt. Als de belasting van de generator stijgt, dan neemt de ankerstroom toe. Door die hogere stroom wordt de spanningsval $I_a R_a$ over de ankerwikkeling groter, en dat heeft als gevolg dat de klemspanning lager wordt.
  - *Te kort:* Bij hogere belasting daalt de klemspanning.
  - *Goed:* Bij hogere belasting stijgt de ankerstroom, waardoor de spanningsval $I_a R_a$ groeit en de klemspanning daalt.
- **Twee passes bij moeilijke stof:** schrijf eerst de volledige redenering uit en schrap daarna pas. Pers in de tweede pass nooit twee oorzaak-gevolgstappen in één bijzin.
- **Korter maken is niet in bullets hakken:** mechanismen en argumenten blijven proza. Drie of meer losse eigenschappen zonder eigen *omdat*/*dus* zet je wel in bullets, net als keuzeredenen, voor- en nadelen en teststappen (`SKILL.md`, Proza, lijst of tabel).

## Toevoegen en afstemmen
- **Vraagt Ruben enkel in te korten, voeg dan niets toe.**
- **Bij herschrijven of verbeteren** mag ontbrekende uitleg die het begrip helpt (een schakel, symbooldefinitie, rekenstap of figuur) erbij als ze uit de bronnen komt. Meld in één regel onder de tekst wat je toevoegde. Vindt geen bron het, schrijf dan `TODO`.
- **Voorbeelden en examenvragen:** zie `formules.md`.
- **Behoud Rubens stem (`SKILL.md`, Zinnen):** laat persoonlijke notes, links, meningen, goed werkende zinnen, analogieën van de docent en Engelse vaktermen en afkortingen uit de bron staan. Zet dat ook in elke prompt voor een worker.
