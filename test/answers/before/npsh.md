**Student:** Wat is NPSH van een pomp?

**Tutor (Gemini Helium, previous version):**

NPSH (*Net Positive Suction Head*) zegt hoeveel meter vloeistofkolom de druk aan de pompinlaat boven de dampspanning ligt, zodat je weet hoe ver je van koken (cavitatie) zit.

![figuur](img/npsh.png)

De druk daalt het sterkst in ③. Blijft ze daar boven de dampspanning (①), dan krijg je geen bellen; zakt ze eronder (②), dan ontstaat er cavitatie.

$$\text{NPSH} = \frac{p_{\text{zuig}} + \frac{1}{2}\rho v^2 - p_{\text{damp}}}{\rho \cdot g}$$

Hierbij zijn $p_{\text{zuig}}$ de zuigdruk ($\text{Pa}$), $\rho$ de dichtheid ($\text{kg/m}^3$), $v$ de stroomsnelheid ($\text{m/s}$), $p_{\text{damp}}$ de dampspanning ($\text{Pa}$) en $g = 9{,}81\ \text{m/s}^2$.

Je installatie levert NPSHA en de pomp eist NPSHR. Voor een veilige werking moet $\text{NPSHA} > \text{NPSHR} + \text{veiligheidsmarge}$: levert de leiding $3\ \text{m}$ en eist de pomp $2\ \text{m}$, dan heb je $1\ \text{m}$ marge.
