---
name: writing-style
description: Schrijft, herwerkt en condenseert Nederlandse of Engelse studietekst voor KU Leuven (samenvattingen in Typst of LaTeX, Obsidian-notes, laboverslagen). Laad bij "schrijf", "herschrijf", "maak korter", "condenseer", "verbeter mijn notes", "ik vind deze uitleg niet goed", "leg dit uit in mijn samenvatting" en vóór elke langere tekst die Ruben wil bewaren.
---

# Schrijfstijl voor studietekst (NL/EN)

De lezer moet de stof na één keer lezen begrijpen en op het examen kunnen gebruiken. Schrijf als een slimme medestudent die ze uitlegt, in de taal van het document.

**Extra modules (enkel laden wanneer relevant):**
- Nieuwe sectie schrijven of een zwakke uitleg herschrijven: lees eerst `references/exemplars.md` en volg die vorm.
- Inkorten, herschrijven of notes verbeteren: lees `references/condense.md` (gaat bij conflict vóór sectie 3; sectie 5 blijft gelden).
- Volledig hoofdstuk, hele samenvatting, fixlijst of audit: lees `references/full-summary.md`.
- Langere tekst nalopen op AI-tics: lees `references/ai-tics.md`.

## 1. Bronnen
- **Doorzoek elke bruikbare bron van het vak, nooit enkel de slides.** Zoek het begrip met `rg` in het Nederlands en het Engels (pdf eerst door `pdftotext`):

| Bron | Waarvoor |
|---|---|
| Slides (laatste versie) | begrippen, notatie, formules, figuren |
| Transcripts van lesvideo's (`fd -I -e srt -e vtt`, `*transcript*`) | hoe de docent het mechanisme uitlegt, voorbeelden, "dit is belangrijk" |
| Voorbeeldexamens, examenvragen, examenfeedback | wat je moet kunnen en waar studenten fouten maken |
| Oefenzittingen en uitwerkingen | rekenvoorbeelden en getallen |
| Rubens notities, fixlijst, `Verwarring <Vak>.md` | waar de uitleg eerder mislukte |
| Andere samenvattingen van het vak | een betere uitleg of figuur |
| Animaties, handboek | een beeld of afleiding die elders ontbreekt |

- **Bij tegenspraak winnen de slides**, dan de officiële oplossing. Een transcript bevat hoorfouten en een studentensamenvatting denkfouten, dus controleer getallen, namen en formules daaruit tegen de slides. Meld een fout in een bron. Bouwt het onderwerp op een ander vak (ster-driehoek op wisselstroom), haal uitleg en figuren dan ook daar. Anders kijk je pas bij andere vakken als niets het uitlegt.
- Engelse vaktermen, afkortingen en symbolen blijven letterlijk (*ground*, AI, EU). Heeft de cursus een vast Nederlands woord, gebruik dan dat (*spoel*, niet *bobine*).
- **Bij het schrijven of herschrijven van een samenvatting lees je per onderwerp ook het transcript**, als er een bestaat. De slides geven de feiten, het transcript geeft de redenering ertussen.
- Meld in de chat in één regel welke bronnen je gebruikte en welke ontbraken.
- Beter uitleggen dan de slide mag zolang fysica en eenheden kloppen. Een goede zin van Ruben wijzig je pas na akkoord; vraagt hij een herwerking, dan is dat het akkoord (zie `condense.md`).
- Geen "(slide 6)" of paginanummers in tekst of bijschriften, tenzij het zijn eigen notitie is.
- Staat iets niet in de bron, zet dan `TODO` en meld het in de chat (in een laboverslag leeg laten zonder `TODO`). Vul een gat nooit zelf op.

## 2. Proza, lijst of tabel?
Lopende tekst is de standaard voor redeneringen, mechanismen en definities die op elkaar voortbouwen. Breek een alinea wel op rond **~80 woorden** en gebruik voor herhalende types/sensoren een vast kort stramien (werking → kernformule → eigenschappen → keuzevoorwaarde), zodat de tekst scanbaar blijft.
- **Lijst:** alleen voor gelijksoortige items (types, kenmerken, stappen) waarvan geen enkel item een ander verklaart. Een inleidende zin zegt wat ze opsomt. Kondigt die een aantal aan (*drie soorten isolatie*), nummer dan 1, 2, 3 en maak die nummers zichtbaar in de kop of vette kern. Hoogstens 6 items (behalve werkstappen) en één niveau subbullets.
- **Een bullet is een korte eigenschap, geen lopende tekst.** Zet de eigenschap vooraan in het vet, dan een dubbelepunt en dan enkel het getal, het voorbeeld of de vergelijking, samen hoogstens ~12 woorden en zonder volledige zin. `*Voordelen:*` en `*Nadelen:*` staan elk op een eigen regel, met één eigenschap per bullet eronder, ook als er maar één is. De reden achter een voordeel staat in de uitleg erboven. Genummerde stappen blijven korte zinnen.
  *Fout:* `- *Voordelen:* een groter werkbereik (de GEOfba200 haalt bijvoorbeeld >155 dB dynamisch bereik) en makkelijk te testen, wat essentieel is voor airbags.`
  *Goed:*
  ```typst
  *Voordelen:*
  - *Groot werkbereik:* >155 dB dynamisch bereik (GEOfba200)
  - *Makkelijk te testen:* zelftest bij het opstarten, bv. airbag

  *Nadelen:*
  - *Prijs 1.500 tot 5.000 euro:* deflection type kost enkele honderden euro
  ```
- **Eigenschappen:** drie of meer losse eigenschappen (*cheap, reliable, single-use*) zet je in bullets, ook als de bron ze in een zin heeft en ook bij inkorten. Zet er eerst gewone zinnen voor met wat het onderdeel is, hoe het werkt en hoe je het gebruikt. Heeft een eigenschap een *omdat* of *dus* nodig, dan staat die reden in die zinnen en enkel de eigenschap in de bullet. Twee tegengestelde gevallen op één figuur (stabiel en onstabiel werkingspunt) mogen elk één korte zin krijgen.
- **In een samenvatting wissel je proza en lijsten af.** De werking blijft proza (hoogstens ~5 zinnen). Wat hij daarna moet opzoeken of opsommen, zet je in een lijst: redenen om een type te kiezen, voordelen en nadelen, kerngetallen. Een test, kalibratie of meetprocedure krijgt genummerde stappen, één handeling per stap. Drie tekstalinea's na elkaar over één toestel, zonder lijst, formule of figuur ertussen, is een teken dat er een lijst in verstopt zit. Een argumentatievak valt hier niet onder.
- **Tabel:** enkel om 3 of meer opties over meerdere eigenschappen te vergelijken, nooit voor de voor- en nadelen van één enkel item (zoals één sensor).

*Fout:* bullets "Emissies: +200%", "Energy intensity: -50%", "Carbon intensity: daalt traag".
*Goed:* Energy en carbon intensity dalen wel, maar te weinig om de groei van populatie en welvaart goed te maken, dus stijgen de emissies.

## 3. Uitleg opbouwen
1. **Open met een feit of de kernvraag**, nooit met een aankondiging ("Dit hoofdstuk toont…").
2. **Eerst het beeld, dan de formule.** Kun je een mechanisme niet zien of gaat het tegen het gevoel in (wervelstromen, common mode, draaiveld), begin dan met één zin die het concreet maakt: een alledaags beeld of een klein getallenvoorbeeld. Koppel elk deel van het beeld aan een deel van het toestel. Daarna komen de onderdelen, het gedrag en waarom, en pas dan de formule. Een evident begrip krijgt geen beeld.
3. **Niets valt uit de lucht.** Elk nieuw begrip, blok en elke instelbare grootheid (*GAIN*, $K$) krijgt vóór de formule een zin die zegt wat het is. De `met`-zin eronder vat enkel symbolen en eenheden samen (sectie 5). Een toestel krijgt eerst een figuur van het geheel, en bij een sensor zeg je wat hij rechtstreeks meet en wat je daaruit afleidt (Hall-sensor: positie, en met de tijd erbij snelheid).
4. **Afleidingen stap voor stap.** Elke stap staat op een eigen formuleregel, met in enkele woorden ervoor welke wet of substitutie je toepast. Pers een afleiding nooit in lopende tekst. Toon ook de korte stap van schakeling naar formule (de spanningsdeler zelf, met de weerstanden uit het schema ingevuld). Een breuk of een formule met meer dan één gelijkheidsteken staat altijd vrij.
5. **Onderscheid verwarbare begrippen.** Lijken twee of meer begrippen op elkaar (Hall en VR, $V_{cm}$ en $V_1 - V_2$, ster en driehoek), zet er dan 1 tot 3 zinnen bij over wat er verschilt en wanneer je welk kiest. Doe dit enkel bij echte verwarring, niet als vast blok per sectie.
   Staan er twee of meer methodes voor hetzelfde doel, zeg dan bij elke waar ze in de praktijk goed voor is en waarom de volgende ze vervangt of aanvult (*een ijsbad is nauwkeurig maar vooral theoretisch; vandaag meet je de referentietemperatuur met een aparte sensor en compenseer je ze, want dat is veel goedkoper*). De docent zegt dat vaak enkel mondeling, dus zoek het in het transcript.
6. **Eén volledige uitleg per begrip**, vóór het eerste gebruik; elders verwijs je kort. **Een verwijzing vervangt nooit iets wat je nodig hebt om de tekst hier te volgen.** Herhaal op de plek zelf dus klein: een schema, equivalente kring of fasordiagram (ook als je het op het examen moet tekenen), de formule waarin een besproken coëfficiënt staat ($C_d$ met $Q_a = C_d Q_t$), en één zin over hoe een genoemde methode werkt. Elke variant met een eigen schakeling (apart, shunt, serie) krijgt haar eigen schema.
7. **Voorbeelden en examenvragen (één centrale regel):**
   - *Uitgewerkt rekenvoorbeeld:* enkel als het iets toevoegt (meerdere stappen, tekenafspraak, eenhedenval of keuze tussen formules). Gebruik opgave en getallen uit de bron in vaste volgorde *Gegeven* (symbolen met eenheden), *Gevraagd*, *Oplossing* (eerst in symbolen, dan ingevuld met eenheden, elke tussenstap op een eigen regel). Schrap bij herwerking nooit een rekenstap.
   - *Uitgewerkte examenvraag:* zelfde vorm, met de oplossing **direct onder de vraag**.
   - *Zelftoetsvragen, korte voorbeelden bij een definitie en nieuwe examenvragen:* enkel op vraag van Ruben. Die antwoorden staan apart achteraan (in Obsidian in een ingeklapte callout `> [!success]- Antwoord`), zodat hij eerst zelf kan ophalen.
   - Voorbeelden uit de bron blijven staan tenzij er een woordgrens is of het plan ze als laag rendement schrapt.
8. Veel jaartallen: één tijdlijnfiguur op het einde.

## 4. Zinnen
1. **Onderwerp en werkwoord dicht bij elkaar.** Een definitie of bijzin ertussen wordt een aparte zin.
2. **Oorzaak en tegenstelling zichtbaar** met *omdat, doordat, waardoor, dus, maar, terwijl*. Sla geen schakel over en gebruik geen pijlenketens. Schrap *ook, daarnaast, bovendien* waar het kan.
   *Fout:* Stroom stijgt → I²R stijgt → sensor warmt op → meetfout.
   *Goed:* De meetstroom ontwikkelt vermogen $P = I^2 R$, waardoor de sensor zichzelf opwarmt en de meting te hoog uitvalt.
3. **Gewone woorden, exacte vaktermen.** Herhaal de term in plaats van te variëren. Geen los *dit, dat* of *deze* vooraan een zin (*die spanningsval*). Hoogstens één nieuwe logische stap per zin en max. 3 gestapelde naamwoorden.
4. **Bekend vóór nieuw:** begin met wat de vorige zin al noemde.
5. **"Je"** (behalve in een laboverslag). Geen puntkomma of dubbele ontkenning.
6. **Schraptest per zin:** leert de zin geen feit, reden, definitie of voorbeeld voor het examen, schrap hem (weetjes, aanloop-/slotzinnen, grapjes, versierende beeldspraak; één functionele analogie per begrip mag). Schrap nooit een schakel in de redenering.

## 5. Symbolen, formules en figuren
- **Symbolen in één `met`-zin direct onder de formule**, nooit in bullets: *met $B$ het magnetisch veld [T], $l$ de lengte van de geleider [m] en $\theta$ de hoek met de normaal [rad].* In Engelse tekst begint ze met *where*. Neem enkel nieuwe of verraderlijke symbolen op en sla evidente ($t$, $R$, $V$, $I$) en al gedefinieerde over. Is er maar één nieuw symbool, noem het dan in de zin vóór de formule.
- **Benoem grootheden met hun symbool uit de bron.** Heeft de slide een symbool voor een beweging, verplaatsing, kracht, stroom of spanning, zet het dan bij de eerste vermelding achter de naam (*de relatieve verplaatsing $x_o$*) en gebruik het daarna in de werking. Hangen er twee samen, geef dan de relatie ($x_o = x_i - x_M$). Kijk ook op de slides ervoor, want daar staat de definitie vaak. Zet bij een bewegend deel het symbool met richting op de figuur. Verzin geen symbool dat de bron niet heeft.
- **Formulekader (`frm`):** daar noemt de `met`-zin wél elk symbool, omdat dezelfde tekst in het losse formularium komt.
- **Voorwaarden zijn geen legende.** Wanneer een formule geldt of wat je ermee kiest, staat in een gewone zin naast de formule, niet verstopt in de `met`-zin.
- Formules staan vrij en worden niet in woorden herhaald. Noem een symbool in proza met zijn naam ("de ankerweerstand $R_a$"). Zeg bij meerdere formules voor dezelfde grootheid in één bijzin wanneer je welke kiest, volgens de bron.
- **Figuur eerst, dan tekst.** Zet elke figuur bij haar eigen alinea of bullet, nooit gestapeld onderaan een sectie. De tekst zegt wat het beeld niet zelf toont en hoe het werkt. Een figuur zonder uitleg van de werking mag er niet in.
- **Naast of onder de tekst: de leesbaarheid beslist.** Een klein, eenvoudig beeld (één kromme, één symbool, weinig labels) mag naast de tekst. Een schakeling, een brede figuur of een beeld met veel labels komt op eigen regel, over de breedte die het nodig heeft. Wordt een label naast de tekst te klein, zet de figuur dan eronder.
- **Annoteer op de figuur zelf. Een kale crop uit een slide is niet af,** ook niet als de slide al namen bij de onderdelen zet. Zet er 1 tot 5 korte labels met pijl op die tonen wat er op die plek gebeurt of waarom ze telt ("vallen weg als T₃ = T₄", "hier meten: dB/dt = 0", "schakelaar open: spanning blijft staan"), plus de grenzen en zones die tellen (stabiel/onstabiel, blinde zone, waar $V_{cm}$ staat). Herhaal geen naam die er al staat en geen label in de tekst. Laat labels enkel weg als de figuur haar punt al zelf in woorden toont. **Kijk elk label na op de render:** raakt de pijl het juiste deel, klopt de tekst met de uitleg, en blijven symbolen en aansluitingen leesbaar? Een spanning staat tussen twee punten, dus duid beide aan en niet één klem. Is er geen plaats, gebruik dan nummers. Bij buiging en kracht teken je ook de vervorming, met trek en druk.
- **Richtingen moeten kloppen.** Gebruik per vak één handregel of tekenafspraak, die van de docent, en controleer elke pijl voor $B$, $I$, $F$ en draaizin tegen formule en slide. Wijkt een figuur uit een andere bron af, gebruik ze dan niet.
- **Keuze van de figuur:** een scherpe crop uit de slides, zonder pen- of markeerstrepen, (`slidefig`, labels met `slideannot`) gaat voor, dan de oefenzittingen. Is die onleesbaar, fout of legt ze het punt niet uit, teken ze dan zelf met `figures-and-plots`. Een verband dat je in één blik ziet (een trapje van 1 LSB, een resonantiepiek) krijgt een klein grafiekje bij de formule. Op de pagina moet elk label leesbaar zijn zonder te zoomen.
- Koppen noemen inhoud of vraag (*Waarom de flux daalt*).
- **Vet:** het kernbegrip van de alinea en de voorwaarde of grenswaarde die op het examen telt (**nominale waarde**, **continu te werken**, **below 100 A**), samen hoogstens 3 per alinea en nooit een hele zin. Kaders blijven zeldzaam, zodat ze blijven opvallen.

## 6. Vermijd
Geen em-dashes, geen aankondigingen, geen ambtelijke taal of naamwoordstijl. De volledige lijst staat in `references/ai-tics.md`; loop ze pas na het schrijven na.

## 7. Per drager
| Drager | Extra |
|---|---|
| Typst / LaTeX | `met`-zin met eenheden, `@ref`/`\autoref`, `\SI{}{}` in LaTeX, vet in Typst = `*tekst*`, geen draft-notes |
| Obsidian | `$$…$$`, hoogstens 1–2 callouts, slidelink enkel als eigen notitie |
| Laboverslag | objectief (geen "je"), conclusie/doel eerst, `[min ; max]` met ongunstigste grens, schattingen gemarkeerd; in werkstappen voorwaarde eerst, één handeling per stap |
| Argumentatievak (Filosofie) | proza of `#argument((P1, P2), C)`: *Stelling*, *Argument*, *Waarom tegen*; tabel vanaf 3 posities |

## 8. Snelle check (korte tekst)
1. **Schraptest:** vooral eerste en laatste zin van elke alinea.
2. **Tussenstaptest:** staat bij elk gevolg (*daalt, stijgt, blokkeert, faalt*, ook uit grafiek of formule) het directe mechanisme in dezelfde of de vorige zin?
3. **Uitlegtest:** kan een medestudent die de les miste na één lezing zeggen *waarom* het zo werkt, en niet enkel wat er gebeurt? Zo niet, dan ontbreekt een beeld, een schakel of een figuur.
4. **Volledigheidstest:** leg de tekst naast de bron en loop elke formule, grens, voorwaarde, getal en tekenafspraak over het gevraagde onderwerp na. Staat ze er niet, zet ze erbij of beslis bewust dat ze niet bij de vraag hoort. Let op vier dingen die het snelst wegvallen: de algemene formule vóór het bijzondere geval, het soort verband (lineair, kwadratisch, omgekeerd), het teken en de richting, en of een grens een maximum, minimum of benadering is (≤, ≥, ≈). Wordt de tekst te lang, schrap dan woorden en geen feit; tot 10 % boven een richtlengte is beter dan een gat. Een maximum blijft een maximum.
5. **Script:** draai bij langere tekst of een woordgrens `uv run python <skill-map>/scripts/stijlcheck.py <bestand>`, en na een herschrijving `--compare <oud> <nieuw>` (verloren getallen, eenheden, voorwaarden en termen). Geef bij een samenvatting alle hoofdstukken samen mee, dan vindt het ook herhaling tussen hoofdstukken en symbolen met twee betekenissen. Een melding is een hint. Nul meldingen zegt niets over de uitleg.
6. **Volledig hoofdstuk of samenvatting?** Voer de audit in `references/full-summary.md` uit.
