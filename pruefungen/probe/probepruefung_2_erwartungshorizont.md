# Erwartungshorizont zu Probeprüfung 2

> Zu [Probeprüfung 2](probepruefung_2.md). Die Bewertungseinheiten stehen am jeweiligen Teilschritt. Andere richtige Lösungswege werden gleichwertig bewertet. Folgefehler kosten nur einmal Punkte, solange die weitere Rechnung stimmig ist und nicht einfacher wird.

## Prüfungsteil A, Aufgabengruppe 1 (Pflichtteil)

### Aufgabe A1: Definitionslücken (5 BE, ohne Hilfsmittel)

**a)** Der Nenner $x^2 - 2x = x \cdot (x - 2)$ hat die Nullstellen $0$ und $2$. *(1 BE)*

$$f(x) = \frac{(x - 2) \cdot (x + 2)}{x \cdot (x - 2)} = \frac{x + 2}{x} = 1 + \frac{2}{x}$$

*(1 BE)*

**Ergebnis a):** $D = \mathbb{R} \setminus \{0; 2\}$

**b)** Senkrechte Asymptote $x = 0$, denn $\frac{2}{x}$ ist in der Umgebung von $0$ unbeschränkt. *(1 BE)*

Waagrechte Asymptote $y = 1$, denn $\frac{2}{x} \to 0$ für $x \to \pm\infty$. *(1 BE)*

Für $x \to 2$ strebt $f(x) = 1 + \frac{2}{x}$ gegen den endlichen Wert $2$. Die Definitionslücke ist also hebbar, es gibt dort keine senkrechte Asymptote. *(1 BE)*

**Ergebnis b):** Asymptoten $x = 0$ und $y = 1$, Grenzwert an der Lücke $\lim_{x \to 2} f(x) = 2$

### Aufgabe A2: Sinusfunktion (5 BE, ohne Hilfsmittel)

**a)** $f(x) = 0$ ist gleichbedeutend mit $\sin(x) = -\frac{1}{2}$. *(1 BE)*

Wegen $\sin\left(\frac{\pi}{6}\right) = \frac{1}{2}$ liegen die Lösungen in $[0;2\pi]$ bei $\pi + \frac{\pi}{6}$ und $2\pi - \frac{\pi}{6}$. *(2 BE)*

**Ergebnis a):** $x_1 = \frac{7\pi}{6}$, $x_2 = \frac{11\pi}{6}$

**b)** Stammfunktion und Grenzen: *(2 BE)*

$$\int_0^{\pi} (2\sin(x) + 1)\,\mathrm{d}x = \left[-2\cos(x) + x\right]_0^{\pi} = (2 + \pi) - (-2 + 0) = 4 + \pi$$

**Ergebnis b):** $\int_0^{\pi} f(x)\,\mathrm{d}x = 4 + \pi$

## Prüfungsteil A, Aufgabengruppe 2 (Wahlteil)

### Aufgabe A3: Tangenten an Funktion und Umkehrfunktion (5 BE, ohne Hilfsmittel)

**a)** Der Graph von $g$ entsteht aus dem Graphen von $f$ durch Spiegelung an der Geraden $y = x$. Aus dem Punkt $(1 \mid 3)$ wird $(3 \mid 1)$. *(1 BE)*

Die Steigung geht dabei in den Kehrwert über: $\frac{1}{f'(1)} = 2$ *(1 BE)*

**Ergebnis a):** $g(3) = 1$, $g'(3) = 2$

**b)** Tangente an den Graphen von $f$: $y = \frac{1}{2} \cdot (x - 1) + 3 = \frac{1}{2}x + \frac{5}{2}$

Tangente an den Graphen von $g$: $y = 2 \cdot (x - 3) + 1 = 2x - 5$ *(1 BE)*

Gleichsetzen: $\frac{1}{2}x + \frac{5}{2} = 2x - 5$ liefert $\frac{3}{2}x = \frac{15}{2}$, also $x = 5$. *(1 BE)*

Mit $y = 2 \cdot 5 - 5 = 5$ stimmen beide Koordinaten überein, der Punkt liegt also auf der Geraden $y = x$. *(1 BE)*

**Ergebnis b):** $S(5 \mid 5)$

### Aufgabe A4: Extrempunkte einer Schar (5 BE, ohne Hilfsmittel)

**a)** $f_a'(x) = 3x^2 - 3a^2$ und $f_a'(a) = 0$; außerdem $f_a''(x) = 6x$ und $f_a''(a) = 6a > 0$ wegen $a > 0$. Also liegt ein Tiefpunkt vor. *(1 BE)*

$f_a(a) = a^3 - 3a^3 = -2a^3$ *(1 BE)*

**Ergebnis a):** Der Tiefpunkt ist nachgewiesen: $T_a(a \mid -2a^3)$

**b)** Der Graph ist punktsymmetrisch zum Ursprung, also ist $(-a \mid 2a^3)$ der Hochpunkt. *(1 BE)*

Steigung der Geraden: $\frac{-2a^3 - 2a^3}{a - (-a)} = \frac{-4a^3}{2a} = -2a^2$ *(1 BE)*

Aus $-2a^2 = -8$ folgt $a^2 = 4$, wegen $a > 0$ also $a = 2$. *(1 BE)*

**Ergebnis b):** $a = 2$

## Prüfungsteil B

### Aufgabe B1: Wurzelfunktion und Pegelstand (30 BE, mit Hilfsmitteln)

**a)** Der Radikand darf nicht negativ sein: $8 - x^2 \geq 0$, also $-2\sqrt{2} \leq x \leq 2\sqrt{2}$. *(1 BE)*

$f(x) = 0$ gilt für $x = 0$ oder $8 - x^2 = 0$. *(2 BE)*

$D$ ist symmetrisch bezüglich $0$, und es gilt $f(-x) = -x \cdot \sqrt{8 - (-x)^2} = -x \cdot \sqrt{8 - x^2} = -f(x)$, also ist $G_f$ punktsymmetrisch zum Ursprung. *(1 BE)*

**Ergebnis a):** $D = [-2\sqrt{2};2\sqrt{2}]$, Nullstellen $x_1 = 0$, $x_{2/3} = \pm 2\sqrt{2}$

**b)** Produkt- und Kettenregel: *(1 BE)*

$$f'(x) = \sqrt{8 - x^2} + x \cdot \frac{-2x}{2\sqrt{8 - x^2}} = \sqrt{8 - x^2} - \frac{x^2}{\sqrt{8 - x^2}}$$

Zusammenfassen auf einen Nenner: *(1 BE)*

$$f'(x) = \frac{8 - x^2 - x^2}{\sqrt{8 - x^2}} = \frac{8 - 2x^2}{\sqrt{8 - x^2}}$$

$f'(x) = 0$ liefert $8 - 2x^2 = 0$, also $x = -2$ oder $x = 2$. *(1 BE)*

Der Nenner ist positiv, das Vorzeichen von $f'$ ist also das von $8 - 2x^2$: negativ für $-2\sqrt{2} < x < -2$, positiv für $-2 < x < 2$, negativ für $2 < x < 2\sqrt{2}$. *(1 BE)*

$f(2) = 2 \cdot \sqrt{4} = 4$ und $f(-2) = -4$ *(1 BE)*

Damit ist die Art der beiden Punkte bestimmt. *(1 BE)*

**Ergebnis b):** Hochpunkt $H(2 \mid 4)$, Tiefpunkt $T(-2 \mid -4)$

**c)** Für $x \to 2\sqrt{2}$ strebt der Zähler von $f'(x)$ gegen $-8$ und der Nenner gegen $0^+$, also $f'(x) \to -\infty$. *(1 BE)*

Der Graph wird bei Annäherung an seinen rechten Randpunkt beliebig steil, er mündet dort mit senkrechter Tangente in die $x$-Achse. *(1 BE)*

**Ergebnis c):** $f'(x) \to -\infty$ für $x \to 2\sqrt{2}$, senkrechte Tangente im Randpunkt

**d)** Kettenregel: *(2 BE)*

$$F'(x) = -\frac{1}{3} \cdot \frac{3}{2} \cdot \left(8 - x^2\right)^{\frac{1}{2}} \cdot (-2x) = x \cdot \sqrt{8 - x^2}$$

Integrationsgrenzen sind die Nullstellen $0$ und $2\sqrt{2}$. *(1 BE)*

Mit $F(2\sqrt{2}) = 0$ (stetige Fortsetzung am Rand) ergibt sich

$$A = 0 - F(0) = \frac{1}{3} \cdot 8^{\frac{3}{2}} = \frac{16\sqrt{2}}{3} \approx 7{,}54$$

*(1 BE)*

**Ergebnis d):** $A = \frac{16}{3}\sqrt{2} \approx 7{,}54$

**e)** $(f(x))^2 = x^2 \cdot (8 - x^2) = 8x^2 - x^4$ *(1 BE)*

$$V = \pi \cdot \int_0^{2\sqrt{2}} (8x^2 - x^4)\,\mathrm{d}x = \pi \cdot \left[\frac{8}{3}x^3 - \frac{1}{5}x^5\right]_0^{2\sqrt{2}} = \frac{256\sqrt{2}}{15}\pi \approx 75{,}8$$

*(2 BE)*

**Ergebnis e):** $V = \frac{256\sqrt{2}}{15}\pi \approx 75{,}8$

**f)** Die Funktionswerte an den Rändern von $D$ sind null, also sind $4$ und $-4$ der größte und der kleinste Funktionswert von $f$. *(1 BE)*

Die Verschiebung in $x$-Richtung ändert die Wertemenge nicht. Der Faktor $-\frac{1}{2}$ macht aus $[-4;4]$ die Menge $[-2;2]$, die Addition von $3$ verschiebt sie um $3$ nach oben. *(1 BE)*

Wegen des negativen Faktors wird aus dem tiefsten Punkt $T(-2 \mid -4)$ von $G_f$ der höchste Punkt des Graphen von $h$. *(1 BE)*

Koordinaten: $x = -2 + 1 = -1$ und $y = -\frac{1}{2} \cdot (-4) + 3 = 5$ *(1 BE)*

**Ergebnis f):** Wertemengen $W_f = [-4;4]$ und $W_h = [1;5]$, höchster Punkt $(-1 \mid 5)$

**g)** Die Periode ist $\frac{2\pi}{\pi / 6} = 12$. *(1 BE)*

Der Sinus nimmt Werte von $-1$ bis $1$ an, der Wasserstand liegt also zwischen $4 - 1{,}5$ und $4 + 1{,}5$. *(1 BE)*

**Ergebnis g):** Zeitspanne $12$ Stunden, höchster Wasserstand $5{,}5$ Meter, niedrigster Wasserstand $2{,}5$ Meter

**h)** Ansatz für den durchschnittlichen Funktionswert: *(1 BE)*

$$\frac{1}{6} \cdot \int_0^6 \left(1{,}5 \cdot \sin\left(\frac{\pi}{6}t\right) + 4\right)\,\mathrm{d}t = \frac{1}{6} \cdot \left[-\frac{9}{\pi} \cdot \cos\left(\frac{\pi}{6}t\right) + 4t\right]_0^6 = \frac{1}{6} \cdot \left(\frac{18}{\pi} + 24\right) = \frac{3}{\pi} + 4 \approx 4{,}95$$

*(2 BE)*

**Ergebnis h):** Der durchschnittliche Wasserstand beträgt $m = \frac{3}{\pi} + 4 \approx 4{,}95$ Meter.

**i)** Mittelwert $\frac{6 + 2}{2} = 4$ und Amplitude $\frac{6 - 2}{2} = 2$ *(1 BE)*

Faktor im Argument: $\frac{2\pi}{10} = \frac{\pi}{5}$ *(1 BE)*

Jede Verschiebung in $t$-Richtung und jede gleichwertige Kosinusfunktion ist ebenfalls richtig.

**Ergebnis i):** Zum Beispiel $q(t) = 2 \cdot \sin\left(\frac{\pi}{5}t\right) + 4$

## Auswertung

Anforderungsbereiche: I Wiedergeben, II Zusammenhänge herstellen, III Verallgemeinern und Reflektieren. Zuordnung nach eigener Einschätzung.

| Aufgabe | BE | überwiegender Anforderungsbereich |
|---|---:|---|
| A1 | 5 | I und II |
| A2 | 5 | I und II |
| A3 (Wahl) | 5 | II und III |
| A4 (Wahl) | 5 | II und III |
| B1 a bis f | 23 | I und II, f auch III |
| B1 g bis i | 7 | II |
| **Summe** | **50** | |

Notenpunkte nach den prozentualen Grenzen des KMS vom 23.07.2024, umgerechnet auf 50 BE und auf ganze BE aufgerundet:

| BE mindestens | 48 | 45 | 43 | 40 | 38 | 35 | 33 | 30 | 28 | 25 | 23 | 20 | 17 | 14 | 10 |
|------------------|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Notenpunkte | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
