# Erwartungshorizont zu Probeprüfung 3

> Zu [Probeprüfung 3](probepruefung_3.md). Die Bewertungseinheiten stehen am jeweiligen Teilschritt. Andere richtige Lösungswege werden gleichwertig bewertet. Folgefehler kosten nur einmal Punkte, solange die weitere Rechnung stimmig ist und nicht einfacher wird.

## Prüfungsteil A, Aufgabengruppe 1 (Pflichtteil)

### Aufgabe A1: Vom Graphen der Ableitung zur Funktion (5 BE, ohne Hilfsmittel)

**a)** $f'$ wechselt bei $-1$ das Vorzeichen von plus nach minus und bei $3$ von minus nach plus. *(2 BE)*

**Ergebnis a):** Maximumstelle $x_1 = -1$, Minimumstelle $x_2 = 3$

**b)** $f'$ hat am Scheitel der Parabel ein Extremum. Der Scheitel liegt in der Mitte zwischen den Nullstellen, also bei $1$. *(1 BE)*

Für $0 \leq x \leq 2$ verläuft der Graph von $f'$ unterhalb der $x$-Achse. *(1 BE)*

Also ist $f$ in diesem Bereich streng monoton fallend, und damit gilt $f(0) > f(2)$. *(1 BE)*

**Ergebnis b):** Wendestelle $x_W = 1$

### Aufgabe A2: Fläche unter einem Graphen (5 BE, ohne Hilfsmittel)

**a)** Produktregel: *(2 BE)*

$$F'(x) = -1 \cdot \mathrm{e}^x + (3 - x) \cdot \mathrm{e}^x = (2 - x) \cdot \mathrm{e}^x = f(x)$$

**Ergebnis a):** Die Ableitung von $F$ stimmt mit dem Term von $f$ überein: $F'(x) = (2 - x) \cdot \mathrm{e}^x$

**b)** Einzige Nullstelle von $f$ ist $x = 2$, und für $0 \leq x < 2$ ist $f(x) > 0$. Integriert wird also von $0$ bis $2$. *(1 BE)*

$$A = \left[(3 - x) \cdot \mathrm{e}^x\right]_0^2 = 1 \cdot \mathrm{e}^2 - 3 \cdot \mathrm{e}^0 = \mathrm{e}^2 - 3$$

*(2 BE)*

**Ergebnis b):** $A = \mathrm{e}^2 - 3$

## Prüfungsteil A, Aufgabengruppe 2 (Wahlteil)

### Aufgabe A3: Integralfunktion (5 BE, ohne Hilfsmittel)

**a)** Für $x = 1$ stimmen untere und obere Grenze überein, also ist $J(1) = 0$. *(1 BE)*

Nach dem Hauptsatz der Differential- und Integralrechnung gilt $J'(x) = 3x^2 - 3$, also $J'(1) = 0$. *(1 BE)*

$J'(x) = 3 \cdot (x - 1) \cdot (x + 1)$ wechselt an der Stelle $1$ das Vorzeichen, also liegt dort eine Extremstelle vor. *(1 BE)*

**Ergebnis a):** Nullstelle und Extremstelle $x = 1$

**b)** Integrieren: *(1 BE)*

$$J(x) = \left[t^3 - 3t\right]_1^x = x^3 - 3x - (1 - 3) = x^3 - 3x + 2$$

Da $1$ Nullstelle und Extremstelle ist, ist $1$ eine doppelte Nullstelle. Zerlegung: $x^3 - 3x + 2 = (x - 1)^2 \cdot (x + 2)$ *(1 BE)*

**Ergebnis b):** weitere Nullstelle $x = -2$

### Aufgabe A4: Sekanten der Normalparabel (5 BE, ohne Hilfsmittel)

**a)** $m = \frac{v^2 - u^2}{v - u} = \frac{(v - u) \cdot (v + u)}{v - u} = u + v$ *(1 BE)*

**Ergebnis a):** $m = u + v$

**b)** $f'(x) = 2x$, also $f'\left(\frac{u + v}{2}\right) = 2 \cdot \frac{u + v}{2} = u + v$. Die Steigungen stimmen überein. *(1 BE)*

**Ergebnis b):** Tangentensteigung $m_t = u + v$

**c)** Mit $u = 1$ und der $x$-Koordinate $v > 0$ des weiteren Punkts gilt nach a) $m = 1 + v$. *(1 BE)*

Aus $v > 0$ folgt $m > 1$. *(1 BE)*

Der weitere Punkt ist vom Punkt $(1 \mid 1)$ verschieden, also $v \neq 1$ und damit $m \neq 2$. Alle übrigen Werte größer als $1$ kommen vor. *(1 BE)*

**Ergebnis c):** $m \in ]1;2[ \cup ]2;\infty[$

## Prüfungsteil B

### Aufgabe B1: Logarithmus und Abkühlung (30 BE, mit Hilfsmitteln)

**a)** Der Logarithmus verlangt $x > 0$. *(1 BE)*

Wegen $x > 0$ ist $f(x) = 0$ gleichbedeutend mit $\ln(x) = 2$, also $x = \mathrm{e}^2$. *(1 BE)*

**Ergebnis a):** $D = \mathbb{R}^+$, Nullstelle $x = \mathrm{e}^2$

**b)** Umformen: $f(x) = 2x - x \cdot \ln(x)$. Für $x \to 0$ streben beide Summanden gegen null. *(1 BE)*

Für $x \to \infty$ strebt $2 - \ln(x)$ gegen $-\infty$ und $x$ gegen $\infty$. *(1 BE)*

**Ergebnis b):** $f(x) \to 0$ für $x \to 0$, $f(x) \to -\infty$ für $x \to \infty$

**c)** Produktregel: $f'(x) = 1 \cdot (2 - \ln(x)) + x \cdot \left(-\frac{1}{x}\right) = 1 - \ln(x)$ *(1 BE)*

$f'(x) = 0$ liefert $x = \mathrm{e}$. Für $x < \mathrm{e}$ ist $f'(x) > 0$, für $x > \mathrm{e}$ ist $f'(x) < 0$, also Hochpunkt. *(1 BE)*

$f(\mathrm{e}) = \mathrm{e} \cdot (2 - 1) = \mathrm{e}$ *(1 BE)*

**Ergebnis c):** Hochpunkt $H(\mathrm{e} \mid \mathrm{e})$

**d)** $f''(x) = -\frac{1}{x} < 0$ für alle $x > 0$, also ist $G_f$ überall rechtsgekrümmt. *(2 BE)*

Steigung an der Nullstelle: $f'(\mathrm{e}^2) = 1 - 2 = -1$ *(1 BE)*

Tangente: $y = -1 \cdot (x - \mathrm{e}^2) = -x + \mathrm{e}^2$ *(1 BE)*

**Ergebnis d):** rechtsgekrümmt in $]0;\infty[$, Tangente $y = -x + \mathrm{e}^2$

**e)** Graph durch die Nullstelle $(\mathrm{e}^2 \mid 0)$ mit $\mathrm{e}^2 \approx 7{,}4$ und den Hochpunkt $(\mathrm{e} \mid \mathrm{e})$ mit $\mathrm{e} \approx 2{,}7$, überall rechtsgekrümmt, Annäherung an den Ursprung. *(1 BE)*

Tangente durch die Punkte $(0 \mid \mathrm{e}^2)$ und $(\mathrm{e}^2 \mid 0)$, oberhalb von $G_f$. *(1 BE)*

![Lösung zu Aufgabe B1 e: Graph und Tangente](../../aufgaben/assets/probe3_b1e.png){width=65%}

**Ergebnis e):** Zeichnung mit Hochpunkt, Nullstelle und Tangente

**f)** Produktregel: *(2 BE)*

$$F'(x) = 2x \cdot \left(\frac{5}{4} - \frac{1}{2}\ln(x)\right) + x^2 \cdot \left(-\frac{1}{2x}\right) = \frac{5}{2}x - x \cdot \ln(x) - \frac{1}{2}x = x \cdot (2 - \ln(x))$$

Das Dreieck hat die Katheten $\mathrm{e}^2$ und $\mathrm{e}^2$, also den Inhalt $\frac{1}{2} \cdot \mathrm{e}^2 \cdot \mathrm{e}^2 = \frac{1}{2}\mathrm{e}^4$. *(1 BE)*

Inhalt der Fläche zwischen $G_f$ und der $x$-Achse von $0$ bis $\mathrm{e}^2$: Mit $F(x) \to 0$ für $x \to 0$ ergibt sich

$$F(\mathrm{e}^2) = \mathrm{e}^4 \cdot \left(\frac{5}{4} - \frac{1}{2} \cdot 2\right) = \frac{1}{4}\mathrm{e}^4$$

*(2 BE)*

Für $0 < x < \mathrm{e}^2$ ist $f(x) > 0$, und da $G_f$ rechtsgekrümmt ist, verläuft er unterhalb der Tangente $t$. Die Fläche liegt also ganz im Dreieck. Ihr Inhalt ist genau die Hälfte des Dreiecksinhalts. *(1 BE)*

**Ergebnis f):** Dreieck $A_D = \frac{1}{2}\mathrm{e}^4$, Fläche unter $G_f$ und Restfläche jeweils $A = \frac{1}{4}\mathrm{e}^4$

**g)** $w(0) = 18 + 144 = 162$ *(1 BE)*

Langfristig nähert sich die Temperatur des Werkstücks der Temperatur der Werkhalle an: $w(t) \to 18$ für $t \to \infty$. *(1 BE)*

**Ergebnis g):** Anfangstemperatur $162$ Grad Celsius, Temperatur der Werkhalle $18$ Grad Celsius

**h)** Ansatz $18 + 144 \cdot \mathrm{e}^{-0{,}06t} = 50$, also $\mathrm{e}^{-0{,}06t} = \frac{32}{144} = \frac{2}{9}$ *(1 BE)*

$t = -\frac{50}{3} \cdot \ln\left(\frac{2}{9}\right) \approx 25$ *(1 BE)*

**Ergebnis h):** nach $t = \frac{50}{3} \cdot \ln\left(\frac{9}{2}\right) \approx 25$ Minuten

**i)** Ansatz für den durchschnittlichen Funktionswert: *(1 BE)*

$$\frac{1}{10} \cdot \int_0^{10} \left(18 + 144 \cdot \mathrm{e}^{-0{,}06t}\right)\,\mathrm{d}t = \frac{1}{10} \cdot \left[18t - 2400 \cdot \mathrm{e}^{-0{,}06t}\right]_0^{10}$$

Stammfunktion. *(2 BE)*

$$\frac{1}{10} \cdot \left(180 - 2400 \cdot \mathrm{e}^{-0{,}6} + 2400\right) = 258 - 240 \cdot \mathrm{e}^{-0{,}6} \approx 126{,}3$$

*(1 BE)*

**Ergebnis i):** Die durchschnittliche Temperatur beträgt $m = 258 - 240\mathrm{e}^{-0{,}6} \approx 126{,}3$ Grad Celsius.

**j)** $w'(t) = 144 \cdot (-0{,}06) \cdot \mathrm{e}^{-0{,}06t} = -0{,}06 \cdot 144 \cdot \mathrm{e}^{-0{,}06t}$ *(1 BE)*

Wegen $144 \cdot \mathrm{e}^{-0{,}06t} = w(t) - 18$ folgt die Behauptung. *(1 BE)*

Deutung: Die Temperatur sinkt zu jedem Zeitpunkt umso schneller, je größer der Unterschied zur Temperatur der Werkhalle ist. *(1 BE)*

**Ergebnis j):** Die Abkühlungsrate ist proportional zum Temperaturunterschied zwischen Werkstück und Werkhalle.

## Auswertung

Anforderungsbereiche: I Wiedergeben, II Zusammenhänge herstellen, III Verallgemeinern und Reflektieren. Zuordnung nach eigener Einschätzung.

| Aufgabe | BE | überwiegender Anforderungsbereich |
|---|---:|---|
| A1 | 5 | I und II |
| A2 | 5 | I und II |
| A3 (Wahl) | 5 | II und III |
| A4 (Wahl) | 5 | II und III |
| B1 a bis f | 19 | I und II, f auch III |
| B1 g bis j | 11 | II |
| **Summe** | **50** | |

Notenpunkte nach den prozentualen Grenzen des KMS vom 23.07.2024, umgerechnet auf 50 BE und auf ganze BE aufgerundet:

| BE mindestens | 48 | 45 | 43 | 40 | 38 | 35 | 33 | 30 | 28 | 25 | 23 | 20 | 17 | 14 | 10 |
|------------------|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Notenpunkte | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
