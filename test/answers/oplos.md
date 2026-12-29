**Student:** Toon oplossing: balk van 2 m op steunpunten A en B, puntlast 6 kN op 0,5 m van A. Bereken R_A en R_B.

**Tutor (Gemini Helium):**

**Gegeven:**
- Balklengte: $L = 2\ \text{m}$
- Puntlast naar beneden: $F = 6\ \text{kN}$
- Afstand van steunpunt $A$ tot de puntlast: $a = 0{,}5\ \text{m}$
- *Aanname:* de balk is gewichtloos en de steunpuntsreacties $R_A$ en $R_B$ zijn naar boven gericht.

**Gevraagd:**
- $R_A$
- $R_B$

**Methode:**
De balk is in statisch evenwicht, dus de som van alle verticale krachten en de som van alle momenten rond een willekeurig punt zijn gelijk aan nul. Omdat er twee onbekenden zijn ($R_A$ en $R_B$) en er twee bruikbare evenwichtsvergelijkingen gelden ($\sum M_A = 0$ en $\sum F_y = 0$), ligt de oplossing eenduidig vast. Let goed op de tekenconventie voor het moment: in deze uitwerking zijn momenten tegen de klok in positief, en krachten naar boven positief.

**Oplossing:**

**Stap 1: momentenevenwicht rond $A$**
Door het moment rond steunpunt $A$ te nemen, valt de onbekende $R_A$ weg en kun je $R_B$ rechtstreeks berekenen.

$$\sum M_A = 0 \implies R_B \cdot L - F \cdot a = 0 \tag{1}$$

$$R_B = \frac{F \cdot a}{L}$$

$$R_B = \frac{6\ \text{kN} \cdot 0{,}5\ \text{m}}{2\ \text{m}} = 1{,}5\ \text{kN}$$

**Stap 2: verticaal krachtenevenwicht**
Met de gevonden waarde voor $R_B$ volgt $R_A$ uit het evenwicht van de verticale krachten.

$$\sum F_y = 0 \implies R_A + R_B - F = 0 \tag{2}$$

$$R_A = F - R_B$$

$$R_A = 6\ \text{kN} - 1{,}5\ \text{kN} = 4{,}5\ \text{kN}$$

**Controle:**
Beide reacties zijn positief (dus effectief naar boven gericht), hun som is $4{,}5\ \text{kN} + 1{,}5\ \text{kN} = 6\ \text{kN} = F$, en omdat de last dichter bij $A$ aangrijpt dan bij $B$, klopt het dat $R_A > R_B$.
