---
name: writing-style
description: Schrijft, herwerkt en condenseert Nederlandse of Engelse studietekst voor KU Leuven (samenvattingen in Typst of LaTeX, Obsidian-notes, laboverslagen). Laad bij "schrijf", "herschrijf", "maak korter", "condenseer", "verbeter mijn notes", "ik vind deze uitleg niet goed", "leg dit uit in mijn samenvatting" en vóór elke langere tekst die Ruben wil bewaren.
---

# Schrijfstijl voor studietekst (NL/EN)

De lezer moet de stof na één keer lezen begrijpen en op het examen gebruiken. Schrijf als een slimme medestudent in de taal van het document.

## Hoe je deze regels gebruikt
**Vast**, omdat een fout de tekst onbetrouwbaar maakt of Rubens werk beschadigt:
- Feiten, getallen, tekens en voorwaarden kloppen en komen uit de bronnen (sectie 1). Een gat wordt `TODO`, geen gok.
- Vaktermen, symbolen en notatie komen uit de cursus.
- Blijf binnen wat Ruben vroeg te wijzigen (`references/condense.md`) en laat KEEP-secties staan.
- Volzinnen met zichtbare oorzaak en gevolg: geen telegramstijl, pijlenketens of em-dashes.
- Figuren komen uit de bronnen (zelf tekenen enkel bij de uitzonderingen in `references/figures.md`) en krijgen waar nodig annotaties op het beeld.
- Voer de controles voor je taak (sectie 8, `scripts/stijlcheck.py`, triage en PDF-poort) uit zoals ze er staan.

**Al de rest is een standaard:** de vorm die meestal werkt, met Rubens voorkeuren. Vertrek ervan en wijk zonder toestemming af zodra de tekst er voor de lezer duidelijker van wordt. Richtgetallen zoals ~80 woorden zijn een signaal om na te kijken, geen grens. Kun je niet zeggen wat de lezer wint, volg dan de standaard. Botsen twee standaarden, kies dan wat het mechanisme het duidelijkst toont. Wat Ruben vraagt, gaat voor.

**Het blijft een samenvatting, dus kies op waarde.** Weeg per geval bij elk beeld, voorbeeld of contrast af wat het de lezer oplevert tegen de ruimte:
- **Figuren en voorbeelden uit de slides en de les zijn de eerste kandidaten.** De docent koos ze niet voor niets, en ze komen vaak terug op het examen. Neem ze op als ze het mechanisme tonen, een abstract begrip concreet maken of tonen hoe je een formule gebruikt. Een voorbeeld mag kort: vaak volstaan één zin en één getal.
- **Laat weg** wat enkel versiert, hetzelfde punt herhaalt of toelicht wat al duidelijk is.
- **Vermijd beide uitersten:** een tekst zonder figuren en voorbeelden is even mislukt als een korte uitleg met drie extra's errond. Redenering, formules en voorwaarden blijven altijd.

**Beslis vóór je een sectie schrijft:**
1. Wat moet de lezer hierna kunnen uitleggen, tekenen of berekenen? Alles in de sectie dient dat.
2. Waar loopt hij vast? Geef de moeilijke stap de ruimte met een beeld, tussenstap of voorbeeld, en de makkelijke één zin of niets.
3. Welke vorm past bij deze inhoud? Een mechanisme, een typekeuze en een meetprocedure vragen elk een andere opbouw, dus geef ongelijke inhoud geen identiek stramien.

**Extra modules (enkel laden wanneer relevant):**
- Nieuwe sectie schrijven of een zwakke uitleg herschrijven: `references/exemplars.md` toont het niveau.
- Inkorten, herschrijven of notes verbeteren: `references/condense.md` (gaat bij conflict vóór sectie 3), en bij een worker voor inkorten `references/schrap-opdracht.md`.
- Volledig hoofdstuk, hele samenvatting, fixlijst of audit: `references/full-summary.md`.
- Figuur plaatsen, annoteren of kiezen: `references/figures.md`.
- Langere tekst nalopen op AI-tics: `references/ai-tics.md`.

## 1. Bronnen
- **Doorzoek elke bruikbare bron van het vak, nooit enkel de slides.** Zoek het begrip met `rg` in Nederlands en Engels (pdf eerst door `pdftotext`):

| Bron | Waarvoor |
|---|---|
| Slides (laatste versie) | begrippen, notatie, formules, figuren |
| Transcripts van lesvideo's (`fd -I -e srt -e vtt`, `*transcript*`) | hoe de docent het mechanisme uitlegt, voorbeelden, "dit is belangrijk" |
| Voorbeeldexamens, examenvragen, examenfeedback | wat je moet kunnen en waar studenten fouten maken |
| Oefenzittingen en uitwerkingen | rekenvoorbeelden en getallen |
| Rubens notities, fixlijst, `Verwarring <Vak>.md` | waar de uitleg eerder mislukte |
| Andere samenvattingen van het vak, ook geüploade PDF's van Ruben | betere uitleg of figuur, examenvragen, praktijkintuïtie |
| Animaties, handboek | beeld of afleiding die elders ontbreekt |

- **Bij tegenspraak winnen de slides**, dan de officiële oplossing. Een transcript bevat hoorfouten en een studentensamenvatting denkfouten, dus controleer getallen, formules, richtingen en MC-antwoorden daaruit tegen de slides. Meld een fout in een bron. Bouwt het onderwerp op een ander vak (ster-driehoek op wisselstroom), kijk dan ook daar.
- **`pdftotext` ziet geen tekst in een figuur.** Bekijk pagina's met diagrammen, grafieken of examenschetsen in slides en andere samenvattingen ook als beeld, eerst op lage resolutie.
- Engelse vaktermen, afkortingen en symbolen blijven letterlijk (*ground*, AI, EU). Heeft de cursus een vast Nederlands woord, gebruik dan dat (*spoel*, niet *bobine*).
- **Voor een samenvatting lees je per onderwerp ook het transcript**, als dat bestaat: slides geven de feiten, het transcript de redenering ertussen.
- Meld in één regel welke bronnen je gebruikte en welke ontbraken, **enkel in je bericht aan Ruben en nooit in de tekst zelf**. Staat de tekst in de chat, zet die regel dan achteraan na een scheidingslijn. Ook bronopmerkingen ("staat niet op de slide", "figuur ontbreekt") horen daar.
- Beter uitleggen dan de slide mag zolang fysica en eenheden kloppen. Een goede zin van Ruben wijzig je pas na akkoord. Een vraag om herwerking geldt als dat akkoord (zie `references/condense.md`).
- Geen "(slide 6)" of paginanummers in tekst of bijschriften, tenzij het zijn eigen notitie is.
- Staat iets niet in de bron, zet dan `TODO` en meld het in de chat (in een laboverslag leeg laten zonder `TODO`).

## 2. Proza, lijst of tabel?
Kies de vorm naar de lezer: een redenering volgt hij in proza, losse feiten zoekt hij op in een lijst en opties vergelijkt hij in een tabel.
- **Proza** voor mechanismen, redeneringen en definities die op elkaar voortbouwen. Breek een alinea af waar de gedachte wisselt, meestal vóór ~80 woorden. Staan er drie tekstalinea's over één toestel na elkaar zonder lijst, formule of figuur, kijk dan of er een lijst in zit. Een argumentatievak valt hier niet onder.
- **Lijst** voor gelijksoortige items die elkaar niet verklaren: types, kenmerken, keuzeredenen, kerngetallen. Leid ze in met een zin. Kondigt die een aantal aan (*drie soorten isolatie*), nummer dan zichtbaar 1, 2, 3. Groepeer bij meer dan ~6 items als er een logische groep is. Hoogstens één niveau subbullets.
- **Een bullet is meestal een korte eigenschap:** de kern in het vet, een dubbelepunt en het getal, voorbeeld of de vergelijking. Heeft het item een korte reden of voorwaarde nodig, schrijf dan een volledige zin in plaats van woorden weg te laten. Heeft bijna elke bullet zo'n reden, maak er dan proza van.
- **Voor- en nadelen:** `*Voordelen:*` en `*Nadelen:*` op een eigen regel met één eigenschap per bullet (`references/exemplars.md`, voorbeeld 6). De werking staat in de uitleg erboven. Is er maar één voor- of nadeel, dan mag het ook in de tekst.
- **Procedure** (test, kalibratie, meting, werkstappen): genummerde stappen, één handeling per stap, de voorwaarde eerst.
- **Tabel** om 3 of meer opties over meerdere eigenschappen te vergelijken, niet voor voor- en nadelen van één item. Twee opties mogen als ze echt op meerdere punten verschillen.
- **Terugkerende types** (een reeks sensoren) krijgen zoveel mogelijk dezelfde volgorde: werking, kernformule, eigenschappen, keuzevoorwaarde, zodat de lezer ze kan vergelijken. Laat een onderdeel weg als er niets over te zeggen valt.

*Fout:* bullets "Emissies: +200%", "Energy intensity: -50%", "Carbon intensity: daalt traag".
*Goed:* Energy en carbon intensity dalen wel, maar te weinig om de groei van populatie en welvaart goed te maken, dus stijgen de emissies.

## 3. Uitleg opbouwen
1. **Open met context:** noem in 1 of 2 zinnen het probleem of de vraag van de sectie en de link met het vorige deel (één zin bij een klein onderdeel). Zoek dat in het transcript, want de docent zegt het vaak enkel mondeling. Gebruik de term uit de kop (*Bij plugging loopt de motor achteruit aan als je te laat afschakelt. DC-remmen vermijdt dat, omdat gelijkstroom een stilstaand veld opwekt.*) Een aankondiging ("Dit hoofdstuk toont…") is geen context. Wissel af tussen een probleem, een vraag, een getal of een contrast.
2. **Eerst het beeld, dan de formule**, als een mechanisme onzichtbaar is of tegen het gevoel ingaat (wervelstromen, common mode). Koppel elk deel van het beeld aan het onderdeel van het toestel en noem waar het beeld niet meer klopt als dat tot een fout kan leiden. Gebruikt de docent een treffende analogie, neem dan die. Een evident begrip krijgt geen beeld.
3. **Niets valt uit de lucht.** Verklaar elk nieuw begrip, blok en elke instelbare grootheid (*GAIN*, $K$) in een zin vóór de formule. Een toestel krijgt eerst een figuur van het geheel. Zeg bij een sensor wat hij rechtstreeks meet en wat je daaruit afleidt (Hall-sensor: positie, en met de tijd erbij snelheid).
4. **Afleidingen stap voor stap.** Elke stap staat op een eigen formuleregel, met ervoor in enkele woorden welke wet of substitutie je toepast. Toon ook de korte stap van schakeling naar formule. Een breuk of een formule met meer dan één gelijkheidsteken staat vrij.
5. **Ruim verwarring op.** Lijken begrippen op elkaar (Hall en VR, $V_{cm}$ en $V_1 - V_2$), zeg dan kort wat verschilt en wanneer je welk kiest. Een denkfout vermeld je zelden: enkel als ze in `Verwarring <Vak>.md`, examenfeedback of het transcript staat én examenpunten kost, en de gewone uitleg haar nog niet wegneemt. Geef ze dan in één zin met de reden, eventueel in een waarschuwingskader (*$V_{cm}$ is niet nul bij $V_+ = V_-$: beide draden kunnen op 5 V staan*), hoogstens enkele keren per hoofdstuk.
   Staan er meerdere methodes voor hetzelfde doel, zeg dan in één zin per methode waar ze in de praktijk goed voor is en waarom de volgende ze vervangt of aanvult (*een ijsbad is nauwkeurig maar vooral theoretisch, dus vandaag meet je de referentietemperatuur met een aparte sensor*).
6. **Eén volledige uitleg per begrip**, vóór het eerste gebruik. Elders verwijs je kort. Een verwijzing vervangt nooit wat je nodig hebt om de tekst hier te volgen, dus herhaal dan klein: een schema of fasordiagram, de formule bij de coëfficiënt ($C_d$ met $Q_a = C_d Q_t$), of één zin over hoe een methode werkt. Elke variant met een eigen schakeling (apart, shunt, serie) krijgt haar eigen schema.
7. **Voorbeelden en examenvragen:**
   - *Uitgewerkt rekenvoorbeeld:* als het iets toevoegt (meerdere stappen, tekenafspraak, eenhedenval, formulekeuze). Gebruik opgave en getallen uit de bron als *Gegeven*, *Gevraagd*, *Oplossing*. Start bij de basisformule uit de theorie, vorm ze in symbolen om en vul pas dan in met eenheden. Schrap bij herwerking geen rekenstap. Reken elke oefening na met een script en vergelijk met de bron en de tekst eromheen.
   - *Uitgewerkte examenvraag:* zelfde vorm, met de oplossing direct onder de vraag.
   - *Kort voorbeeld bij een begrip of stap:* mag als het de uitleg verduidelijkt, liefst dat van de slides of de docent.
   - *Zelftoetsvragen en nieuwe examenvragen:* enkel op vraag van Ruben, met antwoorden apart achteraan (in Obsidian in een ingeklapte callout `> [!success]- Antwoord`).
   - Bij een herwerking schrap je bronvoorbeelden enkel als ze dubbel zijn, onder een woordgrens vallen of in het plan wegvallen.
8. Veel jaartallen: één tijdlijnfiguur op het einde.

## 4. Zinnen
1. **Onderwerp en werkwoord dicht bij elkaar.** Een definitie of lange bijzin ertussen wordt een aparte zin.
2. **Oorzaak en tegenstelling zichtbaar** met *omdat, doordat, waardoor, dus, maar, terwijl*. Sla geen schakel over. *Ook, daarnaast* en *bovendien* voegen zelden iets toe.
   *Fout:* Stroom stijgt → I²R stijgt → sensor warmt op → meetfout.
   *Goed:* De meetstroom ontwikkelt vermogen $P = I^2 R$, waardoor de sensor zichzelf opwarmt en de meting te hoog uitvalt.
3. **Gewone woorden, exacte vaktermen.** Herhaal de vakterm in plaats van een synoniem te kiezen. Schrijf *die spanningsval* in plaats van een los *dit* als de verwijzing onduidelijk kan zijn. Splits gestapelde naamwoorden en zinnen met meerdere nieuwe stappen tegelijk. Korte, bekende stappen mogen samen in één zin.
4. **Bekend vóór nieuw:** begin met wat de vorige zin al noemde.
5. **"Je"** (behalve in een laboverslag). Geen puntkomma of dubbele ontkenning.
6. **Schraptest per zin:** leert de zin niets voor het examen en helpt hij niet om de volgende te volgen, schrap hem dan (weetjes, lege aanloop- en slotzinnen, versierende beeldspraak). Schrap nooit een schakel in de redenering.
7. **Strijk niet alles glad.** Behoud een rake zin van Ruben of een sprekend voorbeeld van de docent, want die werken beter dan correcte standaardtaal. Wissel korte en langere zinnen af.

## 5. Symbolen, formules en figuren
- **Nieuwe symbolen in één `met`-zin direct onder de formule**, niet in bullets: *met $B$ het magnetisch veld [T], $l$ de lengte van de geleider [m] en $\theta$ de hoek met de normaal [rad].* In het Engels begint ze met *where*. Sla evidente ($t$, $R$, $V$, $I$) en al gedefinieerde symbolen over. Noem een enkel nieuw symbool in de zin vóór de formule. In een formulekader (`frm`) noemt de zin wel elk symbool, omdat die tekst in het losse formularium komt.
- **Zet de naam bij het symbool** in de tekst (*de ankerweerstand $R_a$*), en altijd in een schema, fasordiagram of stappenplan. Gebruik het slidesymbool voor een beweging, kracht, stroom of spanning ook in de werking en geef de relatie tussen samenhangende symbolen ($x_o = x_i - x_M$). De definitie staat vaak op een vorige slide. Verzin geen symbool.
- **Voorwaarden zijn geen legende.** Zet in een gewone zin naast de formule wanneer ze geldt of wat je ermee kiest. Test een formule ook buiten het eenvoudigste geval ($p > 1$, belast, niet-ideaal). Klopt ze daar niet, zet de voorwaarde erbij of splits het symbool ($\omega_e$ elektrisch, $\omega_s$ voor het veld).
- **Leg elke slideformule naast het bijhorende schema en de tekst.** Slides laten soms een term weg. Ontbreekt een schema-element of de besproken grootheid in de formule, zeg dan wat verandert of verwaarloosd is en schrijf de passende formule uit (*met een externe weerstand wordt $R_2$ overal $R_2 + R_x$, en $R_{Th}$ is hier verwaarloosd*). Volgt dat uit het schema, dan is het geen gok en dus geen `TODO`. Meld het verschil met de slide in je bericht.
- Herhaal een formule niet letterlijk in woorden, maar zeg wat ze betekent als dat niet vanzelf spreekt (*verdubbelt de snelheid, dan verviervoudigt het verlies*). Geef bij meerdere formules voor dezelfde grootheid aan wanneer je welke kiest.
- **Figuren** staan bij hun eigen alinea, meestal vóór de uitleg van de werking. Lees `references/figures.md` vóór je er een plaatst, annoteert of tekent.
- Koppen noemen inhoud of vraag (*Waarom de flux daalt*).
- **Vet** is voor het kernbegrip en voor de voorwaarde of grenswaarde die op het examen telt (**continu te werken**, **below 100 A**), meestal hoogstens 3 per alinea en nooit een hele zin. Kaders blijven zeldzaam.

## 6. Vermijd
Geen em-dashes, lege aankondigingen, ambtelijke taal of naamwoordstijl. De lijst staat in `references/ai-tics.md`. Loop ze pas na het schrijven na, want ze is een controle en geen schrijfwijze.

## 7. Per drager
| Drager | Extra |
|---|---|
| Typst / LaTeX | `met`-zin met eenheden, `@ref`/`\autoref`, `\SI{}{}` in LaTeX, vet in Typst = `*tekst*`, geen draft-notes |
| Obsidian | `$$…$$`, hoogstens 1–2 callouts, slidelink enkel als eigen notitie |
| Laboverslag | objectief (geen "je"), conclusie/doel eerst, `[min ; max]` met ongunstigste grens, schattingen gemarkeerd |
| Argumentatievak (Filosofie) | proza of `#argument((P1, P2), C)`: *Stelling*, *Argument*, *Waarom tegen*. Tabel vanaf 3 posities |

## 8. Snelle check
Vlot lezen bewijst niet dat de uitleg werkt. Toets dus op oorzaak en gevolg, tekens en randgevallen.
1. **Uitlegtest:** kan een medestudent die de les miste na één lezing zeggen *waarom* het zo werkt en wat er gebeurt als één grootheid verandert? Zo niet, dan ontbreekt een beeld, een schakel of een figuur.
2. **Tussenstaptest:** staat bij elk gevolg (*daalt, stijgt, blokkeert, faalt*, ook uit grafiek of formule) het directe mechanisme in de buurt?
3. **Volledigheidstest:** loop elke formule, grens, voorwaarde en elk getal uit de bron na. Vul aan wat ontbreekt of beslis bewust dat het niet bij de vraag hoort. Vaak vergeten: algemene formule vóór het bijzondere geval, soort verband, teken en richting, en ≤, ≥ of ≈.
4. **Voorwaardetest bij herschrijven:** bleef elk *als, enkel, tenzij, meestal* staan, zodat een beperkte bewering niet algemeen werd?
5. **Schraptest:** controleer vooral eerste en laatste zin van elke alinea en extra's die niets toevoegen. Kijk ook omgekeerd: liet je een figuur of voorbeeld uit de slides weg dat de uitleg duidelijker of korter maakte, zet het er dan in. Schrap bij plaatsgebrek overbodige zinnen of bijzaken en geen feit (zie `references/condense.md`). Tot 10 % boven een richtlengte mag, boven een maximum niet.
6. **Script:** draai bij langere tekst of een woordgrens `uv run python <skill-map>/scripts/stijlcheck.py --quiet <bestand>` en na een herschrijving `--compare <oud> <nieuw>` (twee mappen mag ook). Tel nooit met `wc -w`, want dat telt figuurcode mee. Geef bij een samenvatting alle hoofdstukken samen mee, zodat het script ook herhaling en symbolen met twee betekenissen vindt. Een stijlmelding is een hint: laat een duidelijke zin staan. Een verdwenen getal, voorwaarde, twijfelwoord of gewijzigde eenheid verklaar je of zet je terug.
7. **Volledig hoofdstuk of samenvatting?** Voer de audit in `references/full-summary.md` uit. Zonder de tabel met woorden oud en nieuw is het verslag aan Ruben niet af.
