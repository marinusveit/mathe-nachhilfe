# Lösungen zu Rezept 19: Newton-Verfahren

> Lösungen zum [Übungssatz 19](../19_newton_verfahren.md). Verfahren: [Rezept 19: Newton-Verfahren](../../rezepte/19_newton_verfahren.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Die ersten Schritte (5 BE, ohne Hilfsmittel)

**a)** Mit $f'(x) = 3x^2 - 2$ ist $f(2) = 8 - 4 - 2 = 2$ und $f'(2) = 12 - 2 = 10$. Einsetzen in die Formel:

$$x_1 = 2 - \frac{2}{10} = \frac{9}{5}$$

**Ergebnis a):** $x_1 = \frac{9}{5}$

**b)** Mit $g'(x) = 2x$ ist $g(2) = 4 - 3 = 1$ und $g'(2) = 4$, also

$$x_1 = 2 - \frac{1}{4} = \frac{7}{4}$$

Zweiter Schritt mit $g\left(\frac{7}{4}\right) = \frac{49}{16} - 3 = \frac{1}{16}$ und $g'\left(\frac{7}{4}\right) = \frac{7}{2}$:

$$x_2 = \frac{7}{4} - \frac{\frac{1}{16}}{\frac{7}{2}} = \frac{7}{4} - \frac{1}{56} = \frac{98}{56} - \frac{1}{56} = \frac{97}{56}$$

**Ergebnis b):** $x_1 = \frac{7}{4}$, $x_2 = \frac{97}{56}$

**Typischer Fehler:** Im zweiten Schritt wird wieder $x_0 = 2$ eingesetzt statt $x_1$. In jedem Schritt gehört an alle drei Stellen der Formel der zuletzt berechnete Wert.

### Aufgabe 2: Tangente und Näherungswert (5 BE, ohne Hilfsmittel)

**a)** Es ist $f(3) = 9 - 3 - 3 = 3$. Mit $f'(x) = 2x - 1$ ergibt sich die Steigung $f'(3) = 5$. Also

$$y = 5 \cdot (x - 3) + 3 = 5x - 12$$

**Ergebnis a):** $y = 5x - 12$

**b)** Aus $5x - 12 = 0$ folgt $x = \frac{12}{5}$.

**Ergebnis b):** $x = \frac{12}{5}$

**c)** Die Tangente an der Stelle $x_0$ hat die Gleichung $y = f'(x_0) \cdot (x - x_0) + f(x_0)$. An ihrer Nullstelle gilt $f'(x_0) \cdot (x - x_0) + f(x_0) = 0$. Wegen $f'(x_0) \neq 0$ darf man durch $f'(x_0)$ teilen und erhält $x - x_0 + \frac{f(x_0)}{f'(x_0)} = 0$. Nach $x$ aufgelöst steht rechts $x_0 - \frac{f(x_0)}{f'(x_0)}$. Das ist genau die Formel für $x_1$.

**Ergebnis c):** Setzt man die Tangentengleichung gleich null und löst nach der Variablen auf, entsteht die Formel des Newton-Verfahrens.

**Typischer Fehler:** In c) wird nur das Zahlenbeispiel aus b) nachgerechnet. Das Wort „allgemein" verlangt eine Rechnung mit $x_0$.

### Aufgabe 3: Genau eine Nullstelle (6 BE, mit Hilfsmitteln)

**a)** Es ist $f'(x) = 3x^2 + 1$. Wegen $3x^2 \geq 0$ ist $f'(x)$ für alle $x$ positiv, also ist $f$ streng monoton steigend und hat höchstens eine Nullstelle.

Außerdem gilt $f(1) = 1 + 1 - 4 = -2 < 0$ und $f(2) = 8 + 2 - 4 = 6 > 0$. Da $f$ stetig ist, liegt zwischen $1$ und $2$ eine Nullstelle.

**Ergebnis a):** Die Ableitung ist überall positiv, und die Funktionswerte an den Stellen 1 und 2 haben verschiedene Vorzeichen.

**b)** Erster Schritt mit $f(1) = -2$ und $f'(1) = 4$:

$$x_1 = 1 - \frac{-2}{4} = 1{,}5$$

Zweiter Schritt mit $f(1{,}5) = 3{,}375 + 1{,}5 - 4 = 0{,}875$ und $f'(1{,}5) = 7{,}75$:

$$x_2 = 1{,}5 - \frac{0{,}875}{7{,}75} \approx 1{,}387$$

**Ergebnis b):** $x_2 \approx 1{,}387$

**Typischer Fehler:** Das doppelte Minus im ersten Schritt geht verloren, dann entsteht $x_1 = 0{,}5$. Ein Blick auf a) hilft: Die Nullstelle liegt rechts vom Startwert, der erste Wert muss also größer als $1$ sein.

### Aufgabe 4: Fehler finden (4 BE, ohne Hilfsmittel)

**a)** Mit $f'(x) = 2x - 5$ ist $f(4) = 16 - 20 + 5 = 1$ und $f'(4) = 3$. Der Schüler hat Zähler und Nenner vertauscht. Richtig ist

$$x_1 = 4 - \frac{1}{3} = \frac{11}{3}$$

**Ergebnis a):** Der Bruch steht auf dem Kopf, richtig ist $x_1 = \frac{11}{3}$.

**b)** Es gilt

$$f(3{,}6) = 12{,}96 - 18 + 5 = -0{,}04 < 0$$

$$f\left(\frac{11}{3}\right) = \frac{121}{9} - \frac{55}{3} + 5 = \frac{121 - 165 + 45}{9} = \frac{1}{9} > 0$$

Da $f$ stetig ist, liegt zwischen diesen beiden Stellen eine Nullstelle.

**Ergebnis b):** Die Funktionswerte an den beiden Stellen haben verschiedene Vorzeichen, und die Funktion ist stetig.

**Typischer Fehler:** In b) fehlt der Hinweis auf die Stetigkeit. Ein Vorzeichenwechsel allein genügt nicht, wie eine Funktion mit Polstelle zeigt.

## Stufe 2: Abiturniveau

### Aufgabe 5: Schnittstelle zweier Graphen (7 BE, mit Hilfsmitteln)

**a)** Schnittstellen sind die Nullstellen der Differenz $d$ mit $d(x) = \ln(x) + x - 3$. Ihre Ableitung ist $d'(x) = \frac{1}{x} + 1$. Für $x > 0$ ist sie positiv, also ist $d$ streng monoton steigend und hat höchstens eine Nullstelle.

Es gilt $d(2) = \ln(2) - 1 \approx -0{,}31$ und $d(3) = \ln(3) \approx 1{,}10$. Da $d$ stetig ist und zwischen $2$ und $3$ das Vorzeichen wechselt, liegt dort genau eine Nullstelle.

**Ergebnis a):** Die Differenz der Funktionen ist streng monoton steigend und wechselt zwischen den Stellen 2 und 3 das Vorzeichen.

**b)** Erster Schritt mit $d(2) = \ln(2) - 1$ und $d'(2) = \frac{3}{2}$:

$$x_1 = 2 - \frac{\ln(2) - 1}{1{,}5} \approx 2{,}20457$$

Zweiter Schritt mit dem ungerundeten Wert von $x_1$: Es ist $d(x_1) \approx -0{,}00490$ und $d'(x_1) \approx 1{,}45360$, also

$$x_2 = x_1 - \frac{d(x_1)}{d'(x_1)} \approx 2{,}208$$

**Ergebnis b):** $x_2 \approx 2{,}208$

**c)** Einsetzen in $g$: $3 - 2{,}208 = 0{,}792 \approx 0{,}79$

**Ergebnis c):** $y \approx 0{,}79$

**Typischer Fehler:** Das Verfahren wird auf $f$ statt auf die Differenz angewendet. Dann nähert man sich der Nullstelle $1$ von $f$ und nicht der Schnittstelle.

### Aufgabe 6: Straßenfest (10 BE, mit Hilfsmitteln)

**a)** Produkt- und Kettenregel:

$$B'(t) = 600 \cdot \mathrm{e}^{-0{,}5t} - 300t \cdot \mathrm{e}^{-0{,}5t} = 300 \cdot (2 - t) \cdot \mathrm{e}^{-0{,}5t}$$

Die e-Funktion ist nie null, also ist $t = 2$ die einzige Nullstelle von $B'$. Für $t < 2$ ist $B'(t)$ positiv, für $t > 2$ negativ. An der Stelle $2$ liegt deshalb das Maximum im ganzen Intervall, mit $B(2) = 1200 \cdot \mathrm{e}^{-1} \approx 441$.

**Ergebnis a):** Nach $t = 2$ Stunden sind die meisten Personen auf dem Fest, nämlich $B(2) \approx 441$ Personen.

**b)** Es ist $B(7) = 4200 \cdot \mathrm{e}^{-3{,}5} \approx 127$ und $B(8) = 4800 \cdot \mathrm{e}^{-4} \approx 88$. Der Wert $100$ liegt dazwischen. Da $B$ stetig ist und für $t > 2$ streng monoton fällt, wird er zwischen diesen Zeitpunkten genau einmal angenommen.

**Ergebnis b):** Nach sieben Stunden liegt die Anzahl über, nach acht Stunden unter dem gesuchten Wert, und dazwischen fällt sie durchgehend.

**c)** Gesucht ist eine Nullstelle von $k$ mit $k(t) = B(t) - 100$. Die Ableitung von $k$ stimmt mit $B'$ überein:

$$k(7) = 4200 \cdot \mathrm{e}^{-3{,}5} - 100 \approx 26{,}829$$

$$k'(7) = 300 \cdot (-5) \cdot \mathrm{e}^{-3{,}5} \approx -45{,}296$$

$$t_1 = 7 - \frac{4200 \cdot \mathrm{e}^{-3{,}5} - 100}{-1500 \cdot \mathrm{e}^{-3{,}5}} \approx 7{,}59$$

**Ergebnis c):** $t_1 \approx 7{,}59$

**d)** $B(7{,}59) = 4554 \cdot \mathrm{e}^{-3{,}795} \approx 102$. Das ist noch mehr als $100$. Da die Anzahl weiter fällt, wird der Wert erst danach erreicht.

**Ergebnis d):** Der Wert wird in Wirklichkeit etwas später erreicht.

**Typischer Fehler:** In c) wird $B(7)$ statt $B(7) - 100$ in den Zähler gesetzt. Damit sucht man eine Nullstelle von $B$, und die gibt es für $t > 0$ nicht.

### Aufgabe 7: Näherung für eine Extremstelle (7 BE, mit Hilfsmitteln)

**a)** Es ist $f'(x) = \mathrm{e}^x + 2x$ und $f''(x) = \mathrm{e}^x + 2$. Die zweite Ableitung ist überall positiv, also ist $f'$ streng monoton steigend und hat höchstens eine Nullstelle.

Wegen $f'(-1) = \mathrm{e}^{-1} - 2 \approx -1{,}63$ und $f'(0) = 1$ hat die stetige Funktion $f'$ zwischen $-1$ und $0$ genau eine Nullstelle. Dort wechselt $f'$ das Vorzeichen von minus nach plus, also hat $f$ an dieser Stelle ein Minimum. Weitere Extremstellen gibt es nicht.

**Ergebnis a):** Die Ableitung ist streng monoton steigend und hat genau eine Nullstelle mit Vorzeichenwechsel von minus nach plus. Dort hat der Graph einen Tiefpunkt.

**b)** Gesucht ist die Nullstelle von $f'$. In der Formel stehen deshalb $f'$ und $f''$:

$$x_1 = 0 - \frac{f'(0)}{f''(0)} = -\frac{1}{3}$$

$$x_2 = -\frac{1}{3} - \frac{\mathrm{e}^{-\frac{1}{3}} - \frac{2}{3}}{\mathrm{e}^{-\frac{1}{3}} + 2} \approx -0{,}352$$

**Ergebnis b):** $x_2 \approx -0{,}352$

**Typischer Fehler:** In b) werden $f$ und $f'$ eingesetzt. Das würde eine Nullstelle von $f$ suchen, die es hier gar nicht gibt, denn $\mathrm{e}^x + x^2$ ist immer positiv.

### Aufgabe 8: Wurzeln ohne Taschenrechner (6 BE, ohne Hilfsmittel)

**a)** Mit $f_a'(x) = 2x$ und $x_0 > 0$ ergibt sich

$$x_0 - \frac{x_0^2 - a}{2x_0} = \frac{2x_0^2 - x_0^2 + a}{2x_0} = \frac{x_0^2 + a}{2x_0} = \frac{1}{2} \cdot \left(x_0 + \frac{a}{x_0}\right)$$

**Ergebnis a):** Einsetzen in die Formel ergibt $x_1 = \frac{1}{2} \cdot \left(x_0 + \frac{a}{x_0}\right)$.

**b)** $x_1 = \frac{1}{2} \cdot \left(3 + \frac{10}{3}\right) = \frac{1}{2} \cdot \frac{19}{3} = \frac{19}{6}$

**Ergebnis b):** $x_1 = \frac{19}{6}$

**c)** Beide Zahlen sind positiv, es genügt also, die Quadrate zu vergleichen: $\left(\frac{19}{6}\right)^2 = \frac{361}{36}$ und $10 = \frac{360}{36}$. Das Quadrat des Näherungswerts ist größer.

**Ergebnis c):** Das Quadrat des Näherungswerts ist größer als zehn, und beide Zahlen sind positiv.

**Typischer Fehler:** In a) wird beim Zusammenfassen das Minus vor dem Bruch nur auf $x_0^2$ bezogen. Richtig ist $-\left(x_0^2 - a\right) = -x_0^2 + a$.

## Stufe 3: Knifflig

### Aufgabe 9: Wenn das Verfahren scheitert (7 BE, ohne Hilfsmittel)

**a)** Mit $f'(x) = 3x^2 - 2$ ist $f(0) = 2$ und $f'(0) = -2$, also

$$x_1 = 0 - \frac{2}{-2} = 1$$

Mit $f(1) = 1 - 2 + 2 = 1$ und $f'(1) = 1$ folgt

$$x_2 = 1 - \frac{1}{1} = 0$$

Das ist wieder der Startwert. Die Rechnung wiederholt sich, die Werte springen ständig zwischen $0$ und $1$ hin und her.

**Ergebnis a):** $x_1 = 1$, $x_2 = 0$. Die weiteren Werte wechseln immer zwischen diesen beiden Zahlen, eine Näherung für eine Nullstelle entsteht nicht.

**b)** Der Schritt ist nicht möglich, wenn $f'(x_0) = 0$ ist, weil man sonst durch null teilen müsste. Aus $3x^2 - 2 = 0$ folgt $x^2 = \frac{2}{3}$.

**Ergebnis b):** $x_{1/2} = \pm\sqrt{\frac{2}{3}}$

**c)** Es ist $f(-2) = -8 + 4 + 2 = -2 < 0$ und $f(-1) = -1 + 2 + 2 = 3 > 0$. Da $f$ stetig ist, hat $f$ zwischen diesen Stellen eine Nullstelle.

**Ergebnis c):** Wegen des Vorzeichenwechsels liegt eine Nullstelle in $[-2;-1]$.

**Typischer Fehler:** Aus dem Scheitern in a) wird geschlossen, dass $f$ keine Nullstelle hat. Das Verfahren sagt darüber nichts aus, es hängt nur am ungünstigen Startwert.

### Aufgabe 10: Immer auf der sicheren Seite (6 BE, ohne Hilfsmittel)

**a)** Weil $f$ streng monoton steigt, ist $z$ die einzige Nullstelle. Für $x_0 \neq z$ ist also $f(x_0) \neq 0$, und damit ist $x_1$ von $x_0$ verschieden.

An der Stelle $x_1$ hat die Tangente den Wert null. Der Graph verläuft dort oberhalb der Tangente, denn $x_1$ ist nicht die Berührstelle. Also ist $f(x_1) > 0$. Da $f$ streng monoton steigt und $f(z) = 0$ gilt, muss $x_1$ rechts von $z$ liegen.

**Ergebnis a):** Der Funktionswert an der neuen Stelle ist positiv, und eine streng monoton steigende Funktion ist nur rechts von ihrer Nullstelle positiv.

**b)** Mit $h'(x) = \mathrm{e}^x$ ist $h(0) = 1 - 2 = -1$ und $h'(0) = 1$, also

$$x_1 = 0 - \frac{-1}{1} = 1$$

Aus $\mathrm{e}^x = 2$ folgt die Nullstelle $\ln(2)$. Wegen $2 < \mathrm{e}$ ist $\ln(2) < \ln(\mathrm{e}) = 1$. Der Wert $x_1$ ist also größer als die Nullstelle.

**Ergebnis b):** $x_1 = 1$, Nullstelle $z = \ln(2)$. Die Aussage ist bestätigt, denn der Logarithmus von zwei ist kleiner als eins.

**Typischer Fehler:** In a) wird nur der Fall betrachtet, dass der Startwert rechts von der Nullstelle liegt. Links davon springt das Verfahren über die Nullstelle hinweg, auch dann gilt die Aussage.

### Aufgabe 11: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

**a)** Ist der Graph eine Gerade, so stimmt er mit seiner Tangente überein. Deren Nullstelle ist $x_1$, also ist $x_1$ auch die Nullstelle von $f$. Wegen $f'(x_0) \neq 0$ ist die Gerade nicht waagrecht, eine Nullstelle gibt es also.

**Ergebnis a):** Die Aussage ist wahr.

**b)** Gegenbeispiel: $f(x) = 1 - x$ mit $x_0 = 0$. Hier ist $f(0) = 1 > 0$ und $f'(0) = -1$, also $x_1 = 0 - \frac{1}{-1} = 1$. Dieser Wert ist größer als der Startwert. Entscheidend ist auch das Vorzeichen der Ableitung.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Aus $x_1 = x_0$ folgt, dass der abgezogene Bruch $\frac{f(x_0)}{f'(x_0)}$ null ist. Ein Bruch ist nur dann null, wenn sein Zähler null ist, also gilt $f(x_0) = 0$.

**Ergebnis c):** Die Aussage ist wahr.

**Typischer Fehler:** In b) wird nur an steigende Graphen gedacht. Bei einem fallenden Graphen liegt die Nullstelle der Tangente rechts vom Startwert, wenn der Funktionswert positiv ist.
