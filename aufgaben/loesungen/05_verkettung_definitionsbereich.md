# Lösungen zu Rezept 05: Verkettung und Definitionsbereich

> Lösungen zum [Übungssatz 05](../05_verkettung_definitionsbereich.md). Verfahren: [Rezept 05: Verkettung und Definitionsbereich](../../rezepte/05_verkettung_definitionsbereich.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Maximale Definitionsbereiche (5 BE, ohne Hilfsmittel)

**a)** Das Argument des Logarithmus muss positiv sein: $8 - 2x > 0$, also $2x < 8$ und damit $x < 4$.

**Ergebnis a):** $D_f = ]-\infty;4[$

**b)** Der Radikand darf nicht negativ sein: $3x + 12 \geq 0$, also $x \geq -4$. Die Zahl $-4$ gehört dazu, weil die Wurzel aus null definiert ist.

**Ergebnis b):** $D_g = [-4;\infty[$

**c)** Der Nenner darf nicht null sein. Faktorisieren:

$$x^2 - 2x - 15 = (x + 3) \cdot (x - 5)$$

Der Nenner ist also genau für $x = -3$ und $x = 5$ null.

**Ergebnis c):** $D_h = \mathbb{R} \setminus \{-3; 5\}$

**d)** Die Wurzel verlangt $x - 7 \geq 0$. Weil sie im Nenner steht, darf sie zusätzlich nicht null sein. Zusammen: $x - 7 > 0$, also $x > 7$.

**Ergebnis d):** $D_k = ]7;\infty[$

**Typischer Fehler:** In a) wird beim Teilen durch $-2$ das Ungleichheitszeichen nicht umgedreht. Eine Probe mit $x = 0$ zeigt es sofort: $\ln(8)$ ist definiert, also muss $0$ zu $D_f$ gehören. In d) wird die Zahl $7$ mitgenommen, obwohl der Nenner dort null ist.

### Aufgabe 2: Reihenfolge der Verkettung (5 BE, ohne Hilfsmittel)

**a)** Bei $h$ wird der Term $f(x)$ in $g$ eingesetzt, bei $k$ der Term $g(x)$ in $f$:

$$h(x) = \sqrt{x^2 - 4x}$$

$$k(x) = \left(\sqrt{x}\right)^2 - 4\sqrt{x} = x - 4\sqrt{x}$$

Die Vereinfachung ist erlaubt, weil $\sqrt{x}$ nur für $x \geq 0$ definiert ist.

**Ergebnis a):** $h(x) = \sqrt{x^2 - 4x}$, $k(x) = x - 4\sqrt{x}$

**b)** Für $h$ muss der Radikand mindestens null sein: $x \cdot (x - 4) \geq 0$. Der Graph des Terms $x^2 - 4x$ ist eine nach oben geöffnete Parabel mit den Nullstellen $0$ und $4$. Sie verläuft außerhalb der Nullstellen oberhalb der $x$-Achse. Die Bedingung gilt also für $x \leq 0$ oder $x \geq 4$.

Für $k$ muss nur die innere Funktion $g$ definiert sein, denn in $f$ darf jede reelle Zahl eingesetzt werden. Das verlangt $x \geq 0$.

**Ergebnis b):** $D_h = ]-\infty;0] \cup [4;\infty[$, $D_k = [0;\infty[$

**Typischer Fehler:** Die Reihenfolge wird vertauscht, also $\sqrt{x}$ in $f$ eingesetzt, obwohl $f$ die innere Funktion ist. Bei $D_h$ wird aus $x^2 - 4x \geq 0$ durch Teilen durch $x$ die Bedingung $x \geq 4$ gewonnen. Dabei geht der Teil mit $x \leq 0$ verloren. Die Probe $h(-1) = \sqrt{5}$ deckt das auf.

### Aufgabe 3: Ableiten mit der Kettenregel (5 BE, ohne Hilfsmittel)

**a)** Äußere Funktion: vierte Potenz. Innere Ableitung: $-3$.

$$f'(x) = 4 \cdot (5 - 3x)^3 \cdot (-3) = -12 \cdot (5 - 3x)^3$$

**Ergebnis a):** $f'(x) = -12 \cdot (5 - 3x)^3$

**b)** Die e-Funktion bleibt stehen, die innere Ableitung ist $2x - 6$.

**Ergebnis b):** $g'(x) = (2x - 6) \cdot \mathrm{e}^{x^2 - 6x}$

**c)** Innere Ableitung im Zähler, innere Funktion im Nenner:

**Ergebnis c):** $h'(x) = \frac{8x}{4x^2 + 9}$

**d)** Aus dem Sinus wird der Kosinus mit unverändertem Argument, die innere Ableitung ist $8x$.

**Ergebnis d):** $k'(x) = 8x \cdot \cos(4x^2)$

**e)** Innere Ableitung $6$ und Kürzen mit $2$:

$$p'(x) = \frac{6}{2\sqrt{6x + 5}} = \frac{3}{\sqrt{6x + 5}}$$

**Ergebnis e):** $p'(x) = \frac{3}{\sqrt{6x + 5}}$

**Typischer Fehler:** Die innere Funktion wird beim Ableiten der äußeren gleich mit abgeleitet. So entsteht in d) fälschlich $\cos(8x)$ statt $8x \cdot \cos(4x^2)$. Merkhilfe: Das Argument der äußeren Ableitung ist immer die unveränderte innere Funktion.

### Aufgabe 4: Definitionsbereich aus Eigenschaften (4 BE, ohne Hilfsmittel)

Vorüberlegung: Die Parabel ist nach unten geöffnet. Also ist $f(x) > 0$ zwischen den Nullstellen und $f(x) < 0$ außerhalb.

**a)** Der Logarithmus verlangt $f(x) > 0$. Das gilt genau zwischen den Nullstellen, die Nullstellen selbst gehören nicht dazu.

**Ergebnis a):** $D_g = ]-2;6[$

**b)** Die Wurzel verlangt $f(x) \geq 0$. Im Vergleich zu a) kommen die Nullstellen hinzu.

**Ergebnis b):** $D_h = [-2;6]$

**c)** Der Nenner darf nicht null sein, das Vorzeichen von $f(x)$ spielt keine Rolle.

**Ergebnis c):** $D_k = \mathbb{R} \setminus \{-2; 6\}$

**d)** Die Wurzel im Nenner verlangt $-f(x) > 0$, also $f(x) < 0$. Das gilt genau außerhalb der Nullstellen.

**Ergebnis d):** $D_p = ]-\infty;-2[ \cup ]6;\infty[$

**Typischer Fehler:** Die drei Bedingungen „positiv", „nicht negativ" und „nicht null" werden vermischt. Man merkt es an den Rändern: Setzt man eine Nullstelle von $f$ ein, entsteht bei der Wurzel der Wert null, beim Logarithmus und beim Bruch gibt es dagegen keinen Wert.

## Stufe 2: Abiturniveau

### Aufgabe 5: Logarithmus einer Funktion mit bekanntem Graphen (7 BE, ohne Hilfsmittel)

**a)** Der Logarithmus verlangt $f(x) > 0$. Weil es nur zwei Extrempunkte gibt, ist $f$ links von $T$ streng monoton fallend, zwischen $T$ und $H$ streng monoton steigend und rechts von $H$ streng monoton fallend.

- Für $x < -1$ fällt $f$ auf den Wert $0$ in $T$, die Funktionswerte sind dort also positiv.
- Für $-1 < x < 5$ steigt $f$ vom Wert $0$ auf $4$ und fällt danach bis $5$ auf den Wert $0$, die Funktionswerte sind positiv.
- Für $x > 5$ fällt $f$ weiter, die Funktionswerte sind negativ.

An den Stellen $-1$ und $5$ ist der Funktionswert null, sie gehören nicht zu $D_g$.

**Ergebnis a):** $D_g = ]-\infty;-1[ \cup ]-1;5[$

**b)** An beiden Stellen strebt $f(x)$ gegen null, und zwar durch positive Werte. Der Logarithmus strebt dann gegen $-\infty$.

**Ergebnis b):** $g(x) \to -\infty$ für $x \to -1$, $g(x) \to -\infty$ für $x \to 5^-$

**c)** Kettenregel: $g'(x) = \frac{f'(x)}{f(x)}$. Aus den Angaben zum Punkt $P$ folgen der Funktionswert $2$ und die Steigung $\frac{3}{2}$.

$$g'(1) = \frac{f'(1)}{f(1)} = \frac{\frac{3}{2}}{2} = \frac{3}{4}$$

**Ergebnis c):** $g'(1) = \frac{3}{4}$

**d)** In $D_g$ ist der Nenner von $g'(x) = \frac{f'(x)}{f(x)}$ positiv. Also hat $g'(x)$ dasselbe Vorzeichen wie $f'(x)$, und $g$ hat in $D_g$ dieselben Extremstellen wie $f$. Die Stelle $-1$ gehört nicht zu $D_g$. Es bleibt die Stelle $3$. Dort wechselt $f'$ und damit auch $g'$ das Vorzeichen von plus nach minus. Der Funktionswert ist $g(3) = \ln(4)$.

**Ergebnis d):** Hochpunkt $(3 \mid \ln(4))$

**Typischer Fehler:** In a) wird nur $x < 5$ angegeben und die Stelle $-1$ übersehen, weil der Graph von $f$ dort die Achse nur berührt. Folgefehler in d): Aus dem Tiefpunkt $T$ wird ein Tiefpunkt von $g$, obwohl $\ln(0)$ nicht definiert ist.

### Aufgabe 6: Kettenregel mit einer Wertetabelle (5 BE, ohne Hilfsmittel)

**a)** Von innen nach außen: Der innere Wert an der Stelle $1$ ist $2$. Also ist $h(1)$ der Wert von $g$ an der Stelle $2$, das ist $3$.

Kettenregel: $h'(x) = g'(f(x)) \cdot f'(x)$. An der Stelle $1$ ist der erste Faktor der Wert von $g'$ an der Stelle $2$, also $-3$, und der zweite Faktor ist $3$.

$$h'(1) = g'(2) \cdot f'(1) = -3 \cdot 3 = -9$$

**Ergebnis a):** $h(1) = 3$, $h'(1) = -9$

**b)** Kettenregel: $k'(x) = f'(g(x)) \cdot g'(x)$. Der innere Wert an der Stelle $3$ ist $1$.

$$k'(3) = f'(1) \cdot g'(3) = 3 \cdot (-1) = -3$$

**Ergebnis b):** $k'(3) = -3$

**c)** Kettenregel mit der äußeren Funktion „Quadrat": $p'(x) = 2 \cdot f(x) \cdot f'(x)$.

$$p'(4) = 2 \cdot f(4) \cdot f'(4) = 2 \cdot 1 \cdot (-2) = -4$$

Kettenregel mit der äußeren e-Funktion: $q'(x) = g'(x) \cdot \mathrm{e}^{g(x)}$. Der Exponent ist an der Stelle $4$ gleich $2$, die innere Ableitung ist $3$.

$$q'(4) = 3 \cdot \mathrm{e}^2$$

**Ergebnis c):** $p'(4) = -4$, $q'(4) = 3\mathrm{e}^2$

**Typischer Fehler:** Die äußere Ableitung wird an der Stelle $x$ statt an der Stelle der inneren Funktion abgelesen. In a) stünde dann $g'(1) \cdot f'(1)$ mit dem falschen Wert $-6$.

### Aufgabe 7: Boot am Seil (11 BE, mit Hilfsmitteln)

**a)** Nach $t$ Sekunden ist das Seil $10 - 0{,}5t$ Meter lang. Das Seil ist die Hypotenuse eines rechtwinkligen Dreiecks. Die Katheten sind der Höhenunterschied $2\,\mathrm{m}$ und die waagrechte Entfernung. Nach dem Satz des Pythagoras gilt:

$$a(t) = \sqrt{(10 - 0{,}5t)^2 - 2^2} = \sqrt{100 - 10t + 0{,}25t^2 - 4} = \sqrt{0{,}25t^2 - 10t + 96}$$

**Ergebnis a):** $a(t) = \sqrt{0{,}25t^2 - 10t + 96}$

**b)** Der Radikand darf nicht negativ sein. Seine Nullstellen ergeben sich aus $0{,}25t^2 - 10t + 96 = 0$. Multiplizieren mit $4$ führt auf $t^2 - 40t + 384 = 0$:

$$t_{1/2} = \frac{40 \pm \sqrt{1600 - 1536}}{2} = \frac{40 \pm 8}{2}$$

Also sind die Nullstellen $16$ und $24$. Der Graph des Radikanden ist eine nach oben geöffnete Parabel, der Radikand ist also für $t \leq 16$ und für $t \geq 24$ nicht negativ.

Der Vorgang beginnt bei $t = 0$. Bei $t = 16$ ist das Seil noch $2\,\mathrm{m}$ lang und hängt senkrecht, das Boot hat die Mauer erreicht. Sinnvoll ist also nur der Bereich von $0$ bis $16$.

Für $t \geq 24$ wäre die Seillänge $10 - 0{,}5t$ höchstens $-2$, also negativ. Das ist nicht möglich. Der Term ist dort nur definiert, weil die Seillänge quadriert wird.

**Ergebnis b):** $D = ]-\infty;16] \cup [24;\infty[$, im Sachzusammenhang sinnvoll: $[0;16]$. Im zweiten Teilintervall wäre die Seillänge negativ.

**c)** Abgeleitet wird $a(t) = \sqrt{0{,}25t^2 - 10t + 96}$ mit der Kettenregel, die innere Ableitung ist $0{,}5t - 10$:

$$a'(t) = \frac{0{,}5t - 10}{2\sqrt{0{,}25t^2 - 10t + 96}}$$

$$a'(8) = \frac{4 - 10}{2\sqrt{16 - 80 + 96}} = \frac{-6}{2\sqrt{32}} \approx -0{,}53$$

Das Minuszeichen zeigt, dass die Entfernung abnimmt. Das Boot nähert sich der Mauer nach $8$ Sekunden mit etwa $0{,}53$ Metern pro Sekunde, also etwas schneller, als das Seil eingeholt wird.

**Ergebnis c):** $a'(8) \approx -0{,}53$. Acht Sekunden nach Beginn nimmt die Entfernung zur Mauer mit dieser momentanen Rate (in Metern pro Sekunde) ab.

**d)** Für $t \to 16^-$ strebt der Zähler $0{,}5t - 10$ gegen $-2$. Der Nenner strebt durch positive Werte gegen null. Also wird $a'(t)$ unbeschränkt negativ.

Das Modell sagt damit kurz vor der Mauer eine beliebig große Geschwindigkeit des Boots voraus. Das ist nicht realistisch, denn ein Boot kann nicht beliebig schnell werden.

**Ergebnis d):** $a'(t) \to -\infty$ für $t \to 16^-$. Unmittelbar vor der Mauer beschreibt das Modell den Vorgang nicht realistisch.

**Typischer Fehler:** In b) wird der Definitionsbereich des Terms mit dem sinnvollen Bereich der Sachsituation gleichgesetzt. Ein Term kann auch dort definiert sein, wo die beschriebene Größe keinen Sinn ergibt. In c) fehlt die innere Ableitung, dann ist das Ergebnis positiv und das Boot würde sich entfernen.

### Aufgabe 8: Logarithmus eines Bruchs (6 BE, ohne Hilfsmittel)

**a)** Der Bruch muss positiv sein, also müssen Zähler und Nenner dasselbe Vorzeichen haben.

- Beide positiv: $x > -3$ und $x < 5$, also $-3 < x < 5$.
- Beide negativ: $x < -3$ und $x > 5$. Das ist nicht gleichzeitig möglich.

**Ergebnis a):** $D = ]-3;5[$

**b)** Ableitung der inneren Funktion mit der Quotientenregel:

$$\left[\frac{x + 3}{5 - x}\right]' = \frac{1 \cdot (5 - x) - (x + 3) \cdot (-1)}{(5 - x)^2} = \frac{8}{(5 - x)^2}$$

Kettenregel: Kehrwert der inneren Funktion mal innere Ableitung.

$$f'(x) = \frac{5 - x}{x + 3} \cdot \frac{8}{(5 - x)^2} = \frac{8}{(x + 3) \cdot (5 - x)}$$

**Ergebnis b):** $f'(x) = \frac{8}{(x + 3) \cdot (5 - x)}$

**c)** Für $-3 < x < 5$ sind beide Faktoren im Nenner positiv, also ist $f'(x) > 0$ in ganz $D$. Da $D$ ein Intervall ist, ist $f$ dort streng monoton steigend und damit umkehrbar.

**Ergebnis c):** Die Ableitung ist im gesamten Definitionsbereich positiv, also ist die Funktion streng monoton und damit umkehrbar.

**Typischer Fehler:** In a) wird nur der Nenner geprüft und $\mathbb{R} \setminus \{5\}$ angegeben. Der Logarithmus verlangt aber zusätzlich, dass der ganze Bruch positiv ist. In b) wird nur der Kehrwert $\frac{5 - x}{x + 3}$ notiert und die innere Ableitung vergessen.

## Stufe 3: Knifflig

### Aufgabe 9: Definitionsbereich mit Parameter (6 BE, ohne Hilfsmittel)

**a)** Quadratische Ergänzung:

$$x^2 - 6x + a = (x - 3)^2 + a - 9$$

Der kleinste Wert dieses Terms ist $a - 9$, er wird an der Stelle $3$ angenommen. Der Term ist genau dann für alle $x$ positiv, wenn sein kleinster Wert positiv ist, also für $a > 9$.

**Ergebnis a):** $a > 9$

**b)** Genau eine Zahl fehlt, wenn der kleinste Wert gleich null ist, also für $a = 9$. Dann ist das Argument $(x - 3)^2$, und dieses ist nur an der Stelle $3$ nicht positiv.

**Ergebnis b):** $a = 9$, nicht zum Definitionsbereich gehört die Zahl $3$

**c)** Für $a < 9$ hat das Argument zwei Nullstellen. Aus $(x - 3)^2 = 9 - a$ folgt

$$x_{1/2} = 3 \pm \sqrt{9 - a}$$

Zwischen den Nullstellen ist das Argument negativ, in den Nullstellen ist es null. Nicht zum Definitionsbereich gehört also das abgeschlossene Intervall zwischen den Nullstellen. Seine Länge ist $2\sqrt{9 - a}$.

Aus $2\sqrt{9 - a} = 4$ folgt $\sqrt{9 - a} = 2$, also $9 - a = 4$ und $a = 5$.

Kontrolle: Für $a = 5$ ist das Argument $x^2 - 6x + 5 = (x - 1) \cdot (x - 5)$. Es fehlen genau die Zahlen von $1$ bis $5$.

**Ergebnis c):** $a = 5$

**Typischer Fehler:** In a) wird $a \geq 9$ angegeben. Für $a = 9$ ist das Argument an der Stelle $3$ aber null, und $\ln(0)$ ist nicht definiert. Bei einer Wurzel statt des Logarithmus wäre $a \geq 9$ richtig.

### Aufgabe 10: Äußere Funktion mit eingeschränktem Definitionsbereich (5 BE, ohne Hilfsmittel)

**a)** In $f$ dürfen nur Zahlen von $0$ bis $4$ eingesetzt werden. Der innere Term muss also zwei Bedingungen erfüllen:

$0 \leq x^2 - 5$ und $x^2 - 5 \leq 4$, zusammen $5 \leq x^2 \leq 9$.

Daraus folgt für den Betrag $\sqrt{5} \leq \lvert x \rvert \leq 3$. Das gilt für positive $x$ von $\sqrt{5}$ bis $3$ und für negative $x$ von $-3$ bis $-\sqrt{5}$.

**Ergebnis a):** $D_h = [-3;-\sqrt{5}] \cup [\sqrt{5};3]$

**b)** Da $f$ streng monoton fallend ist, gehört der größte Funktionswert zum kleinsten eingesetzten Wert. Der kleinste Wert, den $x^2 - 5$ in $D_h$ annimmt, ist $0$. Er wird für $x^2 = 5$ angenommen, also an den Stellen $-\sqrt{5}$ und $\sqrt{5}$. Dort hat $h$ den Funktionswert $f(0) = 6$.

**Ergebnis b):** größter Wert $6$, angenommen für $x_{1/2} = \pm\sqrt{5}$

**Typischer Fehler:** In a) wird $[0;4]$ als Bedingung für $x$ statt für $x^2 - 5$ verwendet. Die Probe $x = 0$ zeigt den Fehler: Der innere Wert wäre $-5$, dort ist $f$ nicht definiert. Außerdem fehlen oft die negativen Stellen.

### Aufgabe 11: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

**a)** Für $f$ ist $x^2 - 4 > 0$ nötig, also $x < -2$ oder $x > 2$. Für $g$ müssen beide Argumente positiv sein, also $x > 2$ und $x > -2$. Das bedeutet $x > 2$.

Beispielsweise ist $f(-3) = \ln(5)$ definiert, $g$ ist an der Stelle $-3$ dagegen nicht definiert. Das Logarithmengesetz $\ln(a \cdot b) = \ln(a) + \ln(b)$ gilt nur für positive $a$ und $b$.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Weil $u$ nur positive Werte hat, ist $w$ in $\mathbb{R}$ definiert. Die Kettenregel liefert $w'(x) = \frac{u'(x)}{u(x)}$. Der Nenner ist positiv, also haben $w'$ und $u'$ überall dasselbe Vorzeichen. Somit steigen und fallen beide Funktionen in denselben Bereichen und haben dieselben Extremstellen.

**Ergebnis b):** Die Aussage ist wahr.

**c)** Gegenbeispiel: $v(x) = \mathrm{e}^x$ ist in $\mathbb{R}$ definiert und streng monoton steigend. Alle Funktionswerte sind positiv, also ist $\sqrt{v(x)}$ für alle reellen Zahlen definiert. Die Menge $\mathbb{R}$ hat keine kleinste Zahl.

Eine kleinste Zahl gibt es, wenn $v$ eine Nullstelle hat. Strenge Monotonie allein garantiert keine Nullstelle.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** In a) wird nur der Term umgeformt und daraus auf gleiche Definitionsbereiche geschlossen. Der Definitionsbereich gehört aber zum ursprünglichen Term und muss vor dem Umformen bestimmt werden. In c) wird stillschweigend angenommen, dass eine streng monoton steigende Funktion immer eine Nullstelle hat.
