**Student:** Leg uit hoe drie stilstaande spoelen een draaiveld maken.

**Tutor (Gemini Helium, previous version):**

![figuur](img/draaiveld.png)

De figuur toont hoe drie stilstaande statorwikkelingen samen een draaiveld maken: de drie schuivers (①) stellen de faseverschoven stromen voor, de spoelen (②) liggen vast op 120° van elkaar waardoor hun afzonderlijke veldgolfpieken (③) ook 120° verschoven liggen, en de optelling van die drie staande golven draait als één golf met constante grootte rond de luchtspleet (④).

### Stap 1: één spoel maakt enkel een wisselveld
Een enkele stilstaande spoel op plaats $\theta = 0\ \text{rad}$ wekt in de luchtspleet een veld op dat in de ruimte sinusvormig verdeeld is. Omdat de spoel zelf niet beweegt, kan dat veld alleen maar groeien, nul worden en omkeren op dezelfde plaats. Dat is een staande golf (*wisselveld*):

$$B_a(t, \theta) = \hat{B} \cdot \sin(\omega_s t) \cdot \cos(\theta)$$

Hierin is $\hat{B}$ de maximale magnetische fluxdichtheid in $\text{T}$, $\omega_s = 2\pi f$ de elektrische hoekfrequentie van het net in $\text{rad/s}$, $t$ de tijd in $\text{s}$ en $\theta$ de hoekpositie langs de luchtspleet in $\text{rad}$.

### Stap 2: drie spoelen op 120° met driefasenstroom
In de stator liggen drie identieke wikkelingen vast op $0$, $\frac{2\pi}{3}$ en $\frac{4\pi}{3}\ \text{rad}$ van elkaar (②). Door elke spoel vloeit een wisselstroom die eveneens $\frac{2\pi}{3}\ \text{rad}$ in de tijd verschoven is (①):

$$i_a(t) = \hat{I}\sin(\omega_s t), \qquad i_b(t) = \hat{I}\sin\!\left(\omega_s t - \frac{2\pi}{3}\right), \qquad i_c(t) = \hat{I}\sin\!\left(\omega_s t - \frac{4\pi}{3}\right)$$

Doordat de spoelen ruimtelijk én hun stromen in de tijd 120° verschoven zijn, krijg je drie staande golven waarvan de pieken in de ruimte op $0$, $\frac{2\pi}{3}$ en $\frac{4\pi}{3}\ \text{rad}$ staan (③):

$$B_a(t, \theta) = \hat{B}\sin(\omega_s t)\cos(\theta)$$

$$B_b(t, \theta) = \hat{B}\sin\!\left(\omega_s t - \frac{2\pi}{3}\right)\cos\!\left(\theta - \frac{2\pi}{3}\right)$$

$$B_c(t, \theta) = \hat{B}\sin\!\left(\omega_s t - \frac{4\pi}{3}\right)\cos\!\left(\theta - \frac{4\pi}{3}\right)$$

### Stap 3: hoe de optelling een lopende golf wordt
Neem als concreet moment $\omega_s t = \frac{\pi}{2}\ \text{rad}$. Dan is $i_a$ maximaal ($+1$), terwijl $i_b$ en $i_c$ allebei negatief zijn ($-0{,}5$). De rode vector wijst volledig omhoog met lengte $1$, en de gele en blauwe vector keren om zodat ze schuin omhoog wijzen met lengte $0{,}5$. Hun horizontale delen heffen elkaar op en hun verticale delen geven elk $0{,}5 \cdot \cos 60^\circ = 0{,}25$ extra omhoog, zodat de som precies $\frac{3}{2}$ bedraagt in de richting van spoel a.

Algemeen kun je elke term opsplitsen met de goniometrische identiteit $\sin A \cos B = \frac{1}{2}\big[\sin(A - B) + \sin(A + B)\big]$:

$$B_a(t, \theta) = \frac{\hat{B}}{2}\sin(\omega_s t - \theta) + \frac{\hat{B}}{2}\sin(\omega_s t + \theta)$$

$$B_b(t, \theta) = \frac{\hat{B}}{2}\sin(\omega_s t - \theta) + \frac{\hat{B}}{2}\sin\!\left(\omega_s t + \theta - \frac{4\pi}{3}\right)$$

$$B_c(t, \theta) = \frac{\hat{B}}{2}\sin(\omega_s t - \theta) + \frac{\hat{B}}{2}\sin\!\left(\omega_s t + \theta - \frac{2\pi}{3}\right)$$

De eerste termen zijn in alle drie de vergelijkingen identiek en tellen dus op tot $\frac{3}{2}$. De tweede termen zijn drie even grote sinussen die exact $120^\circ$ verschoven zijn, waardoor hun som op elk tijdstip $0\ \text{T}$ is.

### Resultaat
Wat overblijft is het totale luchtspleetveld:

$$B_{\text{tot}}(t, \theta) = \frac{3}{2}\,\hat{B}\,\sin(\omega_s t - \theta)$$

De piek van dit veld ligt waar $\omega_s t - \theta = \frac{\pi}{2}\ \text{rad}$, dus op $\theta(t) = \omega_s t - \frac{\pi}{2}$. Daardoor draait één veld met constante amplitude $\frac{3}{2}\hat{B}$ en constante hoeksnelheid $\omega_s$ rond de stilstaande spoelen (④).

*Opmerking: lesvideo-transcripts, vaknotities en de animatie van het draaiveld waren hier niet beschikbaar, dus ik kon enkel de aangeleverde slidepagina's gebruiken.*
