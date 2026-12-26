# Lösungen zu Rezept 14: Rotationsvolumen

> Lösungen zum [Übungssatz 14](../14_rotationsvolumen.md). Verfahren: [Rezept 14: Rotationsvolumen](../../rezepte/14_rotationsvolumen.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Rotation um die x-Achse (5 BE, ohne Hilfsmittel)

**a)** Quadrieren: $(f(x))^2 = 2x + 1$.

$$V = \pi \cdot \int_0^4 (2x + 1)\,\mathrm{d}x = \pi \cdot \left[x^2 + x\right]_0^4 = \pi \cdot (16 + 4) = 20\pi$$

**Ergebnis a):** $V = 20\pi$

**b)** Quadrieren: $(g(x))^2 = (1 - x)^2 = 1 - 2x + x^2$.

$$V = \pi \cdot \int_0^4 (1 - 2x + x^2)\,\mathrm{d}x = \pi \cdot \left[x - x^2 + \frac{1}{3}x^3\right]_0^4 = \pi \cdot \left(4 - 16 + \frac{64}{3}\right) = \frac{28}{3}\pi$$

Der Vorzeichenwechsel von $g$ bei $1$ stört nicht, denn durch das Quadrieren ist der Integrand nirgends negativ. Aufteilen ist nicht nötig.

**Ergebnis b):** $V = \frac{28}{3}\pi$

**c)** Der Graph ist eine Strecke von $(0 \mid 1)$ bis $(4 \mid -3)$, die die $x$-Achse bei $1$ schneidet. Links davon entsteht ein Kegel mit dem Radius $1$ und der Höhe $1$, rechts davon ein Kegel mit dem Radius $3$ und der Höhe $3$.

Kontrolle mit der Kegelformel: $\frac{1}{3}\pi \cdot 1^2 \cdot 1 + \frac{1}{3}\pi \cdot 3^2 \cdot 3 = \frac{28}{3}\pi$.

**Ergebnis c):** Der Körper besteht aus zwei unterschiedlich großen Kegeln mit gemeinsamer Achse, die sich an ihren Spitzen berühren.

**Typischer Fehler:** In b) wird $(1 - x)^2$ als $1 - x^2$ oder $1 + x^2$ ausmultipliziert, der gemischte Term $-2x$ fehlt. Mit den beiden Kegeln aus c) lässt sich das Ergebnis kontrollieren.

### Aufgabe 2: Exponentialfunktion und Hyperbel (4 BE, ohne Hilfsmittel)

**a)** Quadrieren verdoppelt den Exponenten: $\left(\mathrm{e}^{\frac{1}{2}x}\right)^2 = \mathrm{e}^x$.

$$V = \pi \cdot \int_0^{\ln(5)} \mathrm{e}^x\,\mathrm{d}x = \pi \cdot \left[\mathrm{e}^x\right]_0^{\ln(5)} = \pi \cdot (5 - 1) = 4\pi$$

**Ergebnis a):** $V = 4\pi$

**b)** Quadrieren: $\left(\frac{3}{x}\right)^2 = \frac{9}{x^2}$. Eine Stammfunktion davon ist $-\frac{9}{x}$.

$$V = \pi \cdot \int_1^3 \frac{9}{x^2}\,\mathrm{d}x = \pi \cdot \left[-\frac{9}{x}\right]_1^3 = \pi \cdot (-3 + 9) = 6\pi$$

**Ergebnis b):** $V = 6\pi$

**Typischer Fehler:** In a) wird $\left(\mathrm{e}^{\frac{1}{2}x}\right)^2$ zu $\mathrm{e}^{\frac{1}{4}x^2}$, weil der Exponent quadriert statt verdoppelt wird. In b) wird der Logarithmus als Stammfunktion verwendet, der gehört aber zu $\frac{1}{x}$ und nicht zu $\frac{1}{x^2}$.

### Aufgabe 3: Rotation um die y-Achse (5 BE, ohne Hilfsmittel)

**a)** Quadrieren von $y = \sqrt{x - 1}$ ergibt $y^2 = x - 1$, also $x = y^2 + 1$.

$f$ ist streng monoton steigend und stetig mit $f(1) = 0$ und $f(2) = 1$. Also nimmt $f$ genau die Werte zwischen $0$ und $1$ an, die Ränder eingeschlossen.

**Ergebnis a):** $x = y^2 + 1$, $W = [0;1]$

**b)** In der Höhe $y$ reicht das Flächenstück von der $y$-Achse bis zum Graphen, der Radius der Kreisscheibe ist also $y^2 + 1$. Die Höhe $y$ läuft von $0$ bis $1$.

$$V = \pi \cdot \int_0^1 (y^2 + 1)^2\,\mathrm{d}y = \pi \cdot \int_0^1 (y^4 + 2y^2 + 1)\,\mathrm{d}y = \pi \cdot \left[\frac{1}{5}y^5 + \frac{2}{3}y^3 + y\right]_0^1$$

$$V = \pi \cdot \left(\frac{1}{5} + \frac{2}{3} + 1\right) = \pi \cdot \frac{3 + 10 + 15}{15} = \frac{28}{15}\pi$$

**Ergebnis b):** $V = \frac{28}{15}\pi$

**Typischer Fehler:** Es wird mit den $x$-Grenzen $1$ und $2$ integriert. Bei Rotation um die $y$-Achse werden die Scheiben entlang der $y$-Achse gestapelt, deshalb gehören $y$-Werte an das Integral.

### Aufgabe 4: Körper mit Bohrung (5 BE, ohne Hilfsmittel)

**a)** $4 - x^2 = 3$ führt auf $x^2 = 1$, also $x = -1$ oder $x = 1$.

**Ergebnis a):** $x_1 = -1$, $x_2 = 1$

**b)** Zwischen den Schnittstellen liegt der Graph von $f$ oberhalb der Geraden, denn $f(0) = 4 > 3$. Außenradius ist $4 - x^2$, Innenradius ist $3$. Die Quadrate werden einzeln gebildet:

$$(4 - x^2)^2 - 3^2 = 16 - 8x^2 + x^4 - 9 = 7 - 8x^2 + x^4$$

$$V = \pi \cdot \int_{-1}^1 (7 - 8x^2 + x^4)\,\mathrm{d}x = \pi \cdot \left[7x - \frac{8}{3}x^3 + \frac{1}{5}x^5\right]_{-1}^1$$

Obere Grenze: $7 - \frac{8}{3} + \frac{1}{5} = \frac{105 - 40 + 3}{15} = \frac{68}{15}$. Die untere Grenze liefert wegen der ungeraden Exponenten den Wert $-\frac{68}{15}$.

$$V = \pi \cdot \left(\frac{68}{15} + \frac{68}{15}\right) = \frac{136}{15}\pi$$

**Ergebnis b):** $V = \frac{136}{15}\pi$

**Typischer Fehler:** Es wird $(f(x) - 3)^2$ integriert. Das wäre der Körper, der entsteht, wenn das Flächenstück um die Gerade $y = 3$ rotiert, also ohne Bohrung. Bei Hohlkörpern gilt: außen zum Quadrat minus innen zum Quadrat.

## Stufe 2: Abiturniveau

### Aufgabe 5: Blumenvase (10 BE, mit Hilfsmitteln)

**a)** $f'(x) = 0{,}04x - 0{,}4$. Die Bedingung $f'(x) = 0$ liefert $x = 10$. Der Graph ist eine nach oben geöffnete Parabel, also liegt dort das Minimum.

$f(10) = 2 - 4 + 5 = 3$. Der Durchmesser ist doppelt so groß wie der Radius: $2 \cdot 3 = 6$.

**Ergebnis a):** In $10\,\mathrm{cm}$ Höhe ist die Vase am engsten, der Innendurchmesser beträgt dort $6\,\mathrm{cm}$.

**b)** Quadrieren des dreigliedrigen Terms:

$$\left(0{,}02x^2 - 0{,}4x + 5\right)^2 = 0{,}0004x^4 - 0{,}016x^3 + 0{,}36x^2 - 4x + 25$$

Der Koeffizient von $x^2$ setzt sich aus $(-0{,}4)^2 = 0{,}16$ und $2 \cdot 0{,}02 \cdot 5 = 0{,}2$ zusammen.

$$V = \pi \cdot \int_0^{20} \left(0{,}0004x^4 - 0{,}016x^3 + 0{,}36x^2 - 4x + 25\right)\,\mathrm{d}x$$

$$V = \pi \cdot \left[0{,}00008x^5 - 0{,}004x^4 + 0{,}12x^3 - 2x^2 + 25x\right]_0^{20} = \pi \cdot (256 - 640 + 960 - 800 + 500) = 276\pi \approx 867$$

**Ergebnis b):** Der Innenraum hat das Volumen $V = 276\pi \approx 867$ Kubikzentimeter.

**c)** Der Graph von $f$ ist eine Parabel mit dem Scheitel an der Stelle $10$, also symmetrisch zur Geraden $x = 10$. Der untere und der obere Teil des Innenraums sind daher gleich geformt und haben dasselbe Volumen.

**Ergebnis c):** Der Innenraum ist symmetrisch zur Ebene in halber Höhe, also fasst die untere Hälfte genauso viel wie die obere.

**d)** Außenradius $f(x) + 0{,}4$, Innenradius $f(x)$. Die Differenz der Quadrate ist

$$(f(x) + 0{,}4)^2 - (f(x))^2 = 0{,}8 \cdot f(x) + 0{,}16 = 0{,}016x^2 - 0{,}32x + 4{,}16$$

$$V_W = \pi \cdot \int_0^{20} \left(0{,}016x^2 - 0{,}32x + 4{,}16\right)\,\mathrm{d}x = \pi \cdot \left[\frac{0{,}016}{3}x^3 - 0{,}16x^2 + 4{,}16x\right]_0^{20}$$

$$V_W = \pi \cdot \left(\frac{128}{3} - 64 + 83{,}2\right) = \frac{928}{15}\pi \approx 194$$

**Ergebnis d):** Die Wand besteht aus $V_W = \frac{928}{15}\pi \approx 194$ Kubikzentimetern Material.

**Typischer Fehler:** In d) wird nur mit $0{,}4^2$ gerechnet, also $\pi \cdot \int_0^{20} 0{,}16\,\mathrm{d}x$. Das ergibt rund $10$ Kubikzentimeter und damit viel zu wenig für eine Vase dieser Größe. Das Quadrat der Differenz ist nicht die Differenz der Quadrate. In a) wird oft der Radius statt des Durchmessers angegeben.

### Aufgabe 6: Müslischale (8 BE, mit Hilfsmitteln)

**a)** Auflösen von $y = \frac{1}{8}x^2$ nach $x^2$ ergibt $x^2 = 8y$. Wegen $x \geq 0$ ist die Zuordnung umkehrbar. Der Radius der Kreisscheibe in der Höhe $y$ ist $x$, sein Quadrat also $8y$. Die Flüssigkeit reicht von der Höhe $0$ bis zur Höhe $h$:

$$V(h) = \pi \cdot \int_0^h 8y\,\mathrm{d}y = \pi \cdot \left[4y^2\right]_0^h = 4\pi \cdot h^2$$

Wegen $f(8) = 8$ ist die Schale $8\,\mathrm{cm}$ hoch, der Term gilt also für $0 \leq h \leq 8$.

**Ergebnis a):** Die Integration der Kreisflächen vom Boden bis zur Füllhöhe liefert den angegebenen Term.

**b)** Ein halber Liter sind $500\,\mathrm{cm}^3$. Bedingung:

$$4\pi \cdot h^2 = 500$$

$$h^2 = \frac{125}{\pi}$$

Da $h$ positiv ist, folgt $h = \sqrt{\frac{125}{\pi}} \approx 6{,}3$. Der Wert ist kleiner als $8$, die Milch passt in die Schale.

**Ergebnis b):** Die Füllhöhe beträgt $h = \sqrt{\frac{125}{\pi}} \approx 6{,}3$ Zentimeter.

**c)** Fassungsvermögen: $V(8) = 4\pi \cdot 64 = 256\pi$. Bei halber Höhe: $V(4) = 4\pi \cdot 16 = 64\pi$. Das ist nur ein Viertel des Fassungsvermögens.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** Die Umrechnung von Litern in Kubikzentimeter fehlt oder ist falsch. Ein Liter sind $1000\,\mathrm{cm}^3$. In a) wird $f$ selbst quadriert und nach $x$ integriert, das beschreibt aber die Rotation um die $x$-Achse.

### Aufgabe 7: Eine Fläche, zwei Drehachsen (7 BE, ohne Hilfsmittel)

**a)** Produkt- und Kettenregel:

$$H'(x) = 1 \cdot \left((\ln(x))^2 - 2\ln(x) + 2\right) + x \cdot \left(2\ln(x) \cdot \frac{1}{x} - \frac{2}{x}\right)$$

$$H'(x) = (\ln(x))^2 - 2\ln(x) + 2 + 2\ln(x) - 2 = (\ln(x))^2$$

Also ist $H$ eine Stammfunktion von $h$.

Der Graph von $f$ schneidet die $x$-Achse bei $1$, das Flächenstück reicht also von $1$ bis $\mathrm{e}$.

$$V_x = \pi \cdot \int_1^{\mathrm{e}} (\ln(x))^2\,\mathrm{d}x = \pi \cdot \left(H(\mathrm{e}) - H(1)\right)$$

$H(\mathrm{e}) = \mathrm{e} \cdot (1 - 2 + 2) = \mathrm{e}$ und $H(1) = 1 \cdot (0 - 0 + 2) = 2$, also $V_x = \pi \cdot (\mathrm{e} - 2)$.

**Ergebnis a):** Die Ableitung der angegebenen Funktion ergibt den quadrierten Logarithmus. Das Volumen ist $V_x = \pi \cdot (\mathrm{e} - 2)$.

**b)** Auflösen von $y = \ln(x)$ nach $x$ ergibt $x = \mathrm{e}^y$. Die Höhe $y$ läuft von $\ln(1) = 0$ bis $\ln(\mathrm{e}) = 1$.

In der Höhe $y$ reicht das Flächenstück vom Graphen bis zur Geraden $x = \mathrm{e}$. Es entsteht ein Hohlkörper mit dem Außenradius $\mathrm{e}$ und dem Innenradius $\mathrm{e}^y$:

$$V_y = \pi \cdot \int_0^1 \left(\mathrm{e}^2 - \mathrm{e}^{2y}\right)\,\mathrm{d}y = \pi \cdot \left[\mathrm{e}^2 \cdot y - \frac{1}{2}\mathrm{e}^{2y}\right]_0^1$$

$$V_y = \pi \cdot \left(\mathrm{e}^2 - \frac{1}{2}\mathrm{e}^2 + \frac{1}{2}\right) = \frac{\pi}{2} \cdot (\mathrm{e}^2 + 1)$$

**Ergebnis b):** $V_y = \frac{\pi}{2} \cdot (\mathrm{e}^2 + 1)$

**Typischer Fehler:** In b) wird nur $\pi \cdot \int_0^1 \mathrm{e}^{2y}\,\mathrm{d}y$ berechnet. Das ist der Körper zwischen dem Graphen und der $y$-Achse, also gerade der Hohlraum. Eine Skizze des Flächenstücks zeigt, dass es an die Gerade $x = \mathrm{e}$ grenzt und nicht an die $y$-Achse.

### Aufgabe 8: Parameter aus dem Volumen (5 BE, ohne Hilfsmittel)

Nullstellen: $ax - x^2 = x \cdot (a - x) = 0$ hat die Lösungen $0$ und $a$. Wegen $a > 0$ sind das die Integrationsgrenzen.

Quadrieren: $(ax - x^2)^2 = a^2x^2 - 2ax^3 + x^4$.

$$V = \pi \cdot \int_0^a (a^2x^2 - 2ax^3 + x^4)\,\mathrm{d}x = \pi \cdot \left(\frac{a^2}{3} \cdot a^3 - \frac{a}{2} \cdot a^4 + \frac{1}{5}a^5\right)$$

Zusammenfassen: $\frac{1}{3} - \frac{1}{2} + \frac{1}{5} = \frac{10 - 15 + 6}{30} = \frac{1}{30}$, also $V = \frac{\pi}{30} \cdot a^5$.

Bedingung:

$$\frac{\pi}{30} \cdot a^5 = \frac{16}{15}\pi$$

Daraus folgt $a^5 = 32$, also $a = 2$.

**Ergebnis:** $a = 2$

**Typischer Fehler:** Beim Integrieren wird $a$ wie eine Variable behandelt und mit integriert. Der Parameter ist beim Integrieren nach $x$ ein fester Faktor. Erst durch das Einsetzen der Grenze $a$ entstehen höhere Potenzen von $a$.

## Stufe 3: Knifflig

### Aufgabe 9: Durchbohrte Kugel (7 BE, ohne Hilfsmittel)

**a)** Es gilt $(f(x))^2 = r^2 - x^2$. Dabei ist $r$ eine feste Zahl.

$$V = \pi \cdot \int_{-r}^r (r^2 - x^2)\,\mathrm{d}x = \pi \cdot \left(r^3 - \frac{1}{3}r^3 - \left(-r^3 + \frac{1}{3}r^3\right)\right) = \pi \cdot \left(2r^3 - \frac{2}{3}r^3\right) = \frac{4}{3}\pi r^3$$

**Ergebnis a):** Das Integral über die Kreisflächen liefert die bekannte Formel für das Kugelvolumen.

**b)** Der Restkörper endet dort, wo der Zylindermantel der Bohrung die Kugeloberfläche trifft, also an den Stellen $-h$ und $h$. Dort stimmt der Radius der Bohrung mit dem Radius der Kugelscheibe überein, und das ist $f(h) = \sqrt{r^2 - h^2}$.

Der Restkörper ist ein Hohlkörper mit dem Außenradius $\sqrt{r^2 - x^2}$ und dem konstanten Innenradius $\sqrt{r^2 - h^2}$. Differenz der Quadrate:

$$(r^2 - x^2) - (r^2 - h^2) = h^2 - x^2$$

$$V = \pi \cdot \int_{-h}^{h} (h^2 - x^2)\,\mathrm{d}x = \frac{4}{3}\pi h^3$$

Der letzte Schritt ist die Rechnung aus a) mit $h$ statt $r$.

**Ergebnis b):** Am Rand des Restkörpers trifft die Bohrung auf die Kugeloberfläche, daher stimmen dort die Radien überein. Das Volumen ist $V = \frac{4}{3}\pi h^3$.

**c)** Im Term aus b) kommt $r$ nicht vor, das Volumen hängt nur von $h$ ab. Für $h = 3$ ergibt sich in beiden Fällen $\frac{4}{3}\pi \cdot 27 = 36\pi$, also $36\pi\,\mathrm{cm}^3$.

**Ergebnis c):** Beide Restkörper haben dasselbe Volumen, weil es nur von ihrer Höhe abhängt.

**Typischer Fehler:** In b) wird vom Kugelvolumen nur der Zylinder der Höhe $2h$ abgezogen. Dabei bleiben die beiden Kugelkappen an den Enden der Bohrung stehen, die beim Bohren ebenfalls wegfallen.

### Aufgabe 10: Aussagen beurteilen (5 BE, ohne Hilfsmittel)

**a)** Aus dem Radius $f(x)$ wird der Radius $2 \cdot f(x)$. Beim Quadrieren entsteht $4 \cdot (f(x))^2$. Der Faktor $4$ lässt sich vor das Integral ziehen, das Volumen vervierfacht sich also. Da das ursprüngliche Volumen wegen $f(x) > 0$ positiv ist, ist das nicht dasselbe wie eine Verdopplung.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Zum Volumen des Hohlkörpers gehört der Integrand $(f(x))^2 - (g(x))^2$. Er wird mit $(f(x) - g(x))^2$ verglichen. Beide Terme enthalten den Faktor $f(x) - g(x)$:

- $(f(x))^2 - (g(x))^2$ ist das Produkt aus $f(x) - g(x)$ und $f(x) + g(x)$.
- $(f(x) - g(x))^2$ ist das Produkt aus $f(x) - g(x)$ und $f(x) - g(x)$.

Der gemeinsame Faktor $f(x) - g(x)$ ist nach Voraussetzung positiv. Wegen $g(x) > 0$ ist außerdem $f(x) + g(x)$ größer als $f(x) - g(x)$. Also ist der erste Integrand an jeder Stelle größer als der zweite, und damit ist auch das Integral größer.

**Ergebnis b):** Die Aussage ist wahr.

**Typischer Fehler:** In a) wird vom Flächeninhalt auf das Volumen geschlossen. Der Flächeninhalt unter dem Graphen verdoppelt sich, im Volumen steht der Radius aber zum Quadrat. In b) wird die Aussage nur an einem Beispiel überprüft.
