# Aufgaben zu Rezept 08: Integrale und Flächenberechnung

> Übungssatz zu [Rezept 08: Integrale und Flächenberechnung](../rezepte/08_integrale_flaeche.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/08_integrale_flaeche.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Integralwert und Flächeninhalt (5 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = 3x^2 - 6x - 9$.

**a)** Berechnen Sie den Wert des Integrals $\int_0^4 f(x)\,\mathrm{d}x$. *(2 BE)*

**b)** Der Graph von $f$, die $x$-Achse, die $y$-Achse und die Gerade mit der Gleichung $x = 4$ begrenzen zwei Flächenstücke. Berechnen Sie die Summe der beiden Flächeninhalte. *(3 BE)*

### Aufgabe 2: Integrale berechnen (6 BE, ohne Hilfsmittel)

Berechnen Sie den Wert des Integrals.

**a)** $\int_0^{\ln(3)} \mathrm{e}^{2x}\,\mathrm{d}x$ *(2 BE)*

**b)** $\int_{-\mathrm{e}^2}^{-1} \frac{3}{x}\,\mathrm{d}x$ *(2 BE)*

**c)** $\int_0^{\frac{\pi}{4}} \cos(2x)\,\mathrm{d}x$ *(2 BE)*

### Aufgabe 3: Schmuckanhänger (6 BE, ohne Hilfsmittel)

Die Form eines flachen Schmuckanhängers wird durch das Flächenstück beschrieben, das die Graphen der in $\mathbb{R}$ definierten Funktionen $f$ und $g$ mit $f(x) = 1 - x^2$ und $g(x) = x^2 - 4x + 1$ einschließen. Eine Längeneinheit entspricht $1\,\mathrm{cm}$.

**a)** Berechnen Sie die Schnittstellen der Graphen von $f$ und $g$. *(2 BE)*

**b)** Berechnen Sie den Inhalt des Flächenstücks. *(3 BE)*

**c)** Der Anhänger ist überall $0{,}3\,\mathrm{cm}$ dick. Geben Sie sein Volumen in Kubikzentimetern an. *(1 BE)*

### Aufgabe 4: Flächeninhalte und Integralwerte (4 BE, ohne Hilfsmittel)

Eine in $\mathbb{R}$ definierte ganzrationale Funktion $f$ hat genau die Nullstellen $-2$, $1$, $4$ und $6$. Ihr Graph schließt mit der $x$-Achse drei Flächenstücke ein:

- zwischen $-2$ und $1$ oberhalb der $x$-Achse mit dem Inhalt $5$,
- zwischen $1$ und $4$ unterhalb der $x$-Achse mit dem Inhalt $8$,
- zwischen $4$ und $6$ oberhalb der $x$-Achse mit dem Inhalt $2$.

**a)** Geben Sie den Wert des Integrals $\int_{-2}^4 f(x)\,\mathrm{d}x$ an. *(1 BE)*

**b)** Geben Sie den Wert des Integrals $\int_{-2}^6 \lvert f(x) \rvert\,\mathrm{d}x$ an. *(1 BE)*

**c)** Die Funktion $F$ ist die Stammfunktion von $f$ mit $F(-2) = 1$. Bestimmen Sie $F(6)$. *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Fläche zwischen Graph und Tangente (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^3 - 2x^2$. Die Gerade $t$ ist die Tangente an den Graphen von $f$ an der Stelle $1$.

**a)** Bestimmen Sie eine Gleichung von $t$. *(2 BE)*

**b)** Berechnen Sie die $x$-Koordinaten aller gemeinsamen Punkte von $t$ und dem Graphen von $f$. *(2 BE)*

**c)** Berechnen Sie den Inhalt des Flächenstücks, das der Graph von $f$ und die Gerade $t$ einschließen. *(3 BE)*

### Aufgabe 6: Grenzen aus Flächeninhalten (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = \frac{4}{x}$ und $x > 0$.

**a)** Für $k > 1$ schließt der Graph von $f$ mit der $x$-Achse und den Geraden mit den Gleichungen $x = 1$ und $x = k$ ein Flächenstück mit dem Inhalt $6$ ein. Bestimmen Sie den Wert von $k$. *(2 BE)*

**b)** Der Graph von $f$, die $x$-Achse und die Geraden mit den Gleichungen $x = 1$ und $x = 9$ begrenzen ein Flächenstück. Die Gerade mit der Gleichung $x = c$ teilt es in zwei Teile mit gleichem Inhalt. Bestimmen Sie den Wert von $c$. *(3 BE)*

**c)** Zeigen Sie, dass der Inhalt des Flächenstücks, das der Graph von $f$ mit der $x$-Achse und den Geraden mit den Gleichungen $x = u$ und $x = 2u$ für $u > 0$ einschließt, nicht von $u$ abhängt. *(2 BE)*

### Aufgabe 7: Integralfunktion am Graphen (6 BE, ohne Hilfsmittel)

Die Abbildung zeigt den Graphen einer in $[0;8]$ definierten Funktion $f$. Er besteht aus vier Strecken mit den Eckpunkten $(0 \mid 2)$, $(2 \mid 2)$, $(4 \mid -2)$, $(6 \mid -2)$ und $(8 \mid 2)$. Betrachtet wird die in $[0;8]$ definierte Integralfunktion $J$ mit $J(x) = \int_0^x f(t)\,\mathrm{d}t$.

![Abbildung zu Aufgabe 7: Graph der Funktion f aus vier Strecken](assets/08_7.png){width=60%}

**a)** Geben Sie $J(2)$ und $J(4)$ an. *(2 BE)*

**b)** Bestimmen Sie die Stelle, an der $J$ den größten Wert annimmt, und geben Sie diesen Wert an. *(2 BE)*

**c)** Beurteilen Sie die folgende Aussage: Die Funktion $J$ hat genau zwei Nullstellen. *(2 BE)*

### Aufgabe 8: Fläche mit e-Funktion (8 BE, mit Hilfsmitteln)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = (4x - x^2) \cdot \mathrm{e}^{-0{,}5x}$.

**a)** Berechnen Sie die Nullstellen von $f$ und weisen Sie nach, dass die in $\mathbb{R}$ definierte Funktion $F$ mit $F(x) = 2x^2 \cdot \mathrm{e}^{-0{,}5x}$ eine Stammfunktion von $f$ ist. *(3 BE)*

**b)** Berechnen Sie den Inhalt des Flächenstücks, das der Graph von $f$ mit der $x$-Achse einschließt, auf zwei Dezimalen genau. *(2 BE)*

**c)** Zeigen Sie, dass $\int_0^b f(x)\,\mathrm{d}x > 0$ für alle $b > 0$ gilt, und deuten Sie diese Aussage geometrisch für den Fall $b > 4$. *(3 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Stammfunktion und Integralfunktion (5 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = 2x - 6$ und ihre Stammfunktionen $F_c$ mit $F_c(x) = x^2 - 6x + c$ und $c \in \mathbb{R}$.

**a)** Bestimmen Sie den Wert von $c$, für den $F_c(x) = \int_1^x f(t)\,\mathrm{d}t$ für alle $x \in \mathbb{R}$ gilt. *(2 BE)*

**b)** Bestimmen Sie alle Werte von $c$, für die es eine Zahl $a \in \mathbb{R}$ gibt, sodass $F_c(x) = \int_a^x f(t)\,\mathrm{d}t$ für alle $x \in \mathbb{R}$ gilt. *(3 BE)*

### Aufgabe 10: Aussagen beurteilen (5 BE, ohne Hilfsmittel)

Die Funktionen $f$ und $g$ sind in $\mathbb{R}$ definiert und stetig, und es gilt $a < b$. Beurteilen Sie jeweils, ob die Aussage für alle solchen Funktionen und Grenzen wahr ist.

**a)** Gilt $\int_a^b f(x)\,\mathrm{d}x > 0$, so verläuft der Graph von $f$ im Intervall $[a;b]$ nirgends unterhalb der $x$-Achse. *(2 BE)*

**b)** Gilt $\int_a^b f(x)\,\mathrm{d}x = \int_a^b g(x)\,\mathrm{d}x$, so haben die Graphen von $f$ und $g$ im Intervall $[a;b]$ mindestens einen gemeinsamen Punkt. *(3 BE)*

### Aufgabe 11: Parabel und Ursprungsgerade (6 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierten Funktionen $f$ mit $f(x) = 6x - x^2$ und $g_m$ mit $g_m(x) = mx$ für $0 \leq m < 6$.

**a)** Die Graphen von $f$ und $g_m$ schneiden sich im Koordinatenursprung und in einem weiteren Punkt. Bestimmen Sie dessen $x$-Koordinate in Abhängigkeit von $m$. *(1 BE)*

**b)** Zeigen Sie, dass die Graphen von $f$ und $g_m$ ein Flächenstück mit dem Inhalt $A(m) = \frac{1}{6} \cdot (6 - m)^3$ einschließen. *(3 BE)*

**c)** Der Graph von $f$ schließt mit der $x$-Achse ein Flächenstück ein. Bestimmen Sie denjenigen Wert von $m$, für den genau ein Achtel dieses Flächenstücks oberhalb des Graphen von $g_m$ liegt. *(2 BE)*
