# Lösungen zu Rezept 16: Verschachtelte Kettenregel

> Lösungen zum [Übungssatz 16](../16_kettenregel_verschachtelt.md). Verfahren: [Rezept 16: Verschachtelte Kettenregel](../../rezepte/16_kettenregel_verschachtelt.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Grundmuster (4 BE, ohne Hilfsmittel)

**a)** Innere Funktion $x^3 + 1$, innere Ableitung $3x^2$. Die innere Ableitung kommt in den Zähler, die innere Funktion in den Nenner.

**Ergebnis a):** $f'(x) = \frac{3x^2}{x^3 + 1}$

**b)** Innere Ableitung $-4$, danach mit $2$ kürzen:

$$g'(x) = \frac{-4}{2\sqrt{9 - 4x}} = -\frac{2}{\sqrt{9 - 4x}}$$

**Ergebnis b):** $g'(x) = -\frac{2}{\sqrt{9 - 4x}}$

**c)** Der Exponent $1 - \frac{x}{3}$ hat die Ableitung $-\frac{1}{3}$. Der Faktor $6$ bleibt stehen:

$$h'(x) = 6 \cdot \mathrm{e}^{1 - \frac{x}{3}} \cdot \left(-\frac{1}{3}\right) = -2 \cdot \mathrm{e}^{1 - \frac{x}{3}}$$

**Ergebnis c):** $h'(x) = -2 \cdot \mathrm{e}^{1 - \frac{x}{3}}$

**d)** Die Ableitung des Kosinus ist der negative Sinus, die innere Ableitung ist $6x$.

**Ergebnis d):** $k'(x) = -6x \cdot \sin(3x^2)$

**Typischer Fehler:** Das Minuszeichen der inneren Ableitung fehlt, vor allem in b) und c). Kontrolle: Beide Funktionen fallen streng monoton, also muss die Ableitung negativ sein.

### Aufgabe 2: Produktregel mit Kettenregel (6 BE, ohne Hilfsmittel)

**a)** Erster Faktor $x^2$ mit Ableitung $2x$, zweiter Faktor $\mathrm{e}^{-4x}$ mit Ableitung $-4\mathrm{e}^{-4x}$ (Kettenregel):

$$f'(x) = 2x \cdot \mathrm{e}^{-4x} + x^2 \cdot (-4) \cdot \mathrm{e}^{-4x} = 2x \cdot (1 - 2x) \cdot \mathrm{e}^{-4x}$$

**Ergebnis a):** $f'(x) = 2x \cdot (1 - 2x) \cdot \mathrm{e}^{-4x}$

**b)** Der Faktor $\ln(5x)$ hat die Ableitung $\frac{5}{5x} = \frac{1}{x}$:

$$g'(x) = 1 \cdot \ln(5x) + x \cdot \frac{1}{x} = \ln(5x) + 1$$

**Ergebnis b):** $g'(x) = \ln(5x) + 1$

**c)** Der Faktor $(2x + 1)^3$ hat die Ableitung $3 \cdot (2x + 1)^2 \cdot 2 = 6 \cdot (2x + 1)^2$:

$$h'(x) = (2x + 1)^3 + (x - 4) \cdot 6 \cdot (2x + 1)^2$$

Der gemeinsame Faktor $(2x + 1)^2$ wird ausgeklammert:

$$h'(x) = (2x + 1)^2 \cdot (2x + 1 + 6x - 24) = (2x + 1)^2 \cdot (8x - 23)$$

**Ergebnis c):** $h'(x) = (2x + 1)^2 \cdot (8x - 23)$

**Typischer Fehler:** Produkt- und Kettenregel werden vermischt, etwa wenn in c) nur die beiden Ableitungen $1$ und $6 \cdot (2x + 1)^2$ multipliziert werden. Abhilfe: Zuerst das Gerüst der Produktregel mit zwei Summanden hinschreiben, dann den verketteten Faktor ableiten.

### Aufgabe 3: Doppelte Verkettung (6 BE, ohne Hilfsmittel)

**a)** Von außen nach innen gibt es drei Schichten: e-Funktion, Wurzel, linearer Term. Die drei Ableitungen werden multipliziert:

$$f'(x) = \mathrm{e}^{\sqrt{2x + 1}} \cdot \frac{1}{2\sqrt{2x + 1}} \cdot 2 = \frac{\mathrm{e}^{\sqrt{2x + 1}}}{\sqrt{2x + 1}}$$

**Ergebnis a):** $f'(x) = \frac{\mathrm{e}^{\sqrt{2x + 1}}}{\sqrt{2x + 1}}$

**b)** Schichten: Quadrat, Logarithmus, linearer Term.

$$g'(x) = 2 \cdot \ln(3x) \cdot \frac{1}{3x} \cdot 3 = \frac{2 \cdot \ln(3x)}{x}$$

**Ergebnis b):** $g'(x) = \frac{2 \cdot \ln(3x)}{x}$

**c)** Die innere Funktion $5 + \mathrm{e}^{-x^2}$ ist selbst verkettet. Ihre Ableitung ist $-2x \cdot \mathrm{e}^{-x^2}$, der Summand $5$ fällt weg.

$$h'(x) = \frac{-2x \cdot \mathrm{e}^{-x^2}}{5 + \mathrm{e}^{-x^2}}$$

**Ergebnis c):** $h'(x) = \frac{-2x \cdot \mathrm{e}^{-x^2}}{5 + \mathrm{e}^{-x^2}}$

**Typischer Fehler:** Die innerste Ableitung wird vergessen, weil nach zwei Schritten schon ein längerer Term dasteht. Kontrolle: Die Zahl der Faktoren muss zur Zahl der Schichten passen, hier also drei.

### Aufgabe 4: Fehler finden (4 BE, ohne Hilfsmittel)

**a)** Es wurde nur die äußere Funktion abgeleitet. Die innere Ableitung $-2$ fehlt.

**Ergebnis a):** Die innere Ableitung wurde vergessen. Richtig ist $f'(x) = -\frac{2}{7 - 2x}$.

**b)** Es wurden die Ableitungen der beiden Faktoren multipliziert. Ein Produkt wird aber mit der Produktregel abgeleitet, die zwei Summanden liefert:

$$g'(x) = 1 \cdot \mathrm{e}^{3x} + x \cdot 3 \cdot \mathrm{e}^{3x} = (1 + 3x) \cdot \mathrm{e}^{3x}$$

**Ergebnis b):** Die Produktregel wurde nicht angewendet, sondern nur die Ableitungen der Faktoren multipliziert. Richtig ist $g'(x) = (1 + 3x) \cdot \mathrm{e}^{3x}$.

**Typischer Fehler:** Es wird nur das richtige Ergebnis notiert. Der Operator „Beschreiben" verlangt zusätzlich einen Satz dazu, welche Regel verletzt wurde.

## Stufe 2: Abiturniveau

### Aufgabe 5: Tangente und Extrempunkt einer Wurzelfunktion (7 BE, ohne Hilfsmittel)

**a)** Der Faktor $\sqrt{2x + 1}$ hat die Ableitung $\frac{2}{2\sqrt{2x + 1}} = \frac{1}{\sqrt{2x + 1}}$. Produktregel:

$$f'(x) = 1 \cdot \sqrt{2x + 1} + (x - 1) \cdot \frac{1}{\sqrt{2x + 1}}$$

Den ersten Summanden mit $\sqrt{2x + 1}$ erweitern:

$$f'(x) = \frac{(2x + 1) + (x - 1)}{\sqrt{2x + 1}} = \frac{3x}{\sqrt{2x + 1}}$$

**Ergebnis a):** $f'(x) = \frac{3x}{\sqrt{2x + 1}}$

**b)** Funktionswert und Steigung an der Stelle $4$:

$f(4) = 3 \cdot \sqrt{9} = 9$ und $f'(4) = \frac{12}{\sqrt{9}} = 4$.

Einsetzen von $P(4 \mid 9)$ in den Ansatz mit Steigung $4$ und $y$-Achsenabschnitt $c$: $9 = 4 \cdot 4 + c$, also $c = -7$.

**Ergebnis b):** $y = 4x - 7$

**c)** Der Bruch ist genau dann null, wenn sein Zähler null ist: $3x = 0$, also $x = 0$.

Der Nenner ist für $x > -\frac{1}{2}$ positiv. Also hat $f'(x)$ das Vorzeichen von $3x$: negativ für $-\frac{1}{2} < x < 0$, positiv für $x > 0$. Der Wechsel von minus nach plus bedeutet einen Tiefpunkt.

Funktionswert: $f(0) = -1 \cdot \sqrt{1} = -1$.

**Ergebnis c):** Tiefpunkt $T(0 \mid -1)$

**Typischer Fehler:** In a) wird der erste Summand nicht erweitert, sondern einfach auf den Bruchstrich geschrieben. Dann steht im Zähler $\sqrt{2x + 1} + x - 1$, und der vorgegebene Term lässt sich nicht erreichen.

### Aufgabe 6: Logarithmus einer quadratischen Funktion (7 BE, ohne Hilfsmittel)

**a)** Quadratische Ergänzung: $x^2 - 4x + 8 = (x - 2)^2 + 4$. Ein Quadrat ist nie negativ, das Argument des Logarithmus ist also mindestens $4$ und damit für alle reellen Zahlen positiv.

**Ergebnis a):** Das Argument des Logarithmus ist für jede reelle Zahl positiv.

**b)** Kettenregel:

$$f'(x) = \frac{2x - 4}{x^2 - 4x + 8}$$

Der Nenner ist nach a) immer positiv. Der Zähler ist null für $x = 2$, negativ für $x < 2$ und positiv für $x > 2$. Also liegt bei $2$ ein Tiefpunkt vor.

Funktionswert: $f(2) = \ln(4 - 8 + 8) = \ln(4)$.

**Ergebnis b):** Tiefpunkt $T(2 \mid \ln(4))$

**c)** Quotientenregel:

$$f''(x) = \frac{2 \cdot (x^2 - 4x + 8) - (2x - 4) \cdot (2x - 4)}{(x^2 - 4x + 8)^2}$$

Zähler vereinfachen:

$$2x^2 - 8x + 16 - (4x^2 - 16x + 16) = -2x^2 + 8x = -2x \cdot (x - 4)$$

Damit steht der vorgegebene Term da. Der Zähler hat die einfachen Nullstellen $0$ und $4$, der Nenner ist positiv. Also wechselt $f''$ an beiden Stellen das Vorzeichen, und es liegen Wendestellen vor.

Funktionswerte: $f(0) = \ln(8)$ und $f(4) = \ln(16 - 16 + 8) = \ln(8)$.

**Ergebnis c):** $f''(x) = \frac{-2x \cdot (x - 4)}{(x^2 - 4x + 8)^2}$, $W_1(0 \mid \ln(8))$, $W_2(4 \mid \ln(8))$

**Typischer Fehler:** Beim Subtrahieren des Quadrats $(2x - 4)^2$ fehlt die Klammer, sodass aus $-16x$ kein $+16x$ wird. Dann kommt im Zähler ein Term mit anderen Nullstellen heraus, was beim Vergleich mit dem vorgegebenen Term auffällt.

### Aufgabe 7: Wachstum einer Hopfenpflanze (11 BE, mit Hilfsmitteln)

**a)** Als Potenz geschrieben ist $h(t) = 7 \cdot \left(1 + 34 \cdot \mathrm{e}^{-0{,}12t}\right)^{-1}$. Es gibt drei Schichten: Potenz mit Exponent $-1$, e-Funktion, linearer Exponent.

Ableitung der Klammer: $34 \cdot \mathrm{e}^{-0{,}12t} \cdot (-0{,}12) = -4{,}08 \cdot \mathrm{e}^{-0{,}12t}$

$$h'(t) = 7 \cdot (-1) \cdot \left(1 + 34 \cdot \mathrm{e}^{-0{,}12t}\right)^{-2} \cdot (-4{,}08) \cdot \mathrm{e}^{-0{,}12t} = \frac{28{,}56 \cdot \mathrm{e}^{-0{,}12t}}{\left(1 + 34 \cdot \mathrm{e}^{-0{,}12t}\right)^2}$$

**Ergebnis a):** $h'(t) = \frac{28{,}56 \cdot \mathrm{e}^{-0{,}12t}}{\left(1 + 34 \cdot \mathrm{e}^{-0{,}12t}\right)^2}$

**b)** Aus $h(t) = 3{,}5$ folgt, dass der Nenner den Wert $2$ hat:

$1 + 34 \cdot \mathrm{e}^{-0{,}12t} = 2$, also $\mathrm{e}^{-0{,}12t} = \frac{1}{34}$ und $-0{,}12t = -\ln(34)$.

$$t = \frac{\ln(34)}{0{,}12} \approx 29{,}4$$

Zu diesem Zeitpunkt hat $\mathrm{e}^{-0{,}12t}$ den Wert $\frac{1}{34}$, der Nenner von $h'(t)$ hat den Wert $2^2$. Die Wachstumsgeschwindigkeit ist also

$$\frac{28{,}56 \cdot \frac{1}{34}}{2^2} = \frac{0{,}84}{4} = 0{,}21$$

**Ergebnis b):** Die Pflanze erreicht diese Höhe nach $t = \frac{\ln(34)}{0{,}12} \approx 29{,}4$ Tagen und wächst dann mit $0{,}21$ Metern pro Tag.

**c)** Der zweite Faktor wird auf einen Bruch gebracht:

$$1 - \frac{h(t)}{7} = 1 - \frac{1}{1 + 34 \cdot \mathrm{e}^{-0{,}12t}} = \frac{34 \cdot \mathrm{e}^{-0{,}12t}}{1 + 34 \cdot \mathrm{e}^{-0{,}12t}}$$

Damit gilt:

$$0{,}12 \cdot h(t) \cdot \left(1 - \frac{h(t)}{7}\right) = 0{,}12 \cdot \frac{7}{1 + 34 \cdot \mathrm{e}^{-0{,}12t}} \cdot \frac{34 \cdot \mathrm{e}^{-0{,}12t}}{1 + 34 \cdot \mathrm{e}^{-0{,}12t}} = \frac{28{,}56 \cdot \mathrm{e}^{-0{,}12t}}{\left(1 + 34 \cdot \mathrm{e}^{-0{,}12t}\right)^2}$$

Das ist der Term aus a).

Die Wachstumsgeschwindigkeit hängt also nur von der Höhe ab. Bezeichnet $z$ die Höhe, so ist die Wachstumsgeschwindigkeit $0{,}12 \cdot z \cdot \left(1 - \frac{z}{7}\right)$. Der zugehörige Graph ist eine nach unten geöffnete Parabel mit den Nullstellen $0$ und $7$. Ihr Scheitel liegt in der Mitte bei $3{,}5$. Diese Höhe wird nach b) tatsächlich erreicht, also ist die Wachstumsgeschwindigkeit dort am größten.

**Ergebnis c):** Die Wachstumsgeschwindigkeit ist ein quadratischer Term der Höhe. Seine Parabel ist nach unten geöffnet und hat ihren Scheitel in der Mitte der beiden Nullstellen, also bei der angegebenen Höhe.

**Typischer Fehler:** In a) werden die Minuszeichen aus dem Exponenten $-1$ und aus der inneren Ableitung $-0{,}12$ nicht beide berücksichtigt. Ein negatives Ergebnis würde bedeuten, dass die Pflanze schrumpft. In b) wird $\mathrm{e}^{-0{,}12t}$ mit dem gerundeten Zeitpunkt statt mit dem exakten Wert $\frac{1}{34}$ berechnet.

### Aufgabe 8: Verkettung mit einer Funktion ohne Term (6 BE, ohne Hilfsmittel)

**a)** Der Exponent $-f(x)$ hat die Ableitung $-f'(x)$. Die e-Funktion bleibt unverändert stehen:

$$g'(x) = -f'(x) \cdot \mathrm{e}^{-f(x)}$$

**Ergebnis a):** Die Ableitung ist das Produkt aus der unveränderten e-Funktion und der mit minus eins multiplizierten Ableitung der gegebenen Funktion.

**b)** Die e-Funktion ist immer positiv. Also hat $g'(x)$ stets das entgegengesetzte Vorzeichen von $f'(x)$ und dieselben Nullstellen $2$ und $5$.

- An der Stelle $2$ hat $f$ einen Hochpunkt, $f'$ wechselt von plus nach minus. Also wechselt $g'$ von minus nach plus, und $g$ hat dort einen Tiefpunkt mit dem Funktionswert $\mathrm{e}^{-3}$.
- An der Stelle $5$ hat $f$ einen Tiefpunkt, $f'$ wechselt von minus nach plus. Also wechselt $g'$ von plus nach minus, und $g$ hat dort einen Hochpunkt mit dem Funktionswert $\mathrm{e}^{-(-1)} = \mathrm{e}$.

**Ergebnis b):** Tiefpunkt $(2 \mid \mathrm{e}^{-3})$, Hochpunkt $(5 \mid \mathrm{e})$

**c)** Kettenregel: $k'(x) = f'(x^2 + 1) \cdot 2x$. Das Produkt ist null, wenn ein Faktor null ist.

- $2x = 0$ gilt für $x = 0$.
- $f'(x^2 + 1)$ ist genau dann null, wenn das Argument $2$ oder $5$ ist. $x^2 + 1 = 2$ gilt für $x = -1$ und $x = 1$. Ferner gilt $x^2 + 1 = 5$ für $x = -2$ und $x = 2$.

**Ergebnis c):** $x \in \{-2; -1; 0; 1; 2\}$

**Typischer Fehler:** In b) wird die Art der Extrempunkte von $f$ übernommen. Das Minuszeichen im Exponenten vertauscht aber Hoch- und Tiefpunkt. In c) wird die innere Ableitung $2x$ vergessen, dann fehlt die Stelle $0$.

## Stufe 3: Knifflig

### Aufgabe 9: Zweite Ableitung einer Verkettung (5 BE, ohne Hilfsmittel)

**a)** Erste Ableitung mit der Kettenregel: $f'(x) = u'(x) \cdot \mathrm{e}^{u(x)}$

Zweite Ableitung mit der Produktregel. Der Faktor $\mathrm{e}^{u(x)}$ wird dabei wieder mit der Kettenregel abgeleitet:

$$f''(x) = u''(x) \cdot \mathrm{e}^{u(x)} + u'(x) \cdot u'(x) \cdot \mathrm{e}^{u(x)} = \left(u''(x) + \left(u'(x)\right)^2\right) \cdot \mathrm{e}^{u(x)}$$

**Ergebnis a):** Kettenregel, dann Produktregel mit erneuter Kettenregel und Ausklammern der e-Funktion ergeben den angegebenen Term.

**b)** Der Summand $u''(x)$ ist nach Voraussetzung positiv, das Quadrat $\left(u'(x)\right)^2$ ist nie negativ. Die Klammer ist also positiv. Da auch die e-Funktion positiv ist, gilt $f''(x) > 0$ für alle $x$.

**Ergebnis b):** Beide Faktoren der zweiten Ableitung sind überall positiv, also ist der Graph linksgekrümmt.

**c)** Der Summand $\left(u'(x)\right)^2$ kann dafür sorgen, dass die Klammer positiv ist, obwohl $u''(x)$ es nicht ist. Einfachstes Gegenbeispiel: Für $u(x) = x$ ist $u''(x) = 0$, der Graph von $u$ ist eine Gerade und nicht gekrümmt. Der Graph von $f(x) = \mathrm{e}^x$ ist dagegen in $\mathbb{R}$ linksgekrümmt.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** In a) wird beim zweiten Ableiten die Produktregel vergessen, sodass nur $u''(x) \cdot \mathrm{e}^{u(x)}$ dasteht. Mit diesem Term erscheint die Aussage in c) fälschlich als wahr.

### Aufgabe 10: Schar von e-Funktionen (6 BE, ohne Hilfsmittel)

**a)** Kettenregel mit der inneren Ableitung $a - 2x$:

$$f_a'(x) = (a - 2x) \cdot \mathrm{e}^{ax - x^2}$$

Die e-Funktion ist positiv, also entscheidet der Faktor $a - 2x$. Er ist null für $x = \frac{a}{2}$, links davon positiv und rechts davon negativ. Also liegt ein Hochpunkt vor.

Funktionswert: Der Exponent ist an dieser Stelle $a \cdot \frac{a}{2} - \left(\frac{a}{2}\right)^2 = \frac{a^2}{2} - \frac{a^2}{4} = \frac{a^2}{4}$.

**Ergebnis a):** Hochpunkt $H_a\left(\frac{a}{2} \mid \mathrm{e}^{\frac{a^2}{4}}\right)$

**b)** Einsetzen der $x$-Koordinate in $g$:

$$g\left(\frac{a}{2}\right) = \mathrm{e}^{\left(\frac{a}{2}\right)^2} = \mathrm{e}^{\frac{a^2}{4}}$$

Das ist die $y$-Koordinate des Hochpunkts, und zwar für jeden Wert von $a$.

**Ergebnis b):** Die Koordinaten des Hochpunkts erfüllen die Funktionsgleichung für jeden Wert des Parameters.

**c)** Es seien $a$ und $b$ zwei verschiedene Werte des Parameters. Gleichsetzen: $\mathrm{e}^{ax - x^2} = \mathrm{e}^{bx - x^2}$. Die e-Funktion ist streng monoton, also müssen die Exponenten gleich sein:

$ax - x^2 = bx - x^2$, umgeformt $(a - b) \cdot x = 0$.

Wegen $a \neq b$ ist der Faktor $a - b$ nicht null, also bleibt nur die Stelle $0$. Der Funktionswert dort ist $\mathrm{e}^0 = 1$.

**Ergebnis c):** $(0 \mid 1)$

**Typischer Fehler:** In c) werden nur zwei Beispielwerte des Parameters eingesetzt. Das zeigt die Aussage nur für diese beiden Graphen. Ebenso reicht es nicht, den Punkt auf der $y$-Achse nachzurechnen, denn es muss auch begründet werden, dass es keinen weiteren gemeinsamen Punkt gibt.
