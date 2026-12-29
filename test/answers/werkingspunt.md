**Student:** Ik snap niet hoe het werkingspunt van een pomp in een leidingsysteem bepaald wordt.

**Tutor (Gemini Helium):**

![figuur](img/werkingspunt.png)

Het werkingspunt ① is het snijpunt van de pompcurve ② en de leidingcurve ③, omdat het systeem en de pomp daar precies dezelfde druk $p_{\text{man}}$ bij hetzelfde volumedebiet $q_{ve}$ hebben.

De grafiek toont links-omhoog wat de pomp levert en wat de leiding vraagt, uitgezet tegen het debiet $q_{ve}$:

- **De leidingcurve ③ bouw je eerst op uit twee delen.** Het statisch deel ④ is een horizontale lijn, omdat het hoogteverschil en het eventuele drukverschil tussen aanzuig- en persvat niet veranderen met het debiet. Daarbovenop tel je het wrijvingsverlies ⑤ door buizen, bochten en kleppen, dat kwadratisch stijgt met het debiet.

$$p_{\text{leiding}}(q_{ve}) = p_{\text{stat}} + k \cdot q_{ve}^2$$

Hier is $p_{\text{stat}}$ de statische druk in $\text{Pa}$ (lijn `b`) en $k \cdot q_{ve}^2$ het wrijvingsverlies in $\text{Pa}$ (lijn `a`), met weerstandsfactor $k$ in $\text{Pa}\cdot\text{s}^2/\text{m}^6$. Door ④ en ⑤ bij elk debiet op te tellen krijg je de leidingcurve ③ (`c`).

- **De pompcurve ② lees je af bij een vast toerental ($n = \text{constant}$).** Deze curve `d` daalt meestal naarmate het debiet stijgt, omdat de pomp bij een groter debiet minder drukverhoging $p_{\text{man}}$ kan opbouwen.

- **Het snijpunt ① legt de enige stabiele werkingstoestand vast.** Op de rode stippellijnen lees je meteen het werkingsdebiet $q_{ve}$ op de horizontale as en de bijhorende manometrische opvoerdruk $p_{\text{man}}$ op de verticale as af. Bij een lager debiet levert de pomp meer druk dan de leiding vraagt, waardoor het debiet toeneemt richting ①. Bij een hoger debiet vraagt de leiding meer druk dan de pomp kan leveren, waardoor het debiet weer terugvalt richting ①.

$$p_{\text{pomp}}(q_{ve}) = p_{\text{leiding}}(q_{ve})$$

In de figuur staan twee paren curves voor `a` en `c`, want zodra je de leidingweerstand $k$ vergroot (bijvoorbeeld door een klep gedeeltelijk te sluiten), krijg je een steilere leidingcurve en schuift het snijpunt naar een lager debiet.

**Concreet voorbeeld (illustratieve getallen, de figuur heeft geen schaal):** stel dat het hoogteverschil $p_{\text{stat}} = 2{,}0\ \text{bar}$ is en de pomp bij $q_{ve} = 10\ \text{m}^3/\text{h}$ een druk van $3{,}0\ \text{bar}$ levert. Als de wrijving in de leiding bij datzelfde debiet precies $1{,}0\ \text{bar}$ bedraagt, vraagt de leiding $2{,}0 + 1{,}0 = 3{,}0\ \text{bar}$ en is $(10\ \text{m}^3/\text{h},\ 3{,}0\ \text{bar})$ het werkingspunt.
