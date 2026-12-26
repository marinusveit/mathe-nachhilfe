# Erwartungshorizont zu Probeprüfung 1

> Zu [Probeprüfung 1](probepruefung_1.md). Die Bewertungseinheiten stehen am jeweiligen Teilschritt. Andere richtige Lösungswege werden gleichwertig bewertet. Folgefehler kosten nur einmal Punkte, solange die weitere Rechnung stimmig ist und nicht einfacher wird.

## Prüfungsteil A, Aufgabengruppe 1 (Pflichtteil)

### Aufgabe A1: Logarithmusfunktion (5 BE, ohne Hilfsmittel)

**a)** Das Argument des Logarithmus muss positiv sein: $2x - 3 > 0$, also $x > \frac{3}{2}$. *(1 BE)*

$f(x) = 0$ gilt genau dann, wenn $2x - 3 = 1$, also $x = 2$. *(1 BE)*

**Ergebnis a):** $D = ]\frac{3}{2};\infty[$, Nullstelle $x = 2$

**b)** Kettenregel: $f'(x) = \frac{2}{2x - 3}$ *(1 BE)*

Steigung im Punkt $(2 \mid 0)$: $f'(2) = \frac{2}{1} = 2$ *(1 BE)*

Tangente: $y = 2 \cdot (x - 2) + 0 = 2x - 4$ *(1 BE)*

**Ergebnis b):** $y = 2x - 4$

### Aufgabe A2: Parabelschar (5 BE, ohne Hilfsmittel)

**a)** $f_k(x) = x \cdot (x - k)$ *(1 BE)*

**Ergebnis a):** $x_1 = 0$, $x_2 = k$

**b)** Zwischen den Nullstellen verläuft der Graph unterhalb der $x$-Achse. Der Flächeninhalt ist daher der Betrag des Integrals von $0$ bis $k$. *(1 BE)*

$$\int_0^k (x^2 - kx)\,\mathrm{d}x = \left[\frac{1}{3}x^3 - \frac{k}{2}x^2\right]_0^k = \frac{k^3}{3} - \frac{k^3}{2} = -\frac{k^3}{6}$$

Stammfunktion und Einsetzen der Grenzen. *(2 BE)*

Aus $\frac{k^3}{6} = 36$ folgt $k^3 = 216$, also $k = 6$. *(1 BE)*

**Ergebnis b):** $k = 6$

## Prüfungsteil A, Aufgabengruppe 2 (Wahlteil)

### Aufgabe A3: Symmetrie und Integral (5 BE, ohne Hilfsmittel)

**a)** Wegen der Punktsymmetrie heben sich die Flächenbilanzen links und rechts vom Ursprung auf. *(2 BE)*

**Ergebnis a):** $\int_{-3}^{3} f(x)\,\mathrm{d}x = 0$, $\int_{-3}^{0} f(x)\,\mathrm{d}x = -4$

**b)** Zu zeigen ist $J(-x) = J(x)$ für alle $x \in \mathbb{R}$. *(1 BE)*

Nach Definition und durch Vertauschen der Grenzen gilt

$$J(-x) = \int_0^{-x} f(t)\,\mathrm{d}t = -\int_{-x}^{0} f(t)\,\mathrm{d}t$$

*(1 BE)*

Wegen der Punktsymmetrie von $f$ ist das Integral von $-x$ bis $0$ das Negative des Integrals von $0$ bis $x$. Also ist $J(-x) = J(x)$. *(1 BE)*

**Ergebnis b):** Die Aussage ist wahr.

### Aufgabe A4: Rotationskörper teilen (5 BE, ohne Hilfsmittel)

**a)** Ansatz mit $\left(\sqrt{4 - x}\right)^2 = 4 - x$ *(1 BE)*

$$V = \pi \cdot \int_0^4 (4 - x)\,\mathrm{d}x = \pi \cdot \left[4x - \frac{1}{2}x^2\right]_0^4 = \pi \cdot (16 - 8) = 8\pi$$

*(1 BE)*

**Ergebnis a):** $V = 8\pi$

**b)** Der linke Teilkörper hat das halbe Volumen: $\pi \cdot \left(4c - \frac{1}{2}c^2\right) = 4\pi$ *(1 BE)*

Umformen zu $c^2 - 8c + 8 = 0$ mit den Lösungen

$$c_{1/2} = \frac{8 \pm \sqrt{64 - 32}}{2} = \frac{8 \pm 4\sqrt{2}}{2} = 4 \pm 2\sqrt{2}$$

*(1 BE)*

Wegen $0 < c < 4$ kommt nur die kleinere Lösung infrage. *(1 BE)*

**Ergebnis b):** $c = 4 - 2\sqrt{2}$

## Prüfungsteil B

### Aufgabe B1: Zufluss in ein Rückhaltebecken (30 BE, mit Hilfsmitteln)

**a)** Wegen $\mathrm{e}^{-0{,}5x} > 0$ ist nur $x + 1 = 0$ möglich, also $x = -1$. *(1 BE)*

Für $x \to -\infty$ strebt $x + 1$ gegen $-\infty$ und $\mathrm{e}^{-0{,}5x}$ gegen $\infty$, also $f(x) \to -\infty$. *(1 BE)*

Für $x \to \infty$ fällt die e-Funktion schneller, als der lineare Faktor wächst, also $f(x) \to 0$. *(1 BE)*

**Ergebnis a):** $x = -1$, $f(x) \to -\infty$ für $x \to -\infty$, $\lim_{x \to \infty} f(x) = 0$

**b)** Produkt- und Kettenregel: *(2 BE)*

$$f'(x) = 4 \cdot \mathrm{e}^{-0{,}5x} + 4 \cdot (x + 1) \cdot (-0{,}5) \cdot \mathrm{e}^{-0{,}5x} = (2 - 2x) \cdot \mathrm{e}^{-0{,}5x}$$

$f'(x) = 0$ gilt nur für $x = 1$. *(1 BE)*

$f'$ wechselt dort das Vorzeichen von plus nach minus, also liegt genau ein Extrempunkt vor, und er ist ein Hochpunkt. *(1 BE)*

$f(1) = 4 \cdot 2 \cdot \mathrm{e}^{-0{,}5} = 8\mathrm{e}^{-0{,}5} \approx 4{,}85$ *(1 BE)*

**Ergebnis b):** Hochpunkt $H(1 \mid 8\mathrm{e}^{-0{,}5})$

**c)** Ableiten mit Produkt- und Kettenregel: *(2 BE)*

$$F'(x) = -8 \cdot \mathrm{e}^{-0{,}5x} - (8x + 24) \cdot (-0{,}5) \cdot \mathrm{e}^{-0{,}5x} = (4x + 4) \cdot \mathrm{e}^{-0{,}5x} = 4 \cdot (x + 1) \cdot \mathrm{e}^{-0{,}5x}$$

Das ist $f(x)$. Das Flächenstück liegt zwischen der Nullstelle $-1$ und der $y$-Achse oberhalb der $x$-Achse. *(1 BE)*

$$\int_{-1}^0 f(x)\,\mathrm{d}x = F(0) - F(-1) = -24 + 16\mathrm{e}^{0{,}5} \approx 2{,}38$$

*(1 BE)*

**Ergebnis c):** $A = 16\mathrm{e}^{0{,}5} - 24 \approx 2{,}38$

**d)** Für $b > -1$ gilt

$$\int_{-1}^b f(x)\,\mathrm{d}x = F(b) - F(-1) = -(8b + 24) \cdot \mathrm{e}^{-0{,}5b} + 16\mathrm{e}^{0{,}5}$$

*(1 BE)*

Für $b \to \infty$ strebt $(8b + 24) \cdot \mathrm{e}^{-0{,}5b}$ gegen $0$, weil die e-Funktion überwiegt. *(1 BE)*

Der Inhalt ist also endlich. *(1 BE)*

**Ergebnis d):** Der Inhalt ist endlich und beträgt $A = 16\mathrm{e}^{0{,}5} \approx 26{,}4$

**e)** Produkt- und Kettenregel: *(1 BE)*

$$f''(x) = -2 \cdot \mathrm{e}^{-0{,}5x} + (2 - 2x) \cdot (-0{,}5) \cdot \mathrm{e}^{-0{,}5x} = (x - 3) \cdot \mathrm{e}^{-0{,}5x}$$

Wegen $\mathrm{e}^{-0{,}5x} > 0$ hat $f''$ nur die Nullstelle $3$ und wechselt dort das Vorzeichen von minus nach plus. Also liegt ein Wendepunkt vor. *(1 BE)*

**Ergebnis e):** Wendestelle $x_W = 3$

**f)** Der $y$-Achsenabschnitt gibt die Zuflussrate zu Beobachtungsbeginn an. *(1 BE)*

Der Hochpunkt gibt an, dass die Zuflussrate nach einer Stunde am größten ist. *(1 BE)*

**Ergebnis f):** Zu Beginn fließen $f(0) = 4$ Kubikmeter pro Stunde zu. Nach $x = 1$ Stunde ist die Zuflussrate mit $f(1) \approx 4{,}85$ Kubikmetern pro Stunde am größten.

**g)** Man sucht in der Abbildung den Schnittpunkt von $G_f$ mit der Geraden $y = 1$. *(1 BE)*

Er liegt ungefähr an der Stelle $7$, danach verläuft $G_f$ unterhalb dieser Geraden. *(1 BE)*

**Ergebnis g):** Ab etwa $x \approx 7$ Stunden nach Beobachtungsbeginn ist die Zuflussrate kleiner als ein Kubikmeter pro Stunde.

**h)** Die zugeflossene Wassermenge ist das Integral der Zuflussrate: *(1 BE)*

$$\int_0^6 f(x)\,\mathrm{d}x = F(6) - F(0) = -72\mathrm{e}^{-3} + 24 \approx 20{,}4$$

*(2 BE)*

**Ergebnis h):** In den ersten sechs Stunden fließen $V = 24 - 72\mathrm{e}^{-3} \approx 20{,}4$ Kubikmeter zu.

**i)** Es gilt $g(5) = 24\mathrm{e}^{-2{,}5} - 2 \approx -0{,}030$ und $g'(5) = f'(5) = -8\mathrm{e}^{-2{,}5} \approx -0{,}657$. *(2 BE)*

$$x_1 = 5 - \frac{g(5)}{g'(5)} = 5 + \frac{24\mathrm{e}^{-2{,}5} - 2}{8\mathrm{e}^{-2{,}5}} \approx 4{,}95$$

*(1 BE)*

**Ergebnis i):** $x_1 \approx 4{,}95$, also knapp fünf Stunden nach Beobachtungsbeginn

**j)** Ableiten: $f_a'(x) = 4 \cdot \mathrm{e}^{-0{,}5x} - 2 \cdot (x + a) \cdot \mathrm{e}^{-0{,}5x} = (4 - 2x - 2a) \cdot \mathrm{e}^{-0{,}5x}$ *(1 BE)*

$f_a'(x) = 0$ liefert $x = 2 - a$, also $a = 2 - x$. *(1 BE)*

Einsetzen in $f_a(x)$: $y = 4 \cdot (x + 2 - x) \cdot \mathrm{e}^{-0{,}5x} = 8\mathrm{e}^{-0{,}5x}$ *(1 BE)*

**Ergebnis j):** $y = 8\mathrm{e}^{-0{,}5x}$

## Auswertung

Anforderungsbereiche: I Wiedergeben, II Zusammenhänge herstellen, III Verallgemeinern und Reflektieren. Zuordnung nach eigener Einschätzung.

| Aufgabe | BE | überwiegender Anforderungsbereich |
|---|---:|---|
| A1 | 5 | I |
| A2 | 5 | II |
| A3 (Wahl) | 5 | II und III |
| A4 (Wahl) | 5 | II und III |
| B1 a bis e | 17 | I und II |
| B1 f bis j | 13 | II und III |
| **Summe** | **50** | |

Notenpunkte nach den prozentualen Grenzen des KMS vom 23.07.2024, umgerechnet auf 50 BE und auf ganze BE aufgerundet:

| BE mindestens | 48 | 45 | 43 | 40 | 38 | 35 | 33 | 30 | 28 | 25 | 23 | 20 | 17 | 14 | 10 |
|------------------|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Notenpunkte | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
