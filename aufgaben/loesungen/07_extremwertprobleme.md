# Lösungen zu Rezept 07: Extremwertprobleme

> Lösungen zum [Übungssatz 07](../07_extremwertprobleme.md). Verfahren: [Rezept 07: Extremwertprobleme](../../rezepte/07_extremwertprobleme.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Produkt mit Nebenbedingung (5 BE, ohne Hilfsmittel)

**a)** Die Nebenbedingung $x + y = 12$ wird nach $y$ aufgelöst: $y = 12 - x$. Einsetzen in das Produkt:

$$p(x) = x^2 \cdot (12 - x) = 12x^2 - x^3$$

Beide Zahlen dürfen nicht negativ sein. Aus $x \geq 0$ und $12 - x \geq 0$ folgt $0 \leq x \leq 12$.

**Ergebnis a):** $p(x) = 12x^2 - x^3$, $D = [0;12]$

**b)** $p'(x) = 24x - 3x^2 = 3x \cdot (8 - x)$

$p'(x) = 0$ liefert $x = 0$ oder $x = 8$.

Für $0 < x < 8$ ist $p'(x) > 0$, für $8 < x < 12$ ist $p'(x) < 0$. Also steigt $p$ bis zur Stelle $8$ und fällt danach. Dort liegt der größte Wert im ganzen Definitionsbereich.

$y = 12 - 8 = 4$ und $p(8) = 64 \cdot 4 = 256$.

**Ergebnis b):** $x = 8$, $y = 4$, größter Wert $256$

**Typischer Fehler:** Der Zusammenhang $x + y = 12$ wird erst nach dem Ableiten verwendet, und $x^2 \cdot y$ wird abgeleitet, als wäre $y$ eine feste Zahl. Zuerst muss die Zielfunktion von einer einzigen Variablen abhängen.

### Aufgabe 2: Rechteck unter einer Parabel (5 BE, ohne Hilfsmittel)

**a)** Wegen der Symmetrie zur $y$-Achse reicht das Rechteck von $-u$ bis $u$, seine Breite ist $2u$. Die Höhe ist die $y$-Koordinate von $P$, also $f(u) = 12 - u^2$.

$$A(u) = 2u \cdot (12 - u^2) = 24u - 2u^3$$

**Ergebnis a):** Breite mal Höhe des Rechtecks ergibt den angegebenen Term.

**b)** Zielfunktion ist $A(u) = 24u - 2u^3$ mit der Ableitung $A'(u) = 24 - 6u^2$.

$A'(u) = 0$ bedeutet $u^2 = 4$, wegen $u > 0$ also $u = 2$. Dieser Wert liegt im Definitionsbereich, denn $2 < 2\sqrt{3}$.

Für $0 < u < 2$ ist $A'(u) > 0$, für $2 < u < 2\sqrt{3}$ ist $A'(u) < 0$. Also ist das Maximum global.

$$A(2) = 48 - 16 = 32$$

**Ergebnis b):** $u = 2$, größter Flächeninhalt $32$

**Typischer Fehler:** Als Breite wird $u$ statt $2u$ angesetzt. Die Stelle des Maximums bleibt dabei zufällig gleich, der Flächeninhalt ist aber nur halb so groß. Der vorgegebene Term in a) zeigt den Fehler.

### Aufgabe 3: Größter Wert auf einem Intervall (5 BE, ohne Hilfsmittel)

**a)** $f'(x) = 3x^2 - 12 = 3 \cdot (x - 2) \cdot (x + 2)$

$f'(x) = 0$ liefert $x = -2$ oder $x = 2$. Beide Stellen liegen im Intervall. Der größte und der kleinste Wert können nur an diesen Stellen oder an den Rändern auftreten:

- $f(-3) = -27 + 36 + 5 = 14$
- $f(-2) = -8 + 24 + 5 = 21$
- $f(2) = 8 - 24 + 5 = -11$
- $f(5) = 125 - 60 + 5 = 70$

Der größte Wert wird am rechten Rand angenommen.

**Ergebnis a):** größter Wert $70$, kleinster Wert $-11$

**b)** Bei $-2$ liegt ein lokales Maximum mit dem Wert $21$, danach fällt $f$ bis zur Stelle $2$ und steigt dann wieder. Gesucht ist die Stelle rechts von $2$, an der $f$ den Wert $21$ erneut erreicht:

$$x^3 - 12x + 5 = 21$$

$$x^3 - 12x - 16 = 0$$

Die Stelle $-2$ ist wegen der waagrechten Tangente eine doppelte Lösung. Abspalten von $(x + 2)^2 = x^2 + 4x + 4$ ergibt

$$(x + 2)^2 \cdot (x - 4) = 0$$

Also ist $x = 4$ die gesuchte Stelle. Kontrolle: $f(4) = 64 - 48 + 5 = 21$. Für $b > 4$ kommen größere Werte als $21$ vor.

**Ergebnis b):** $b = 4$

**Typischer Fehler:** In a) wird das lokale Maximum $21$ als größter Wert angegeben, ohne die Ränder zu prüfen. Die Berechnung von $f(5)$ zeigt, dass am Rand ein größerer Wert auftritt.

### Aufgabe 4: Offenes Aquarium (5 BE, ohne Hilfsmittel)

**a)** Nebenbedingung: $a^2 \cdot h = 32$, also $h = \frac{32}{a^2}$.

Ohne Deckel besteht die Glasfläche aus der Grundfläche $a^2$ und vier Seitenflächen mit je $a \cdot h$:

$$O(a) = a^2 + 4a \cdot \frac{32}{a^2} = a^2 + \frac{128}{a}$$

**Ergebnis a):** Grundfläche und vier Seitenflächen ergeben zusammen mit der Bedingung für das Volumen den angegebenen Term.

**b)** Zielfunktion ist $O(a) = a^2 + \frac{128}{a}$ mit der Ableitung $O'(a) = 2a - \frac{128}{a^2}$.

$O'(a) = 0$ bedeutet $2a^3 = 128$, also $a^3 = 64$ und $a = 4$.

$O''(a) = 2 + \frac{256}{a^3}$ ist für alle $a > 0$ positiv. Also ist $O'$ streng monoton steigend und wechselt nur bei $4$ das Vorzeichen, und zwar von minus nach plus. Das Minimum ist damit global.

$h = \frac{32}{16} = 2$

**Ergebnis b):** Das Aquarium hat die Seitenlänge $a = 4\,\mathrm{dm}$ und die Höhe $h = 2\,\mathrm{dm}$.

**Typischer Fehler:** Es wird mit zwei Grundflächen gerechnet, obwohl der Deckel fehlt. Dann entsteht $2a^2$ statt $a^2$ und als Ergebnis ein Würfel. Der vorgegebene Term in a) deckt das auf.

## Stufe 2: Abiturniveau

### Aufgabe 5: Beschädigte Glasscheibe (9 BE, mit Hilfsmitteln)

**a)** Die Gerade durch $(60 \mid 60)$ und $(80 \mid 50)$ hat die Steigung

$$\frac{50 - 60}{80 - 60} = -\frac{1}{2}$$

Ansatz $y = -\frac{1}{2}x + t$. Einsetzen von $(60 \mid 60)$ ergibt $60 = -30 + t$, also $t = 90$. Die Bruchkante liegt auf der Geraden mit der Gleichung $y = 90 - \frac{1}{2}x$, und zwar für $60 \leq x \leq 80$.

Das Rechteck hat die Breite $x$ und die Höhe $90 - \frac{1}{2}x$:

$$A(x) = x \cdot \left(90 - \frac{1}{2}x\right) = 90x - \frac{1}{2}x^2$$

**Ergebnis a):** Breite mal Höhe ergibt mit der Geradengleichung der Bruchkante den angegebenen Term.

**b)** Zielfunktion ist $A(x) = 90x - \frac{1}{2}x^2$ mit der Ableitung $A'(x) = 90 - x$. Die Nullstelle $90$ liegt außerhalb des Definitionsbereichs. Für $60 \leq x \leq 80$ gilt $A'(x) \geq 10 > 0$, also ist $A$ dort streng monoton steigend. Der größte Wert wird am rechten Rand angenommen, also für $x = 80$.

Höhe: $90 - 40 = 50$. Flächeninhalt: $A(80) = 7200 - 3200 = 4000$.

**Ergebnis b):** Das größte Rechteck ist $80\,\mathrm{cm}$ breit und $50\,\mathrm{cm}$ hoch. Sein Flächeninhalt beträgt $4000\,\mathrm{cm}^2$.

**c)** Steigung der neuen Bruchkante: $\frac{30 - 60}{80 - 50} = -1$. Einsetzen von $(50 \mid 60)$ ergibt die Gleichung $y = 110 - x$ für $50 \leq x \leq 80$.

$$B(x) = x \cdot (110 - x) = 110x - x^2$$

$B'(x) = 110 - 2x$ ist null für $x = 55$. Dieser Wert liegt im Intervall. Für $x < 55$ ist $B'$ positiv, für $x > 55$ negativ, also ist das Maximum global. Die Höhe ist $110 - 55 = 55$.

Randvergleich zur Kontrolle: $B(50) = 3000$, $B(55) = 3025$ und $B(80) = 2400$.

**Ergebnis c):** Das größte Rechteck ist $55\,\mathrm{cm}$ breit und $55\,\mathrm{cm}$ hoch.

**Typischer Fehler:** In b) wird mit der Nullstelle $90$ der Ableitung weitergerechnet. Ein $90\,\mathrm{cm}$ breites Rechteck passt aber nicht in eine $80\,\mathrm{cm}$ breite Scheibe. Liegt die Nullstelle außerhalb des Definitionsbereichs, entscheidet das Monotonieverhalten über den Rand.

### Aufgabe 6: Kürzester Abstand (7 BE, ohne Hilfsmittel)

**a)** Die Differenz der $x$-Koordinaten ist $u - 4$, die der $y$-Koordinaten ist $\sqrt{u}$. Satz des Pythagoras:

$$d(u) = \sqrt{(u - 4)^2 + \left(\sqrt{u}\right)^2} = \sqrt{u^2 - 8u + 16 + u} = \sqrt{u^2 - 7u + 16}$$

**Ergebnis a):** Der Satz des Pythagoras mit den Koordinatendifferenzen liefert den angegebenen Term.

**b)** Die Wurzelfunktion ist streng monoton steigend. Der Abstand ist also genau dort am kleinsten, wo der Radikand am kleinsten ist:

$$s(u) = u^2 - 7u + 16$$

$s'(u) = 2u - 7$ ist null für $u = \frac{7}{2}$. Wegen $s''(u) = 2 > 0$ ist $s$ eine nach oben geöffnete Parabel, das Minimum ist global.

$$s\left(\frac{7}{2}\right) = \frac{49}{4} - \frac{49}{2} + 16 = \frac{49 - 98 + 64}{4} = \frac{15}{4}$$

Der kleinste Abstand ist $\sqrt{\frac{15}{4}} = \frac{\sqrt{15}}{2}$. Der Punkt hat die $y$-Koordinate $\sqrt{\frac{7}{2}}$.

**Ergebnis b):** $P\left(\frac{7}{2} \mid \sqrt{\frac{7}{2}}\right)$, kleinster Abstand $\frac{\sqrt{15}}{2}$

**c)** Für den Punkt $Q_c$ lautet der Radikand

$$(u - c)^2 + u = u^2 - (2c - 1) \cdot u + c^2$$

Der Graph ist eine nach oben geöffnete Parabel mit dem Scheitel an der Stelle $c - \frac{1}{2}$. Zugelassen ist nur $u \geq 0$.

- Für $c - \frac{1}{2} \leq 0$ steigt der Radikand auf dem ganzen Definitionsbereich, der kleinste Wert liegt am Rand bei $0$, also im Ursprung.
- Für $c - \frac{1}{2} > 0$ liegt das Minimum an einer positiven Stelle, also nicht im Ursprung.

Zusammen mit $c > 0$ folgt $0 < c \leq \frac{1}{2}$.

**Ergebnis c):** $c \in \left]0;\frac{1}{2}\right]$

**Typischer Fehler:** In c) wird nur die Ableitung an der Stelle $0$ gleich null gesetzt. Das liefert allein $c = \frac{1}{2}$. Ein Minimum am Rand braucht aber keine waagrechte Tangente, deshalb gehören auch die kleineren Werte von $c$ dazu.

### Aufgabe 7: Eintrittspreis (9 BE, mit Hilfsmitteln)

**a)** Jeder Besucher zahlt $p$ Euro und verursacht $4$ Euro Kosten, je Besucher bleiben also $p - 4$ Euro. Multipliziert mit der Besucherzahl $n(p)$ ergibt sich

$$G(p) = (p - 4) \cdot n(p) = 1000 \cdot (p - 4) \cdot \mathrm{e}^{-0{,}05p}$$

**Ergebnis a):** Der Überschuss ist das Produkt aus dem Überschuss je Besucher und der Besucherzahl.

**b)** Zielfunktion ist $G(p) = 1000 \cdot (p - 4) \cdot \mathrm{e}^{-0{,}05p}$. Produkt- und Kettenregel:

$$G'(p) = 1000 \cdot \mathrm{e}^{-0{,}05p} + 1000 \cdot (p - 4) \cdot (-0{,}05) \cdot \mathrm{e}^{-0{,}05p}$$

$$G'(p) = 1000 \cdot \mathrm{e}^{-0{,}05p} \cdot (1 - 0{,}05p + 0{,}2) = 1000 \cdot \mathrm{e}^{-0{,}05p} \cdot (1{,}2 - 0{,}05p)$$

Der Faktor mit der e-Funktion ist positiv. $G'(p) = 0$ liefert daher $1{,}2 - 0{,}05p = 0$, also $p = 24$.

Für $4 \leq p < 24$ ist $G'(p) > 0$, für $24 < p \leq 60$ ist $G'(p) < 0$. Also ist das Maximum global.

$$G(24) = 1000 \cdot 20 \cdot \mathrm{e}^{-1{,}2} = 20000 \cdot \mathrm{e}^{-1{,}2} \approx 6024$$

**Ergebnis b):** Bei einem Eintrittspreis von $24$ Euro ist der Überschuss am größten. Er beträgt $20000 \cdot \mathrm{e}^{-1{,}2} \approx 6024$ Euro.

**c)** Nun ist nur $4 \leq p \leq 20$ zugelassen. In diesem Bereich ist $G'(p) > 0$, also ist $G$ dort streng monoton steigend, und der größte Wert liegt am rechten Rand bei $20$ Euro.

$$G(20) = 1000 \cdot 16 \cdot \mathrm{e}^{-1} = 16000 \cdot \mathrm{e}^{-1} \approx 5886$$

$$G(24) - G(20) = 20000 \cdot \mathrm{e}^{-1{,}2} - 16000 \cdot \mathrm{e}^{-1} \approx 138$$

**Ergebnis c):** Der Überschuss steigt bis zur erlaubten Obergrenze, der beste Preis ist also $20$ Euro. Der Überschuss ist dann um $20000 \cdot \mathrm{e}^{-1{,}2} - 16000 \cdot \mathrm{e}^{-1} \approx 138$ Euro kleiner.

**Typischer Fehler:** Es werden nur die Einnahmen $p \cdot n(p)$ maximiert. Dann ergibt sich der Preis $20$ Euro, weil die Kosten je Besucher fehlen. In c) wird oft erneut die Ableitung null gesetzt, obwohl die Lösung $24$ nicht mehr zugelassen ist.

### Aufgabe 8: Zylinder im Kegel (7 BE, ohne Hilfsmittel)

**a)** Im Querschnitt liegt über dem Zylinder ein kleiner Kegel mit dem Radius $r$ und der Höhe $12 - h$. Er ist zum ganzen Kegel ähnlich. Nach dem Strahlensatz gilt

$$\frac{12 - h}{r} = \frac{12}{6}$$

Daraus folgt $12 - h = 2r$, also $h = 12 - 2r$. Der Radius ist positiv, und aus $h > 0$ folgt $r < 6$.

**Ergebnis a):** Der Strahlensatz im Querschnitt liefert den Zusammenhang, die Einschränkung folgt aus positivem Radius und positiver Höhe.

**b)** Zielfunktion:

$$V(r) = \pi r^2 \cdot (12 - 2r) = 12\pi r^2 - 2\pi r^3$$

$$V'(r) = 24\pi r - 6\pi r^2 = 6\pi r \cdot (4 - r)$$

$V'(r) = 0$ hat im Bereich $0 < r < 6$ nur die Lösung $r = 4$. Für $0 < r < 4$ ist $V'(r) > 0$, für $4 < r < 6$ ist $V'(r) < 0$. Also ist das Maximum global.

$h = 12 - 8 = 4$ und $V(4) = \pi \cdot 16 \cdot 4 = 64\pi$.

**Ergebnis b):** Der Zylinder hat den Radius $r = 4\,\mathrm{cm}$ und die Höhe $h = 4\,\mathrm{cm}$. Sein Volumen beträgt $64\pi\,\mathrm{cm}^3$.

**c)** Kegelvolumen in $\mathrm{cm}^3$: $\frac{1}{3} \cdot \pi \cdot 6^2 \cdot 12 = 144\pi$. Anteil:

$$\frac{64\pi}{144\pi} = \frac{4}{9}$$

**Ergebnis c):** $\frac{4}{9}$

**Typischer Fehler:** Beim Strahlensatz wird $h$ statt $12 - h$ zum Radius $r$ ins Verhältnis gesetzt, also $h = 2r$. Dann wäre der Zylinder umso höher, je breiter er ist. Der Blick auf die Abbildung zeigt das Gegenteil.

## Stufe 3: Knifflig

### Aufgabe 9: Dreieck aus Tangente und Achsen (7 BE, ohne Hilfsmittel)

**a)** $f'(x) = -\mathrm{e}^{-x}$. Die Tangente im Punkt $P$ hat die Steigung $-\mathrm{e}^{-u}$ und die Gleichung

$$y = -\mathrm{e}^{-u} \cdot (x - u) + \mathrm{e}^{-u} = \mathrm{e}^{-u} \cdot (u + 1 - x)$$

Schnitt mit der $x$-Achse: $u + 1 - x = 0$, also $x = u + 1$. Schnitt mit der $y$-Achse: Für $x = 0$ ist $y = (u + 1) \cdot \mathrm{e}^{-u}$.

Beide Achsenabschnitte sind für $u \geq 0$ positiv. Das Dreieck ist rechtwinklig mit diesen Abschnitten als Katheten:

$$A(u) = \frac{1}{2} \cdot (u + 1) \cdot (u + 1) \cdot \mathrm{e}^{-u} = \frac{1}{2} \cdot (u + 1)^2 \cdot \mathrm{e}^{-u}$$

**Ergebnis a):** Das halbe Produkt der beiden Achsenabschnitte der Tangente ist der angegebene Term.

**b)** Zielfunktion ist $A(u) = \frac{1}{2} \cdot (u + 1)^2 \cdot \mathrm{e}^{-u}$. Produktregel und Ausklammern:

$$A'(u) = (u + 1) \cdot \mathrm{e}^{-u} - \frac{1}{2} \cdot (u + 1)^2 \cdot \mathrm{e}^{-u} = \frac{1}{2} \cdot (u + 1) \cdot (1 - u) \cdot \mathrm{e}^{-u}$$

Für $u \geq 0$ sind $u + 1$ und $\mathrm{e}^{-u}$ positiv, das Vorzeichen ist das von $1 - u$. Also steigt $A$ für $0 \leq u \leq 1$ und fällt für $u \geq 1$. Das Maximum bei $1$ ist global.

$$A(1) = \frac{1}{2} \cdot 4 \cdot \mathrm{e}^{-1} = \frac{2}{\mathrm{e}}$$

**Ergebnis b):** $u = 1$, größter Flächeninhalt $\frac{2}{\mathrm{e}}$

**c)** Für $u \to \infty$ strebt $A(u)$ gegen null, weil die e-Funktion stärker fällt, als der quadratische Term wächst. Der Flächeninhalt wird also beliebig klein. Er ist aber für jedes $u \geq 0$ positiv und erreicht den Wert null nie. Zu jedem Dreieck gibt es daher ein anderes mit kleinerem Flächeninhalt. Auch der Rand $u = 0$ liefert mit $A(0) = \frac{1}{2}$ kein kleinstes Dreieck.

**Ergebnis c):** Es gibt kein Dreieck mit kleinstem Flächeninhalt, denn der Inhalt ist stets positiv und kommt der Null beliebig nahe.

**Typischer Fehler:** In c) wird der Randwert an der Stelle $0$ als kleinster Flächeninhalt angegeben. Der Definitionsbereich ist aber nach rechts unbeschränkt, dort ersetzt der Grenzwert den zweiten Randwert.

### Aufgabe 10: Aussagen beurteilen (5 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $f(x) = x$ im Intervall $[0;1]$. Der größte Funktionswert wird am rechten Rand an der Stelle $1$ angenommen, dort ist aber $f'(1) = 1$. Eine Nullstelle der Ableitung ist nur bei Extremstellen im Inneren des Intervalls notwendig.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Ein Rechteck mit den Seitenlängen $x$ und $y$ und der Diagonalen $d$ erfüllt die Nebenbedingung $x^2 + y^2 = d^2$. Der Flächeninhalt ist genau dann am größten, wenn sein Quadrat am größten ist, weil er positiv ist. Mit $y^2 = d^2 - x^2$ lautet das Quadrat des Flächeninhalts

$$q(x) = x^2 \cdot (d^2 - x^2) = d^2x^2 - x^4$$

$$q'(x) = 2d^2x - 4x^3 = 2x \cdot (d^2 - 2x^2)$$

Für $0 < x < d$ ist $q'$ nur dann null, wenn $x^2 = \frac{d^2}{2}$ gilt. Links davon ist $q'$ positiv, rechts davon negativ, also liegt ein globales Maximum vor. Dann hat auch $d^2 - x^2$, also $y^2$, den Wert $\frac{d^2}{2}$, und wegen positiver Seitenlängen folgt $x = y$. Das Rechteck mit dem größten Flächeninhalt ist ein Quadrat.

**Ergebnis b):** Die Aussage ist wahr.

**Typischer Fehler:** Für b) werden nur einzelne Rechtecke mit einem Quadrat verglichen. Das belegt die Aussage nicht, denn sie bezieht sich auf alle Rechtecke mit dieser Diagonalen.
