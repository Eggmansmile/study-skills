# Volledige samenvatting: plannen, herbouwen en nakijken

Laad dit bestand bij het opstellen, grondig herwerken of nakijken van een hoofdstuk of hele samenvatting, en bij een fixlijst.

## 1. Verzamelen
Maak eerst een **bronnenlijst per hoofdstuk** in `PLAN.md`: loop elke rij van de tabel in `SKILL.md` sectie 1 af en noteer bestand en pagina of tijdstip, of *niet gevonden*. Zet er elk bestand in dat er is (zoek in de vakmap en vraag naar geüploade PDF's), elke andere samenvatting apart, met de status *gelezen* of *ontbreekt*. Begin de triage pas als elke rij een status heeft.

- **Transcripts zijn verplicht**: begin niet aan een hoofdstuk voor je het transcript van die les las, tenzij *niet gevonden* in de bronnenlijst staat. Ze zijn lang. Zoek de tijdstippen van het onderwerp en lees dat stuk volledig, niet enkel de zoekhit. Lees door tot het volgende onderwerp begint, want een docent komt later vaak op hetzelfde terug met de praktijk (wat men vandaag gebruikt, wat te duur is). Neem de redenering over, niet de spreektaal. Noteer ook hoe de docent het onderwerp inleidt en wat hij aanduidt als belangrijk, examenstof of niet te kennen, telkens met een letterlijk citaat. Meld per hoofdstuk of er een transcript was.
- **Examenvragen** sorteer je per hoofdstuk. Ze bepalen het rendement in stap 2, en elke gestelde vraag moet met de tekst te beantwoorden zijn.
- **Andere samenvattingen** vergelijk je per begrip: legt een ervan het beter uit, gebruik dan die uitleg in eigen woorden.
- **`Verwarring <Vak>.md`:** elk open punt krijgt in het plan een betere uitleg. Staat er iets bij *Wat hielp*, ook bij een opgelost punt, vertrek dan van die uitleg.
- **Fixlijst:** bekijk ook de afbeeldingen, want de klacht staat vaak enkel daarop. Nummer elk punt.

Een fixpunt is een voorbeeld van een fout. Staat er "figuur bij hun deel plaatsen", dan geldt dat voor elke figuur in het document.

## 2. Plan (`PLAN.md`, niet in de PDF)
**Triage (verplicht bij bestaande tekst).** Vóór je iets wijzigt, krijgt elke sectie en subsectie van elk hoofdstuk dat binnen de vraag valt een rij:

| Sectie | Actie | Concrete reden en wat er verandert |
|---|---|---|

Schrijf in *Sectie* de kop letterlijk (`Bovenkop > Kop` als de titel twee keer voorkomt) of het `<label>`, want `triagecheck.py` zoekt erop.

- **KEEP** (standaard): de uitleg klopt en is te volgen. Je verandert geen woord. Geef KEEP pas nadat je slides en transcript onderwerp per onderwerp naast de tekst legde en elke rekenoefening narekende (`SKILL.md` 3.7), want wat ontbreekt, zie je niet in de tekst zelf.
- **TRIM:** de uitleg klopt, maar bevat herhaling, bijzaken of een tweede voorbeeld. Je schrapt volledige zinnen volgens `condense.md` en voegt niets toe.
- **PATCH:** de opbouw is goed. Noem de punten (ontbrekende stap, figuur, notatie, fout) en raak enkel die aan.
- **REWRITE:** een aanwijsbaar probleem dat je niet met losse punten herstelt: een fixpunt, een open punt in `Verwarring <Vak>.md`, een ontbrekend mechanisme, of een verkeerde opbouw. Ook als een lezer na één keer lezen niet kan zeggen wat een grootheid is of waarom een stap volgt. Staan er drie of meer PATCH-punten in één subsectie, kijk dan of REWRITE beter is.

Zonder concrete reden is het KEEP. "Kan vlotter" en het woordenbudget zijn geen reden om te herschrijven. Voor te lange tekst dient TRIM. Haal je het budget zo niet, meld dat dan. Vroeg Ruben om alles van nul (`references/condense.md`), dan is elke rij REWRITE.

Per hoofdstuk één rij of blok met:
- **Kernvragen:** wat moet je na dit hoofdstuk kunnen uitleggen, tekenen of berekenen? Stem ze af op het examen: mondeling vraagt vooral waarom en tekenen, meerkeuze vooral verschillen en randgevallen. Ze blijven in `PLAN.md`.
- **Rendement:** hoog, middel of laag, volgens hoe vaak het op examens komt en hoe moeilijk het is. Het aantal slides telt niet.

| Rendement | Wat het meestal krijgt |
|---|---|
| Hoog, of Ruben liep er vast | wat het onderwerp vraagt uit: mechanisme, geannoteerde figuur, afleiding, beeld (bij een onzichtbaar mechanisme) en een rekenvoorbeeld als er gerekend wordt |
| Middel | werking, kernformule en keuzevoorwaarde, met figuur als die helpt |
| Laag | 2 tot 3 zinnen, of weg |

Beslis dit **vóór het schrijven** per onderwerp, met de nadruk van de docent erbij, want achteraf inkorten levert weinig op. Wil je een onderwerp uit de bestaande tekst weglaten, leg die lijst dan eerst aan Ruben voor.

- **Woordenbudget:** een getal per hoofdstuk, met het totaal en de oude telling ernaast (`stijlcheck.py` telt). Tel examenvragen met hun antwoord apart, anders lijkt de uitleg langer dan ze is. Bij een herwerking is het nieuwe totaal niet hoger dan het oude: een slecht uitgelegd stuk mag langer worden ten koste van stukken met laag rendement. Enkel ontbrekende examenstof, een ontbrekende schakel of een nodig rekenvoorbeeld mag het totaal doen stijgen, nadat je de herhaling schrapte, en dan noem je in het verslag elk toegevoegd blok met de reden.
- **Waar elk begrip eenmalig staat**, en welke schema's je bewust klein herhaalt.
- **Notatielijst:** elk symbool met zijn betekenis en eenheid over het hele vak. Heeft de cursus één letter voor twee grootheden, noteer dan waar je dat in de tekst zegt.
- **Verwarbare paren** en **figuren**: per figuur de pdf en de pagina, en het pad van het opgehaalde beeld. Haal ze op met `pdfimages` terwijl je het plan maakt (`references/figures.md`, sectie 1). "Zelf tekenen" mag er enkel staan met de bekeken pagina's en de reden erbij.
- **Fixpunten** die in dit hoofdstuk vallen, met hun nummer.

Een vergelijkingstabel volgt `SKILL.md` sectie 2, nooit als vaste regel per hoofdstuk. Vroeg Ruben al om de herwerking, ga dan na het plan meteen door, behalve met onderwerpen die je wilt weglaten.

## 3. Uitvoeren volgens de triage
1. **Eén hoofdstuk per pass**, nooit het hele document tegelijk. Bij workers krijgt elk hoofdstuk een eigen opdracht met zijn deel van `PLAN.md`, de bronnen, de paden van de opgehaalde figuren, `references/exemplars.md` en het verbod om zelf figuren te tekenen (`references/figures.md`, sectie 1). Draai na elk geschreven hoofdstuk `stijlcheck.py --quiet` (de subagent zelf als hij een shell heeft, anders jij) en herstel puntkomma's, vet-overschot en te lange zinnen.
2. **Maak voor elk REWRITE-stuk eerst een feitenlijst** uit de oude tekst en de slides: feiten, getallen, voorwaarden, formules, figuren.
3. **Een REWRITE-sectie schrijf je nieuw** vanuit plan, bronnen en feitenlijst, niet met kleine edits, want dan blijft de oude structuur staan. PATCH doe je met gerichte edits en KEEP laat je staan. Overschrijf nooit een heel bestand zolang er een KEEP- of PATCH-rij in staat. Workers krijgen de triage mee.
4. **Controleer de diff.** Draai `uv run python <skill-map>/scripts/triagecheck.py PLAN.md <oud> <nieuw>` (bestanden of mappen, met als oud een kopie of `git show` van vooraf) en herstel elke `FOUT`. Het script controleert KEEP en TRIM. PATCH controleer je zelf met `git diff --word-diff`: draai elke wijziging buiten de punten van een PATCH-sectie terug. Lees de diff van het eerste hoofdstuk van een worker volledig voor je de rest uitbesteedt, en toets elk voorstel van een worker aan de slides. Een fixpunt of notatiecorrectie die ook daar geldt, zet je eerst als PATCH in de triage.
5. **Vergelijk na elk hoofdstuk** met `stijlcheck.py --compare --budget <oud> <nieuw>` en verklaar wat verdween. Meldt het script `BUDGET OVERSCHREDEN`, schrap dan eerst herhaling in dat hoofdstuk voor je verdergaat, of meld waarom de groei nodig is. Draai het script daarna op alle hoofdstukken samen, voor herhaling en dubbele symbolen.
6. **Aparte controleronde met altijd beide vragen:** wat staat in de bronnen en niet in de tekst, en wat kan weg? Enkel naar gaten zoeken maakt de tekst langer.
7. **Vergelijk de hoofdstukken onderling:** zoek begrippen en grenswaarden die in meer dan één hoofdstuk staan (de duur van een spanningsdip) en leg de getallen naast elkaar. Lossen de slides een tegenspraak niet op, meld ze dan aan Ruben.

**Je bent pas klaar als elk hoofdstuk binnen de vraag in deze tabel staat.**

| Hoofdstuk | Woorden oud | Woorden nieuw | Wat structureel veranderde | Fixpunten |
|---|---|---|---|---|

De laatste rij is het totaal. Steeg dat, zeg het dan in de eerste zin van je verslag.

Sluit af met de fixlijst: per nummer *opgelost* (met plaats) of *open* (met reden).

## 4. Verse lezer
Bedenk per hoofdstuk 2 of 3 examenvragen, die niet in de tekst komen. Geef enkel de tekst en de vragen aan een lichter model dat de tekst niet schreef (`agy-worker -e low`, anders `sonnet`):
1. **Verander de vraag**, zodat voorkennis niet volstaat, en mik op oorzaak-gevolg, tekens en randgevallen, niet op hoe vlot de tekst leest: een ander teken, een andere waarde, een anonieme naam ("sensor X") of een voorwaarde die net niet geldt.
2. **Hij antwoordt enkel uit de tekst en citeert de gebruikte zin.** Geen zin om te citeren telt als niet beantwoord.
3. **Hij noemt per sectie** waar hij een *waarom* mist, en minstens één zin die weg kan.

Herstel daarna enkel de zinnen die faalden. Een hele sectie opnieuw schrijven brengt nieuwe fouten binnen. De lezer is een model en geen student: slagen bewijst niet dat de uitleg goed is, falen wijst wel een gat aan.

## 5. PDF-poort
Compileer en laat `visual-critic` de gerenderde pagina's nakijken. Bij een herwerking geef je enkel de gewijzigde pagina's mee: `uv run python <skill-map>/scripts/paginadiff.py <oud.pdf> <nieuw.pdf>` noemt ze (kopieer de PDF vóór je hercompileert naar `/tmp` als `<oud.pdf>`, anders wordt ze overschreven). Elk punt is `PASS` of `FAIL` met paginanummer:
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
