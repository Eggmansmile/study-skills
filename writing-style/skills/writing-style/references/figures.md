# Figuren in een studietekst

Laad dit bestand vóór je een figuur kiest, plaatst, annoteert of laat tekenen.

## 1. Kiezen
- **Haal de figuur uit de slides, teken ze niet na.** Dat geldt ook bij herschrijven. Volgorde: de figuur die al in de tekst staat (als ze scherp en juist is), de slides, de oefenzittingen, een andere samenvatting van het vak, en pas dan zelf tekenen.
- **Ophalen gaat met `pdfimages`**, want dat geeft het originele beeld. Zoek de pagina met `pdftotext`. Het paginanummer van de pdf wijkt soms af van het slidenummer.
  ```bash
  pdfimages -list -f N -l N slides.pdf            # welke beelden staan op pagina N?
  pdfimages -png -f N -l N slides.pdf <tmp>/pN    # originelen, nooit een screenshot
  ```
  Bekijk de beelden, kies het juiste en kopieer het met een duidelijke naam naar de figurenmap van het document. Is de achtergrond zwart of verdwenen (een `smask` in de lijst), gebruik dan `slidefig -i <pdf> N`. Staat de figuur niet in de lijst, dan is ze vectorwerk: render de pagina met `pdftoppm -r 300 -png` en snijd ze bij. Neem een versie zonder pen- of markeerstrepen.
- **Zelf tekenen mag enkel** als geen enkele bron de figuur heeft, als ze fout is of als haar labels ook in het origineel onleesbaar zijn. Gebruik dan `figures-and-plots` en noteer per figuur welke pagina's je bekeek en waarom geen ervan volstaat. Legt een slidefiguur het punt niet volledig uit, annoteer ze dan (sectie 3) in plaats van ze te vervangen. Andere kleuren, een nettere stijl of een ander lettertype is geen reden.
- **Een bestaande eigen figuur vervang je niet blind.** Leg ze op leesgrootte naast de slidefiguur. Ze verdwijnt enkel als de slidefiguur daar duidelijker is of als de eigen figuur fout is.
- **Klein grafiekje erbij:** een verband dat je in één blik ziet (een trapje van 1 LSB, een resonantiepiek) en dat in geen bron getekend staat, mag je bij de formule tekenen.
- **Bij agents en workers** haalt de hoofdsessie de figuren op vóór ze de opdracht geeft, want een worker zonder shell kan `pdfimages` niet draaien en tekent ze dan zelf. Annoteren doet de hoofdsessie ook zelf. Zet in de opdracht per figuur het pad en de slidepagina, plus: "Teken geen eigen figuren. Ontbreekt er een, schrijf dan `TODO figuur: <wat>, slide <N>`." De hoofdsessie vult die TODO's daarna in.
- Op de pagina moet elk label leesbaar zijn zonder te zoomen.

## 2. Plaatsen
- **Figuur eerst, dan tekst.** Zet elke figuur bij haar eigen alinea of bullet, nooit gestapeld onderaan een sectie. De tekst zegt wat het beeld niet zelf toont en hoe het werkt. Een figuur zonder uitleg in de tekst mag er niet in.
- **Naast of onder de tekst: de leesbaarheid beslist.** Een klein, eenvoudig beeld (één kromme, één symbool, weinig labels) mag naast de tekst. Een schakeling, een brede figuur of een beeld met veel labels komt op eigen regel, over de breedte die het nodig heeft. Wordt een label naast de tekst te klein, zet de figuur dan eronder.

## 3. Annoteren
- **Annoteer op de figuur zelf, op de plek waarover het gaat.** Een kale crop uit een slide is niet af, ook niet als de slide al namen bij de onderdelen zet, en **een zin onder het beeld is geen annotatie**, en een apart schema ernaast ook niet (nieuw tekenen mag enkel volgens sectie 1). Zet er enkele tekens op (zelden meer dan 5) die tonen wat er gebeurt of waarom het telt, met korte labels ("vallen weg als T₃ = T₄", "hier meten: dB/dt = 0"). Herhaal geen naam die er al staat en geen label in de tekst. Laat ze enkel weg als de figuur haar punt al zelf in woorden toont.
- **Kies het teken bij wat je toont:** een dikke punt op een werkings- of snijpunt, een cirkel of kader rond het onderdeel, een pijl voor stroom of kracht, een gebogen pijl voor hoe iets draait of verschuift, een gekleurde zone voor een grens of gebied (onstabiel, blinde zone). Beweegt of verschuift er iets in de uitleg, dan staat die beweging als pijl op de figuur. Nummers enkel als er geen plaats is voor labels. Gebruik wat je het best lijkt (Python met Pillow of matplotlib, TikZ of CeTZ over het beeld), met labels die op de pagina even leesbaar zijn als de lopende tekst.
- Zet bij een bewegend deel het symbool uit de bron met zijn richting op de figuur.
- Bij buiging en kracht teken je ook de vervorming, met trek en druk.

## 4. Nakijken op de render
- **Kijk elk label na:** bedekt het geen tekst, punt of lijn van de figuur, raakt de pijl het juiste deel, klopt de tekst met de uitleg, en blijven symbolen en aansluitingen leesbaar? Een spanning staat tussen twee punten, dus duid beide aan en niet één klem.
- **Richtingen moeten kloppen.** Gebruik per vak één handregel of tekenafspraak, die van de docent, en controleer elke pijl voor $B$, $I$, $F$, $\omega$ en draaizin en elke fasorhoek (na-ijlend is een negatieve hoek) tegen formule en slide. Doe dat ook bij je eigen TikZ- of CeTZ-tekening, op de render. Wijkt een figuur uit een andere bron af, gebruik ze dan niet.
