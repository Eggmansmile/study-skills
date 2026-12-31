# Voorbeelden om na te volgen

Ze tonen het gewenste niveau van duidelijkheid, geen vast stramien. Kijk waarom elk voorbeeld werkt en kies de opbouw die bij je onderwerp past.

## Inhoud
- 1. Van probleem naar oplossing (LaTeX)
- 2. Verwarbare begrippen (Typst)
- 3. Afleiding (LaTeX)
- 4. Uitgewerkte oefening (Typst)
- 5. Voor- en nadelen (Typst)

## 1. Van probleem naar oplossing (LaTeX)
Uit de samenvatting van Elektrische Machines. Ruben prees de opbouw van deze sectie na drie mislukte versies.

```latex
\subsection{Zware last starten: externe rotorweerstanden}

De vorige methodes beperken de startstroom, maar verlagen ook het startkoppel. Voor een zware last, zoals een trein met vijftig wagons, wil je net een \textbf{groot startkoppel}. Daarom blijf je van de spanning af en verander je de \textbf{rotor}: bij een \textbf{gewikkelde rotor} zet je via sleepringen en borstels externe weerstanden in de rotorkring (\autoref{fig:externerotorweerstandenschema.png}).

\imfig{externerotorweerstandenschema.png}{0.52}{Weerstandenbank in de rotorkring. De contactoren MC1, MC2 en MC3 sluiten de weerstanden stap voor stap kort}{fig:externerotorweerstandenschema.png}

Meer rotorweerstand verandert de karakteristiek op twee manieren (\autoref{fig:startstroomenstartkoppelbijverschillenderotorweerstanden.png}):
\begin{itemize}
  \item \textbf{Koppel:} het kipkoppel blijft even groot, maar treedt op bij een lager toerental. Met de grootste weerstand (T4) ligt het bij stilstand.
  \item \textbf{Stroom:} de startstroom uit het net daalt (C4 tegenover C1), omdat de externe weerstand $R_x$ (herleid naar de stator) in serie in de rotorkring staat:
  \begin{equation*}
    I_\text{start} \approx \frac{V_\phi}{\sqrt{(R_1 + R_2 + R_x)^2 + (X_1 + X_2)^2}}
  \end{equation*}
\end{itemize}

\imfig{startstroomenstartkoppelbijverschillenderotorweerstanden.png}{0.46}{Koppel (rood) en statorstroom (blauw) tegen het toerental: T4 en C4 met alle weerstand, T1 en C1 zonder externe weerstand}{fig:startstroomenstartkoppelbijverschillenderotorweerstanden.png}

Zonder die weerstanden (T1) komt de trein wel in beweging, maar heel traag. De grote stroom, hier vier keer nominaal, loopt dan minutenlang. Dat geeft zestien keer meer opwarming in de kabels en de wikkelingen, terwijl de rotor bij laag toerental slecht koelt.

Met de weerstanden start je van T4 naar T1. Het lage startkoppel van T1 speelt dus geen rol, want op T1 draait de motor al bijna op volle snelheid.
\begin{enumerate}
  \item \textbf{Start op T4:} het koppel is meteen maximaal.
  \item \textbf{Versnellen:} zakt het koppel, dan sluit je een trap kort (T3, T2) en spring je terug naar een hoog koppel.
  \item \textbf{Bedrijf op T1:} alle externe weerstanden zijn kortgesloten, zodat slip en verlies klein blijven.
\end{enumerate}
```
**Waarom dit werkt**
- De eerste zinnen noemen het probleem (zware last, te laag startkoppel) en meteen de oplossing (de rotor veranderen, niet de spanning), zonder labels.
- Elke alinea heeft één taak: probleem en oplossing, effect, waarom niet zonder, stappen.
- De twee effecten zijn bullets en de start is een genummerde lijst, elk naast de figuur.

**Waarom de vorige versies mislukten:** ze openden met gevolgen (opwarming, lange stroom) vóór duidelijk was waar de sectie over ging, en alles stond in één of twee dichte alinea's.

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

## 4. Uitgewerkte oefening (Typst)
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

## 5. Voor- en nadelen (Typst)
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
