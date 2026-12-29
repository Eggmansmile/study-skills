# Figuren in een studietekst

Laad dit bestand vóór je een figuur kiest, plaatst, annoteert of laat tekenen.

## 1. Kiezen
- **Haal de figuur uit de slides, teken ze niet na.** Dat geldt ook bij herschrijven. Volgorde: de figuur die al in de tekst staat (als ze scherp en juist is), de slides, de oefenzittingen, een andere samenvatting van het vak, en pas dan zelf tekenen.
- **Ophalen gaat met `pdfimages`**, want dat geeft het originele beeld. Zoek de pagina met `pdftotext`; het paginanummer van de pdf wijkt soms af van het slidenummer.
  ```bash
  pdfimages -list -f N -l N slides.pdf            # welke beelden staan op pagina N?
  pdfimages -png -f N -l N slides.pdf <tmp>/pN    # originelen, nooit een screenshot
  ```
  Bekijk de beelden, kies het juiste en kopieer het met een duidelijke naam naar de figurenmap van het document. Is de achtergrond zwart of verdwenen (een `smask` in de lijst), gebruik dan `slidefig -i <pdf> N`. Staat de figuur niet in de lijst, dan is ze vectorwerk: render de pagina met `pdftoppm -r 300 -png` en snijd ze bij. Neem een versie zonder pen- of markeerstrepen.
- **Zelf tekenen mag enkel** als geen enkele bron de figuur heeft, als ze fout is of als haar labels ook in het origineel onleesbaar zijn. Gebruik dan `figures-and-plots` en noteer per figuur welke pagina's je bekeek en waarom geen ervan volstaat. Legt een slidefiguur het punt niet volledig uit, annoteer ze dan (sectie 3) in plaats van ze te vervangen. Andere kleuren, een nettere stijl of een ander lettertype is geen reden.
- **Een bestaande eigen figuur vervang je niet blind.** Leg ze op leesgrootte naast de slidefiguur. Ze verdwijnt enkel als de slidefiguur daar duidelijker is of als de eigen figuur fout is.
- **Klein grafiekje erbij:** een verband dat je in één blik ziet (een trapje van 1 LSB, een resonantiepiek) en dat in geen bron getekend staat, mag je bij de formule tekenen.
- **Bij agents en workers** haalt de hoofdsessie de figuren op vóór ze de opdracht geeft, want een worker zonder shell kan `pdfimages` niet draaien en tekent ze dan zelf. Zet in de opdracht per figuur het pad en de slidepagina, plus: "Teken geen eigen figuren. Ontbreekt er een, schrijf dan `TODO figuur: <wat>, slide <N>`." De hoofdsessie vult die TODO's daarna in.
- Op de pagina moet elk label leesbaar zijn zonder te zoomen.

## 2. Plaatsen
- **Figuur eerst, dan tekst.** Zet elke figuur bij haar eigen alinea of bullet, nooit gestapeld onderaan een sectie. De tekst zegt wat het beeld niet zelf toont en hoe het werkt. Een figuur zonder uitleg van de werking mag er niet in.
- **Naast of onder de tekst: de leesbaarheid beslist.** Een klein, eenvoudig beeld (één kromme, één symbool, weinig labels) mag naast de tekst. Een schakeling, een brede figuur of een beeld met veel labels komt op eigen regel, over de breedte die het nodig heeft. Wordt een label naast de tekst te klein, zet de figuur dan eronder.

## 3. Annoteren
- **Annoteer op de figuur zelf. Een kale crop uit een slide is niet af,** ook niet als de slide al namen bij de onderdelen zet. Zet er 1 tot 5 korte labels met pijl op die tonen wat er op die plek gebeurt of waarom ze telt ("vallen weg als T₃ = T₄", "hier meten: dB/dt = 0", "schakelaar open: spanning blijft staan"), plus de grenzen en zones die tellen (stabiel/onstabiel, blinde zone, waar $V_{cm}$ staat). Herhaal geen naam die er al staat en geen label in de tekst. Laat labels enkel weg als de figuur haar punt al zelf in woorden toont. Is er geen plaats, gebruik dan nummers.
- Zet bij een bewegend deel het symbool uit de bron met zijn richting op de figuur.
- Bij buiging en kracht teken je ook de vervorming, met trek en druk.

## 4. Nakijken op de render
- **Kijk elk label na:** raakt de pijl het juiste deel, klopt de tekst met de uitleg, en blijven symbolen en aansluitingen leesbaar? Een spanning staat tussen twee punten, dus duid beide aan en niet één klem.
- **Richtingen moeten kloppen.** Gebruik per vak één handregel of tekenafspraak, die van de docent, en controleer elke pijl voor $B$, $I$, $F$ en draaizin tegen formule en slide. Wijkt een figuur uit een andere bron af, gebruik ze dan niet.
