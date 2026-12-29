# Volledige samenvatting: plannen, herbouwen en nakijken

Laad dit bestand bij het opstellen, grondig herwerken of nakijken van een hoofdstuk of hele samenvatting, en bij een fixlijst.

## 1. Verzamelen
Maak eerst een **bronnenlijst per hoofdstuk** in `PLAN.md`: loop elke rij van de tabel in `SKILL.md` sectie 1 af en noteer bestand en pagina of tijdstip, of *niet gevonden*. Lees ze vóór je schrijft.

- **Transcripts zijn verplicht**: begin niet aan een hoofdstuk voor je het transcript van die les las, tenzij *niet gevonden* in de bronnenlijst staat. Ze zijn lang. Zoek de tijdstippen van het onderwerp en lees dat stuk volledig, niet enkel de zoekhit. Lees door tot het volgende onderwerp begint, want een docent komt later vaak op hetzelfde terug met de praktijk (wat men vandaag gebruikt, wat te duur is). Neem de redenering over, niet de spreektaal.
- **Examenvragen** sorteer je per hoofdstuk. Ze bepalen het rendement in stap 2, en elke gestelde vraag moet met de tekst te beantwoorden zijn.
- **Andere samenvattingen** vergelijk je per begrip: legt een ervan het beter uit, gebruik dan die uitleg in eigen woorden.
- **`Verwarring <Vak>.md`:** elk open punt krijgt in het plan een betere uitleg. Staat er iets bij *Wat hielp*, ook bij een opgelost punt, vertrek dan van die uitleg.
- **Fixlijst:** bekijk ook de afbeeldingen, want de klacht staat vaak enkel daarop. Nummer elk punt.

Een fixpunt is een voorbeeld van een fout. Staat er "figuur bij hun deel plaatsen", dan geldt dat voor elke figuur in het document.

## 2. Plan (`PLAN.md`, niet in de PDF)
Per hoofdstuk één rij of blok met:
- **Kernvragen:** wat moet je na dit hoofdstuk kunnen uitleggen, tekenen of berekenen?
- **Rendement:** hoog, middel of laag, volgens hoe vaak het op examens komt en hoe moeilijk het is. Het aantal slides telt niet.

| Rendement | Wat het krijgt |
|---|---|
| Hoog, of Ruben liep er vast | beeld, mechanisme, geannoteerde figuur, afleiding, en een rekenvoorbeeld als er gerekend wordt |
| Middel | werking, kernformule en keuzevoorwaarde, met figuur als die helpt |
| Laag | 2 tot 3 zinnen, of weg |

- **Woordenbudget:** een getal per hoofdstuk, met het totaal en de oude telling ernaast (`stijlcheck.py` telt). Bij een herwerking is het nieuwe totaal niet hoger dan het oude, maar een slecht uitgelegd stuk mag langer worden ten koste van stukken met laag rendement.
- **Waar elk begrip eenmalig staat**, en welke schema's je bewust klein herhaalt.
- **Notatielijst:** elk symbool met zijn betekenis en eenheid over het hele vak. Heeft de cursus één letter voor twee grootheden, noteer dan waar je dat in de tekst zegt.
- **Verwarbare paren** en **figuren**: per figuur de pdf en de pagina, en het pad van het opgehaalde beeld. Haal ze op met `pdfimages` terwijl je het plan maakt (`references/figures.md`, sectie 1). "Zelf tekenen" mag er enkel staan met de bekeken pagina's en de reden erbij.
- **Fixpunten** die in dit hoofdstuk vallen, met hun nummer.

Een vergelijkingstabel komt enkel in de tekst als 3 of meer types echt door elkaar gehaald worden, nooit als vaste regel per hoofdstuk. Vroeg Ruben al om de herwerking, ga dan na het plan meteen door.

## 3. Herbouwen, niet oplappen
1. **Eén hoofdstuk per pass**, nooit het hele document tegelijk. Bij workers krijgt elk hoofdstuk een eigen opdracht met zijn deel van `PLAN.md`, de bronnen, de paden van de opgehaalde figuren, `references/exemplars.md` en het verbod om zelf figuren te tekenen (`references/figures.md`, sectie 1).
2. **Maak eerst een feitenlijst** uit de oude tekst en de slides: feiten, getallen, voorwaarden, formules, figuren.
3. **Schrijf het hoofdstuk nieuw** vanuit plan, bronnen en feitenlijst. Werk niet met kleine edits in de oude tekst, want dan blijft de oude structuur staan. Enkel alinea's die al goed zijn, neem je over.
4. **Vergelijk** met `stijlcheck.py --compare <oud> <nieuw>` en verklaar wat verdween. Draai het script daarna op alle hoofdstukken samen, voor herhaling en dubbele symbolen.

**Je bent pas klaar als elk hoofdstuk in deze tabel staat.** "Ongewijzigd" mag enkel met een reden.

| Hoofdstuk | Woorden oud | Woorden nieuw | Wat structureel veranderde | Fixpunten |
|---|---|---|---|---|

Sluit af met de fixlijst: per nummer *opgelost* (met plaats) of *open* (met reden).

## 4. Verse lezer
Bedenk per hoofdstuk 2 of 3 examenvragen, die niet in de tekst komen. Geef enkel de tekst en de vragen aan een lichter model dat de tekst niet schreef (`agy-worker -e low`, anders `haiku`):
1. **Verander de vraag**, zodat voorkennis niet volstaat: een ander teken, een andere waarde, een anonieme naam ("sensor X") of een voorwaarde die net niet geldt.
2. **Hij antwoordt enkel uit de tekst en citeert de gebruikte zin.** Geen zin om te citeren telt als niet beantwoord.
3. **Hij noemt per sectie** waar hij een *waarom* mist, en minstens één zin die weg kan.

Herstel daarna enkel de zinnen die faalden. Een hele sectie opnieuw schrijven brengt nieuwe fouten binnen. De lezer is een model en geen student: slagen bewijst niet dat de uitleg goed is, falen wijst wel een gat aan.

## 5. PDF-poort
Compileer en laat `visual-critic` de gerenderde pagina's nakijken. Elk punt is `PASS` of `FAIL` met paginanummer:
- **Nabijheid:** staat elke figuur op dezelfde of de volgende pagina als haar uitleg, en niets gestapeld op het einde?
- **Leesbaar:** zijn figuren, labels en indices scherp en groot genoeg op 100 %, zonder overlap? Is een figuur naast de tekst te klein, zet ze dan eronder.
- **Formules:** kloppen indices, breuken en afgeleiden in de render ($omega$ is geen w, één punt of d/dt, duidelijk wat onder de breukstreep staat)?
- **Herkomst:** komt elke figuur uit een bron, en heeft elke zelfgetekende een geldige reden in het plan?
- **Geannoteerd:** staan de delen, grenzen en zones waar de tekst over gaat op de figuur, en verdween er geen label tegenover de oude versie?
- **Geen tekstmuur:** heeft elke pagina een formule, figuur, lijst of duidelijke kop?
- **Breuken:** geen wees-koppen, halflege pagina's, gesplitste tabellen of formules los van hun `met`-zin.
- **Scantest:** vind je per begrip in 10 seconden werking, formule en keuzevoorwaarde?
- **Herhaling:** staat elke uitleg op één plek (kleine herhaalde schema's mogen)?

Herstel elke `FAIL` en render opnieuw. Vergelijk je oud en nieuw met een AI-oordeel, wissel dan de volgorde om.
