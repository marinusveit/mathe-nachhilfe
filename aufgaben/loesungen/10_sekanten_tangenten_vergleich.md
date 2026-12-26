# Lösungen zu Rezept 10: Sekanten- und Tangentensteigungen vergleichen

> Lösungen zum [Übungssatz 10](../10_sekanten_tangenten_vergleich.md). Verfahren: [Rezept 10: Sekanten- und Tangentensteigungen vergleichen](../../rezepte/10_sekanten_tangenten_vergleich.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Von der Sekante zur Tangente (5 BE, ohne Hilfsmittel)

**a)** Mit $f(4) = 16 - 12 = 4$ ergibt sich

$$\frac{f(4) - f(1)}{4 - 1} = \frac{4 - (-2)}{3} = 2$$

**Ergebnis a):** $2$

**b)** Differenzenquotient mit $f(1) = -2$:

$$m(q) = \frac{f(q) - f(1)}{q - 1} = \frac{q^2 - 3q + 2}{q - 1}$$

Der Zähler hat die Nullstellen $1$ und $2$, also $q^2 - 3q + 2 = (q - 1) \cdot (q - 2)$. Wegen $q \neq 1$ darf gekürzt werden:

$$m(q) = \frac{(q - 1) \cdot (q - 2)}{q - 1} = q - 2$$

**Ergebnis b):** Der Zähler des Differenzenquotienten enthält den Nenner als Faktor, Kürzen liefert den angegebenen Term.

**c)** Für $q \to 1$ strebt $q - 2$ gegen $-1$. Der Punkt $Q$ wandert dabei auf dem Graphen zu $P$, und die Sekante dreht sich in die Tangente. Kontrolle: $f'(x) = 2x - 3$ und $f'(1) = 2 - 3 = -1$.

**Ergebnis c):** $\lim_{q \to 1} m(q) = -1$. Der Grenzwert ist die Steigung der Tangente an den Graphen im Punkt $P$.

**Typischer Fehler:** Beim Abziehen von $f(1) = -2$ geht das Vorzeichen verloren, und im Zähler steht $q^2 - 3q - 2$. Man merkt es daran, dass sich der Faktor $q - 1$ dann nicht kürzen lässt.

### Aufgabe 2: Mögliche Steigungen (6 BE, ohne Hilfsmittel)

**a)** Differenzenquotient mit $f(2) = 3$, Zähler auf einen Nenner gebracht:

$$m(q) = \frac{\frac{6}{q} - 3}{q - 2} = \frac{\frac{6 - 3q}{q}}{q - 2} = \frac{-3 \cdot (q - 2)}{q \cdot (q - 2)} = -\frac{3}{q}$$

Gekürzt werden darf wegen $q \neq 2$.

**Ergebnis a):** Der Differenzenquotient lässt sich mit dem Faktor im Nenner kürzen und ergibt den angegebenen Term.

**b)** Für $q \to 0^+$ wächst $\frac{3}{q}$ unbeschränkt, mit dem Minuszeichen strebt der Term gegen $-\infty$. Für $q \to 2$ setzt man $2$ in den gekürzten Term ein. Das ist die Tangentensteigung in $P$: $f'(x) = -\frac{6}{x^2}$ und $f'(2) = -\frac{6}{4} = -\frac{3}{2}$. Für $q \to \infty$ strebt der Bruch gegen null.

**Ergebnis b):** $m(q) \to -\infty$ für $q \to 0^+$, $\lim_{q \to 2} m(q) = -\frac{3}{2}$, $\lim_{q \to \infty} m(q) = 0$

**c)** Der Term $-\frac{3}{q}$ ist für $q > 0$ streng monoton steigend und stetig. Er durchläuft alle Werte zwischen $-\infty$ und $0$, jeden genau einmal. Der Wert $0$ ist nur Grenzwert und wird nicht erreicht. Der Wert $-\frac{3}{2}$ würde nur für $q = 2$ angenommen, und dieser Wert ist ausgeschlossen.

**Ergebnis c):** $m \in ]-\infty;-\frac{3}{2}[ \cup ]-\frac{3}{2};0[$

**Typischer Fehler:** In c) wird die Tangentensteigung $-\frac{3}{2}$ nicht herausgenommen, obwohl die Tangente den Graphen nur in $P$ trifft. Außerdem wird der Grenzwert $0$ als erreichbar angesehen. Eine waagrechte Gerade durch $P$ trifft den Graphen aber kein zweites Mal.

### Aufgabe 3: Steigungen am Graphen vergleichen (4 BE, ohne Hilfsmittel)

**a)** Steigungen aus den Koordinaten:

Gerade $AP$: $\frac{4 - 0}{2 - 0} = 2$

Gerade $PB$: $\frac{4 - 4}{4 - 2} = 0$

Gerade $PC$: $\frac{0 - 4}{6 - 2} = -1$

**Ergebnis a):** $2$, $0$, $-1$

**b)** Bei einem rechtsgekrümmten Graphen ist $f'$ streng monoton fallend. Links von $P$ sind alle Tangentensteigungen größer als $f'(2)$, rechts davon alle kleiner.

Die Steigung $2$ der Geraden $AP$ ist die mittlere Änderungsrate zwischen $A$ und $P$, also ein Mittelwert von Steigungen, die alle größer als $f'(2)$ sind. Daher ist $f'(2) < 2$.

Die Steigung $0$ der Geraden $PB$ ist entsprechend ein Mittelwert von Steigungen, die alle kleiner als $f'(2)$ sind. Daher ist $f'(2) > 0$.

**Ergebnis b):** Wegen der Rechtskrümmung nehmen die Tangentensteigungen von links nach rechts ab. Deshalb liegt die Tangentensteigung in $P$ zwischen den Steigungen der beiden Geraden, die $P$ mit $A$ und mit $B$ verbinden.

**Typischer Fehler:** Die Tangentensteigung wird nur nach Augenmaß abgelesen. „Begründen Sie mithilfe des Krümmungsverhaltens" verlangt das Argument mit der abnehmenden Steigung, ein Ablesewert genügt nicht.

### Aufgabe 4: Gerade durch den Ursprung und Parabel (4 BE, ohne Hilfsmittel)

**a)** Gleichsetzen: $x^2 + 4 = mx$, also

$$x^2 - mx + 4 = 0$$

Die Diskriminante ist $m^2 - 16$. Die Gerade berührt die Parabel genau dann, wenn es genau eine (doppelte) Lösung gibt, also für $m^2 - 16 = 0$. Das ist für $m = 4$ und für $m = -4$ der Fall.

**Ergebnis a):** $m_{1/2} = \pm 4$

**b)** Genau zwei gemeinsame Punkte gibt es für eine positive Diskriminante, also für $m^2 > 16$. Das gilt für $m < -4$ und für $m > 4$.

**Ergebnis b):** $m \in ]-\infty;-4[ \cup ]4;\infty[$

**Typischer Fehler:** Aus $m^2 > 16$ wird nur $m > 4$ gefolgert. Der Graph von $f$ ist symmetrisch zur $y$-Achse, also müssen auch die Lösungen symmetrisch zu null liegen.

## Stufe 2: Abiturniveau

### Aufgabe 5: Eingeschränkter Definitionsbereich (7 BE, ohne Hilfsmittel)

**a)** Differenzenquotient mit $f(1) = 1 - 4 + 2 = -1$:

$$m(q) = \frac{f(q) - f(1)}{q - 1} = \frac{q^3 - 4q + 2 - (-1)}{q - 1} = \frac{q^3 - 4q + 3}{q - 1}$$

Der Zähler enthält den Faktor $q - 1$. Kontrolle durch Ausmultiplizieren (oder Polynomdivision):

$$(q - 1) \cdot (q^2 + q - 3) = q^3 + q^2 - 3q - q^2 - q + 3 = q^3 - 4q + 3$$

Wegen $q \neq 1$ darf gekürzt werden, und es bleibt $m(q) = q^2 + q - 3$.

**Ergebnis a):** Der Zähler des Differenzenquotienten ist das Produkt aus dem Nenner und dem angegebenen Term.

**b)** Der Graph des Terms ist ein Stück einer nach oben geöffneten Parabel. Scheitel über die Ableitung: $m'(q) = 2q + 1$, und $m'(q) = 0$ liefert $q = -\frac{1}{2}$.

$$m\left(-\frac{1}{2}\right) = \frac{1}{4} - \frac{1}{2} - 3 = -\frac{13}{4}$$

Randwerte: $m(-2) = 4 - 2 - 3 = -1$ und $m(3) = 9 + 3 - 3 = 9$.

Für $q$ von $-\frac{1}{2}$ bis $3$ steigt der Term von $-\frac{13}{4}$ bis $9$ an und nimmt dabei alle Werte dazwischen an. Ausgelassen wird dort nur die Stelle $1$, an der sich der Wert $1 + 1 - 3 = -1$ ergeben würde. Genau dieser Wert wird aber an der Stelle $-2$ angenommen, denn $m(-2) = -1$. Es fehlt also kein Wert.

**Ergebnis b):** $m \in [-\frac{13}{4};9]$

**c)** Mit $f'(x) = 3x^2 - 4$ ist $f'(1) = 3 - 4 = -1$ die Steigung der Tangente in $P$. Nach b) hat auch die Gerade durch $P$ und den Punkt $(-2 \mid f(-2))$ die Steigung $-1$. Zwei Geraden durch $P$ mit derselben Steigung sind gleich. Die Tangente verläuft also durch den Punkt $(-2 \mid 2)$.

**Ergebnis c):** Die Tangente in $P$ und die Gerade durch $P$ und den linken Randpunkt des Graphen haben dieselbe Steigung und den Punkt $P$ gemeinsam, also sind sie identisch.

**Typischer Fehler:** Die Tangentensteigung wird immer ausgeschlossen. Das ist nur richtig, wenn die Tangente den Graphen kein zweites Mal trifft. Hier trifft sie ihn am Rand. Außerdem wird oft nur mit den Randwerten gearbeitet und der Scheitel übersehen.

### Aufgabe 6: Fallende e-Funktion (7 BE, ohne Hilfsmittel)

**a)** Für $q \to -\infty$ wächst $\mathrm{e}^{-q}$ viel schneller als der Betrag des Nenners. Der Zähler ist positiv, der Nenner negativ, also $m(q) \to -\infty$.

Für $q \to \infty$ strebt der Zähler gegen $-1$, während der Nenner unbeschränkt wächst, also $m(q) \to 0$.

Für $q \to 0$ ist $m(q)$ der Differenzenquotient von $f$ an der Stelle $0$. Sein Grenzwert ist die Ableitung an dieser Stelle. Mit $f'(x) = -\mathrm{e}^{-x}$ ist $f'(0) = -1$.

**Ergebnis a):** $m(q) \to -\infty$ für $q \to -\infty$, $\lim_{q \to \infty} m(q) = 0$, $\lim_{q \to 0} m(q) = -1$

**b)** Ableitung von $z$ mit der Produktregel:

$$z'(q) = -\left(1 \cdot \mathrm{e}^{-q} - (q + 1) \cdot \mathrm{e}^{-q}\right) = q \cdot \mathrm{e}^{-q}$$

Wegen $\mathrm{e}^{-q} > 0$ ist $z'(q) < 0$ für $q < 0$ und $z'(q) > 0$ für $q > 0$. Also fällt $z$ streng monoton bis zur Stelle $0$ und steigt danach streng monoton. Der kleinste Wert ist $z(0) = 1 - 1 = 0$, und er wird nur an der Stelle $0$ angenommen. An allen anderen Stellen ist $z(q)$ größer, also positiv.

**Ergebnis b):** Die Funktion $z$ hat an der Stelle null ihr globales Minimum mit dem Wert null und ist deshalb an allen anderen Stellen positiv.

**c)** Nach b) ist $m'(q) > 0$ für $q \neq 0$, also ist $m$ links und rechts von $0$ jeweils streng monoton steigend. Links von $0$ durchläuft $m(q)$ alle Werte von $-\infty$ bis zum Grenzwert $-1$, rechts von $0$ alle Werte von $-1$ bis zum Grenzwert $0$. Die Grenzwerte selbst werden nicht angenommen.

**Ergebnis c):** $m(q) \in ]-\infty;-1[ \cup ]-1;0[$

**Typischer Fehler:** In a) wird für $q \to 0$ aus „null durch null" auf den Wert $0$ oder $1$ geschlossen. Der Ausdruck ist unbestimmt, erst die Deutung als Differenzenquotient liefert den Grenzwert.

### Aufgabe 7: Anzahl gemeinsamer Punkte (7 BE, ohne Hilfsmittel)

**a)** Die Berührstelle heißt $a$. Die Tangente hat die Steigung $f'(a) = 3a^2$. Da sie durch den Ursprung verläuft, ist die $y$-Koordinate $a^3 + 16$ des Berührpunkts gleich dem Produkt aus Steigung und Stelle $a$:

$$a^3 + 16 = 3a^3$$

Also ist $a^3 = 8$ und damit $a = 2$. Die Steigung ist $f'(2) = 3 \cdot 4 = 12$.

**Ergebnis a):** $m = 12$

**b)** Für gemeinsame Punkte gilt $x^3 + 16 = mx$. Die Stelle $0$ ist keine Lösung, denn links ergäbe sich $16$ und rechts $0$. Also darf durch $x$ geteilt werden, und man erhält $x^2 + \frac{16}{x} = m$.

**Ergebnis b):** Die Stelle null ist keine gemeinsame Stelle, daher darf man die Schnittgleichung durch $x$ teilen und erhält die angegebene Gleichung.

**c)** Gezählt wird, wie oft $h$ den Wert $m$ annimmt. Ableitung:

$$h'(x) = 2x - \frac{16}{x^2} = \frac{2 \cdot (x^3 - 8)}{x^2}$$

Für $x < 0$ ist $h'(x) < 0$, also fällt $h$ streng monoton. Dabei gilt $h(x) \to \infty$ für $x \to -\infty$ und $h(x) \to -\infty$ für $x \to 0^-$. Jeder Wert $m$ wird links von null genau einmal angenommen.

Für $x > 0$ ist $h'(x) < 0$ bis zur Stelle $2$ und danach $h'(x) > 0$. Der kleinste Wert in diesem Bereich ist $h(2) = 4 + 8 = 12$. Für $x \to 0^+$ und für $x \to \infty$ gilt $h(x) \to \infty$. Rechts von null wird der Wert $m$ also für $m < 12$ nicht, für $m = 12$ genau einmal und für $m > 12$ genau zweimal angenommen.

Zusammen mit der einen Stelle links von null ergibt sich die Anzahl.

**Ergebnis c):** genau ein gemeinsamer Punkt für $m < 12$, genau zwei gemeinsame Punkte für $m = 12$, genau drei gemeinsame Punkte für $m > 12$

**Typischer Fehler:** Es wird nur der Bereich $x > 0$ betrachtet. Dann scheint es für $m < 12$ keinen gemeinsamen Punkt zu geben. Jede Gerade durch den Ursprung trifft den Graphen aber auch einmal links der $y$-Achse.

### Aufgabe 8: Ladevorgang eines Akkus (10 BE, mit Hilfsmitteln)

**a)** Funktionswerte: $L(0) = 100 - 80 = 20$ und $L(20) = 100 - 80 \cdot \mathrm{e}^{-0{,}6}$.

$$\frac{L(20) - L(0)}{20 - 0} = \frac{80 - 80 \cdot \mathrm{e}^{-0{,}6}}{20} = 4 - 4 \cdot \mathrm{e}^{-0{,}6} \approx 1{,}80$$

**Ergebnis a):** $4 - 4 \cdot \mathrm{e}^{-0{,}6} \approx 1{,}80$. In den ersten 20 Minuten nimmt der Ladestand im Mittel um etwa 1,80 Prozentpunkte pro Minute zu.

**b)** Kettenregel:

$$L'(t) = -80 \cdot (-0{,}03) \cdot \mathrm{e}^{-0{,}03t} = 2{,}4 \cdot \mathrm{e}^{-0{,}03t}$$

$$L'(20) = 2{,}4 \cdot \mathrm{e}^{-0{,}6} \approx 1{,}32$$

**Ergebnis b):** $L'(20) = 2{,}4 \cdot \mathrm{e}^{-0{,}6} \approx 1{,}32$ Prozentpunkte pro Minute

**c)** Bedingung mit dem ungerundeten Wert aus a):

$$2{,}4 \cdot \mathrm{e}^{-0{,}03t} = 4 - 4 \cdot \mathrm{e}^{-0{,}6}$$

Division durch $2{,}4$ und Logarithmieren:

$$-0{,}03t = \ln\left(\frac{4 - 4 \cdot \mathrm{e}^{-0{,}6}}{2{,}4}\right) \approx -0{,}2850$$

Damit ist $t \approx 9{,}5$.

Die mittlere Änderungsrate ist die Steigung der Geraden durch die Punkte $(0 \mid L(0))$ und $(20 \mid L(20))$, die momentane Änderungsrate ist die Steigung einer Tangente.

**Ergebnis c):** $t \approx 9{,}5$. Zu diesem Zeitpunkt ist die Tangente an den Graphen parallel zur Geraden durch die Punkte zu Beginn und nach 20 Minuten.

**d)** Der Faktor $\mathrm{e}^{-0{,}03t}$ nimmt mit wachsendem $t$ ab, also ist $L'$ streng monoton fallend. Vor dem Zeitpunkt $q$ ist die momentane Änderungsrate damit stets größer als $L'(q)$. Die mittlere Änderungsrate in $[0;q]$ ist der Mittelwert dieser größeren Werte und deshalb ebenfalls größer als $L'(q)$.

**Ergebnis d):** Die momentane Änderungsrate nimmt ständig ab. Ihr Mittelwert über die Zeit vor einem Zeitpunkt ist deshalb größer als ihr Wert zu diesem Zeitpunkt.

**Typischer Fehler:** In a) wird $L(20)$ durch $20$ geteilt und der Anfangsladestand vergessen. Das ergibt etwa $2{,}80$ statt $1{,}80$. Kontrolle: Die mittlere Änderungsrate kann nicht größer sein als die momentane zu Beginn, und die beträgt $L'(0) = 2{,}4$.

## Stufe 3: Knifflig

### Aufgabe 9: Sekanten durch beliebige Punkte (6 BE, ohne Hilfsmittel)

**a)** Differenzenquotient:

$$\frac{f(b) - f(a)}{b - a} = \frac{b^3 - a^3 + 2 \cdot (b - a)}{b - a}$$

Es gilt $b^3 - a^3 = (b - a) \cdot (a^2 + ab + b^2)$, wie man durch Ausmultiplizieren bestätigt:

$$(b - a) \cdot (a^2 + ab + b^2) = a^2b + ab^2 + b^3 - a^3 - a^2b - ab^2 = b^3 - a^3$$

Kürzen mit $b - a \neq 0$ ergibt $a^2 + ab + b^2 + 2$.

**Ergebnis a):** Der Differenzenquotient lässt sich mit der Differenz der beiden Stellen kürzen und ergibt den angegebenen Term.

**b)** Zu zeigen ist $a^2 + ab + b^2 > 0$. Quadratische Ergänzung:

$$a^2 + ab + b^2 = \left(a + \frac{b}{2}\right)^2 + \frac{3}{4}b^2$$

Beide Summanden sind Quadrate mit positivem Faktor, also nie negativ. Die Summe ist nur dann null, wenn beide Summanden null sind, also $b = 0$ und damit auch $a = 0$. Das ist wegen $a \neq b$ ausgeschlossen. Also ist die Summe positiv und die Steigung größer als $2$.

**Ergebnis b):** Der Term ohne den Summanden zwei ist eine Summe von Quadraten, die nur für zwei gleiche Stellen den Wert null hat. Für verschiedene Stellen ist er positiv.

**c)** Parallele Geraden haben dieselbe Steigung. Mit $f'(x) = 3x^2 + 2$ ist $f'(0) = 2$, die Tangente im Ursprung hat also die Steigung $2$. Nach b) hat jede Gerade durch zwei verschiedene Punkte des Graphen eine Steigung, die größer als $2$ ist. Zur Tangente im Ursprung gibt es daher keine solche Parallele.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** In b) wird behauptet, $a^2 + ab + b^2$ sei positiv, weil Quadrate positiv sind. Der Summand $ab$ kann aber negativ sein, etwa für $a = 1$ und $b = -1$. Erst die quadratische Ergänzung klärt das Vorzeichen.

### Aufgabe 10: Steigung in der Intervallmitte (5 BE, ohne Hilfsmittel)

**a)** Steigung der Geraden durch die beiden Punkte:

$$\frac{f(v) - f(u)}{v - u} = \frac{a \cdot (v^2 - u^2) + b \cdot (v - u)}{v - u}$$

Mit $v^2 - u^2 = (v - u) \cdot (v + u)$ und $v - u \neq 0$ bleibt nach dem Kürzen $a \cdot (u + v) + b$.

Steigung der Tangente: Mit $f'(x) = 2ax + b$ ist

$$f'\left(\frac{u + v}{2}\right) = 2a \cdot \frac{u + v}{2} + b = a \cdot (u + v) + b$$

Beide Steigungen stimmen überein, die Geraden sind also parallel.

**Ergebnis a):** Die Steigung der Geraden durch die beiden Punkte und die Ableitung in der Mitte zwischen den beiden Stellen haben denselben Term.

**b)** Gegenbeispiel: $g(x) = x^3$ mit den Stellen $0$ und $2$. Die Gerade durch $(0 \mid 0)$ und $(2 \mid 8)$ hat die Steigung $\frac{8 - 0}{2 - 0} = 4$. In der Mitte ist mit $g'(x) = 3x^2$ die Steigung $g'(1) = 3$. Die beiden Werte sind verschieden.

**Ergebnis b):** Die Aussage ist falsch.

**Typischer Fehler:** In b) wird nur mit dem Grad argumentiert, etwa „die Rechnung aus a) gilt nur für Grad zwei". Das zeigt noch nicht, dass die Eigenschaft bei Grad drei wirklich verletzt ist. Zum Widerlegen gehören ein konkreter Term, zwei Stellen und die beiden verschiedenen Zahlenwerte.

### Aufgabe 11: Aussagen beurteilen (4 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $p(x) = x^3 - x^2$ mit dem Punkt $P(0 \mid 0)$. Wegen $p'(x) = 3x^2 - 2x$ ist $p'(0) = 0$. Die Tangente in $P$ ist die $x$-Achse. Wegen $p(1) = 1 - 1 = 0$ liegt auch der Punkt $(1 \mid 0)$ auf dem Graphen, und die Gerade durch beide Punkte hat die Steigung $0$ wie die Tangente.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Die $x$-Koordinate von $P$ heißt $p$. Die Differenz aus $f(x)$ und dem Tangententerm wird mit $d(x)$ bezeichnet. Dann gilt $d(p) = 0$, und $d'(x)$ ist die Differenz aus $f'(x)$ und $f'(p)$. Da $f'$ streng monoton steigend ist, ist $d'(x)$ negativ für $x < p$ und positiv für $x > p$. Also hat $d$ an der Stelle $p$ das globale Minimum mit dem Wert $0$ und ist überall sonst positiv. Der Graph verläuft außerhalb von $P$ oberhalb der Tangente.

**Ergebnis b):** Die Aussage ist wahr.

**Typischer Fehler:** In a) wird aus der Grenzwertidee geschlossen, dass die Tangentensteigung nie von einer Sekante angenommen wird. Das gilt bei durchgehend gleicher Krümmung wie in b), aber nicht allgemein.
