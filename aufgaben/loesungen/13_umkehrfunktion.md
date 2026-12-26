# Lösungen zu Rezept 13: Umkehrfunktion

> Lösungen zum [Übungssatz 13](../13_umkehrfunktion.md). Verfahren: [Rezept 13: Umkehrfunktion](../../rezepte/13_umkehrfunktion.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Terme von Umkehrfunktionen (5 BE, ohne Hilfsmittel)

**a)** $y = 3x - 6$ nach $x$ auflösen: $3x = y + 6$, also $x = \frac{y + 6}{3} = \frac{1}{3}y + 2$. Variablen tauschen. Die Wertemenge von $f$ ist $\mathbb{R}$.

**Ergebnis a):** $f^{-1}(x) = \frac{1}{3}x + 2$, $D_{f^{-1}} = \mathbb{R}$

**b)** $y = 2\mathrm{e}^x + 1$ nach $x$ auflösen: $\mathrm{e}^x = \frac{y - 1}{2}$, also $x = \ln\left(\frac{y - 1}{2}\right)$. Variablen tauschen.

Wegen $\mathrm{e}^x > 0$ ist $2\mathrm{e}^x + 1 > 1$. Für $x \to -\infty$ nähern sich die Werte der Zahl $1$, für $x \to \infty$ wachsen sie unbeschränkt. Die Wertemenge von $g$ ist also $]1;\infty[$, und das ist der Definitionsbereich der Umkehrfunktion.

**Ergebnis b):** $g^{-1}(x) = \ln\left(\frac{x - 1}{2}\right)$, $D_{g^{-1}} = ]1;\infty[$

**c)** $y = \sqrt{x - 3}$ mit $y \geq 0$ quadrieren: $y^2 = x - 3$, also $x = y^2 + 3$. Variablen tauschen. Die Wurzel nimmt alle nicht negativen Werte an, also ist die Wertemenge von $h$ das Intervall $[0;\infty[$.

**Ergebnis c):** $h^{-1}(x) = x^2 + 3$, $D_{h^{-1}} = [0;\infty[$

**Typischer Fehler:** In c) wird als Definitionsbereich der Umkehrfunktion $\mathbb{R}$ angegeben, weil sich $x^2 + 3$ überall berechnen lässt. Maßgeblich ist aber die Wertemenge der Ausgangsfunktion, und eine Wurzel ist nie negativ.

### Aufgabe 2: Umkehrbar oder nicht (5 BE, ohne Hilfsmittel)

**a)** $f'(x) = 3x^2 + 2$. Wegen $x^2 \geq 0$ gilt $f'(x) \geq 2 > 0$ für alle reellen $x$. Also ist $f$ in $\mathbb{R}$ streng monoton steigend und damit umkehrbar.

**Ergebnis a):** Die Ableitung ist überall positiv, also ist die Funktion streng monoton steigend und damit umkehrbar.

**b)** $g(1) = 1 - 6 + 5 = 0$ und $g(5) = 25 - 30 + 5 = 0$. Zwei verschiedene Stellen haben denselben Funktionswert, der Wert $0$ lässt sich also nicht eindeutig zurückverfolgen.

**Ergebnis b):** Der Funktionswert null wird an zwei verschiedenen Stellen angenommen, also ist die Funktion nicht umkehrbar.

**c)** $g'(x) = 2x - 6$ ist null für $x = 3$, negativ für $x < 3$ und positiv für $x > 3$. Der Scheitel der Parabel liegt also bei $3$. Rechts davon ist $g$ streng monoton steigend, und die Zahl $4$ liegt in diesem Bereich. Der Scheitel selbst darf dazugehören. Jedes größere Intervall enthielte Stellen auf beiden Seiten des Scheitels mit gleichem Funktionswert.

**Ergebnis c):** $[3;\infty[$

**Typischer Fehler:** In a) wird nur ein Funktionswert oder der Verlauf für große $x$ betrachtet. Nötig ist das Vorzeichen von $f'$ für alle $x$. In c) wird die Grenze $3$ ausgeschlossen, weil dort $g'(3) = 0$ ist. Eine einzelne Nullstelle der Ableitung am Rand stört die strenge Monotonie nicht.

### Aufgabe 3: Eingeschränkter Definitionsbereich (5 BE, ohne Hilfsmittel)

**a)** $f'(x) = 2 \cdot (x - 2)$ ist für $x < 2$ negativ. Also ist $f$ in $]-\infty;2]$ streng monoton fallend und damit umkehrbar.

Der kleinste Wert ist $f(2) = 0 - 1 = -1$, für $x \to -\infty$ wachsen die Werte unbeschränkt.

**Ergebnis a):** Die Funktion ist im Definitionsbereich streng monoton fallend, also umkehrbar. Wertemenge: $W_f = [-1;\infty[$

**b)** $y = (x - 2)^2 - 1$, also $(x - 2)^2 = y + 1$. Beim Wurzelziehen gibt es zwei Möglichkeiten:

$x - 2 = \sqrt{y + 1}$ oder $x - 2 = -\sqrt{y + 1}$.

Wegen $x \leq 2$ ist $x - 2 \leq 0$, also gilt die zweite: $x = 2 - \sqrt{y + 1}$. Variablen tauschen.

Definitions- und Wertemenge vertauschen sich gegenüber $f$.

**Ergebnis b):** $f^{-1}(x) = 2 - \sqrt{x + 1}$, $D_{f^{-1}} = [-1;\infty[$, $W_{f^{-1}} = ]-\infty;2]$

**Typischer Fehler:** Es wird die positive Wurzel gewählt, also $2 + \sqrt{x + 1}$. Kontrolle mit einem Wert: $f(1) = 0$, die Umkehrfunktion muss an der Stelle $0$ also $1$ liefern. Mit der positiven Wurzel ergibt sich $3$, und diese Zahl liegt nicht im Definitionsbereich von $f$.

### Aufgabe 4: Ablesen am Graphen (5 BE, ohne Hilfsmittel)

**a)** Die Randpunkte sind $(-2 \mid -2)$ und $(7 \mid 4)$. Da $f$ streng monoton steigend und der Graph durchgehend gezeichnet ist, ist die Wertemenge von $f$ das Intervall $[-2;4]$. Definitions- und Wertemenge werden beim Umkehren vertauscht.

**Ergebnis a):** $D_{f^{-1}} = [-2;4]$, $W_{f^{-1}} = [-2;7]$

**b)** Gesucht ist die Stelle, an der $f$ den Wert $0$ hat. Der Graph schneidet die $x$-Achse bei $-1$.

**Ergebnis b):** Der gesuchte Wert der Umkehrfunktion ist $-1$.

**c)** Beim Umkehren werden die Koordinaten jedes Punkts vertauscht. Das ist eine Spiegelung an der Geraden mit der Gleichung $y = x$. Punkte auf dieser Geraden bleiben dabei liegen. Der Graph von $f$ trifft die Gerade in $(-2 \mid -2)$ und in $(2 \mid 2)$, das sind die beiden gemeinsamen Punkte.

**Ergebnis c):** Der Graph wird an der Winkelhalbierenden des ersten und dritten Quadranten gespiegelt. Gemeinsame Punkte: $(-2 \mid -2)$, $(2 \mid 2)$

**Typischer Fehler:** In b) wird der Funktionswert an der Stelle $0$ abgelesen, also der Schnittpunkt mit der $y$-Achse. Für die Umkehrfunktion beginnt das Ablesen auf der $y$-Achse und endet auf der $x$-Achse.

## Stufe 2: Abiturniveau

### Aufgabe 5: Gebrochen-rationale Funktion (7 BE, ohne Hilfsmittel)

**a)** Quotientenregel:

$$f'(x) = \frac{2 \cdot (x - 1) - (2x + 1) \cdot 1}{(x - 1)^2} = \frac{-3}{(x - 1)^2}$$

Der Nenner ist für $x > 1$ positiv, also ist $f'(x) < 0$ im ganzen Definitionsbereich. Dieser ist ein Intervall, daher ist $f$ streng monoton fallend und damit umkehrbar.

**Ergebnis a):** Die Ableitung ist im ganzen Intervall negativ, also ist die Funktion streng monoton fallend und damit umkehrbar.

**b)** Für $x \to 1^+$ strebt der Zähler gegen $3$ und der Nenner gegen $0^+$, also $f(x) \to \infty$. Für $x \to \infty$ bestimmen die höchsten Potenzen den Grenzwert, also $f(x) \to 2$. Da $f$ stetig und streng monoton fallend ist, werden genau die Werte zwischen diesen Grenzen angenommen. Der Wert $2$ selbst wird nicht erreicht.

**Ergebnis b):** $W_f = ]2;\infty[$

**c)** $y = \frac{2x + 1}{x - 1}$ mit dem Nenner multiplizieren und nach $x$ ordnen:

$$(x - 1) \cdot y = 2x + 1$$

$$xy - 2x = y + 1$$

$$(y - 2) \cdot x = y + 1$$

Wegen $y > 2$ darf durch $y - 2$ geteilt werden: $x = \frac{y + 1}{y - 2}$. Variablen tauschen.

**Ergebnis c):** $f^{-1}(x) = \frac{x + 1}{x - 2}$, $D_{f^{-1}} = ]2;\infty[$, $W_{f^{-1}} = ]1;\infty[$

**Typischer Fehler:** Beim Auflösen bleibt $x$ auf beiden Seiten stehen. Alle Summanden mit $x$ müssen auf eine Seite, dann wird $x$ ausgeklammert. Außerdem wird als Definitionsbereich der Umkehrfunktion oft $\mathbb{R} \setminus \{2\}$ angegeben, obwohl die Wertemenge von $f$ nur Zahlen über $2$ enthält.

### Aufgabe 6: Steigung der Umkehrfunktion (7 BE, ohne Hilfsmittel)

**a)** $f'(x) = 1 + \mathrm{e}^x$ ist wegen $\mathrm{e}^x > 0$ für alle $x$ größer als $1$. Also ist $f$ streng monoton steigend.

**Ergebnis a):** Die Ableitung ist überall positiv, also ist die Funktion streng monoton steigend und damit umkehrbar.

**b)** $g(1)$ ist die Stelle, an der $f$ den Wert $1$ hat. Durch Probieren findet man $f(0) = 0 + 1 = 1$, und wegen der strengen Monotonie ist das die einzige Stelle. Also ist $g(1) = 0$.

Der Graph von $g$ entsteht durch Spiegelung an der Geraden mit der Gleichung $y = x$. Dabei tauschen in jedem Steigungsdreieck waagrechte und senkrechte Kathete die Rollen, die Steigung geht in ihren Kehrwert über. Zum Punkt $(1 \mid 0)$ auf dem Graphen von $g$ gehört der Punkt $(0 \mid 1)$ auf dem Graphen von $f$. Dort ist $f'(0) = 1 + 1 = 2$. Also ist $g'(1) = \frac{1}{f'(0)} = \frac{1}{2}$.

Rechnerisch ergibt sich dasselbe mit der Kettenregel: Aus $f(g(x)) = x$ folgt $f'(g(x)) \cdot g'(x) = 1$.

**Ergebnis b):** $g(1) = 0$, $g'(1) = \frac{1}{2}$

**c)** Gerade mit der Steigung $\frac{1}{2}$ durch den Punkt $(1 \mid 0)$: $y = \frac{1}{2} \cdot (x - 1)$

**Ergebnis c):** $y = \frac{1}{2}x - \frac{1}{2}$

**d)** Hat der Graph von $g$ in einem Punkt die Steigung $\frac{1}{1 + \mathrm{e}}$, so hat der Graph von $f$ im gespiegelten Punkt die Steigung $1 + \mathrm{e}$. Aus $1 + \mathrm{e}^x = 1 + \mathrm{e}$ folgt $x = 1$. Der Punkt auf dem Graphen von $f$ ist wegen $f(1) = 1 + \mathrm{e}$ der Punkt $(1 \mid 1 + \mathrm{e})$. Für den Graphen von $g$ werden die Koordinaten vertauscht.

**Ergebnis d):** $(1 + \mathrm{e} \mid 1)$

**Typischer Fehler:** Der Kehrwert wird an der falschen Stelle gebildet, also $\frac{1}{f'(1)}$ statt $\frac{1}{f'(0)}$. In $f'$ gehört die $x$-Koordinate des Punkts auf dem Graphen von $f$, das ist $g(1)$ und nicht $1$.

### Aufgabe 7: Höhenmessung mit dem Luftdruck (9 BE, mit Hilfsmitteln)

**a)** $p'(x) = 1013 \cdot (-0{,}125) \cdot \mathrm{e}^{-0{,}125x}$ ist für alle $x$ negativ. Also ist $p$ streng monoton fallend und damit umkehrbar. Die Umkehrfunktion ordnet einem Luftdruck die zugehörige Höhe zu.

**Ergebnis a):** Der Luftdruck nimmt mit der Höhe streng monoton ab, also ist die Funktion umkehrbar. Der Wert der Umkehrfunktion ist die Höhe über dem Meeresspiegel in Kilometern, in der der eingesetzte Luftdruck in Hektopascal herrscht.

**b)** $y = 1013 \cdot \mathrm{e}^{-0{,}125x}$ nach $x$ auflösen:

$$\mathrm{e}^{-0{,}125x} = \frac{y}{1013}$$

$$-0{,}125x = \ln\left(\frac{y}{1013}\right)$$

Division durch $-0{,}125$ entspricht der Multiplikation mit $-8$. Mit $-\ln\left(\frac{y}{1013}\right) = \ln\left(\frac{1013}{y}\right)$ folgt

$$x = 8 \cdot \ln\left(\frac{1013}{y}\right)$$

Der Definitionsbereich von $q$ ist die Wertemenge von $p$. Da $p$ streng monoton fallend ist, liegen die Grenzen bei $p(10) = 1013 \cdot \mathrm{e}^{-1{,}25}$ und $p(0) = 1013$.

**Ergebnis b):** Auflösen nach der Höhe ergibt den angegebenen Term. Definitionsbereich: $D_q = \left[1013\mathrm{e}^{-1{,}25};1013\right]$

**c)** Aus b) ist $q(y) = 8 \cdot \ln\left(\frac{1013}{y}\right)$ bekannt. Der Wert $700$ liegt im Definitionsbereich, denn $1013 \cdot \mathrm{e}^{-1{,}25} \approx 290$.

$$q(700) = 8 \cdot \ln\left(\frac{1013}{700}\right) \approx 2{,}96$$

**Ergebnis c):** Die Höhe beträgt $q(700) \approx 2{,}96$ Kilometer.

**d)** Mit $\ln\left(\frac{1013}{y}\right) = \ln(1013) - \ln(y)$ ist

$$q'(y) = -\frac{8}{y}$$

$$q'(700) = -\frac{8}{700} \approx -0{,}0114$$

Die Einheit ist Kilometer je Hektopascal. Das negative Vorzeichen bedeutet: Je höher der Luftdruck, desto geringer die Höhe. Umgekehrt steigt die Höhe um etwa $11$ Meter, wenn der Luftdruck ausgehend von $700\,\mathrm{hPa}$ um $1\,\mathrm{hPa}$ sinkt.

**Ergebnis d):** $q'(700) \approx -0{,}0114$. Sinkt der Luftdruck ausgehend vom gemessenen Wert um ein Hektopascal, so nimmt die Höhe um etwa elf Meter zu.

**Typischer Fehler:** Die Grenzen des Definitionsbereichs von $q$ werden in der Reihenfolge der Höhen notiert, also mit dem größeren Wert zuerst. Bei einer fallenden Funktion gehört zum rechten Rand der kleinste Funktionswert.

### Aufgabe 8: Fläche zwischen Graph und Spiegelbild (7 BE, ohne Hilfsmittel)

**a)** $y = \frac{x^2 + 3}{4}$ nach $x$ auflösen: $x^2 = 4y - 3$. Wegen $x \geq 0$ gilt die positive Wurzel: $x = \sqrt{4y - 3}$. Variablen tauschen.

Die Wertemenge von $f$ beginnt bei $f(0) = \frac{3}{4}$ und ist nach oben unbeschränkt.

**Ergebnis a):** $f^{-1}(x) = \sqrt{4x - 3}$, $D_{f^{-1}} = \left[\frac{3}{4};\infty\right[$

**b)** Gleichsetzen: $\frac{x^2 + 3}{4} = x$, also $x^2 - 4x + 3 = 0$ und $(x - 1) \cdot (x - 3) = 0$. Die Schnittstellen sind $1$ und $3$, beide liegen im Definitionsbereich.

Der Graph von $f^{-1}$ entsteht durch Spiegelung an der Geraden mit der Gleichung $y = x$. Punkte auf dieser Geraden werden auf sich selbst abgebildet.

**Ergebnis b):** $S_1(1 \mid 1)$, $S_2(3 \mid 3)$. Beide Punkte liegen auf der Spiegelachse und bleiben bei der Spiegelung fest, also gehören sie auch zum Graphen der Umkehrfunktion.

**c)** Das Flächenstück ist symmetrisch zur Geraden mit der Gleichung $y = x$. Sein Inhalt ist doppelt so groß wie der des Stücks zwischen dieser Geraden und dem Graphen von $f$. Für $1 < x < 3$ ist $x - f(x) = -\frac{1}{4} \cdot (x - 1) \cdot (x - 3)$ positiv, die Gerade verläuft dort also oberhalb des Graphen von $f$.

$$\int_1^3 \left(x - \frac{x^2 + 3}{4}\right)\,\mathrm{d}x = \left[\frac{1}{2}x^2 - \frac{1}{12}x^3 - \frac{3}{4}x\right]_1^3$$

Obere Grenze: $\frac{9}{2} - \frac{27}{12} - \frac{9}{4} = 0$. Untere Grenze: $\frac{1}{2} - \frac{1}{12} - \frac{3}{4} = -\frac{1}{3}$. Das Integral hat also den Wert $0 + \frac{1}{3} = \frac{1}{3}$.

Verdoppeln: $2 \cdot \frac{1}{3} = \frac{2}{3}$

**Ergebnis c):** $\frac{2}{3}$

**Typischer Fehler:** Das Verdoppeln wird vergessen und nur das Stück bis zur Spiegelachse angegeben. Eine Skizze mit beiden Graphen und der Geraden zeigt, dass diese das Flächenstück halbiert.

## Stufe 3: Knifflig

### Aufgabe 9: Funktionen, die ihre eigene Umkehrfunktion sind (7 BE, ohne Hilfsmittel)

**a)** $y = \frac{x + a}{x - 1}$ nach $x$ auflösen:

$$(x - 1) \cdot y = x + a$$

$$xy - x = y + a$$

$$(y - 1) \cdot x = y + a$$

Der Fall $y = 1$ ist nicht möglich, denn dann müsste $x + a = x - 1$ gelten, also $a = -1$, und dieser Wert ist ausgeschlossen. Also darf geteilt werden:

$$x = \frac{y + a}{y - 1}$$

Für jedes $y \neq 1$ liefert diese Formel eine Stelle $x$. Sie ist nie $1$, denn auch $y + a = y - 1$ würde $a = -1$ erfordern. Die Wertemenge von $f_a$ ist daher $\mathbb{R} \setminus \{1\}$.

Nach dem Tausch der Variablen steht wieder der Term von $f_a$ da, und der Definitionsbereich der Umkehrfunktion ist ebenfalls $\mathbb{R} \setminus \{1\}$. Beide Funktionen stimmen überein.

**Ergebnis a):** Auflösen und Tauschen der Variablen führt auf denselben Term, und auch die Definitionsbereiche sind gleich.

**b)** Der Graph der Umkehrfunktion ist das Spiegelbild an der Geraden mit der Gleichung $y = x$. Da beide Graphen gleich sind, wird der Graph von $f_a$ bei dieser Spiegelung auf sich selbst abgebildet.

**Ergebnis b):** Der Graph ist achsensymmetrisch zur Winkelhalbierenden des ersten und dritten Quadranten.

**c)** Gleichsetzen für $x \neq 1$:

$$\frac{x + a}{x - 1} = x$$

$$x + a = x^2 - x$$

$$x^2 - 2x - a = 0$$

Einsetzen von $x = 1$ in die letzte Gleichung ergäbe $a = -1$. Wegen $a \neq -1$ ist $1$ also nie eine Lösung, und jede Lösung der quadratischen Gleichung liegt im Definitionsbereich.

Es gibt genau dann keinen gemeinsamen Punkt, wenn die Diskriminante negativ ist: $4 + 4a < 0$, also $a < -1$.

**Ergebnis c):** $a \in ]-\infty;-1[$

**Typischer Fehler:** In a) wird nur ein Zahlenbeispiel gerechnet, etwa ein Punkt und sein Spiegelpunkt. Gefordert ist der Nachweis für alle $x$ und alle zugelassenen $a$. In c) wird die Ungleichung falsch herum aufgelöst, was die Probe mit $a = 3$ zeigt: $x^2 - 2x - 3 = 0$ hat die Lösungen $-1$ und $3$.

### Aufgabe 10: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $f(x) = \frac{1}{x}$ mit dem Definitionsbereich $\mathbb{R} \setminus \{0\}$. Zu jedem Wert $y \neq 0$ gehört genau eine Stelle, nämlich $\frac{1}{y}$. Also ist $f$ umkehrbar. Es gilt aber $f(-1) = -1$, $f(1) = 1$ und $f(2) = \frac{1}{2}$. Von $-1$ nach $1$ nehmen die Werte zu, von $1$ nach $2$ nehmen sie ab. Also ist $f$ im gesamten Definitionsbereich nicht streng monoton.

Strenge Monotonie reicht für die Umkehrbarkeit aus. Notwendig ist sie nur bei stetigen Funktionen, deren Definitionsbereich ein Intervall ist.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Gegenbeispiel: Die Funktion mit dem Term $\mathrm{e}^{-x}$ ist streng monoton fallend. Ihre Umkehrfunktion hat den Term $-\ln(x)$ und ist ebenfalls streng monoton fallend. Allgemein gehört bei einer fallenden Funktion zum größeren Funktionswert die kleinere Stelle, die Umkehrfunktion fällt also immer mit.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Der Punkt $(u \mid v)$ liege auf beiden Graphen. Dann gilt $f(u) = v$. Weil er auf dem Graphen von $f^{-1}$ liegt, liegt der gespiegelte Punkt $(v \mid u)$ auf dem Graphen von $f$, also gilt auch $f(v) = u$.

- Angenommen, es wäre $u < v$. Da $f$ streng monoton steigend ist, folgt $f(u) < f(v)$, also $v < u$. Das ist ein Widerspruch.
- Angenommen, es wäre $u > v$. Dann folgt $f(u) > f(v)$, also $v > u$. Auch das ist ein Widerspruch.

Es bleibt nur $u = v$. Jeder gemeinsame Punkt liegt also auf der Geraden mit der Gleichung $y = x$.

**Ergebnis c):** Die Aussage ist wahr.

**Typischer Fehler:** In c) wird nur begründet, dass Punkte auf der Geraden zu beiden Graphen gehören. Das ist die umgekehrte Richtung. Für fallende Funktionen gilt die Aussage nicht: Der Graph zu $\frac{1}{x}$ stimmt mit seinem Spiegelbild überein, liegt aber nur in zwei Punkten auf der Geraden.
