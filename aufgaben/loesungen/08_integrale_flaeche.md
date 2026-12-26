# Lösungen zu Rezept 08: Integrale und Flächenberechnung

> Lösungen zum [Übungssatz 08](../08_integrale_flaeche.md). Verfahren: [Rezept 08: Integrale und Flächenberechnung](../../rezepte/08_integrale_flaeche.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Integralwert und Flächeninhalt (5 BE, ohne Hilfsmittel)

**a)** Eine Stammfunktion von $f$ ist $F(x) = x^3 - 3x^2 - 9x$.

$$\int_0^4 (3x^2 - 6x - 9)\,\mathrm{d}x = \left[x^3 - 3x^2 - 9x\right]_0^4 = (64 - 48 - 36) - 0 = -20$$

**Ergebnis a):** $\int_0^4 f(x)\,\mathrm{d}x = -20$

**b)** Nullstellen von $f$ suchen, denn dort kann das Vorzeichen wechseln:

$$f(x) = 3 \cdot (x^2 - 2x - 3) = 3 \cdot (x + 1) \cdot (x - 3)$$

$f(x) = 0$ liefert $x = -1$ oder $x = 3$. Nur $3$ liegt zwischen $0$ und $4$.

Vorzeichen: $f(0) = -9 < 0$ und $f(4) = 48 - 24 - 9 = 15 > 0$. Zwischen $0$ und $3$ liegt der Graph unterhalb, zwischen $3$ und $4$ oberhalb der $x$-Achse.

Teilintegrale mit der Stammfunktion $F(x) = x^3 - 3x^2 - 9x$ aus a):

$$\int_0^3 f(x)\,\mathrm{d}x = F(3) - F(0) = (27 - 27 - 27) - 0 = -27$$

$$\int_3^4 f(x)\,\mathrm{d}x = F(4) - F(3) = -20 - (-27) = 7$$

Summe der Beträge: $A = \lvert -27 \rvert + 7 = 34$.

**Ergebnis b):** $A = 34$

**Typischer Fehler:** In b) wird der Betrag des Integralwerts aus a) als Flächeninhalt angegeben, also $20$. Über die Nullstelle $3$ hinweg heben sich die Beiträge aber teilweise auf. Der Betrag darf erst nach dem Aufteilen an der Nullstelle gebildet werden.

### Aufgabe 2: Integrale berechnen (6 BE, ohne Hilfsmittel)

**a)** Eine Stammfunktion von $\mathrm{e}^{2x}$ ist $\frac{1}{2}\mathrm{e}^{2x}$.

$$\int_0^{\ln(3)} \mathrm{e}^{2x}\,\mathrm{d}x = \left[\frac{1}{2}\mathrm{e}^{2x}\right]_0^{\ln(3)} = \frac{1}{2}\mathrm{e}^{2\ln(3)} - \frac{1}{2}\mathrm{e}^0 = \frac{9}{2} - \frac{1}{2} = 4$$

Dabei gilt $\mathrm{e}^{2\ln(3)} = \left(\mathrm{e}^{\ln(3)}\right)^2 = 3^2 = 9$.

**Ergebnis a):** $4$

**b)** Das Integrationsintervall liegt im Negativen. Dort ist $3 \cdot \ln(\lvert x \rvert)$ eine Stammfunktion.

$$\int_{-\mathrm{e}^2}^{-1} \frac{3}{x}\,\mathrm{d}x = \left[3 \cdot \ln(\lvert x \rvert)\right]_{-\mathrm{e}^2}^{-1} = 3 \cdot \ln(1) - 3 \cdot \ln(\mathrm{e}^2) = 0 - 6 = -6$$

Das Vorzeichen passt: Für $x < 0$ ist $\frac{3}{x}$ negativ.

**Ergebnis b):** $-6$

**c)** Eine Stammfunktion von $\cos(2x)$ ist $\frac{1}{2}\sin(2x)$.

$$\int_0^{\frac{\pi}{4}} \cos(2x)\,\mathrm{d}x = \left[\frac{1}{2}\sin(2x)\right]_0^{\frac{\pi}{4}} = \frac{1}{2}\sin\left(\frac{\pi}{2}\right) - \frac{1}{2}\sin(0) = \frac{1}{2}$$

**Ergebnis c):** $\frac{1}{2}$

**Typischer Fehler:** In a) und c) fehlt der Faktor $\frac{1}{2}$, oder es wird mit $2$ multipliziert wie beim Ableiten. Die Probe durch Ableiten der Stammfunktion deckt das auf. In b) wird $\ln(x)$ ohne Betrag verwendet, was für negative Zahlen nicht definiert ist.

### Aufgabe 3: Schmuckanhänger (6 BE, ohne Hilfsmittel)

**a)** Gleichsetzen:

$$1 - x^2 = x^2 - 4x + 1$$

$$2x^2 - 4x = 0$$

$$2x \cdot (x - 2) = 0$$

Ein Produkt ist genau dann null, wenn ein Faktor null ist: $x = 0$ oder $x = 2$.

**Ergebnis a):** $x_1 = 0$, $x_2 = 2$

**b)** Vergleich an der Stelle $1$: $f(1) = 1 - 1 = 0$ und $g(1) = 1 - 4 + 1 = -2$. Zwischen den Schnittstellen verläuft also der Graph von $f$ oberhalb des Graphen von $g$.

Differenz „oben minus unten":

$$f(x) - g(x) = 1 - x^2 - (x^2 - 4x + 1) = 4x - 2x^2$$

$$A = \int_0^2 (4x - 2x^2)\,\mathrm{d}x = \left[2x^2 - \frac{2}{3}x^3\right]_0^2 = 8 - \frac{16}{3} = \frac{8}{3}$$

Dass das Flächenstück teils unterhalb der $x$-Achse liegt, spielt keine Rolle, denn es zählt nur der Abstand der beiden Graphen.

**Ergebnis b):** $A = \frac{8}{3}$, also $\frac{8}{3}\,\mathrm{cm}^2$

**c)** Volumen gleich Grundfläche mal Dicke: $V = \frac{8}{3} \cdot 0{,}3 = 0{,}8$.

**Ergebnis c):** $V = 0{,}8\,\mathrm{cm}^3$

**Typischer Fehler:** Beim Abziehen von $g(x)$ fehlt die Klammer, und es entsteht $1 - x^2 - x^2 - 4x + 1$. An den Schnittstellen muss die Differenz null sein, damit lässt sich der Term schnell kontrollieren.

### Aufgabe 4: Flächeninhalte und Integralwerte (4 BE, ohne Hilfsmittel)

**a)** Flächenstücke oberhalb der $x$-Achse zählen im Integral positiv, Flächenstücke unterhalb negativ: $5 - 8 = -3$.

**Ergebnis a):** $-3$

**b)** Durch den Betrag wird das mittlere Flächenstück nach oben geklappt. Alle Inhalte zählen positiv: $5 + 8 + 2 = 15$.

**Ergebnis b):** $15$

**c)** Nach dem Hauptsatz gilt

$$F(6) - F(-2) = \int_{-2}^6 f(x)\,\mathrm{d}x = 5 - 8 + 2 = -1$$

Mit $F(-2) = 1$ folgt $F(6) = 1 + (-1) = 0$.

**Ergebnis c):** $F(6) = 0$

**Typischer Fehler:** In c) wird der Integralwert $-1$ schon als $F(6)$ angegeben. Das Integral liefert nur die Änderung von $F$, der Startwert $F(-2)$ kommt noch dazu.

## Stufe 2: Abiturniveau

### Aufgabe 5: Fläche zwischen Graph und Tangente (7 BE, ohne Hilfsmittel)

**a)** $f'(x) = 3x^2 - 4x$, also $f'(1) = 3 - 4 = -1$. Außerdem ist $f(1) = 1 - 2 = -1$.

Ansatz $y = -x + n$ mit dem Punkt $(1 \mid -1)$: $-1 = -1 + n$, also $n = 0$.

**Ergebnis a):** $y = -x$

**b)** Gleichsetzen:

$$x^3 - 2x^2 = -x$$

$$x^3 - 2x^2 + x = 0$$

$$x \cdot (x^2 - 2x + 1) = x \cdot (x - 1)^2 = 0$$

Lösungen sind $x = 0$ und die doppelte Lösung $x = 1$, die zum Berührpunkt gehört.

**Ergebnis b):** $x_1 = 0$, $x_2 = 1$

**c)** Die Differenz von Funktionsterm und Tangententerm ist $x \cdot (x - 1)^2$. Für $0 < x < 1$ sind beide Faktoren positiv, also verläuft der Graph von $f$ dort oberhalb der Tangente.

$$A = \int_0^1 (x^3 - 2x^2 + x)\,\mathrm{d}x = \left[\frac{1}{4}x^4 - \frac{2}{3}x^3 + \frac{1}{2}x^2\right]_0^1 = \frac{1}{4} - \frac{2}{3} + \frac{1}{2} = \frac{3 - 8 + 6}{12} = \frac{1}{12}$$

**Ergebnis c):** $A = \frac{1}{12}$

**Typischer Fehler:** Als Grenzen werden die Nullstellen $0$ und $2$ von $f$ verwendet. Die Fläche liegt aber zwischen Graph und Tangente, also zählen deren gemeinsame Punkte. In b) wird häufig durch $x$ geteilt, dabei geht die Stelle $0$ verloren.

### Aufgabe 6: Grenzen aus Flächeninhalten (7 BE, ohne Hilfsmittel)

**a)** Für $x > 0$ ist $f(x) > 0$, also ist der Flächeninhalt gleich dem Integral:

$$\int_1^k \frac{4}{x}\,\mathrm{d}x = \left[4 \cdot \ln(x)\right]_1^k = 4 \cdot \ln(k) - 4 \cdot \ln(1) = 4 \cdot \ln(k)$$

Bedingung: $4 \cdot \ln(k) = 6$, also $\ln(k) = \frac{3}{2}$ und $k = \mathrm{e}^{\frac{3}{2}}$. Wegen $\frac{3}{2} > 0$ ist $k > 1$ erfüllt.

**Ergebnis a):** $k = \mathrm{e}^{\frac{3}{2}}$

**b)** Der gesamte Inhalt ist $4 \cdot \ln(9)$. Bis zur Geraden $x = c$ muss die Hälfte davon liegen:

$$4 \cdot \ln(c) = \frac{1}{2} \cdot 4 \cdot \ln(9)$$

Mit $\frac{1}{2} \cdot \ln(9) = \ln(\sqrt{9}) = \ln(3)$ folgt $\ln(c) = \ln(3)$, also $c = 3$. Der Wert liegt zwischen $1$ und $9$.

**Ergebnis b):** $c = 3$

**c)** Rechnung mit den allgemeinen Grenzen:

$$\int_u^{2u} \frac{4}{x}\,\mathrm{d}x = 4 \cdot \ln(2u) - 4 \cdot \ln(u) = 4 \cdot \ln\left(\frac{2u}{u}\right) = 4 \cdot \ln(2)$$

Im Ergebnis kommt $u$ nicht mehr vor.

**Ergebnis c):** Beim Einsetzen der Grenzen kürzt sich der Parameter heraus, der Inhalt ist für alle zulässigen Werte gleich.

**Typischer Fehler:** In b) wird die Mitte $5$ des Intervalls genannt. Der Graph fällt, deshalb liegt im linken Teil mehr Fläche, und die Trennstelle muss links von der Mitte liegen.

### Aufgabe 7: Integralfunktion am Graphen (6 BE, ohne Hilfsmittel)

**a)** Zwischen $0$ und $2$ liegt ein Quadrat mit der Seitenlänge $2$ oberhalb der $x$-Achse: $J(2) = 2 \cdot 2 = 4$.

Zwischen $2$ und $4$ fällt der Graph geradlinig vom Wert $2$ auf den Wert $-2$ und schneidet die $x$-Achse bei $3$. Es entstehen zwei Dreiecke mit dem Inhalt $\frac{1}{2} \cdot 1 \cdot 2 = 1$, eines oberhalb und eines unterhalb der Achse: $J(4) = 4 + 1 - 1 = 4$.

**Ergebnis a):** $J(2) = 4$, $J(4) = 4$

**b)** Es gilt $J' = f$. Die Funktion $f$ ist positiv für $0 \leq x < 3$, negativ für $3 < x < 7$ und positiv für $7 < x \leq 8$. Also steigt $J$ bis zur Stelle $3$, fällt dann bis zur Stelle $7$ und steigt danach wieder.

Zu vergleichen sind die Stelle $3$ und der rechte Rand:

- $J(3) = 4 + 1 = 5$
- $J(6) = 4 - 2 \cdot 2 = 0$, denn zwischen $4$ und $6$ liegt ein Quadrat unterhalb der Achse.
- $J(8) = 0 - 1 + 1 = 0$, denn zwischen $6$ und $8$ heben sich zwei gleich große Dreiecke auf.

**Ergebnis b):** An der Stelle $x = 3$ nimmt $J$ den größten Wert $5$ an.

**c)** Aus b) sind $J(6) = 0$ und $J(8) = 0$ bekannt. Außerdem gilt für jede Integralfunktion, dass sie an ihrer unteren Grenze null ist, hier also $J(0) = 0$. Damit gibt es mindestens drei Nullstellen.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** Die Nullstellen von $f$ werden mit den Nullstellen von $J$ verwechselt. Die Nullstellen $3$ und $7$ von $f$ sind Extremstellen von $J$. Nullstellen von $J$ liegen dort, wo sich die Flächen seit der unteren Grenze ausgleichen.

### Aufgabe 8: Fläche mit e-Funktion (8 BE, mit Hilfsmitteln)

**a)** Wegen $\mathrm{e}^{-0{,}5x} > 0$ gilt $f(x) = 0$ genau dann, wenn $4x - x^2 = x \cdot (4 - x)$ null ist, also für $x = 0$ oder $x = 4$.

Nachweis der Stammfunktion mit Produkt- und Kettenregel:

$$F'(x) = 4x \cdot \mathrm{e}^{-0{,}5x} + 2x^2 \cdot (-0{,}5) \cdot \mathrm{e}^{-0{,}5x} = (4x - x^2) \cdot \mathrm{e}^{-0{,}5x} = f(x)$$

**Ergebnis a):** Nullstellen $x_1 = 0$ und $x_2 = 4$. Die Ableitung der angegebenen Funktion stimmt mit dem Funktionsterm überein.

**b)** Zwischen den Nullstellen ist $f(x) > 0$, zum Beispiel $f(2) = (8 - 4) \cdot \mathrm{e}^{-1} > 0$. Das Integral ist also der Flächeninhalt:

$$A = \int_0^4 f(x)\,\mathrm{d}x = F(4) - F(0) = 32 \cdot \mathrm{e}^{-2} - 0 \approx 4{,}33$$

**Ergebnis b):** $A = 32\mathrm{e}^{-2} \approx 4{,}33$

**c)** Mit der Stammfunktion aus a) gilt

$$\int_0^b f(x)\,\mathrm{d}x = F(b) - F(0) = 2b^2 \cdot \mathrm{e}^{-0{,}5b}$$

Für $b > 0$ sind $2b^2$ und $\mathrm{e}^{-0{,}5b}$ positiv, also ist auch das Produkt positiv.

Deutung: Für $x > 4$ ist $4x - x^2$ negativ, der Graph verläuft dort unterhalb der $x$-Achse. Für $b > 4$ ist das Integral der Inhalt des Flächenstücks zwischen $0$ und $4$ vermindert um den Inhalt des Flächenstücks zwischen $4$ und $b$. Dieser Unterschied ist immer positiv.

**Ergebnis c):** Das Flächenstück unterhalb der Achse ist stets kleiner als das Flächenstück oberhalb der Achse, egal wie weit rechts die Grenze liegt.

**Typischer Fehler:** Beim Nachweis wird versucht, $f$ faktorweise zu integrieren. Für Produkte gibt es keine solche Regel. Verlangt ist nur, die angegebene Funktion $F$ abzuleiten.

## Stufe 3: Knifflig

### Aufgabe 9: Stammfunktion und Integralfunktion (5 BE, ohne Hilfsmittel)

**a)** Eine Integralfunktion ist an ihrer unteren Grenze null. Es muss also $F_c(1) = 0$ gelten: $1 - 6 + c = 0$, also $c = 5$.

Kontrolle durch Ausrechnen:

$$\int_1^x (2t - 6)\,\mathrm{d}t = \left[t^2 - 6t\right]_1^x = x^2 - 6x - (1 - 6) = x^2 - 6x + 5$$

**Ergebnis a):** $c = 5$

**b)** Für jede untere Grenze $a$ gilt

$$\int_a^x (2t - 6)\,\mathrm{d}t = x^2 - 6x - (a^2 - 6a)$$

Der Vergleich mit $F_c(x)$ liefert die Bedingung $c = -(a^2 - 6a)$, also $a^2 - 6a + c = 0$. Das heißt: $a$ muss eine Nullstelle von $F_c$ sein.

Diese quadratische Gleichung hat genau dann eine Lösung, wenn ihre Diskriminante nicht negativ ist:

$$(-6)^2 - 4c \geq 0$$

Daraus folgt $c \leq 9$. Für $c > 9$ hat $F_c$ keine Nullstelle und ist deshalb keine Integralfunktion von $f$.

**Ergebnis b):** $c \in ]-\infty;9]$

**Typischer Fehler:** Es wird angenommen, jede Stammfunktion sei auch eine Integralfunktion. Jede Integralfunktion hat aber mindestens eine Nullstelle, nämlich ihre untere Grenze. In b) wird außerdem oft der Randwert $9$ ausgeschlossen, obwohl eine einzige Nullstelle genügt.

### Aufgabe 10: Aussagen beurteilen (5 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $f(x) = x$ mit $a = -1$ und $b = 3$. Es gilt

$$\int_{-1}^3 x\,\mathrm{d}x = \left[\frac{1}{2}x^2\right]_{-1}^3 = \frac{9}{2} - \frac{1}{2} = 4 > 0$$

Trotzdem verläuft der Graph für $-1 \leq x < 0$ unterhalb der $x$-Achse. Ein positives Integral bedeutet nur, dass die Flächen oberhalb der Achse überwiegen.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Betrachtet wird die Differenz $d$ der beiden Funktionen, $d = f - g$. Aus der Voraussetzung folgt, dass das Integral von $d$ über $[a;b]$ null ist.

Angenommen, die Graphen hätten in $[a;b]$ keinen gemeinsamen Punkt. Dann hätte $d$ dort keine Nullstelle. Da $d$ stetig ist, wären alle Werte von $d$ in $[a;b]$ positiv oder alle negativ. Dann wäre auch das Integral positiv beziehungsweise negativ, aber nicht null. Das ist ein Widerspruch, also gibt es einen gemeinsamen Punkt.

**Ergebnis b):** Die Aussage ist wahr.

**Typischer Fehler:** In b) wird die Aussage mit einem einzelnen Beispiel begründet. Verlangt ist ein Argument für alle stetigen Funktionen. Der Weg führt über das Vorzeichen der Differenz.

### Aufgabe 11: Parabel und Ursprungsgerade (6 BE, ohne Hilfsmittel)

**a)** Gleichsetzen: $6x - x^2 = mx$, also $x \cdot (6 - m - x) = 0$. Neben $0$ ist $6 - m$ die zweite Lösung.

**Ergebnis a):** $x = 6 - m$

**b)** Wegen $m < 6$ ist $6 - m > 0$. Für $0 < x < 6 - m$ sind beide Faktoren von $x \cdot (6 - m - x)$ positiv, also liegt der Graph von $f$ dort oberhalb der Geraden.

$$A(m) = \int_0^{6 - m} \left((6 - m) \cdot x - x^2\right)\,\mathrm{d}x = \left[\frac{6 - m}{2} \cdot x^2 - \frac{1}{3}x^3\right]_0^{6 - m}$$

Einsetzen der oberen Grenze:

$$A(m) = \frac{(6 - m)^3}{2} - \frac{(6 - m)^3}{3} = \frac{1}{6} \cdot (6 - m)^3$$

**Ergebnis b):** Integrieren der Differenz zwischen den beiden Schnittstellen liefert den angegebenen Term.

**c)** Für $m = 0$ ist die Gerade die $x$-Achse. Der gesamte Inhalt ist also $A(0) = \frac{1}{6} \cdot 6^3 = 36$.

Der Teil oberhalb der Geraden hat den Inhalt $A(m)$. Bedingung:

$$\frac{1}{6} \cdot (6 - m)^3 = \frac{1}{8} \cdot 36$$

Daraus folgt $(6 - m)^3 = 27$, also $6 - m = 3$ und $m = 3$. Der Wert liegt im zulässigen Bereich.

**Ergebnis c):** $m = 3$

**Typischer Fehler:** Es wird bis zur Nullstelle $6$ der Parabel integriert statt bis zur Schnittstelle $6 - m$. Rechts von der Schnittstelle liegt die Parabel unterhalb der Geraden, dort ist die Differenz negativ.
