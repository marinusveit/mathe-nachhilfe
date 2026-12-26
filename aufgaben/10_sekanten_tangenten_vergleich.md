# Aufgaben zu Rezept 10: Sekanten- und Tangentensteigungen vergleichen

> Übungssatz zu [Rezept 10: Sekanten- und Tangentensteigungen vergleichen](../rezepte/10_sekanten_tangenten_vergleich.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/10_sekanten_tangenten_vergleich.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Von der Sekante zur Tangente (5 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^2 - 3x$. Der Punkt $P(1 \mid -2)$ liegt auf dem Graphen von $f$.

**a)** Berechnen Sie die Steigung der Geraden durch $P$ und den Punkt $R(4 \mid f(4))$. *(1 BE)*

**b)** Für $q \neq 1$ ist $m(q)$ die Steigung der Geraden durch $P$ und den Punkt $Q(q \mid f(q))$. Zeigen Sie, dass $m(q) = q - 2$ gilt. *(2 BE)*

**c)** Geben Sie $\lim_{q \to 1} m(q)$ an und deuten Sie den Grenzwert geometrisch. *(2 BE)*

### Aufgabe 2: Mögliche Steigungen (6 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}^+$ definierte Funktion $f$ mit $f(x) = \dfrac{6}{x}$. Betrachtet werden Geraden durch den Punkt $P(2 \mid 3)$ und einen weiteren Punkt $Q(q \mid f(q))$ des Graphen von $f$ mit $q > 0$ und $q \neq 2$.

**a)** Zeigen Sie, dass $m(q) = -\dfrac{3}{q}$ ein Term für die Steigung einer solchen Geraden ist. *(2 BE)*

**b)** Geben Sie das Verhalten von $m(q)$ für $q \to 0^+$, für $q \to 2$ und für $q \to \infty$ an. *(2 BE)*

**c)** Geben Sie alle Werte an, die die Steigung einer solchen Geraden annehmen kann. *(2 BE)*

### Aufgabe 3: Steigungen am Graphen vergleichen (4 BE, ohne Hilfsmittel)

Die Abbildung zeigt den Graphen einer differenzierbaren, rechtsgekrümmten Funktion $f$. Auf dem Graphen liegen die Punkte $A(0 \mid 0)$, $P(2 \mid 4)$, $B(4 \mid 4)$ und $C(6 \mid 0)$.

![Abbildung zu Aufgabe 3: Rechtsgekrümmter Graph von f mit den Punkten A, P, B und C](assets/10_3.png){width=60%}

**a)** Geben Sie die Steigungen der drei Geraden $AP$, $PB$ und $PC$ in dieser Reihenfolge an. *(2 BE)*

**b)** Begründen Sie mithilfe des Krümmungsverhaltens, dass $0 < f'(2) < 2$ gilt. *(2 BE)*

### Aufgabe 4: Gerade durch den Ursprung und Parabel (4 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^2 + 4$ und für $m \in \mathbb{R}$ die Gerade mit der Gleichung $y = mx$.

**a)** Bestimmen Sie alle Werte von $m$, für die die Gerade den Graphen von $f$ berührt. *(2 BE)*

**b)** Bestimmen Sie alle Werte von $m$, für die die Gerade mit dem Graphen von $f$ genau zwei Punkte gemeinsam hat. *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Eingeschränkter Definitionsbereich (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = x^3 - 4x + 2$ und Definitionsbereich $[-2;3]$. Der Punkt $P(1 \mid -1)$ liegt auf dem Graphen von $f$.

**a)** Zeigen Sie, dass $m(q) = q^2 + q - 3$ für $q \in [-2;3]$ und $q \neq 1$ ein Term für die Steigung der Geraden durch $P$ und $Q(q \mid f(q))$ ist. *(2 BE)*

**b)** Bestimmen Sie alle Steigungen, die eine Gerade durch $P$ und einen weiteren Punkt des Graphen von $f$ haben kann. *(3 BE)*

**c)** Begründen Sie, dass auch die Tangente an den Graphen von $f$ im Punkt $P$ durch einen weiteren Punkt des Graphen verläuft. *(2 BE)*

### Aufgabe 6: Fallende e-Funktion (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = \mathrm{e}^{-x}$. Für $q \neq 0$ ist $m(q) = \dfrac{\mathrm{e}^{-q} - 1}{q}$ die Steigung der Geraden durch die Punkte $P(0 \mid 1)$ und $Q(q \mid f(q))$ des Graphen von $f$.

**a)** Geben Sie das Verhalten von $m(q)$ für $q \to -\infty$ und für $q \to \infty$ an. Bestimmen Sie $\lim_{q \to 0} m(q)$ mithilfe der Ableitung von $f$. *(3 BE)*

**b)** Für $q \neq 0$ gilt $m'(q) = \dfrac{z(q)}{q^2}$ mit $z(q) = 1 - (q + 1) \cdot \mathrm{e}^{-q}$. Zeigen Sie, dass $z(q) > 0$ für alle $q \neq 0$ gilt. *(3 BE)*

**c)** Geben Sie unter Verwendung der bisherigen Ergebnisse alle möglichen Werte von $m(q)$ an. *(1 BE)*

### Aufgabe 7: Anzahl gemeinsamer Punkte (7 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^3 + 16$ und für $m \in \mathbb{R}$ die Gerade mit der Gleichung $y = mx$.

**a)** Genau eine dieser Geraden ist Tangente an den Graphen von $f$. Bestimmen Sie deren Steigung. *(2 BE)*

**b)** Die Stellen gemeinsamer Punkte von Gerade und Graph sind die Lösungen der Gleichung $h(x) = m$ mit $h(x) = x^2 + \dfrac{16}{x}$ und $x \neq 0$. Begründen Sie dies. *(1 BE)*

**c)** Bestimmen Sie die Anzahl der gemeinsamen Punkte in Abhängigkeit von $m$. *(4 BE)*

### Aufgabe 8: Ladevorgang eines Akkus (10 BE, mit Hilfsmitteln)

Der Ladestand eines Akkus wird während des Ladens für $0 \leq t \leq 90$ modellhaft durch die Funktion $L$ mit $L(t) = 100 - 80 \cdot \mathrm{e}^{-0{,}03t}$ beschrieben. Dabei ist $t$ die Zeit in Minuten seit Beginn des Ladens und $L(t)$ der Ladestand in Prozent der Akkukapazität.

**a)** Berechnen Sie die mittlere Änderungsrate des Ladestands in den ersten $20$ Minuten auf zwei Dezimalen genau und deuten Sie den Wert im Sachzusammenhang. *(3 BE)*

**b)** Berechnen Sie die momentane Änderungsrate des Ladestands zum Zeitpunkt $t = 20$ auf zwei Dezimalen genau. *(2 BE)*

**c)** Bestimmen Sie auf eine Dezimale genau den Zeitpunkt, zu dem die momentane Änderungsrate mit der mittleren Änderungsrate aus Teilaufgabe a übereinstimmt, und deuten Sie diesen Zusammenhang geometrisch. Rechnen Sie mit dem nicht gerundeten Wert aus Teilaufgabe a. *(3 BE)*

**d)** Begründen Sie, dass für jeden Zeitpunkt $q$ mit $0 < q \leq 90$ die mittlere Änderungsrate im Zeitintervall $[0;q]$ größer ist als die momentane Änderungsrate zum Zeitpunkt $q$. *(2 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Sekanten durch beliebige Punkte (6 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^3 + 2x$. Für zwei verschiedene Stellen $a$ und $b$ wird die Gerade durch die Punkte $(a \mid f(a))$ und $(b \mid f(b))$ betrachtet.

**a)** Zeigen Sie, dass diese Gerade die Steigung $a^2 + ab + b^2 + 2$ hat. *(2 BE)*

**b)** Begründen Sie, dass diese Steigung stets größer als $2$ ist. *(2 BE)*

**c)** Beurteilen Sie die folgende Aussage: Zu jeder Tangente an den Graphen von $f$ gibt es eine zu ihr parallele Gerade, die durch zwei verschiedene Punkte des Graphen von $f$ verläuft. *(2 BE)*

### Aufgabe 10: Steigung in der Intervallmitte (5 BE, ohne Hilfsmittel)

**a)** Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = ax^2 + bx + c$ und $a \neq 0$. Zeigen Sie, dass für alle Stellen $u$ und $v$ mit $u \neq v$ die Gerade durch $(u \mid f(u))$ und $(v \mid f(v))$ parallel zur Tangente an den Graphen von $f$ an der Stelle $\frac{u + v}{2}$ ist. *(3 BE)*

**b)** Beurteilen Sie die folgende Aussage: Die Eigenschaft aus Teilaufgabe a gilt auch für jede ganzrationale Funktion dritten Grades. *(2 BE)*

### Aufgabe 11: Aussagen beurteilen (4 BE, ohne Hilfsmittel)

Die Funktion $f$ ist in $\mathbb{R}$ definiert und differenzierbar, $P$ ist ein Punkt ihres Graphen. Beurteilen Sie jeweils, ob die Aussage für jede solche Funktion und jeden solchen Punkt wahr ist.

**a)** Keine Gerade durch $P$ und einen weiteren Punkt des Graphen hat dieselbe Steigung wie die Tangente in $P$. *(2 BE)*

**b)** Ist $f'$ streng monoton steigend, so hat die Tangente in $P$ mit dem Graphen von $f$ nur den Punkt $P$ gemeinsam. *(2 BE)*
