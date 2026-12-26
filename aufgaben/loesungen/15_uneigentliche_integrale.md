# Lösungen zu Rezept 15: Uneigentliche Integrale

> Lösungen zum [Übungssatz 15](../15_uneigentliche_integrale.md). Verfahren: [Rezept 15: Uneigentliche Integrale](../../rezepte/15_uneigentliche_integrale.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Unendliche Grenze (6 BE, ohne Hilfsmittel)

**a)** Die obere Grenze wird durch $b$ ersetzt. Eine Stammfunktion des Integranden ist $F$ mit $F(x) = -\frac{3}{x^2}$, denn $F'(x) = \frac{6}{x^3}$. Das Integral von $2$ bis $b$ hat also den Wert

$$F(b) - F(2) = -\frac{3}{b^2} + \frac{3}{4}$$

Für $b \to \infty$ strebt $\frac{3}{b^2}$ gegen null.

**Ergebnis a):** $\int_2^{\infty} \frac{6}{x^3}\,\mathrm{d}x = \frac{3}{4}$

**b)** Der Faktor $-2$ im Exponenten verlangt den Vorfaktor $-\frac{1}{2}$ in der Stammfunktion:

$$\int_0^b 4\mathrm{e}^{-2x}\,\mathrm{d}x = \left[-2\mathrm{e}^{-2x}\right]_0^b = -2\mathrm{e}^{-2b} + 2$$

Für $b \to \infty$ strebt $\mathrm{e}^{-2b}$ gegen null.

**Ergebnis b):** $\int_0^{\infty} 4\mathrm{e}^{-2x}\,\mathrm{d}x = 2$

**c)** Hier ist die untere Grenze unendlich. Sie wird durch $a$ ersetzt:

$$\int_a^0 \mathrm{e}^{3x}\,\mathrm{d}x = \left[\frac{1}{3}\mathrm{e}^{3x}\right]_a^0 = \frac{1}{3} - \frac{1}{3}\mathrm{e}^{3a}$$

Für $a \to -\infty$ strebt $\mathrm{e}^{3a}$ gegen null.

**Ergebnis c):** $\int_{-\infty}^0 \mathrm{e}^{3x}\,\mathrm{d}x = \frac{1}{3}$

**Typischer Fehler:** Das Zeichen $\infty$ wird wie eine Zahl in die Stammfunktion eingesetzt. Verlangt ist immer der Weg über eine Hilfsgrenze und den Grenzwert. In b) wird beim Einsetzen von $0$ der Wert $\mathrm{e}^0 = 1$ als $0$ gelesen.

### Aufgabe 2: Divergenz nachweisen (4 BE, ohne Hilfsmittel)

**a)** Eine Stammfunktion des Integranden ist $F$ mit $F(x) = 4\sqrt{x}$, denn $F'(x) = 4 \cdot \frac{1}{2\sqrt{x}} = \frac{2}{\sqrt{x}}$. Das Integral von $1$ bis $b$ hat also den Wert

$$F(b) - F(1) = 4\sqrt{b} - 4$$

Dieser Term wächst für $b \to \infty$ unbeschränkt, es gibt keinen endlichen Grenzwert.

**Ergebnis a):** $\int_1^b \frac{2}{\sqrt{x}}\,\mathrm{d}x \to \infty$ für $b \to \infty$, also divergiert das Integral.

**b)** Für $x \geq 3$ ist $x - 2$ positiv. Eine Stammfunktion des Integranden ist dort $G$ mit $G(x) = 5 \cdot \ln(x - 2)$, denn $G'(x) = \frac{5}{x - 2}$. Das Integral von $3$ bis $b$ hat also den Wert

$$G(b) - G(3) = 5 \cdot \ln(b - 2) - 5 \cdot \ln(1) = 5 \cdot \ln(b - 2)$$

Der Logarithmus wächst langsam, aber unbeschränkt.

**Ergebnis b):** $\int_3^b \frac{5}{x - 2}\,\mathrm{d}x \to \infty$ für $b \to \infty$, also divergiert das Integral.

**Typischer Fehler:** Weil der Integrand gegen null strebt, wird auf Konvergenz geschlossen. Entscheidend ist aber der Grenzwert der Stammfunktion, nicht der des Integranden.

### Aufgabe 3: Polstelle am Rand (5 BE, ohne Hilfsmittel)

**a)** Für $x \to 2^+$ wächst der Integrand unbeschränkt. Die untere Grenze wird durch $u$ mit $2 < u < 6$ ersetzt. Das entspricht der Grenze $2 + \varepsilon$ im Rezept.

Eine Stammfunktion des Integranden ist $F$ mit $F(x) = 2\sqrt{x - 2}$, denn $F'(x) = \frac{1}{\sqrt{x - 2}}$. Das Integral von $u$ bis $6$ hat also den Wert

$$F(6) - F(u) = 2\sqrt{4} - 2\sqrt{u - 2} = 4 - 2\sqrt{u - 2}$$

Für $u \to 2^+$ strebt $\sqrt{u - 2}$ gegen null.

**Ergebnis a):** $\int_2^6 \frac{1}{\sqrt{x - 2}}\,\mathrm{d}x = 4$

**b)** Der Integrand hat eine Polstelle bei $0$. Eine Stammfunktion ist $G$ mit $G(x) = -\frac{4}{x}$, denn $G'(x) = \frac{4}{x^2}$. Das Integral von $u$ bis $2$ mit $0 < u < 2$ hat also den Wert

$$G(2) - G(u) = -2 + \frac{4}{u}$$

Für $u \to 0^+$ wächst $\frac{4}{u}$ unbeschränkt.

**Ergebnis b):** $\int_u^2 \frac{4}{x^2}\,\mathrm{d}x \to \infty$ für $u \to 0^+$, also divergiert das Integral.

**Typischer Fehler:** Die Merkregel zu $\frac{1}{x^p}$ wird in b) falsch übertragen: „Exponent $2$, also konvergent". Diese Regel gilt für die Grenze unendlich. An der Polstelle $0$ ist es umgekehrt.

### Aufgabe 4: Ein Flächenstück ohne Ende (5 BE, ohne Hilfsmittel)

**a)** Wegen $f(x) > 0$ ist der Flächeninhalt der Wert des Integrals von $0$ bis unendlich. Eine Stammfunktion von $f$ ist $F$ mit $F(x) = -\frac{8}{x + 2}$, denn $F'(x) = \frac{8}{(x + 2)^2} = f(x)$. Das Integral von $0$ bis $b$ hat also den Wert

$$F(b) - F(0) = -\frac{8}{b + 2} + 4$$

Für $b \to \infty$ strebt $\frac{8}{b + 2}$ gegen null.

**Ergebnis a):** $A = 4$

**b)** Der linke Teil muss den Inhalt $2$ haben. Aus der Rechnung in a) mit $u$ statt $b$ folgt

$$4 - \frac{8}{u + 2} = 2$$

Also $\frac{8}{u + 2} = 2$ und damit $u + 2 = 4$.

**Ergebnis b):** $u = 2$

**Typischer Fehler:** Es wird die Mitte des Intervalls gesucht. Bei einem unbeschränkten Flächenstück gibt es keine Mitte, die Bedingung muss über den Flächeninhalt gestellt werden.

## Stufe 2: Abiturniveau

### Aufgabe 5: Stammfunktion nachweisen (6 BE, ohne Hilfsmittel)

**a)** Produkt- und Kettenregel:

$$F'(x) = -(2x + 2) \cdot \mathrm{e}^{-x} + (x^2 + 2x + 2) \cdot \mathrm{e}^{-x} = x^2 \cdot \mathrm{e}^{-x} = f(x)$$

**Ergebnis a):** Die Ableitung der angegebenen Funktion stimmt mit dem Funktionsterm überein.

**b)** Mit der Stammfunktion $F$:

$$\int_0^b f(x)\,\mathrm{d}x = F(b) - F(0) = -(b^2 + 2b + 2) \cdot \mathrm{e}^{-b} + 2$$

Für $b \to \infty$ wächst $\mathrm{e}^b$ schneller als jede Potenz von $b$, der erste Summand strebt also gegen null.

**Ergebnis b):** $\int_0^{\infty} f(x)\,\mathrm{d}x = 2$

**c)** Nach b) unterscheidet sich das Integral von $2$ um den Summanden $-(b^2 + 2b + 2) \cdot \mathrm{e}^{-b}$. Für $b > 0$ sind die Klammer und die e-Funktion positiv, der Summand ist also negativ. Damit bleibt das Integral für jedes $b > 0$ unter dem Grenzwert.

**Ergebnis c):** Vom Grenzwert wird für jede endliche obere Grenze eine positive Zahl abgezogen.

**Typischer Fehler:** Beim Ableiten von $F$ wird das Minuszeichen aus der Ableitung von $\mathrm{e}^{-x}$ vergessen. Dann heben sich die Summanden $2x + 2$ nicht weg. In b) wird $F(0) = 0$ gesetzt, richtig ist $F(0) = -2$.

### Aufgabe 6: Integrale mit Parameter (6 BE, ohne Hilfsmittel)

**a)** Eine Stammfunktion von $f_k$ hat den Term $-\mathrm{e}^{-kx}$:

$$\int_0^b k \cdot \mathrm{e}^{-kx}\,\mathrm{d}x = \left[-\mathrm{e}^{-kx}\right]_0^b = -\mathrm{e}^{-kb} + 1$$

Wegen $k > 0$ strebt $\mathrm{e}^{-kb}$ für $b \to \infty$ gegen null, unabhängig vom genauen Wert von $k$.

**Ergebnis a):** Das Integral hat für jeden zulässigen Parameterwert den Wert $1$.

**b)** Eine Stammfunktion von $g_k$ hat den Term $-\frac{6}{k}\mathrm{e}^{-kx}$:

$$\int_0^b 6\mathrm{e}^{-kx}\,\mathrm{d}x = \left[-\frac{6}{k}\mathrm{e}^{-kx}\right]_0^b = -\frac{6}{k}\mathrm{e}^{-kb} + \frac{6}{k}$$

Für $b \to \infty$ bleibt $\frac{6}{k}$ übrig. Die Bedingung $\frac{6}{k} = 12$ liefert $k = \frac{1}{2}$.

**Ergebnis b):** $k = \frac{1}{2}$

**Typischer Fehler:** Beim Integrieren wird mit $k$ multipliziert statt durch $k$ geteilt. Probe durch Ableiten: Die Kettenregel liefert den Faktor $-k$, den die Stammfunktion ausgleichen muss. Außerdem fehlt oft der Hinweis auf $k > 0$: Nur dann geht der Exponentialterm bei wachsender oberer Grenze gegen null.

### Aufgabe 7: Undichtes Ventil (10 BE, mit Hilfsmitteln)

**a)** Das entwichene Volumen ist das Integral der Ausströmrate:

$$\int_0^5 12 \cdot \mathrm{e}^{-0{,}3t}\,\mathrm{d}t = \left[-40 \cdot \mathrm{e}^{-0{,}3t}\right]_0^5 = 40 - 40 \cdot \mathrm{e}^{-1{,}5} \approx 31{,}1$$

**Ergebnis a):** In den ersten fünf Minuten entweichen $40 - 40\mathrm{e}^{-1{,}5} \approx 31{,}1$ Liter Gas.

**b)** Mit der oberen Grenze $b$:

$$\int_0^b 12 \cdot \mathrm{e}^{-0{,}3t}\,\mathrm{d}t = 40 - 40 \cdot \mathrm{e}^{-0{,}3b}$$

Für $b \to \infty$ strebt $\mathrm{e}^{-0{,}3b}$ gegen null.

**Ergebnis b):** $\int_0^{\infty} r(t)\,\mathrm{d}t = 40$. Das insgesamt entweichende Gasvolumen nähert sich im Modell langfristig diesem Wert in Litern an.

**c)** Gesucht ist die obere Grenze $b$, für die $90\,\%$ von $40$ Litern erreicht sind:

$$40 - 40 \cdot \mathrm{e}^{-0{,}3b} = 0{,}9 \cdot 40$$

Daraus folgt $\mathrm{e}^{-0{,}3b} = 0{,}1$, also

$$b = -\frac{\ln(0{,}1)}{0{,}3} = \frac{\ln(10)}{0{,}3} \approx 7{,}7$$

**Ergebnis c):** $t = \frac{\ln(10)}{0{,}3} \approx 7{,}7$ Minuten nach Beobachtungsbeginn

**d)** Bis zu jedem Zeitpunkt $b$ sind $40 - 40 \cdot \mathrm{e}^{-0{,}3b}$ Liter entwichen. Das sind stets weniger als $40$ Liter und damit auch weniger als $45$ Liter. Nach dem Modell bleiben also immer mehr als $5$ Liter dieser Gasmenge in der Flasche, auch bei beliebig langer Beobachtung.

**Ergebnis d):** Die Aussage ist falsch.

**Typischer Fehler:** In d) wird argumentiert, dass bei unendlich langer Zeit und stets positiver Rate jede Menge entweicht. Eine positive Rate reicht dafür nicht, denn das Integral konvergiert gegen einen endlichen Wert. In a) wird $r(5)$ berechnet, also eine Rate statt eines Volumens.

### Aufgabe 8: Fläche zwischen Graph und Asymptote (6 BE, ohne Hilfsmittel)

**a)** Für $x \to \infty$ strebt $\mathrm{e}^{-2x}$ gegen null.

**Ergebnis a):** $y = 3$

**b)** Wegen $4\mathrm{e}^{-2x} > 0$ verläuft der Graph stets unterhalb der Asymptote. Integriert wird die Differenz „Asymptote minus Funktion":

$$\int_0^b \left(3 - (3 - 4\mathrm{e}^{-2x})\right)\,\mathrm{d}x = \int_0^b 4\mathrm{e}^{-2x}\,\mathrm{d}x = \left[-2\mathrm{e}^{-2x}\right]_0^b = 2 - 2\mathrm{e}^{-2b}$$

Für $b \to \infty$ strebt $\mathrm{e}^{-2b}$ gegen null.

**Ergebnis b):** $A = 2$

**c)** Die Funktion $f$ steigt streng monoton, denn $f'(x) = 8\mathrm{e}^{-2x} > 0$. Für $x \geq 1$ gilt also $f(x) \geq f(1)$ mit $f(1) = 3 - \frac{4}{\mathrm{e}^2}$. Wegen $\mathrm{e}^2 > 4$ ist $\frac{4}{\mathrm{e}^2} < 1$, also $f(1) > 2$.

Der Graph verläuft für $x \geq 1$ demnach oberhalb der Geraden mit der Gleichung $y = 2$. Das Flächenstück zwischen $1$ und $b$ enthält ein Rechteck mit der Breite $b - 1$ und der Höhe $2$. Dessen Inhalt $2 \cdot (b - 1)$ wächst für $b \to \infty$ unbeschränkt.

**Ergebnis c):** Das Flächenstück enthält Rechtecke mit fester Höhe und beliebig großer Breite, sein Inhalt ist daher nicht endlich.

**Typischer Fehler:** In b) wird $f(x)$ selbst integriert. Der Term $3b$ wächst dann unbeschränkt, und es wird fälschlich Divergenz gemeldet. Gesucht ist die Fläche zur Asymptote, nicht zur $x$-Achse.

## Stufe 3: Knifflig

### Aufgabe 9: Polstelle im Inneren (7 BE, ohne Hilfsmittel)

**a)** Der Integrand ist als Kehrwert eines Quadrats überall positiv, wo er definiert ist. Sein Graph verläuft oberhalb der $x$-Achse, ein negativer Integralwert ist daher unmöglich.

**Ergebnis a):** Der Integrand ist überall positiv, das Integral kann also nicht negativ sein.

**b)** Der Integrand hat bei $1$ eine Polstelle, und diese liegt im Inneren von $[0;3]$. Die Stammfunktion ist dort nicht definiert, deshalb darf nicht über $1$ hinweg integriert werden. Das Integral muss an der Stelle $1$ aufgeteilt werden. Für $x < 1$ ist $H$ mit $H(x) = -\frac{1}{x - 1}$ eine Stammfunktion. Das Integral von $0$ bis $u$ mit $0 < u < 1$ hat also den Wert

$$H(u) - H(0) = -\frac{1}{u - 1} - 1 = \frac{1}{1 - u} - 1$$

Für $u \to 1^-$ strebt $1 - u$ mit positiven Werten gegen null, der Term wächst also unbeschränkt. Da schon ein Teilintegral divergiert, divergiert das ganze Integral.

**Ergebnis b):** $\int_0^u \frac{1}{(x - 1)^2}\,\mathrm{d}x \to \infty$ für $u \to 1^-$. Der Schüler hat über eine Polstelle hinweg integriert.

**c)** An der Polstelle aufteilen und den Betrag auflösen. Für $x < 1$ ist $\lvert x - 1 \rvert = 1 - x$, für $x > 1$ ist $\lvert x - 1 \rvert = x - 1$.

Linker Teil mit $0 < u < 1$: Eine Stammfunktion ist $F$ mit $F(x) = -2\sqrt{1 - x}$, denn $F'(x) = -2 \cdot \frac{-1}{2\sqrt{1 - x}} = \frac{1}{\sqrt{1 - x}}$. Das Integral von $0$ bis $u$ hat also den Wert

$$F(u) - F(0) = -2\sqrt{1 - u} + 2$$

Für $u \to 1^-$ strebt dieser Term gegen $2$.

Rechter Teil mit $1 < v < 5$: Eine Stammfunktion ist $G$ mit $G(x) = 2\sqrt{x - 1}$, denn $G'(x) = \frac{1}{\sqrt{x - 1}}$. Das Integral von $v$ bis $5$ hat also den Wert

$$G(5) - G(v) = 4 - 2\sqrt{v - 1}$$

Für $v \to 1^+$ strebt dieser Term gegen $4$. Beide Teile konvergieren, ihre Summe ist $2 + 4 = 6$.

**Ergebnis c):** Das Integral konvergiert und hat den Wert $6$.

**Typischer Fehler:** Die Polstelle im Inneren wird übersehen, weil das Einsetzen der Grenzen problemlos gelingt. Vor dem Integrieren ist deshalb zu prüfen, ob der Nenner im Intervall null wird. In c) wird für den linken Teil das Minuszeichen aus der inneren Ableitung von $1 - x$ vergessen.

### Aufgabe 10: Potenzfunktionen im Vergleich (6 BE, ohne Hilfsmittel)

**a)** Für $p \neq 1$ ist $F_p$ mit $F_p(x) = \frac{1}{1 - p} \cdot x^{1 - p}$ eine Stammfunktion von $f_p$, denn $F_p'(x) = x^{-p} = \frac{1}{x^p}$. Das Integral von $1$ bis $b$ hat also den Wert

$$F_p(b) - F_p(1) = \frac{1}{1 - p} \cdot b^{1 - p} - \frac{1}{1 - p}$$

Für $p > 1$ ist der Exponent $1 - p$ negativ, also strebt $b^{1 - p}$ für $b \to \infty$ gegen null. Der Grenzwert ist $-\frac{1}{1 - p} = \frac{1}{p - 1}$.

Aus $\frac{1}{p - 1} = 4$ folgt $p - 1 = \frac{1}{4}$.

**Ergebnis a):** $p = \frac{5}{4}$

**b)** Über $[1;\infty[$ ist der Inhalt nur für $p > 1$ endlich. Für diese Werte wird nun das Flächenstück über $]0;1]$ untersucht. Mit $0 < u < 1$ und der Stammfunktion $F_p$ aus a) hat das Integral von $u$ bis $1$ den Wert

$$F_p(1) - F_p(u) = \frac{1}{1 - p} - \frac{1}{1 - p} \cdot u^{1 - p} = \frac{1}{p - 1} \cdot \left(\frac{1}{u^{p - 1}} - 1\right)$$

Wegen $p - 1 > 0$ strebt $u^{p - 1}$ für $u \to 0^+$ gegen null, der Kehrwert wächst also unbeschränkt. Das Flächenstück über $]0;1]$ hat für $p > 1$ keinen endlichen Inhalt.

Für $p \leq 1$ hat bereits das Flächenstück über $[1;\infty[$ keinen endlichen Inhalt. Somit gibt es keinen passenden Wert von $p$.

**Ergebnis b):** Die Aussage ist falsch.

**Typischer Fehler:** Die Merkregel „konvergent für $p > 1$" wird auf beide Flächenstücke angewendet. Sie gilt nur für die Grenze unendlich. An der Polstelle $0$ darf der Integrand nicht zu schnell wachsen, dort ist gerade ein kleiner Exponent günstig.

### Aufgabe 11: Aussagen beurteilen (4 BE, ohne Hilfsmittel)

**a)** Für $b > 100$ gilt

$$\int_{100}^b f(x)\,\mathrm{d}x = \int_0^b f(x)\,\mathrm{d}x - \int_0^{100} f(x)\,\mathrm{d}x$$

Das letzte Integral ist eine feste Zahl, weil $f$ in $[0;100]$ stetig ist. Das mittlere Integral hat für $b \to \infty$ nach Voraussetzung einen endlichen Grenzwert. Also hat auch die Differenz einen endlichen Grenzwert.

**Ergebnis a):** Die Aussage ist wahr.

**b)** Gegenbeispiel: $f(x) = \frac{1}{x + 1}$. Diese Funktion ist in $[0;\infty[$ stetig, positiv und streng monoton fallend. Für $x \geq 1000$ gilt $f(x) \leq \frac{1}{1001} < 0{,}001$. Eine Stammfunktion ist $F$ mit $F(x) = \ln(x + 1)$. Das Integral von $0$ bis $b$ hat also den Wert

$$F(b) - F(0) = \ln(b + 1) - \ln(1) = \ln(b + 1)$$

Dieser Term wächst für $b \to \infty$ trotzdem unbeschränkt.

**Ergebnis b):** Die Aussage ist falsch.

**Typischer Fehler:** Aus sehr kleinen Funktionswerten wird auf einen endlichen Flächeninhalt geschlossen. Es kommt darauf an, wie schnell die Werte gegen null streben, nicht darauf, wie klein sie ab einer bestimmten Stelle sind.
