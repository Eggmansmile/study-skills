# Voorbeelden om na te volgen

Ze tonen hoe duidelijk het moet zijn, niet het enige juiste stramien. Kijk waarom elk voorbeeld werkt en kies dan de opbouw die bij jouw onderwerp past. Inhoud komt altijd uit de bronnen van het vak.

## Inhoud
- 1. Mechanisme met figuur (Typst)
- 2. Verwarbare begrippen (Typst)
- 3. Afleiding (LaTeX)
- 4. Drie of meer opties vergelijken (Typst)
- 5. Uitgewerkte oefening (Typst)
- 6. Voor- en nadelen (Typst)

## 1. Mechanisme met figuur (Typst)
**Fout:** alles klopt, maar je leest niet waarom de amplitude daalt, en de figuur staat een pagina verder.

> Ook de *inductive proximity sensor* gebruikt zo'n LC-kring om metaal te detecteren. Een oscillator voedt een open spoel, die een hoogfrequent magnetisch veld opwekt. In een naderend metalen voorwerp wekt dat veld wervelstromen op, die energie dissiperen in de ohmse weerstand van het metaal. Daardoor daalt de oscillatie-amplitude en schakelt een amplitudedetector de uitgang om.

**Goed:** eerst het beeld, dan de figuur, dan het mechanisme en de grens.

```typst
Een *inductive proximity sensor* werkt als een schommel die telkens een klein duwtje krijgt: zolang niets afremt, blijft ze even hoog gaan. De oscillator geeft de duwtjes, de LC-kring is de schommel en naderend metaal is de rem.

#figure(image("assets/L6-proximity.png", width: 75%), caption: [Metaal remt de trilling in de LC-kring af.]) <fig:L6-proximity>

De spoel van de LC-kring is aan één kant open en stuurt een hoogfrequent magnetisch veld naar buiten (@fig:L6-proximity). Komt er metaal in dat veld, dan ontstaan er *wervelstromen* (_eddy currents_) in het metaal. Die stromen warmen het metaal op, en die energie komt uit de LC-kring. Daardoor *daalt de amplitude* van de trilling, tot een amplitudedetector de uitgang omschakelt.

Het verband tussen amplitude en afstand is sterk niet-lineair, dus gebruik je de sensor enkel om *aan of uit* te schakelen. In kunststof ontstaan geen wervelstromen, dus kies je daar een capacitieve sensor.

*Wanneer kies je hem?*
- *Uitgang:* aan of uit
- *Materiaal:* enkel metaal
- *Afstand:* enkele millimeters tot centimeters
```
*Op de figuur, met pijl gezet vóór ze in de tekst komt:* "HF-veld" bij de spoel, "wervelstromen nemen energie weg" in het metaal, "amplitude daalt" bij het signaal. Zonder die labels is het voorbeeld niet af.

## 2. Verwarbare begrippen (Typst)
Het getallenvoorbeeld komt vóór de definitie, en elk nieuw begrip wordt eerst ingevoerd.

```typst
Een Wheatstonebrug op $V_"ex" = 10$ V levert in rust op *beide* uitgangsdraden 5 V. Bij een kleine rek wordt dat bijvoorbeeld $V_1 = 5","0025$ V en $V_2 = 4","9975$ V. De meting zit in het verschil van 5 mV, terwijl de 5 V die beide draden delen niets over de rek zegt. Dat gedeelde niveau heet de *common-mode-spanning*:

$ V_"cm" = (V_1 + V_2) / 2 $

De versterker moet het verschil versterken en $V_"cm"$ negeren. Zijn weerstanden zijn nooit exact gelijk, waardoor toch een klein deel van $V_"cm"$ naar de uitgangsspanning $V_"out"$ lekt:

$ V_"out" = A_"dm" (V_1 - V_2) + A_"cm" V_"cm" $

met $A_"dm"$ de versterking van het verschil [-] en $A_"cm"$ de versterking van het gedeelde niveau [-].

De *CMRR* zegt hoeveel keer sterker het verschil versterkt wordt dan het gedeelde niveau:

$ "CMRR" = abs(A_"dm" / A_"cm") $

*Niet verwarren:* $V_"cm"$ komt van buiten de versterker, uit de brug en uit storing op beide kabels. $A_"cm"$ is een fout van de versterker zelf. Ook bij een ideale opamp met $V_+ = V_-$ staat er dus een common-mode-spanning op de ingangen.
```
*Op de figuur:* 5 V bij beide middenknopen van de brug, 5 mV ertussen.

## 3. Afleiding (LaTeX)
Elke stap noemt de wet of substitutie, en elke formule staat vrij. De voorwaarde staat in een gewone zin.

```latex
In de luchtspleet staat het magnetisch veld $B$ overal loodrecht op de rotor. Op elke actieve zijde van een rotorwinding werkt daardoor een Lorentzkracht langs de omtrek. De kopse uiteinden liggen buiten dat veld en leveren geen koppel.

\textbf{Lorentzkracht op één zijde} met lengte $l$ en stroom $I_a$:
\[ F = B \, I_a \, l \]

\textbf{Koppel van één winding}, met twee zijden op straal $r$:
\[ T_1 = 2 r F = 2 B \, r l \, I_a \]

\textbf{Koppel van $N$ windingen:}
\[ T = 2 N B \, r l \, I_a \]

\textbf{Flux per pool.} Bij twee polen gaat de flux van één pool door de halve rotoromtrek, met oppervlak $\pi r l$:
\[ \varphi = B \, \pi r l \]

\textbf{Flux invullen}, met $B \, r l = \varphi / \pi$:
\[ T = \frac{2 N}{\pi} \, \varphi I_a \]

De factor vooraan hangt enkel af van de bouw. Meer polen of parallelle takken veranderen die factor, maar niet het verband met $\varphi$ en $I_a$. Daarom zit hij in één constante $K$:

\frm{Koppel van een DC-machine}{T = K \varphi I_a}{met $T$ het elektromagnetisch koppel [\si{\newton\meter}], $K$ de motorconstante [-], $\varphi$ de flux per pool [\si{\weber}] en $I_a$ de ankerstroom [\si{\ampere}].}

Bij een motor met permanente magneten ligt $\varphi$ vast, dus is het koppel daar recht evenredig met de ankerstroom.
```
*Op de figuur:* $B$, $I_a$, $F$ op beide zijden en de straal $r$.

## 4. Drie of meer opties vergelijken (Typst)
Eerst het ene verschil dat alles verklaart, dan de tabel, dan de keuze. Zonder die eerste zin is de tabel een lijst om vanbuiten te leren.

```typst
Alle drie meten ze temperatuur, maar het signaal ontstaat anders. In een *RTD* en een *thermistor* verandert de weerstand, dus moet je er een stroom door sturen. Een *thermokoppel* wekt zelf een spanning op en heeft geen voeding nodig, maar die spanning hangt af van het verschil tussen de meetlas en de referentielas.

#table(
  columns: 4,
  table.header([], [*RTD*], [*Thermistor (NTC)*], [*Thermokoppel*]),
  [Wat verandert], [$R$ stijgt met $T$], [$R$ daalt sterk met $T$], [spanning uit $T_"meet" - T_"ref"$],
  [Verband], [bijna lineair], [exponentieel], [licht gekromd],
  [Sterk punt], [nauwkeurig en stabiel], [grote gevoeligheid], [groot bereik],
  [Let op], [zelfopwarming], [klein bereik, zelfopwarming], [referentielas compenseren],
)

*Kiezen:* neem een RTD als nauwkeurigheid telt, een thermistor voor een kleine verandering in een smal bereik en een thermokoppel voor hoge temperaturen.
```

## 5. Uitgewerkte oefening (Typst)
De oplossing staat direct onder de vraag, eerst in symbolen en dan met getallen.

```typst
*Vraag.* Een brug op 10 V geeft een signaal van 5 mV aan een versterker met een CMRR van 100 dB. Hoe groot is de meetfout door de common mode?

*Gegeven:* $V_"ex" = 10$ V, $V_1 - V_2 = 5$ mV, $"CMRR"_"dB" = 100$ dB

*Gevraagd:* de relatieve fout $epsilon$

*Oplossing:* de rustspanning van de brug is de common mode.
$ V_"cm" = V_"ex" / 2 = (10 "V") / 2 = 5 "V" $

Reken de CMRR om van dB naar een verhouding.
$ "CMRR" = 10^("CMRR"_"dB" \/ 20) = 10^(100 \/ 20) = 10^5 $

De gelekte common mode werkt als een extra spanning aan de ingang.
$ V_"fout" = V_"cm" / "CMRR" = (5 "V") / 10^5 = 50 "µV" $

Vergelijk die fout met het nuttige signaal.
$ epsilon = V_"fout" / (V_1 - V_2) = (50 "µV") / (5 "mV") = 0","01 = 1 "%" $
```

## 6. Voor- en nadelen (Typst)
**Fout:** lopende tekst met een bolletje ervoor.

```typst
- *Voordelen:* een groter werkbereik (de GEOfba200 haalt bijvoorbeeld >155 dB dynamisch bereik) en makkelijk te testen, wat essentieel is voor airbags.
```

**Goed:** één eigenschap per bullet. De werking staat in de uitleg erboven.

```typst
*Voordelen:*
- *Groot werkbereik:* >155 dB dynamisch bereik (GEOfba200)
- *Makkelijk te testen:* zelftest bij het opstarten, bv. airbag

*Nadelen:*
- *Prijs 1.500 tot 5.000 euro:* deflection type kost enkele honderden euro
```
