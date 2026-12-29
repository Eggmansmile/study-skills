**Student:** Leg uit hoe drie stilstaande spoelen een draaiveld maken.

**Tutor (Gemini Helium):**

![figuur](img/draaiveld.png)

Drie stilstaande spoelen wekken een draaiveld met constante grootte en hoeksnelheid op doordat ze zowel in de ruimte als in de tijd $120^\circ$ ($\frac{2\pi}{3}\ \text{rad}$) tegenover elkaar verschoven zijn.

De figuur toont het ruimtelijke gedeelte: de drie spoelen liggen bij ① onder hoeken van $120^\circ$ rond de *airgap*, en hun magnetische pieken bij ③ liggen dus op $\theta = 0$, $\frac{2\pi}{3}$ en $\frac{4\pi}{3}\ \text{rad}$. De drie schuifregelaars bij ② stellen de stromen $i_a$, $i_b$ en $i_c$ door die spoelen voor.

Eén stilstaande spoel met een wisselstroom maakt enkel een *alternating field* (een staande golf). Het veld wisselt daar in sterkte en teken, maar de piek blijft steeds op dezelfde plaats staan.

Zetten we de drie spoelen in de ruimte $120^\circ$ uit elkaar en sturen we er drie wisselstromen door die in de tijd $120^\circ$ na elkaar komen, dan krijgen we:

$$i_a(t) = \hat{I} \cdot \sin(\omega_s t)$$

$$i_b(t) = \hat{I} \cdot \sin\!\left(\omega_s t - \frac{2\pi}{3}\right)$$

$$i_c(t) = \hat{I} \cdot \sin\!\left(\omega_s t - \frac{4\pi}{3}\right)$$

Hierbij is $\hat{I}$ de piekstroom in $\text{A}$, $\omega_s$ de elektrische hoekfrequentie in $\text{rad/s}$ en $t$ de tijd in $\text{s}$.

Elke spoel maakt in de *airgap* een veld dat recht evenredig is met haar eigen stroom en cosinusvormig verdeeld is over de omtrekhoek $\theta$ (in $\text{rad}$). Met $\hat{B}$ de piekwaarde van de magnetische fluxdichtheid van één spoel in $\text{T}$ geeft dit:

$$B_a(t, \theta) = \hat{B} \cdot \sin(\omega_s t) \cdot \cos(\theta)$$

$$B_b(t, \theta) = \hat{B} \cdot \sin\!\left(\omega_s t - \frac{2\pi}{3}\right) \cdot \cos\!\left(\theta - \frac{2\pi}{3}\right)$$

$$B_c(t, \theta) = \hat{B} \cdot \sin\!\left(\omega_s t - \frac{4\pi}{3}\right) \cdot \cos\!\left(\theta - \frac{4\pi}{3}\right)$$

Volgens superpositie tellen de drie deelvelden samen op tot het totale veld $B_{\text{tot}}(t, \theta)$. We herschrijven elk product met $\sin(A)\cos(B) = \frac{1}{2}\big[\sin(A - B) + \sin(A + B)\big]$:

$$B_{\text{tot}}(t, \theta) = \frac{\hat{B}}{2}\left[3\sin(\omega_s t - \theta) + \sin(\omega_s t + \theta) + \sin\!\left(\omega_s t + \theta - \frac{4\pi}{3}\right) + \sin\!\left(\omega_s t + \theta - \frac{8\pi}{3}\right)\right]$$

De drie termen met $(\omega_s t + \theta)$ hebben dezelfde amplitude en zijn steeds $\frac{2\pi}{3}\ \text{rad}$ ($120^\circ$) verschoven, waardoor hun som nul wordt. De drie termen met $(\omega_s t - \theta)$ zijn precies in fase, waardoor ze samen $3\sin(\omega_s t - \theta)$ vormen:

$$B_{\text{tot}}(t, \theta) = \frac{3}{2}\hat{B} \cdot \sin(\omega_s t - \theta)$$

Het totale veld behoudt dus een constante amplitude $\frac{3}{2}\hat{B}$ en de piek verplaatst zich met $\omega_s t - \theta = \text{constant}$, waardoor de hoek $\theta$ gelijkmatig toeneemt met hoeksnelheid $\omega_s$ in de zin van ④ (tegenwijzerzin: van fase a over fase b naar fase c).

Als concreet voorbeeld nemen we het ogenblik $\omega_s t = \frac{\pi}{2}\ \text{rad}$. Dan is $i_a = \hat{I}$ en zijn $i_b = i_c = -\frac{1}{2}\hat{I}$, zodat fase a een veld $+\hat{B}$ bij $\theta = 0$ maakt en de twee andere spoelen samen $2 \cdot \left(-\frac{1}{2}\hat{B}\right)\cos(120^\circ) = +\frac{1}{2}\hat{B}$ in dezelfde richting bijdragen, wat opnieuw $\frac{3}{2}\hat{B}$ oplevert (hun dwarscomponenten heffen elkaar op). Een derde periode later is $i_b = \hat{I}$ en wijst dezelfde piek $\frac{3}{2}\hat{B}$ naar $\theta = \frac{2\pi}{3}\ \text{rad}$, dus de piek is zonder enige beweging van de spoelen meegedraaid.
