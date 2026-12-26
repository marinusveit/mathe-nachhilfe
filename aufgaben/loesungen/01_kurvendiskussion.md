# Lösungen zu Rezept 01: Kurvendiskussion

> Lösungen zum [Übungssatz 01](../01_kurvendiskussion.md). Verfahren: [Rezept 01: Kurvendiskussion](../../rezepte/01_kurvendiskussion.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Nullstellen und Extrempunkte (5 BE, ohne Hilfsmittel)

**a)** Ausklammern und binomische Formel:

$$f(x) = x^3 - 6x^2 + 9x = x \cdot (x^2 - 6x + 9) = x \cdot (x - 3)^2$$

Ein Produkt ist genau dann null, wenn ein Faktor null ist: $x = 0$ oder $x = 3$ (doppelte Nullstelle).

**Ergebnis a):** $x_1 = 0$, $x_2 = 3$

**b)** Ableitungen:

$$f'(x) = 3x^2 - 12x + 9 = 3 \cdot (x - 1) \cdot (x - 3)$$

$$f''(x) = 6x - 12$$

Notwendige Bedingung $f'(x) = 0$: $x = 1$ oder $x = 3$.

Hinreichende Bedingung: $f''(1) = -6 < 0$, also Hochpunkt. $f''(3) = 6 > 0$, also Tiefpunkt.

Funktionswerte: $f(1) = 1 - 6 + 9 = 4$ und $f(3) = 27 - 54 + 27 = 0$.

**Ergebnis b):** Hochpunkt $H(1 \mid 4)$, Tiefpunkt $T(3 \mid 0)$

**Typischer Fehler:** In a) wird durch $x$ geteilt statt ausgeklammert. Dabei geht die Nullstelle $x = 0$ verloren. In b) werden die $y$-Koordinaten mit $f'$ statt mit $f$ berechnet.

### Aufgabe 2: Symmetrie (4 BE, ohne Hilfsmittel)

**a)** $f(-x) = (-x)^4 - 5 \cdot (-x)^2 + 4 = x^4 - 5x^2 + 4 = f(x)$

**Ergebnis a):** Der Graph ist symmetrisch bezüglich der $y$-Achse.

**b)** Der Zähler wechselt das Vorzeichen, der Nenner nicht:

$$g(-x) = \frac{(-x)^3}{(-x)^2 + 1} = \frac{-x^3}{x^2 + 1} = -g(x)$$

**Ergebnis b):** Der Graph ist symmetrisch bezüglich des Koordinatenursprungs.

**c)** Im Term kommen ein ungerader und ein gerader Exponent vor, also liegt keine der beiden Symmetrien vor. Ebenso genügt ein Gegenbeispiel: $h(1) = 1 + 2 = 3$ und $h(-1) = -1 + 2 = 1$. Also ist $h(-1) \neq h(1)$ und $h(-1) \neq -h(1)$.

**Ergebnis c):** Der Graph ist weder zur $y$-Achse noch zum Koordinatenursprung symmetrisch.

**Typischer Fehler:** Beim Einsetzen von $-x$ fehlen die Klammern. So wird aus $(-x)^4$ fälschlich $-x^4$. In b) wird die Exponentenregel für ganzrationale Funktionen auf den Bruch übertragen, für den sie nicht gilt.

### Aufgabe 3: Wendepunkte (5 BE, ohne Hilfsmittel)

**a)** Ableitungen:

$$f'(x) = 4x^3 - 12x^2$$

$$f''(x) = 12x^2 - 24x = 12x \cdot (x - 2)$$

$f''(x) = 0$ liefert $x = 0$ oder $x = 2$. Beide Nullstellen von $f''$ sind einfach, also wechselt $f''$ dort das Vorzeichen, und es liegen Wendestellen vor.

Funktionswerte: $f(0) = 0$ und $f(2) = 16 - 32 = -16$.

**Ergebnis a):** $W_1(0 \mid 0)$, $W_2(2 \mid -16)$

**b)** Es gilt $f'(x) = 4x^2 \cdot (x - 3)$. In der Umgebung von $0$ ist $4x^2 \geq 0$ und $x - 3 < 0$. Also ist $f'$ links und rechts von $0$ negativ. Ohne Vorzeichenwechsel von $f'$ liegt keine Extremstelle vor, der Graph hat dort einen Terrassenpunkt.

**Ergebnis b):** Die Ableitung wechselt an der Stelle null das Vorzeichen nicht, also liegt keine Extremstelle vor.

**Typischer Fehler:** Aus $f'(0) = 0$ wird ohne weitere Prüfung auf ein Extremum geschlossen. Auch $f''(0) = 0$ entscheidet nichts, erst das Vorzeichen von $f'$ auf beiden Seiten.

### Aufgabe 4: Monotonie und Krümmung (4 BE, ohne Hilfsmittel)

**a)** Produktregel:

$$f'(x) = 1 \cdot \mathrm{e}^x + (x - 2) \cdot \mathrm{e}^x = (x - 1) \cdot \mathrm{e}^x$$

Wegen $\mathrm{e}^x > 0$ hat $f'(x)$ das Vorzeichen von $x - 1$: negativ für $x < 1$, positiv für $x > 1$.

**Ergebnis a):** streng monoton fallend in $]-\infty;1]$, streng monoton steigend in $[1;\infty[$

**b)** $f''(x) = 1 \cdot \mathrm{e}^x + (x - 1) \cdot \mathrm{e}^x = x \cdot \mathrm{e}^x$. Das Vorzeichen von $f''(x)$ ist das Vorzeichen von $x$.

**Ergebnis b):** rechtsgekrümmt in $]-\infty;0]$, linksgekrümmt in $[0;\infty[$

**Typischer Fehler:** Das Vorzeichen von $f$ statt von $f'$ wird untersucht. Dann erscheint fälschlich die Nullstelle $2$ als Grenze der Monotonieintervalle.

## Stufe 2: Abiturniveau

### Aufgabe 5: Produkt aus Polynom und e-Funktion (11 BE, ohne Hilfsmittel)

**a)** Wegen $\mathrm{e}^x > 0$ gilt $f(x) = 0$ genau dann, wenn $x^2 - 3 = 0$, also $x = \sqrt{3}$ oder $x = -\sqrt{3}$.

Für $x \to -\infty$ strebt $\mathrm{e}^x$ schneller gegen null, als $x^2 - 3$ wächst, also $f(x) \to 0$. Für $x \to \infty$ wachsen beide Faktoren unbeschränkt.

**Ergebnis a):** $x_{1/2} = \pm\sqrt{3}$, $\lim_{x \to -\infty} f(x) = 0$, $f(x) \to \infty$ für $x \to \infty$

**b)** Produktregel und Ausklammern:

$$f'(x) = 2x \cdot \mathrm{e}^x + (x^2 - 3) \cdot \mathrm{e}^x = (x^2 + 2x - 3) \cdot \mathrm{e}^x = (x + 3) \cdot (x - 1) \cdot \mathrm{e}^x$$

$f'(x) = 0$ liefert $x = -3$ oder $x = 1$.

Vorzeichen von $f'$: positiv für $x < -3$, negativ für $-3 < x < 1$, positiv für $x > 1$. Also liegt bei $-3$ ein Hochpunkt und bei $1$ ein Tiefpunkt.

$f(-3) = (9 - 3) \cdot \mathrm{e}^{-3} = 6\mathrm{e}^{-3}$ und $f(1) = (1 - 3) \cdot \mathrm{e} = -2\mathrm{e}$.

**Ergebnis b):** $H(-3 \mid 6\mathrm{e}^{-3})$, $T(1 \mid -2\mathrm{e})$

**c)** Für $x \leq 1$ ist $f(-3) = \frac{6}{\mathrm{e}^3}$ der größte Funktionswert, denn $f$ steigt bis $-3$ und fällt danach bis $1$. Wegen $\mathrm{e}^3 > 20$ gilt $\frac{6}{\mathrm{e}^3} < \frac{6}{20} < 1$. In diesem Bereich gibt es also keine Lösung.

Für $x \geq 1$ steigt $f$ streng monoton vom Wert $-2\mathrm{e} < 1$ aus unbeschränkt. Da $f$ stetig ist, wird der Wert $1$ dort genau einmal angenommen.

**Ergebnis c):** Links vom Tiefpunkt bleiben alle Funktionswerte unter eins, rechts davon wird eins genau einmal angenommen.

**Typischer Fehler:** In b) wird nur der erste Summand der Produktregel notiert. In c) wird nur der steigende Ast betrachtet; der Vergleich des Hochpunkts mit dem Wert $1$ fehlt.

### Aufgabe 6: Kurvendiskussion mit Logarithmus (11 BE, ohne Hilfsmittel)

**a)** Der Logarithmus verlangt $x > 0$, der Nenner ist dann von null verschieden. Also ist der Definitionsbereich die Menge der positiven reellen Zahlen.

Nullstelle: $\ln(x) + 1 = 0$, also $\ln(x) = -1$ und $x = \mathrm{e}^{-1}$.

Für $x \to 0^+$ strebt der Zähler gegen $-\infty$ und der Nenner gegen $0^+$, also $f(x) \to -\infty$. Für $x \to \infty$ wächst $x$ schneller als $\ln(x)$, also $f(x) \to 0$.

**Ergebnis a):** $D = \mathbb{R}^+$, Nullstelle $x = \mathrm{e}^{-1}$, $f(x) \to -\infty$ für $x \to 0^+$, $\lim_{x \to \infty} f(x) = 0$

**b)** Quotientenregel:

$$f'(x) = \frac{\frac{1}{x} \cdot x - (\ln(x) + 1) \cdot 1}{x^2} = \frac{-\ln(x)}{x^2}$$

$f'(x) = 0$ liefert $\ln(x) = 0$, also $x = 1$. Für $0 < x < 1$ ist $f'(x) > 0$, für $x > 1$ ist $f'(x) < 0$. Also liegt ein Hochpunkt vor. $f(1) = \frac{0 + 1}{1} = 1$.

**Ergebnis b):** Hochpunkt $H(1 \mid 1)$

**c)** Nochmals Quotientenregel:

$$f''(x) = \frac{-\frac{1}{x} \cdot x^2 + \ln(x) \cdot 2x}{x^4} = \frac{-x + 2x \cdot \ln(x)}{x^4} = \frac{2\ln(x) - 1}{x^3}$$

$f''(x) = 0$ liefert $\ln(x) = \frac{1}{2}$, also $x = \mathrm{e}^{\frac{1}{2}} = \sqrt{\mathrm{e}}$. Der Zähler $2\ln(x) - 1$ ist streng monoton steigend, also wechselt $f''$ dort das Vorzeichen.

$$f(\sqrt{\mathrm{e}}) = \frac{\frac{1}{2} + 1}{\sqrt{\mathrm{e}}} = \frac{3}{2\sqrt{\mathrm{e}}}$$

**Ergebnis c):** $W\left(\sqrt{\mathrm{e}} \mid \frac{3}{2\sqrt{\mathrm{e}}}\right)$

**Typischer Fehler:** Beim Ableiten von $\frac{-\ln(x)}{x^2}$ treffen im Zähler zwei Minuszeichen aufeinander: $-(-\ln(x)) \cdot 2x = 2x \cdot \ln(x)$. Eines davon wird leicht übersehen. Außerdem wird der Randwert für $x \to 0^+$ oft als $0$ angegeben, weil nur der Nenner betrachtet wird.

### Aufgabe 7: Funktionsterm aus Eigenschaften (6 BE, ohne Hilfsmittel)

**a)** Wegen der Symmetrie zum Ursprung kommen nur ungerade Exponenten vor: $f(x) = ax^3 + cx$ und $f'(x) = 3ax^2 + c$.

Der Punkt $T(2 \mid -8)$ liegt auf dem Graphen: $8a + 2c = -8$.

An der Stelle $2$ liegt ein Extremum: $12a + c = 0$, also $c = -12a$.

Einsetzen: $8a - 24a = -8$, also $a = \frac{1}{2}$ und $c = -6$.

Kontrolle der Art: $f''(x) = 3x$ und $f''(2) = 6 > 0$, also tatsächlich ein Tiefpunkt.

**Ergebnis a):** $f(x) = \frac{1}{2}x^3 - 6x$

**b)** Der Hochpunkt entsteht aus $T$ durch Punktspiegelung am Ursprung.

**Ergebnis b):** $H(-2 \mid 8)$

**Typischer Fehler:** Die Symmetrie wird nicht ausgenutzt, sondern mit vier Unbekannten gerechnet. Außerdem fehlt häufig die Kontrolle, dass bei $2$ wirklich ein Tiefpunkt liegt, denn $f'(2) = 0$ gilt auch für einen Hochpunkt.

### Aufgabe 8: Wirkstoff im Blut (9 BE, mit Hilfsmitteln)

**a)** Produkt- und Kettenregel:

$$k'(t) = 20 \cdot \mathrm{e}^{-0{,}5t} + 20t \cdot (-0{,}5) \cdot \mathrm{e}^{-0{,}5t} = (20 - 10t) \cdot \mathrm{e}^{-0{,}5t}$$

$k'(t) = 0$ liefert $t = 2$. Für $0 \leq t < 2$ ist $k'(t) > 0$, für $t > 2$ ist $k'(t) < 0$. Also ist das Maximum global.

$$k(2) = 40 \cdot \mathrm{e}^{-1} \approx 14{,}7$$

**Ergebnis a):** Die Konzentration ist $t = 2$ Stunden nach der Einnahme am größten und beträgt $k(2) = 40\mathrm{e}^{-1} \approx 14{,}7$ Milligramm pro Liter.

**b)** Gesucht ist das Minimum von $k'$, also eine Nullstelle von $k''$:

$$k''(t) = -10 \cdot \mathrm{e}^{-0{,}5t} + (20 - 10t) \cdot (-0{,}5) \cdot \mathrm{e}^{-0{,}5t} = (5t - 20) \cdot \mathrm{e}^{-0{,}5t}$$

$k''(t) = 0$ liefert $t = 4$. Für $t < 4$ ist $k''(t) < 0$, für $t > 4$ ist $k''(t) > 0$. Also hat $k'$ bei $4$ sein globales Minimum.

$$k'(4) = (20 - 40) \cdot \mathrm{e}^{-2} = -20\mathrm{e}^{-2} \approx -2{,}71$$

**Ergebnis b):** Die Konzentration nimmt $t = 4$ Stunden nach der Einnahme am stärksten ab, mit der Änderungsrate $k'(4) = -20\mathrm{e}^{-2} \approx -2{,}71$ Milligramm pro Liter und Stunde.

**c)** Die e-Funktion fällt schneller, als $20t$ wächst.

**Ergebnis c):** $\lim_{t \to \infty} k(t) = 0$. Langfristig nähert sich die Konzentration im Blut dem Wert null.

**Typischer Fehler:** „Am stärksten abnehmen" wird mit dem Tiefpunkt von $k$ verwechselt. Gesucht ist die Stelle mit der kleinsten Ableitung, also eine Wendestelle von $k$.

## Stufe 3: Knifflig

### Aufgabe 9: Extremstellen in Abhängigkeit von einem Parameter (7 BE, ohne Hilfsmittel)

**a)** $f_a'(x) = 3x^2 + 2ax + 3$ ist quadratisch mit der Diskriminante

$$(2a)^2 - 4 \cdot 3 \cdot 3 = 4a^2 - 36 = 4 \cdot (a^2 - 9)$$

- Diskriminante positiv: zwei einfache Nullstellen mit Vorzeichenwechsel, also zwei Extremstellen.
- Diskriminante null: eine doppelte Nullstelle ohne Vorzeichenwechsel, also keine Extremstelle.
- Diskriminante negativ: keine Nullstelle von $f_a'$, also keine Extremstelle.

Gesucht ist somit $a^2 - 9 \leq 0$, also $-3 \leq a \leq 3$.

**Ergebnis a):** $a \in [-3;3]$

**b)** $f_a''(x) = 6x + 2a$ ist für jeden Wert von $a$ ein linearer Term mit genau einer Nullstelle $x = -\frac{a}{3}$. Dort wechselt $f_a''$ das Vorzeichen, weil die Steigung $6$ von null verschieden ist.

**Ergebnis b):** $x_W = -\frac{a}{3}$

**Typischer Fehler:** Die Randwerte $a = -3$ und $a = 3$ werden ausgeschlossen, weil $f_a'$ dort eine Nullstelle hat. Diese Nullstelle ist aber doppelt, und ohne Vorzeichenwechsel gibt es kein Extremum.

### Aufgabe 10: Aussagen beurteilen (5 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $f(x) = x^4 - 4x^3$ aus Aufgabe 3 hat die zwei Wendepunkte $(0 \mid 0)$ und $(2 \mid -16)$. Die Ableitung $f'(x) = 4x^2 \cdot (x - 3)$ wechselt aber nur bei $x = 3$ das Vorzeichen, also hat $f$ nur eine Extremstelle.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Wegen $f''(x_0) = 0$ und $f'''(x_0) \neq 0$ wechselt $f''$ bei $x_0$ das Vorzeichen, also hat $f'$ dort ein lokales Extremum. Wegen $f'(x_0) = 0$ ist der Extremwert null, somit hat $f'$ auf beiden Seiten von $x_0$ dasselbe Vorzeichen. Ohne Vorzeichenwechsel von $f'$ ist $x_0$ keine Extremstelle, sondern die Stelle eines Terrassenpunkts.

**Ergebnis b):** Die Aussage ist wahr.

**Typischer Fehler:** Eine Aussage wird mit einem passenden Beispiel „bewiesen". Ein Beispiel genügt nur zum Widerlegen. Für „wahr" braucht es ein allgemeines Argument.
