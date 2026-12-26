# Aufgaben zu Rezept 17: Termumformung in der Analysis

> Übungssatz zu [Rezept 17: Termumformung in der Analysis](../rezepte/17_termumformung_analysis.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/17_termumformung_analysis.md). Zum Aufwärmen eignen sich [Drill 1](17_termumformung_drill.md) und [Drill 2](17_termumformung_drill_2.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Negative Exponenten (4 BE, ohne Hilfsmittel)

Zeigen Sie jeweils, dass die Ableitungsfunktion den angegebenen Term hat.

**a)** $f(x) = \dfrac{2}{x^3} - \dfrac{1}{x^2}$ mit $x \neq 0$ und $f'(x) = \dfrac{2x - 6}{x^4}$ *(2 BE)*

**b)** $g(x) = \dfrac{6}{\sqrt{x}} + 2\sqrt{x}$ mit $x > 0$ und $g'(x) = \dfrac{x - 3}{x \cdot \sqrt{x}}$ *(2 BE)*

### Aufgabe 2: Hauptnenner nach dem Ableiten (5 BE, ohne Hilfsmittel)

Bestimmen Sie jeweils die Ableitung und schreiben Sie sie als einen einzigen Bruch. Zerlegen Sie in c) den Zähler in Linearfaktoren.

**a)** $f(x) = \ln(x) + \dfrac{5}{x^2}$ mit $x > 0$ *(2 BE)*

**b)** $g(x) = x - \ln(x + 3)$ mit $x > -3$ *(1 BE)*

**c)** $h(x) = 2x + \dfrac{8}{x - 1}$ mit $x \neq 1$ *(2 BE)*

### Aufgabe 3: Wurzel im Nenner (4 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = (x - 6) \cdot \sqrt{x}$ und $x > 0$.

**a)** Zeigen Sie, dass $f'(x) = \dfrac{3x - 6}{2\sqrt{x}}$ gilt. *(2 BE)*

**b)** Geben Sie $f'(x)$ als Bruch ohne Wurzel im Nenner an. *(1 BE)*

**c)** Berechnen Sie $f'(8)$ und geben Sie das Ergebnis ohne Wurzel im Nenner an. *(1 BE)*

### Aufgabe 4: Doppelbrüche (4 BE, ohne Hilfsmittel)

Zeigen Sie jeweils, dass die Ableitungsfunktion den angegebenen Term hat.

**a)** $f(x) = \ln\left(1 + \dfrac{3}{x}\right)$ mit $x > 0$ und $f'(x) = -\dfrac{3}{x \cdot (x + 3)}$ *(2 BE)*

**b)** $g(x) = \dfrac{1}{2 + \frac{1}{x}}$ mit $x > 0$ und $g'(x) = \dfrac{1}{(2x + 1)^2}$ *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Produkt mit Wurzel (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = x^2 \cdot \sqrt{10 - x}$ und dem Definitionsbereich $]-\infty;10]$.

**a)** Weisen Sie nach, dass $f'(x) = \dfrac{5x \cdot (8 - x)}{2\sqrt{10 - x}}$ für $x < 10$ gilt. *(3 BE)*

**b)** Bestimmen Sie Lage und Art der beiden Punkte des Graphen von $f$ mit waagrechter Tangente. *(4 BE)*

### Aufgabe 6: Kürzen nach der Quotientenregel (6 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = \dfrac{x}{(x^2 + 3)^2}$.

**a)** Zeigen Sie, dass $f'(x) = \dfrac{3 \cdot (1 - x^2)}{(x^2 + 3)^3}$ gilt. *(3 BE)*

**b)** Bestimmen Sie Lage und Art der Extrempunkte des Graphen von $f$. *(3 BE)*

### Aufgabe 7: Zwei Formen derselben Ableitung (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = \dfrac{\left(\ln(x)\right)^2}{x}$ und $x > 0$.

**a)** Weisen Sie nach, dass $f'(x) = \dfrac{\ln(x) \cdot \left(2 - \ln(x)\right)}{x^2}$ gilt. *(3 BE)*

**b)** Jemand erhält für die Ableitung den Term $\dfrac{2\ln(x)}{x^2} - \left(\dfrac{\ln(x)}{x}\right)^2$. Zeigen Sie, dass auch dieser Term richtig ist. *(1 BE)*

**c)** Bestimmen Sie Lage und Art der Extrempunkte des Graphen von $f$. *(3 BE)*

### Aufgabe 8: Der schnellste Weg zur Person im Wasser (9 BE, mit Hilfsmitteln)

Eine Rettungsschwimmerin steht am Punkt $A$ eines geradlinigen Ufers. Eine Person im Wasser ist $20\,\mathrm{m}$ vom Ufer entfernt. Der Punkt $B$ des Ufers, der dieser Person am nächsten liegt, ist $100\,\mathrm{m}$ von $A$ entfernt.

Die Rettungsschwimmerin läuft mit $6\,\mathrm{m}$ pro Sekunde am Ufer entlang in Richtung $B$. In der Entfernung $x$ vor $B$ springt sie ins Wasser und schwimmt mit $1{,}5\,\mathrm{m}$ pro Sekunde geradlinig zur Person ($0 \leq x \leq 100$, $x$ in Metern). Die Zeit für den Sprung und eine Strömung werden vernachlässigt. Die benötigte Zeit in Sekunden wird mit $t(x)$ bezeichnet.

**a)** Begründen Sie, dass $t(x) = \dfrac{100 - x}{6} + \dfrac{\sqrt{x^2 + 400}}{1{,}5}$ gilt. *(2 BE)*

**b)** Weisen Sie nach, dass $t'(x) = \dfrac{4x - \sqrt{x^2 + 400}}{6\sqrt{x^2 + 400}}$ gilt. *(3 BE)*

**c)** Bestimmen Sie den Wert von $x$, für den die benötigte Zeit am kleinsten ist, und diese Zeit, jeweils auf eine Dezimale genau. *(4 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Nachweis einer Stammfunktion (6 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = \dfrac{1}{\sqrt{x^2 + 9}}$.

**a)** Zeigen Sie, dass die in $\mathbb{R}$ definierte Funktion $F$ mit $F(x) = \ln\left(x + \sqrt{x^2 + 9}\right)$ eine Stammfunktion von $f$ ist. *(4 BE)*

**b)** Berechnen Sie $\int_0^4 f(x) \,\mathrm{d}x$ und fassen Sie das Ergebnis zu einem einzigen Logarithmus zusammen. *(2 BE)*

### Aufgabe 10: Umformungen beurteilen (6 BE, ohne Hilfsmittel)

Beurteilen Sie jeweils, ob die Aussage wahr ist.

**a)** Für die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = \sqrt{x^2 + 16}$ gilt $f'(x) = \dfrac{x}{x + 4}$ für alle $x > 0$. *(2 BE)*

**b)** Die Terme $\dfrac{x - 9}{\sqrt{x} + 3}$ und $\sqrt{x} - 3$ haben für jedes $x \geq 0$ denselben Wert. *(2 BE)*

**c)** Für die in $\mathbb{R}$ definierte Funktion $g$ mit $g(x) = \ln\left(\dfrac{\mathrm{e}^x}{\mathrm{e}^x + 1}\right)$ gilt $g'(x) = \dfrac{1}{\mathrm{e}^x + 1}$. *(2 BE)*

### Aufgabe 11: Waagrechte Tangenten in einer Schar (6 BE, ohne Hilfsmittel)

Gegeben sind die Funktionen $f_a$ mit $f_a(x) = (x + a) \cdot \sqrt{x + 3}$, $a \in \mathbb{R}$ und dem Definitionsbereich $[-3;\infty[$.

**a)** Zeigen Sie, dass $f_a'(x) = \dfrac{3x + a + 6}{2\sqrt{x + 3}}$ für $x > -3$ gilt. *(3 BE)*

**b)** Bestimmen Sie alle Werte von $a$, für die der Graph von $f_a$ an einer Stelle $x > -3$ eine waagrechte Tangente besitzt. *(3 BE)*
