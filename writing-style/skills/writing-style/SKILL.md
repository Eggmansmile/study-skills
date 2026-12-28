---
name: writing-style
description: Schrijft, herwerkt en condenseert Nederlandse of Engelse studietekst voor KU Leuven (samenvattingen in Typst of LaTeX, Obsidian-notes, laboverslagen). Laad bij "schrijf", "herschrijf", "maak korter", "condenseer", "verbeter mijn notes", "ik vind deze uitleg niet goed", "leg dit uit in mijn samenvatting" en vóór elke langere tekst die Ruben wil bewaren.
---

# Schrijfstijl voor studietekst (NL/EN)

De lezer moet de stof na één keer lezen begrijpen en op het examen kunnen gebruiken. Schrijf als een slimme medestudent die ze uitlegt, in de taal van het document.

**Extra modules (enkel laden wanneer relevant):**
- Inkorten, herschrijven of notes verbeteren: lees `references/condense.md` (gaat dan vóór sectie 3 en 5).
- Volledig hoofdstuk, hele samenvatting of audit: lees `references/full-summary.md`.
- Langere tekst nalopen op AI-tics: lees `references/ai-tics.md`.

## 1. Bronnen
- Volgorde: slides, Rubens notities, andere samenvattingen, labotekst, pas dan naslagwerk. Engelse vaktermen, afkortingen en symbolen blijven letterlijk (*ground*, AI, EU). Heeft de cursus een vast Nederlands woord, gebruik dan dat (*spoel*, niet *bobine*).
- **Lees nooit enkel de slides.** Zoek bij schrijven, herschrijven of verbeteren het begrip (NL en EN, `rg`) ook in zijn notities en samenvattingen van dat vak. Kijk pas bij andere vakken als die bronnen het niet uitleggen. Zeg in één regel wat je waar haalde. Bij tegenspraak winnen de slides; een fout in een bron meld je.
- Beter uitleggen dan de slide mag zolang fysica en eenheden kloppen. Een goede zin van Ruben wijzig je pas na akkoord.
- Geen "(slide 6)" of paginanummers in tekst of bijschriften, tenzij het zijn eigen notitie is.
- Staat iets niet in de bron, zet dan `TODO` en meld het in de chat (in een laboverslag leeg laten zonder `TODO`). Vul een gat nooit zelf op.

## 2. Proza, lijst of tabel?
Lopende tekst is de standaard voor redeneringen, mechanismen en definities die op elkaar voortbouwen. Breek een alinea wel op rond **~80 woorden** en gebruik voor herhalende types/sensoren een vast kort stramien (werking → kernformule → eigenschappen/keuzevoorwaarde), zodat de tekst scanbaar blijft.
- **Lijst:** alleen voor gelijksoortige items (types, kenmerken, stappen) waarvan geen enkel item een ander verklaart. Een inleidende zin zegt wat ze opsomt. Vette kern vooraan is optioneel; hoogstens 6 items (behalve werkstappen) en hoogstens één niveau subbullets. Voor- en nadelen als `*Voordelen:*` en `*Nadelen:*`.
- **Eigenschappen:** drie of meer losse eigenschappen (*cheap, reliable, single-use*) zet je in bullets, ook als de bron ze in een zin heeft en ook bij inkorten. Zet er eerst gewone zinnen voor met wat het onderdeel is, hoe het werkt en hoe je het gebruikt. Een eigenschap die een *omdat* of *dus* nodig heeft, hoort in die zinnen.
- **Tabel:** enkel om 3 of meer opties over meerdere eigenschappen te vergelijken, nooit voor de voor- en nadelen van één enkel item (zoals één sensor).

*Fout:* bullets "Emissies: +200%", "Energy intensity: -50%", "Carbon intensity: daalt traag".
*Goed:* Energy en carbon intensity dalen wel, maar te weinig om de groei van populatie en welvaart goed te maken, dus stijgen de emissies.

## 3. Volgorde en voorbeelden
1. Open met een feit of de kernvraag, nooit met een aankondiging ("Dit hoofdstuk toont…").
2. Noem het begrip en zijn onderdelen, daarna pas gedrag en waarom. Leg een abstracte definitie uit met gewone woorden en het mechanisme erachter.
3. Leg elk begrip op één plek volledig uit, vóór het eerste gebruik, en verwijs elders kort terug.
4. **Voorbeelden en examenvragen (één centrale regel):**
   - *Uitgewerkt rekenvoorbeeld:* enkel als het iets toevoegt (meerdere stappen, tekenafspraak, eenhedenval of keuze tussen formules). Gebruik opgave en getallen uit de bron in vaste volgorde *Gegeven* (symbolen met eenheden), *Gevraagd*, *Oplossing* (eerst in symbolen, dan ingevuld met eenheden, elke tussenstap). Schrap bij herwerking nooit een rekenstap.
   - *Kort voorbeeld bij een definitie, examenvragen en modelantwoorden:* enkel op vraag van Ruben. Voorbeelden uit de bron blijven staan tenzij er een woordgrens is. Examenvragen (2–3 per hoofdstuk) krijgen enkel een sectieverwijzing; korte modelantwoorden staan apart achteraan.
5. Veel jaartallen: één tijdlijnfiguur op het einde.

## 4. Zinnen
1. **Onderwerp en werkwoord dicht bij elkaar.** Een definitie of bijzin ertussen wordt een aparte zin.
2. **Oorzaak en tegenstelling zichtbaar** met *omdat, doordat, waardoor, dus, maar, terwijl*. Sla geen schakel over en gebruik geen pijlenketens. Schrap *ook, daarnaast, bovendien* waar het kan.
   *Fout:* Stroom stijgt → I²R stijgt → sensor warmt op → meetfout.
   *Goed:* De meetstroom ontwikkelt vermogen $P = I^2 R$, waardoor de sensor zichzelf opwarmt en de meting te hoog uitvalt.
3. **Gewone woorden, exacte vaktermen.** Herhaal de term in plaats van te variëren. Geen los *dit, dat* of *deze* vooraan een zin (*die spanningsval*). Hoogstens één nieuwe logische stap per zin en max. 3 gestapelde naamwoorden.
4. **Bekend vóór nieuw:** begin met wat de vorige zin al noemde. Passief mag als die beter aansluit.
5. **"Je"** (behalve in een laboverslag). Geen puntkomma of dubbele ontkenning.
6. **Schraptest per zin:** leert de zin geen feit, reden, definitie of voorbeeld voor het examen, schrap hem (weetjes, aanloop-/slotzinnen, grapjes, versierende beeldspraak; één functionele analogie per begrip mag). Schrap nooit een schakel in de redenering.

## 5. Symbolen, formules en figuren
- Definieer elk symbool op één plek (vóór gebruik of direct onder de formule) en herhaal die definitie niet. Noem het in proza met zijn naam ("de ankerweerstand $R_a$").
- Formules staan vrij, worden niet in woorden herhaald en krijgen `met:` (nooit `waarbij:`) enkel voor nieuwe, niet-evidente symbolen. Evidente symbolen (zoals $t$, $R$, $V$, $I$, $F$, $m$, $v$, $T$, $P$, $A$) krijgen geen `met:`-lijst.
- Bij meerdere formules voor dezelfde grootheid: zet in één bijzin wanneer je welke kiest, volgens de bron.
- **Figuren:** zet elke figuur **direct bij de bijhorende alinea of bullet** (nooit gestapeld onderaan een sectie), en zeg welk deel je bespreekt. Een figuur zonder uitleg van de werking mag er niet in. Annoteer kort op de figuur en herhaal die labels niet in de tekst. Een crop uit de slides gaat voor, dan de oefenzittingen; teken zelf alleen als de cursus geen bruikbare figuur heeft.
- Koppen noemen inhoud of vraag (*Waarom de flux daalt*). Eén idee per alinea.
- **Vet en kaders spaarzaam:** zet het kernbegrip per alinea en grenswaarden die twee gevallen onderscheiden (**below 100 A** tegenover **from 100 A**) vet, nooit een hele zin. Gebruik ook kaders spaarzaam zodat het signaal blijft werken.

## 6. Vermijd
Ambtelijke woorden, naamwoordstijl, nepcontrast (*niet alleen X, maar ook Y*), *enerzijds… anderzijds…*, clichés (*cruciaal, robuust, kortom*), deelwoordstaarten, em-dashes en aankondigingen. Losse AI-woorden tellen enkel in een opeenstapeling; em-dashes en aankondigingen gaan altijd weg.

## 7. Per drager
| Drager | Extra |
|---|---|
| Typst / LaTeX | symbolentabel met eenheden, `@ref`/`\autoref`, `\SI{}{}` in LaTeX, vet in Typst = `*tekst*`, geen draft-notes |
| Obsidian | `$$…$$`, hoogstens 1–2 callouts, slidelink enkel als eigen notitie |
| Laboverslag | objectief (geen "je"), conclusie/doel eerst, `[min ; max]` met ongunstigste grens, schattingen gemarkeerd; in werkstappen voorwaarde eerst, één handeling per stap |
| Argumentatievak (Filosofie) | proza of `#argument((P1, P2), C)`: *Stelling*, *Argument*, *Waarom tegen*; tabel vanaf 3 posities |

## 8. Snelle check (korte tekst)
1. **Schraptest:** vooral eerste en laatste zin van elke alinea.
2. **Tussenstaptest:** staat bij elk gevolg (*daalt, stijgt, blokkeert, faalt*, ook uit grafiek of formule) het directe mechanisme in dezelfde of de vorige zin?
3. **Script:** draai bij langere tekst of een woordgrens `python3 <skill-map>/scripts/stijlcheck.py <bestand>`. Het script telt prozawoorden en meldt onder andere vaste AI-tics, lange zinnen/alinea's, triviale `met:`-lijsten, 2-koloms voor-/nadelen-tabellen, zwevende/gestapelde `#figure`-blokken en oorzaak in bullets.
4. **Volledig hoofdstuk of samenvatting?** Voer de audit in `references/full-summary.md` uit.
