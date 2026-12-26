# Aufgaben zu Rezept 05: Verkettung und Definitionsbereich

> Übungssatz zu [Rezept 05: Verkettung und Definitionsbereich](../rezepte/05_verkettung_definitionsbereich.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/05_verkettung_definitionsbereich.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Maximale Definitionsbereiche (5 BE, ohne Hilfsmittel)

Bestimmen Sie jeweils den maximalen Definitionsbereich der Funktion.

**a)** $f(x) = \ln(8 - 2x)$ *(1 BE)*

**b)** $g(x) = \sqrt{3x + 12}$ *(1 BE)*

**c)** $h(x) = \dfrac{1}{x^2 - 2x - 15}$ *(2 BE)*

**d)** $k(x) = \dfrac{5}{\sqrt{x - 7}}$ *(1 BE)*

### Aufgabe 2: Reihenfolge der Verkettung (5 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^2 - 4x$ und die für $x \geq 0$ definierte Funktion $g$ mit $g(x) = \sqrt{x}$. Betrachtet werden die Verkettungen $h(x) = g(f(x))$ und $k(x) = f(g(x))$.

**a)** Geben Sie jeweils einen Term von $h$ und $k$ an, in dem $f$ und $g$ nicht mehr vorkommen. *(2 BE)*

**b)** Bestimmen Sie die maximalen Definitionsbereiche $D_h$ und $D_k$. *(3 BE)*

### Aufgabe 3: Ableiten mit der Kettenregel (5 BE, ohne Hilfsmittel)

Bestimmen Sie jeweils einen Term der Ableitungsfunktion.

**a)** $f(x) = (5 - 3x)^4$ mit $x \in \mathbb{R}$ *(1 BE)*

**b)** $g(x) = \mathrm{e}^{x^2 - 6x}$ mit $x \in \mathbb{R}$ *(1 BE)*

**c)** $h(x) = \ln(4x^2 + 9)$ mit $x \in \mathbb{R}$ *(1 BE)*

**d)** $k(x) = \sin(4x^2)$ mit $x \in \mathbb{R}$ *(1 BE)*

**e)** $p(x) = \sqrt{6x + 5}$ mit $x > -\frac{5}{6}$ *(1 BE)*

### Aufgabe 4: Definitionsbereich aus Eigenschaften (4 BE, ohne Hilfsmittel)

Der Graph einer in $\mathbb{R}$ definierten quadratischen Funktion $f$ ist eine nach unten geöffnete Parabel. Die Nullstellen von $f$ sind $-2$ und $6$.

Geben Sie jeweils den maximalen Definitionsbereich an und begründen Sie Ihre Angabe kurz.

**a)** $g(x) = \ln(f(x))$ *(1 BE)*

**b)** $h(x) = \sqrt{f(x)}$ *(1 BE)*

**c)** $k(x) = \dfrac{1}{f(x)}$ *(1 BE)*

**d)** $p(x) = \dfrac{1}{\sqrt{-f(x)}}$ *(1 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Logarithmus einer Funktion mit bekanntem Graphen (7 BE, ohne Hilfsmittel)

Die Funktion $f$ ist in $\mathbb{R}$ definiert und differenzierbar. Ihr Graph hat genau zwei Extrempunkte, den Tiefpunkt $T(-1 \mid 0)$ und den Hochpunkt $H(3 \mid 4)$. Außer in $T$ hat er nur an der Stelle $5$ einen gemeinsamen Punkt mit der $x$-Achse und schneidet sie dort. Im Punkt $P(1 \mid 2)$ hat der Graph von $f$ die Steigung $\frac{3}{2}$.

Betrachtet wird die Funktion $g$ mit $g(x) = \ln(f(x))$ und maximalem Definitionsbereich $D_g$.

**a)** Bestimmen Sie $D_g$ und begründen Sie Ihre Angabe. *(2 BE)*

**b)** Geben Sie das Verhalten von $g$ für $x \to -1$ und für $x \to 5^-$ an. *(1 BE)*

**c)** Berechnen Sie $g'(1)$. *(2 BE)*

**d)** Begründen Sie, dass der Graph von $g$ genau einen Extrempunkt besitzt, und geben Sie dessen Art und Koordinaten an. *(2 BE)*

### Aufgabe 6: Kettenregel mit einer Wertetabelle (5 BE, ohne Hilfsmittel)

Die Funktionen $f$ und $g$ sind in $\mathbb{R}$ definiert und differenzierbar. Die Tabelle enthält einige ihrer Funktionswerte und Ableitungswerte.

| $x$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|
| $f(x)$ | $2$ | $4$ | $3$ | $1$ |
| $f'(x)$ | $3$ | $1$ | $-1$ | $-2$ |
| $g(x)$ | $4$ | $3$ | $1$ | $2$ |
| $g'(x)$ | $-2$ | $-3$ | $-1$ | $3$ |

**a)** Es sei $h(x) = g(f(x))$. Berechnen Sie $h(1)$ und $h'(1)$. *(2 BE)*

**b)** Es sei $k(x) = f(g(x))$. Berechnen Sie $k'(3)$. *(1 BE)*

**c)** Es seien $p(x) = \left(f(x)\right)^2$ und $q(x) = \mathrm{e}^{g(x)}$. Berechnen Sie $p'(4)$ und $q'(4)$. *(2 BE)*

### Aufgabe 7: Boot am Seil (11 BE, mit Hilfsmitteln)

Ein Boot wird mit einem straff gespannten Seil an eine senkrechte Kaimauer gezogen. Die Seilwinde befindet sich an der Mauer, und zwar $2\,\mathrm{m}$ höher als der Befestigungspunkt des Seils am Boot. Zum Zeitpunkt $t = 0$ ist das Seil zwischen Winde und Boot $10\,\mathrm{m}$ lang. Danach verkürzt die Winde das Seil um $0{,}5\,\mathrm{m}$ pro Sekunde. Die waagrechte Entfernung des Befestigungspunkts von der Mauer wird mit $a(t)$ bezeichnet ($t$ in Sekunden, $a(t)$ in Metern).

**a)** Weisen Sie nach, dass $a(t) = \sqrt{0{,}25t^2 - 10t + 96}$ gilt. *(2 BE)*

**b)** Bestimmen Sie den maximalen Definitionsbereich $D$ des Terms $\sqrt{0{,}25t^2 - 10t + 96}$. Geben Sie den Teil von $D$ an, der im Sachzusammenhang sinnvoll ist, und begründen Sie, dass Werte $t \geq 24$ nicht dazugehören. *(4 BE)*

**c)** Berechnen Sie $a'(8)$ auf zwei Dezimalen genau und deuten Sie den Wert im Sachzusammenhang. *(3 BE)*

**d)** Untersuchen Sie das Verhalten von $a'(t)$ für $t \to 16^-$ und beurteilen Sie damit, ob das Modell den Vorgang unmittelbar vor der Mauer realistisch beschreibt. *(2 BE)*

### Aufgabe 8: Logarithmus eines Bruchs (6 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = \ln\left(\dfrac{x + 3}{5 - x}\right)$ und maximalem Definitionsbereich $D$.

**a)** Bestimmen Sie $D$. *(2 BE)*

**b)** Zeigen Sie, dass $f'(x) = \dfrac{8}{(x + 3) \cdot (5 - x)}$ gilt. *(3 BE)*

**c)** Begründen Sie, dass $f$ umkehrbar ist. *(1 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Definitionsbereich mit Parameter (6 BE, ohne Hilfsmittel)

Gegeben sind die Funktionen $f_a$ mit $f_a(x) = \ln(x^2 - 6x + a)$, $a \in \mathbb{R}$ und maximalem Definitionsbereich $D_a$.

**a)** Bestimmen Sie alle Werte von $a$, für die $D_a = \mathbb{R}$ gilt. *(2 BE)*

**b)** Bestimmen Sie den Wert von $a$, für den genau eine reelle Zahl nicht zu $D_a$ gehört, und geben Sie diese Zahl an. *(1 BE)*

**c)** Bestimmen Sie den Wert von $a$, für den die nicht zu $D_a$ gehörenden Zahlen ein Intervall der Länge $4$ bilden. *(3 BE)*

### Aufgabe 10: Äußere Funktion mit eingeschränktem Definitionsbereich (5 BE, ohne Hilfsmittel)

Die Funktion $f$ ist nur im Intervall $[0;4]$ definiert und dort streng monoton fallend. Es gilt $f(0) = 6$ und $f(4) = -2$. Betrachtet wird die Funktion $h$ mit $h(x) = f(x^2 - 5)$ und maximalem Definitionsbereich $D_h$.

**a)** Bestimmen Sie $D_h$. *(3 BE)*

**b)** Bestimmen Sie den größten Funktionswert von $h$ und alle Stellen, an denen er angenommen wird. *(2 BE)*

### Aufgabe 11: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

Beurteilen Sie jeweils, ob die Aussage wahr ist.

**a)** Die Funktionen $f$ mit $f(x) = \ln(x^2 - 4)$ und $g$ mit $g(x) = \ln(x - 2) + \ln(x + 2)$ haben denselben maximalen Definitionsbereich. *(2 BE)*

**b)** Ist $u$ eine in $\mathbb{R}$ definierte, differenzierbare Funktion mit ausschließlich positiven Funktionswerten, so haben $u$ und die Funktion $w$ mit $w(x) = \ln(u(x))$ dieselben Extremstellen. *(2 BE)*

**c)** Ist $v$ eine in $\mathbb{R}$ definierte, streng monoton steigende Funktion, so hat der maximale Definitionsbereich der Funktion $s$ mit $s(x) = \sqrt{v(x)}$ stets eine kleinste Zahl. *(2 BE)*
