# Aufgaben zu Rezept 16: Verschachtelte Kettenregel

> Übungssatz zu [Rezept 16: Verschachtelte Kettenregel](../rezepte/16_kettenregel_verschachtelt.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/16_kettenregel_verschachtelt.md). Weitere kurze Aufgaben: [Rezept 16b: Kettenregel im Abiturstil](../rezepte/16b_kettenregel_abituraufgaben.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Grundmuster (4 BE, ohne Hilfsmittel)

Bestimmen Sie jeweils einen Term der Ableitungsfunktion.

**a)** $f(x) = \ln(x^3 + 1)$ mit $x > -1$ *(1 BE)*

**b)** $g(x) = \sqrt{9 - 4x}$ mit $x < \frac{9}{4}$ *(1 BE)*

**c)** $h(x) = 6 \cdot \mathrm{e}^{1 - \frac{x}{3}}$ mit $x \in \mathbb{R}$ *(1 BE)*

**d)** $k(x) = \cos(3x^2)$ mit $x \in \mathbb{R}$ *(1 BE)*

### Aufgabe 2: Produktregel mit Kettenregel (6 BE, ohne Hilfsmittel)

Bestimmen Sie jeweils einen Term der Ableitungsfunktion. Klammern Sie in a) und c) so weit wie möglich aus.

**a)** $f(x) = x^2 \cdot \mathrm{e}^{-4x}$ mit $x \in \mathbb{R}$ *(2 BE)*

**b)** $g(x) = x \cdot \ln(5x)$ mit $x > 0$ *(2 BE)*

**c)** $h(x) = (x - 4) \cdot (2x + 1)^3$ mit $x \in \mathbb{R}$ *(2 BE)*

### Aufgabe 3: Doppelte Verkettung (6 BE, ohne Hilfsmittel)

Bestimmen Sie jeweils einen Term der Ableitungsfunktion.

**a)** $f(x) = \mathrm{e}^{\sqrt{2x + 1}}$ mit $x > -\frac{1}{2}$ *(2 BE)*

**b)** $g(x) = \left(\ln(3x)\right)^2$ mit $x > 0$ *(2 BE)*

**c)** $h(x) = \ln\left(5 + \mathrm{e}^{-x^2}\right)$ mit $x \in \mathbb{R}$ *(2 BE)*

### Aufgabe 4: Fehler finden (4 BE, ohne Hilfsmittel)

In beiden Rechnungen wurde falsch abgeleitet. Beschreiben Sie jeweils den Fehler und geben Sie einen richtigen Term der Ableitungsfunktion an.

**a)** Für $f(x) = \ln(7 - 2x)$ mit $x < \frac{7}{2}$ wird die Ableitung $\dfrac{1}{7 - 2x}$ angegeben. *(2 BE)*

**b)** Für $g(x) = x \cdot \mathrm{e}^{3x}$ mit $x \in \mathbb{R}$ wird die Ableitung $1 \cdot 3\mathrm{e}^{3x}$ angegeben. *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Tangente und Extrempunkt einer Wurzelfunktion (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = (x - 1) \cdot \sqrt{2x + 1}$ und dem Definitionsbereich $\left[-\frac{1}{2};\infty\right[$.

**a)** Zeigen Sie, dass $f'(x) = \dfrac{3x}{\sqrt{2x + 1}}$ für $x > -\frac{1}{2}$ gilt. *(3 BE)*

**b)** Bestimmen Sie eine Gleichung der Tangente an den Graphen von $f$ im Punkt $P(4 \mid f(4))$. *(2 BE)*

**c)** Der Graph von $f$ hat genau einen Punkt mit waagrechter Tangente. Bestimmen Sie dessen Koordinaten und weisen Sie nach, dass es sich um einen Tiefpunkt handelt. *(2 BE)*

### Aufgabe 6: Logarithmus einer quadratischen Funktion (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = \ln(x^2 - 4x + 8)$ und maximalem Definitionsbereich $D$.

**a)** Begründen Sie, dass $D = \mathbb{R}$ gilt. *(1 BE)*

**b)** Bestimmen Sie Lage und Art des Extrempunkts des Graphen von $f$. *(3 BE)*

**c)** Zeigen Sie, dass $f''(x) = \dfrac{-2x \cdot (x - 4)}{(x^2 - 4x + 8)^2}$ gilt, und geben Sie die Koordinaten der Wendepunkte des Graphen von $f$ an. *(3 BE)*

### Aufgabe 7: Wachstum einer Hopfenpflanze (11 BE, mit Hilfsmitteln)

Die Höhe einer Hopfenpflanze wird für $t \geq 0$ modellhaft durch die Funktion $h$ mit $h(t) = \dfrac{7}{1 + 34 \cdot \mathrm{e}^{-0{,}12t}}$ beschrieben. Dabei ist $t$ die Zeit in Tagen seit Beobachtungsbeginn und $h(t)$ die Höhe in Metern.

**a)** Zeigen Sie, dass $h'(t) = \dfrac{28{,}56 \cdot \mathrm{e}^{-0{,}12t}}{\left(1 + 34 \cdot \mathrm{e}^{-0{,}12t}\right)^2}$ gilt. *(3 BE)*

**b)** Berechnen Sie auf eine Dezimale genau den Zeitpunkt, zu dem die Pflanze $3{,}5\,\mathrm{m}$ hoch ist, und bestimmen Sie die momentane Wachstumsgeschwindigkeit zu diesem Zeitpunkt. *(4 BE)*

**c)** Weisen Sie nach, dass $h'(t) = 0{,}12 \cdot h(t) \cdot \left(1 - \dfrac{h(t)}{7}\right)$ gilt. Begründen Sie damit ohne weitere Ableitung, dass die Pflanze bei einer Höhe von $3{,}5\,\mathrm{m}$ am schnellsten wächst. *(4 BE)*

### Aufgabe 8: Verkettung mit einer Funktion ohne Term (6 BE, ohne Hilfsmittel)

Die Funktion $f$ ist in $\mathbb{R}$ definiert und differenzierbar. Ihr Graph hat den Hochpunkt $H(2 \mid 3)$ und den Tiefpunkt $T(5 \mid -1)$. Außer an den Stellen $2$ und $5$ hat $f'$ keine Nullstellen.

**a)** Gegeben ist die Funktion $g$ mit $g(x) = \mathrm{e}^{-f(x)}$. Drücken Sie $g'(x)$ mithilfe von $f(x)$ und $f'(x)$ aus. *(1 BE)*

**b)** Bestimmen Sie Lage und Art der Extrempunkte des Graphen von $g$. *(3 BE)*

**c)** Gegeben ist die Funktion $k$ mit $k(x) = f(x^2 + 1)$. Bestimmen Sie alle Stellen, an denen der Graph von $k$ eine waagrechte Tangente hat. *(2 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Zweite Ableitung einer Verkettung (5 BE, ohne Hilfsmittel)

Die Funktion $u$ ist in $\mathbb{R}$ definiert und zweimal differenzierbar. Betrachtet wird die Funktion $f$ mit $f(x) = \mathrm{e}^{u(x)}$.

**a)** Zeigen Sie, dass $f''(x) = \left(u''(x) + \left(u'(x)\right)^2\right) \cdot \mathrm{e}^{u(x)}$ gilt. *(2 BE)*

**b)** Es gelte $u''(x) > 0$ für alle $x \in \mathbb{R}$. Begründen Sie, dass der Graph von $f$ dann in $\mathbb{R}$ linksgekrümmt ist. *(1 BE)*

**c)** Beurteilen Sie die folgende Aussage: Ist der Graph von $f$ in $\mathbb{R}$ linksgekrümmt, so ist auch der Graph von $u$ in $\mathbb{R}$ linksgekrümmt. *(2 BE)*

### Aufgabe 10: Schar von e-Funktionen (6 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierten Funktionen $f_a$ mit $f_a(x) = \mathrm{e}^{ax - x^2}$ und $a \in \mathbb{R}$.

**a)** Bestimmen Sie Lage und Art des Extrempunkts des Graphen von $f_a$ in Abhängigkeit von $a$. *(3 BE)*

**b)** Zeigen Sie, dass die Extrempunkte aller Funktionen der Schar auf dem Graphen der Funktion $g$ mit $g(x) = \mathrm{e}^{x^2}$ liegen. *(1 BE)*

**c)** Zeigen Sie, dass die Graphen von je zwei verschiedenen Funktionen der Schar genau einen Punkt gemeinsam haben, und geben Sie dessen Koordinaten an. *(2 BE)*
