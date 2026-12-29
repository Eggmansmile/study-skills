**Student:** Ik snap niet hoe het werkingspunt van een pomp in een leidingsysteem bepaald wordt.

**Tutor (Gemini Helium, previous version):**

Het werkingspunt is het snijpunt van wat de pomp levert en wat het leidingsysteem vraagt, omdat de druk en het debiet van beiden in één punt gelijk moeten zijn.

![figuur](img/werkingspunt.png)

De figuur toont hoe je op één grafiek van de manometrische druk $p_{\text{man}}$ (in $\text{Pa}$ of $\text{bar}$) tegenover het volumedebiet $q_{ve}$ (in $\text{m}^3/\text{s}$) zowel de pompkarakteristiek als de systeemkarakteristiek tekent.

1. Curve ① (`d`) is de **pompkarakteristiek** bij een constant toerental $n$. Ze geeft voor elk debiet $q_{ve}$ de druk $p_{\text{man}}$ die de pomp zelf kan opbouwen. Naarmate het debiet stijgt, daalt die druk meestal.
2. Het leidingsysteem vraagt druk voor twee aparte oorzaken. De eerste is de **statische opvoerdruk** ② (`b`), die ontstaat door het vaste hoogte- en drukverschil tussen aanzuig- en perszijde. Omdat dat verschil niet afhangt van de stroomsnelheid, is ② een horizontale lijn.
3. De tweede oorzaak is het **dynamische drukverlies** ③ (`a`) door wrijving in de leidingen, bochten en kleppen. Dat verlies stijgt kwadratisch met het debiet $q_{ve}$ en is dus nul bij stilstand.
4. Door ② en ③ verticaal bij elkaar op te tellen krijg je de **systeemkarakteristiek** ④ (`c`), de totale druk die het systeem bij elk debiet nodig heeft. (Deze formule staat niet letterlijk op de slide.)

$$p_{\text{sys}} = p_{\text{stat}} + k \, q_{ve}^2$$

met $p_{\text{sys}}$ de gevraagde druk van het systeem, $p_{\text{stat}}$ de statische opvoerdruk (②) en $k$ de weerstandscoëfficiënt van de leidingen (die de steilheid van ③ bepaalt).

5. Het **werkingspunt** ⑤ ligt precies waar ④ en ① elkaar snijden. Via de rode stippellijnen lees je daar het werkelijke debiet $q_{ve}$ en de werkelijke druk $p_{\text{man}}$ af waarop de installatie zich vanzelf instelt.

$$p_{\text{pomp}}(q_{ve}) = p_{\text{sys}}(q_{ve})$$

Ligt het debiet rechts van ⑤, dan vraagt het systeem meer druk dan de pomp kan leveren, waardoor de stroming vertraagt. Ligt het debiet links van ⑤, dan levert de pomp meer druk dan nodig is, waardoor de stroming versnelt tot ze weer in ⑤ uitkomt.

Stel bijvoorbeeld dat een pomp in een leiding bij $q_{ve} = 10\ \text{m}^3/\text{h}$ een druk van $3{,}0\ \text{bar}$ levert, terwijl het systeem daar $2{,}5\ \text{bar}$ vraagt ($p_{\text{stat}} = 2{,}0\ \text{bar}$ en $0{,}5\ \text{bar}$ wrijving). Dan blijft er $0{,}5\ \text{bar}$ over om het water verder te versnellen tot het debiet stijgt en de stijgende systeemcurve de dalende pompcurve snijdt.

Draai je een klep gedeeltelijk dicht, dan wordt $k$ groter, waardoor de wrijvingscurve ③ en de systeemcurve ④ steiler worden (de dunne curves erboven op de figuur). Het snijpunt ⑤ schuift daardoor naar linksboven: het debiet daalt en de geleverde druk stijgt.
