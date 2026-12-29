# Verbeterplan: Data-acquisitie Samenvatting (KU Leuven)

Dit document bundelt alle concrete verbeterpunten voor `Data-acquisitie_Samenvatting.pdf` op basis van Rubens annotaties (`Fixes voor samenvatting.pdf`) en de aangescherpte schrijf- en structuurregels (`writing-style` v0.8.0).

**Opdracht voor de agent:** behandel dit niet als losse tekstpatches, maar herdenk de opbouw en informatiedichtheid van de samenvatting (doel: compacter, visueler, beter scanbaar en 100% examengericht). Gebruik als bronnen de slides, transcripts en andere samenvattingen; bij tegenspraak winnen de slides.

---

## 1. Globale regels (gelden voor het hele document)

1. **Korter en minder handboekproza:** schrap aanloopzinnen, herhalingen en dubbele uitleg. Gebruik voor herhalende sensoren een vast, scanbaar stramien: *1-zin fysische intuïtie → werking + geannoteerde figuur → kernformule → keuzevoorwaarde / contrast*.
2. **Figuren altijd inline bij hun deel:** zet elke figuur (en elke foutcompensatie- of modelschets) direct naast of onder de bijhorende alinea of bullet. **Nooit** figuren stapelen onderaan een sectie en geen zwevende `placement` die figuren wegtrekt van hun uitleg.
3. **Figuren actief uitleggen en annoteren:** toon geen enkele figuur zonder uit te leggen hoe ze werkt. Annoteer kernvariabelen, zones en krachten rechtstreeks op de figuur (max. 5 korte labels) en herhaal die labels niet in de tekst.
4. **Geen 2-kolomstabellen voor voor- en nadelen van één sensor:** vervang overal door korte `*Voordelen:*` en `*Nadelen:*` bullets. Bewaar tabellen enkel om **3 of meer** sensoren/types te vergelijken.
5. **Geen boilerplate `met:`-lijsten:** definieer elk symbool op één plek en laat evidente symbolen ($t, R, V, I, F, m, v, T, P, A$) weg uit `met:`-blokken.
6. **Formules leesbaar zetten:** geen lange breuken of opeengestapelde formules inline in lopende tekst; zet formules vrij op een eigen regel.
7. **Zwaartepunt van de herwerking:** H1–H14 zijn inhoudelijk al grotendeels oké maar moeten compacter en visueler. **Vanaf H15 (Debietsensoren) en H16 (Temperatuursensoren) haakt de lezer af:** herschrijf dit deel grondig van nul op basis van een intern `OUTLINE.md` met examengewogen lengtebudget.

---

## 2. Hoofdstuk-per-hoofdstuk fixes

### Hoofdstuk 3 — Potentiometers
- **H3.2 Belastingseffect & foutcompensatie:** plaats de figuren van foutcompensatie (onbelast/belast vs. met $R_{\text{lin}}$) direct bij hun bijhorende bullet/uitleg, niet los onderaan.
- **H3.3 Foutenvoortplanting (PLC-oefening):** **schrappen of sterk inkorten** (komt in geen enkele andere samenvatting of examenvraag terug).
- **H3.4 Speciale modellen:** plaats Figuur 3.5 (lineaire pot) en Figuur 3.6 (joystick) direct bij hun eigen alinea/bullet.

### Hoofdstuk 4 & 5 — Rekstroken
- **H4.2 Gage Factor:** verbeter de wiskundige afleiding zodat ze de slides helder volgt ($R = \rho L/A$, volumeverandering $dV = AL\epsilon(1-2\nu) \Rightarrow LdA = -2\nu A dL$, stap-voor-stap naar $GF = 1 + 2\nu + \frac{d\rho/\rho}{dL/L}$ met de 3 fysische bijdragen).
- **H5.1.2.3 Halfgeleiderrekstrook (Figuur 5.7):** leg expliciet uit *hoe* de gediffundeerde p-type laag in een n-type drager werkt, in plaats van de figuur enkel te tonen.

### Hoofdstuk 6 — Inductieve sensoren `[HOOG]`
- **H6.1 Self-induction:** herschrijf de uitleg met een duidelijke opdeling van de **3 opstellingen** (zodat je meteen ziet wat er verandert als materiaal nadert):
  1. *Losse spoel:* kern verandert $\mu \Rightarrow L = N^2 G \mu \Rightarrow$ via $v(t) = L\frac{di}{dt}$ meet je een **stroomverandering**.
  2. *Telemetrie (LC-oscillator):* $L$ verandert $\Rightarrow$ **resonantiefrequentie** $f_0 = \frac{1}{2\pi\sqrt{LC}}$ verschuift (draadloos uitleesbaar).
  3. *Inductive proximity sensor:* voeg een korte fysische intuïtie toe (LC-kring als schommel; wervelstromen in naderend metaal dissiperen energie als wrijving $\Rightarrow$ **oscillatie-amplitude** zakt $\Rightarrow$ detector schakelt aan/uit). Contrast met kunststof/capacitief.
- **H6.3.3 AD598 (Figuur 6.10):** **fouten in de figuur herstellen** (controleer alle pinnen en verbindingen tegenover de originele slidefiguur).
- **H6.3.4 LVDT & H6.4 Resolver:** vervang de voor-/nadelentabellen door bullets.

### Hoofdstuk 7 — Capacitieve sensoren
- **H7.2.2 Differentiële condensator in een brug:** tekst is onleesbaar door te veel inline formules. Zet de afleidingsstappen netjes onder elkaar op eigen regels en schrap overbodige `met:`-herhalingen.
- **H7.2.2 Examentip ($d$ vs. $2d$):** sterk inkorten tot 2–3 heldere regels.
- **H7.3 Lineaire capacitieve brugsensor:** zet Figuur 7.5 (opbouw) en Figuur 7.6 (brug) direct bij het stuk dat ze bespreekt, niet samen op het einde.

### Hoofdstuk 8 — Hall- en ultrasone sensoren
- **H8.3.1 Hall-hoekbrug (Figuur 8.10):** duid **$B_x$ en $B_y$** duidelijk aan op de figuur.
- **H8.3.2 Multipolaire magneet (Figuur 8.12):** **teken zelf een propere, scherpe figuur** (huidige scan is rommelig).
- **H8.4 Ultrasone sensoren:**
  - Duid de **blinde zone** expliciet aan op Figuur 8.14 (bundelpatroon).
  - Zet naast de dempingsformule $I = I_0 e^{-ax}$ een heel klein grafiekje (wrapfig) dat het exponentiële verval toont.

### Hoofdstuk 9 — Snelheidssensoren
- **H9.2.1 DC-tachometer (Figuur 9.2):** voeg een kleine schets van $V_{\text{out}}(t)$ (gelijkgerichte pulsen door commutator) toe naast de opbouw.
- **H9.2.1 AC-tachometer (Figuur 9.3):** gebruik symbolen consequent (geen losse `w` in tekst maar $\omega$, en zet toerental $n$ of $\omega$ proper bij de figuur/as).
- **H9.3 Gemiddelde snelheid ($\Delta x$ en $\Delta t$):** maak veel duidelijker dat je met een Hall-sensor (of encoder) eerst de **verplaatsing** ($\Delta x$) meet en vervolgens met een **tijdmeter** ($\Delta t$) de gemiddelde snelheid $\bar{v} = \Delta x / \Delta t$ afleidt.

### Hoofdstuk 10 — Optische encoders
- **H10.1 Incrementele encoder:** veel te lang — sterk inkorten tot de kern (A/B in kwadratuur voor richting, Z-indexpuls, modes 1/2/4 en waarom mode 3 niet bestaat).
- **H10.3 Optische brug (vierkwadrantsensor):** beter en visueler uitleggen hoe de lichtvlek over de 4 kwadranten valt en hoe de twee verschilversterkers $x \propto V_2 - V_4$ en $y \propto V_1 - V_3$ geven.

### Hoofdstuk 11 — Accelerometers
- **H11.1 Relatieve versnelling (Figuur 11.1):** maak de grafiek (1% positieruis → bruikbare snelheid → onbruikbare versnelling) **veel groter** zodat ze leesbaar is.
- **H11.2.1 Deflection type:** **notatiefout fixen** in de amplituderespons: $\dot{x}_i$ (één punt) staat foutief voor versnelling; gebruik duidelijke notatie ($a_i$ of $d^2 x_i / dt^2$, geen onleesbare dubbele punt).
- **H11.3.1 Piëzokristal (Figuur 11.7):** duid `+`, `-` en spanning $e$ aan op de elektroden van de figuur.
- **H11.3.4 Frequentiebereik:** zet de twee frequentiegrenzen (ondergrens $f_0$ door weglekkende lading; bovengrens $f_n$ door resonantie) als **bullets** i.p.v. in één alinea.
- **H11.4 Null-balance (servo) accelerometer:** uitleg is te kort en onduidelijk. Werk iets ruimer uit, duid de spoel (elektrische veer) en terugkoppellus aan op Figuur 11.13, en maak het verband tussen versnelling, spoelstroom en uitgang duidelijk.

### Hoofdstuk 12 — MEMS
- **H12.1 Capacitieve MEMS-accelerometer (Figuur 12.1):** duid de bewegende vingers en $C_{S1} < C_{S2}$ duidelijker aan op de figuur.
- **H12.1 MEMS-vibratiesensor (Figuur 12.5):** duid het **overlappend oppervlak $A$** aan op de figuur.
- **H12.3 MEMS-gyroscope (Figuur 12.9):** de rode nummers (①, ②, ③, ④) renderen slecht/te klein → vergroten en scherper maken.
- **H12.4 Piëzoresistieve MEMS-druksensor (Figuur 12.13):** voeg een klein zijaanzicht-schetsje van het doorbuigende membraan toe waarop je ziet waarom $R_1, R_2$ (rand) en $R_3, R_4$ (midden) tegengesteld vervormen.

### Hoofdstuk 13 — Druksensoren `[HOOG]`
- **H13.1 Meetmethodes (Figuur 13.1):** maak de figuur met de 3 drukreferenties (absoluut, gage, differentieel) groter en zet ze als wrapfigure naast de bullets.
- **H13.2.3 Ingeklemd membraan met rekstroken:**
  - **Visuele figuur tekenen:** zijaanzicht (midden bol/convex = trek $+\Delta R$, rand hol/concave = druk $-\Delta R$) + bovenaanzicht (radiaal $S_r$ aan de rand vs. tangentieel $S_t$ in het midden, plus waaiers/spiralen van de rosette).
  - Betere intuïtieve uitleg (vastgeklemd deksel + waarom $S_r$ aan de rand $1/\nu$ keer groter is dan $S_t$ + waarom enkel lineair bij kleine $y_c/d$).
  - Schrap de dubbele 7-regelige `met:`-lijst onder de rosette-formule; benadruk enkel de valkuil dat $t$ de **membraandikte** is.
- **H13.2.6 Optische druksensor:** zorg dat Figuur 13.11 netjes en duidelijk bij de uitleg over de referentiefotodiode staat.

### Hoofdstuk 14 — Kracht- en torsiesensoren
- **H14.1 Tweede-ordesysteem (Figuur 14.2):** herstel de weggevallen aanduidingen op de figuur en zet er een klein resonantie-/bodediagram naast (gerichte visuele herhaling helpt hier).
- **H14.2.1 Load cell op trek/druk:** zet de eenheid $[\text{V/N}]$ duidelijk bij de gevoeligheidsformule $S = V_o / F$.
- **H14.2.2 Load cell op buiging:**
  - **Schets de buiging** (bovenkant trek $+\Delta R$, onderkant druk $-\Delta R$, neutrale lijn).
  - Kort de overbodige, herhalende tekst rond de tabel en gevoeligheidsformule in.
- **H14.2.3 5-stappenplan:** schrijf $V_o = V_{ex} \frac{1+\nu}{2} \frac{\Delta R}{R}$ als een propere breuk i.p.v. onleesbare inline tekst.
- **H14.2.4 LVDT-krachtsensor:** duid op de figuur aan waar de kracht aangrijpt, wat verplaatst en hoe de LVDT (1 centrale kern + 2 buitenkernen/spoelen) gepositioneerd is.
- **H14.2.5 Dubbele balk en S-balk:** voeg een **2D-schets van de S-vormige buiging** toe zodat je ziet waarom strookjes 1,3 en 2,4 tegengesteld (trek/druk) vervormen, en duid de kracht $F$ duidelijk aan.
- **H14.2.6 Balk met halfgeleiderrekstroken:** voeg een figuur toe (ontbreekt nu).
- **H14.3.1 Torque transducer (Figuur 14.10):** teken een propere **2D-schets** met koppel $M$, krachten en vervorming (welke unbonded draden langer/korter worden).

### Hoofdstuk 15 — Debietsensoren `[HOOG — GRONDIG HERSCHRIJVEN]`
- Maak het hele hoofdstuk compacter en scanbaarder (schrap dubbele `met:`-lijsten en lange proza-blokken).
- **H15.2.2 Drukmeetpunten (Figuur 15.3):** duid op elke tekening (bv. in rood) duidelijk aan **waar de taps liggen** (flange, vena-contracta, pipe taps).
- **H15.2.2 Discharge coefficient ($C_d$):** herhaal/licht de formules $C_d = Q_a / Q_t$ en $\beta = d_{\text{orifice}} / d_{\text{pipe}}$ duidelijk uit (niet verstopt laten in tekst/figuur).
- **H15.4 Elektromagnetische debietmeter:**
  - Toon de spanningsdeler-berekening $U_{\text{in}} = e \frac{R_{\text{in}}}{R_{\text{in}} + R_{\text{fluid}}}$ direct naast het vervangschema (Figuur 15.10).
  - Zet de 4-stappen evolutie van het magneetveld (DC → AC-sinus → AC-blokgolf → trapezium met $dB/dt = 0$ op het plateau) in 4 strakke bullets.
  - Benadruk de examenvraag over geleidbaarheid ($\sigma \ge 5\ \mu\text{S/cm}$; mazout/olie/benzine werken niet).

### Hoofdstuk 16 — Temperatuursensoren `[HOOG — GRONDIG HERSCHRIJVEN]`
- Zet het grote overzicht van de 4 types (thermokoppel, RTD, thermistor, halfgeleider) of een duidelijke structuur logisch in, zodat je het bos door de bomen ziet.
- **H16.2.3 Kabelweerstand RTD:** verwijs niet enkel naar H17.4 — **herhaal de schema's** (3-draads en 4-draads Kelvin) hier al met duidelijke aanduidingen (stroomdraden vs. stroomloze meetdraden) en het contrast met self-heating (stroompulsen).
- **H16.3 Thermistoren (PTC/NTC):** plaats kleine wrapfig-grafieken ($R$ vs. $T$) direct naast de uitleg.
- **H16.3.1 Junctiesensoren & H16.5 Thermokoppels:** **grondig vereenvoudigen en stap voor stap opbouwen** (Ruben haakt hier af). Maak glashelder:
  1. Waarom één junctie op een voltmeter extra ongewenste metaalovergangen geeft.
  2. Waarom je dus altijd **twee juncties** hebt en enkel een **temperatuurverschil** $T_1 - T_2$ meet.
  3. Waarom je de referentietemperatuur $T_2$ (cold junction) altijd moet kennen (ijsbad of isotherm blok met aparte sensor).
- **H16.5.3 Cold junction compensation:** haal Figuren 16.15, 16.16 en 16.17 uit elkaar en plaats elke figuur direct bij haar eigen uitleg (niet gestapeld onderaan).

### Hoofdstuk 17–21 — Signal conditioning, DAC, ADC, Sampling, Interfacing
- Pas dezelfde globale opschoning toe: inline figuren, geen dubbele `met:`-lijsten, korte alinea's ($\le 80$ woorden), geen 2-kolomstabellen voor één item, en behoud alle examentips (CMRR, 4–20 mA live zero, 0.5 LSB vs. 1 LSB, Nyquist $f_s > 2f_{\max}$, I2C pull-up, MQTT lightweight).

---

## 3. Verplichte kwaliteitspoort vóór oplevering

1. **Plan eerst (`OUTLINE.md`):** maak vóór het herschrijven een intern plan (niet in de PDF) met examengewogen lengtebudget per hoofdstuk en waar elk begrip eenmalig wordt uitgelegd.
2. **Linter draaien:** run `scripts/stijlcheck.py` op elk `.typ`-bestand en werk alle echte meldingen weg (lange alinea's, triviale `met:`, zwevende/gestapelde `#figure`, voor-/nadelentabellen).
3. **Visuele PDF-check:** compileer naar PDF, render pagina's en controleer dat:
   - geen enkele figuur los onderaan een sectie hangt,
   - alle zelfgemaakte/geannoteerde figuren scherp en leesbaar zijn (geen slecht gerenderde nummers of te kleine grafieken zoals Figuur 11.1 en 12.9),
   - geen enkele formule een notatiefout bevat ($\ddot{x}_i$ vs. $\dot{x}_i$, inline breuken).