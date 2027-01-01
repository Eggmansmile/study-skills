# Figuren in een studietekst

Laad dit bestand vóór je een figuur kiest, plaatst, annoteert of laat tekenen.

## 1. Kiezen
- **Kies de figuur die het mechanisme het duidelijkst toont.** Zoek eerst in deze volgorde: de figuur die al in de tekst staat (als ze scherp en juist is), slides, oefenzittingen, andere samenvatting van het vak. Toets ze met één vraag: ziet de lezer erop wat de tekst beweert, zoals de richting van stroom en veld, het onderdeel of de som van twee krommen? Zo ja, gebruik ze.
- **Haal originelen op met `pdfimages`** en zoek de pagina met `pdftotext` (het pdf-paginanummer wijkt soms af van het slidenummer).
  ```bash
  pdfimages -list -f N -l N slides.pdf            # welke beelden staan op pagina N?
  pdfimages -png -f N -l N slides.pdf <tmp>/pN    # originelen, nooit een screenshot
  ```
  Bekijk ze, kies het juiste beeld en kopieer het met een duidelijke naam naar de figurenmap. Is de achtergrond zwart of verdwenen (een `smask` in de lijst), gebruik dan `slidefig -i <pdf> N`. Ontbreekt de figuur in de lijst, dan is ze vectorwerk: render met `pdftoppm -r 300 -png` en snijd ze bij. Neem een versie zonder pen- of markeerstrepen.
- **Mist er iets, annoteer dan eerst** (sectie 3). **Teken zelf** als annoteren niet volstaat: geen bron heeft de figuur, ze is fout of onleesbaar, of wat je wilt tonen staat er niet op (*op de slidefoto van de demperwikkeling zie je niet dat staven en platen een gesloten kooi vormen*). Gebruik dan `figures-and-plots` en noteer welke pagina's je bekeek en wat erop ontbreekt. Andere kleuren, een nettere stijl of een ander lettertype zijn geen reden.
- **Een bestaande eigen figuur vervang je niet blind.** Leg ze op leesgrootte naast de slidefiguur en vervang ze enkel als de slidefiguur daar duidelijker is of als de eigen figuur fout is.
- **Klein grafiekje erbij:** een verband dat je in één blik ziet (een trapje van 1 LSB, een resonantiepiek) en dat in geen bron getekend staat, mag je bij de formule tekenen.
- **Bij agents en workers** haalt de hoofdsessie de figuren vooraf op en annoteert ze zelf, want een worker zonder shell kan `pdfimages` niet draaien en tekent ze anders zelf. Zet in de opdracht per figuur het pad en de slidepagina, plus: "Teken geen eigen figuren. Ontbreekt er een, schrijf dan `TODO figuur: <wat>, slide <N>`." De hoofdsessie vult die TODO's daarna in.
- Op de pagina moet elk label leesbaar zijn zonder te zoomen, ook elk label dat je zelf toevoegt.

## 2. Plaatsen
- **Figuur eerst, dan tekst.** Zet elke figuur bij haar eigen alinea of bullet, nooit gestapeld onderaan een sectie. De tekst legt uit wat het beeld niet zelf toont en hoe het werkt. Een figuur zonder uitleg in de tekst mag er niet in.
- **Richtingen vragen een beeld op dezelfde plek.** Schrijf *loodrecht op*, *wijst tegenin* of *draait wijzerzin* niet als de figuur pas in een latere sectie staat. Zet de figuur erbij of verplaats de uitleg.
- **Naast of onder de tekst: leesbaarheid beslist.** Een klein, eenvoudig beeld (één kromme, één symbool, weinig labels) mag naast de tekst. Een schakeling, brede figuur of beeld met veel labels staat op een eigen regel over de nodige breedte. Wordt een label naast de tekst te klein, zet de figuur dan eronder.

- **`wrapfigure` of `#wrap-figure`** voor een smalle figuur met genoeg lopende tekst ernaast, nooit twee kort na elkaar. Bekijk daarna elke pagina: de figuur kan overlappen of verdwijnen zonder foutmelding.

## 3. Annoteren
- **Annoteer op de figuur zelf, op de plek waarover het gaat.** Een kale slidecrop is niet af, ook niet als de slide al namen bij de onderdelen zet. **Een zin onder het beeld is geen annotatie**, en een apart schema ernaast ook niet (nieuw tekenen enkel volgens sectie 1). Zet er enkele tekens op (zelden meer dan 5) met korte labels die tonen wat er gebeurt of waarom het telt ("vallen weg als T₃ = T₄", "hier meten: dB/dt = 0"). Herhaal geen naam die er al staat en geen label in de tekst. Laat ze enkel weg als de figuur haar punt al zelf in woorden toont.
- **Kies het teken bij wat je toont:** een dikke punt op een werkings- of snijpunt, een cirkel of kader rond het onderdeel, een pijl voor stroom of kracht, een gebogen pijl voor draaien of verschuiven, en een gekleurde zone voor een grens of gebied (onstabiel, blinde zone). Beweegt of verschuift iets in de uitleg, zet die beweging dan als pijl op de figuur. Gebruik nummers enkel als er geen plaats is voor labels. Kies vrij het gereedschap (Python met Pillow of matplotlib, TikZ of CeTZ over het beeld) en maak labels op de pagina even leesbaar als de lopende tekst.
- Zet bij een bewegend deel het symbool uit de bron met zijn richting op de figuur.
- Bij buiging en kracht teken je ook de vervorming, met trek en druk.

## 4. Nakijken op de render
- **Kijk elk label na:** bedekt het geen tekst, punt of lijn, raakt de pijl het juiste deel, klopt de tekst met de uitleg en blijven symbolen en aansluitingen leesbaar? Een spanning staat tussen twee punten, dus duid beide aan en niet één klem.
- **Richtingen moeten kloppen.** Gebruik per vak één handregel of tekenafspraak, die van de docent. Controleer elke pijl voor $B$, $I$, $F$, $\omega$ en draaizin en elke fasorhoek (na-ijlend is een negatieve hoek) tegen formule en slide, ook op de render van eigen TikZ- of CeTZ-tekeningen. Gebruik een figuur uit een andere bron niet als ze hiervan afwijkt.
