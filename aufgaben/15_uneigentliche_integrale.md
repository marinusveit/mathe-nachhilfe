# Aufgaben zu Rezept 15: Uneigentliche Integrale

> Übungssatz zu [Rezept 15: Uneigentliche Integrale](../rezepte/15_uneigentliche_integrale.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/15_uneigentliche_integrale.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Unendliche Grenze (6 BE, ohne Hilfsmittel)

Berechnen Sie jeweils den Wert des uneigentlichen Integrals.

**a)** $\displaystyle\int_2^{\infty} \frac{6}{x^3}\,\mathrm{d}x$ *(2 BE)*

**b)** $\displaystyle\int_0^{\infty} 4\mathrm{e}^{-2x}\,\mathrm{d}x$ *(2 BE)*

**c)** $\displaystyle\int_{-\infty}^0 \mathrm{e}^{3x}\,\mathrm{d}x$ *(2 BE)*

### Aufgabe 2: Divergenz nachweisen (4 BE, ohne Hilfsmittel)

Zeigen Sie jeweils, dass das uneigentliche Integral divergiert. Untersuchen Sie dazu das Integral mit der oberen Grenze $b$ für $b \to \infty$.

**a)** $\displaystyle\int_1^{\infty} \frac{2}{\sqrt{x}}\,\mathrm{d}x$ *(2 BE)*

**b)** $\displaystyle\int_3^{\infty} \frac{5}{x - 2}\,\mathrm{d}x$ *(2 BE)*

### Aufgabe 3: Polstelle am Rand (5 BE, ohne Hilfsmittel)

**a)** Der Integrand von $\displaystyle\int_2^6 \frac{1}{\sqrt{x - 2}}\,\mathrm{d}x$ hat an der unteren Grenze eine Polstelle. Berechnen Sie den Wert des Integrals. *(3 BE)*

**b)** Zeigen Sie, dass das Integral $\displaystyle\int_0^2 \frac{4}{x^2}\,\mathrm{d}x$ divergiert. Untersuchen Sie dazu das Integral mit der unteren Grenze $u$ für $u \to 0^+$. *(2 BE)*

### Aufgabe 4: Ein Flächenstück ohne Ende (5 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = \dfrac{8}{(x + 2)^2}$ und $x \geq 0$. Der Graph von $f$, die $x$-Achse und die $y$-Achse begrenzen ein nach rechts unbeschränktes Flächenstück.

**a)** Berechnen Sie den Inhalt des Flächenstücks. *(2 BE)*

**b)** Die Gerade mit der Gleichung $x = u$ und $u > 0$ teilt das Flächenstück in zwei Teile mit gleichem Inhalt. Bestimmen Sie $u$. *(3 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Stammfunktion nachweisen (6 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^2 \cdot \mathrm{e}^{-x}$.

**a)** Weisen Sie nach, dass die Funktion $F$ mit $F(x) = -(x^2 + 2x + 2) \cdot \mathrm{e}^{-x}$ eine Stammfunktion von $f$ ist. *(2 BE)*

**b)** Berechnen Sie den Wert des Integrals $\displaystyle\int_0^{\infty} f(x)\,\mathrm{d}x$. *(2 BE)*

**c)** Begründen Sie, dass $\displaystyle\int_0^b f(x)\,\mathrm{d}x$ für jedes $b > 0$ kleiner ist als der Wert aus Teilaufgabe b). *(2 BE)*

### Aufgabe 6: Integrale mit Parameter (6 BE, ohne Hilfsmittel)

Für $k > 0$ sind die in $\mathbb{R}$ definierten Funktionen $f_k$ mit $f_k(x) = k \cdot \mathrm{e}^{-kx}$ und $g_k$ mit $g_k(x) = 6\mathrm{e}^{-kx}$ gegeben.

**a)** Zeigen Sie, dass der Wert von $\displaystyle\int_0^{\infty} f_k(x)\,\mathrm{d}x$ nicht von $k$ abhängt, und geben Sie diesen Wert an. *(3 BE)*

**b)** Bestimmen Sie den Wert von $k$, für den $\displaystyle\int_0^{\infty} g_k(x)\,\mathrm{d}x = 12$ gilt. *(3 BE)*

### Aufgabe 7: Undichtes Ventil (10 BE, mit Hilfsmitteln)

Aus einer Druckgasflasche entweicht durch ein undichtes Ventil Gas. Die momentane Ausströmrate wird modellhaft durch die Funktion $r$ mit $r(t) = 12 \cdot \mathrm{e}^{-0{,}3t}$ beschrieben. Dabei ist $t \geq 0$ die Zeit in Minuten seit Beginn der Beobachtung und $r(t)$ die Rate in Litern pro Minute.

**a)** Berechnen Sie das Volumen des Gases, das in den ersten fünf Minuten entweicht, auf eine Dezimale genau. *(3 BE)*

**b)** Berechnen Sie den Wert des Integrals $\displaystyle\int_0^{\infty} r(t)\,\mathrm{d}t$ und deuten Sie ihn im Sachzusammenhang. *(3 BE)*

**c)** Bestimmen Sie den Zeitpunkt, bis zu dem $90\,\%$ des Volumens aus Teilaufgabe b) entwichen sind, auf eine Dezimale genau. *(2 BE)*

**d)** Zu Beobachtungsbeginn könnten bis zum vollständigen Druckausgleich noch $45$ Liter Gas entweichen. Beurteilen Sie die folgende Aussage: „Nach dem Modell entweicht diese Gasmenge irgendwann vollständig." *(2 BE)*

### Aufgabe 8: Fläche zwischen Graph und Asymptote (6 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = 3 - 4\mathrm{e}^{-2x}$ und $x \geq 0$.

**a)** Geben Sie eine Gleichung der waagrechten Asymptote des Graphen von $f$ an. *(1 BE)*

**b)** Der Graph von $f$, seine waagrechte Asymptote und die $y$-Achse begrenzen ein nach rechts unbeschränktes Flächenstück. Berechnen Sie dessen Inhalt. *(3 BE)*

**c)** Begründen Sie, dass das Flächenstück zwischen dem Graphen von $f$ und der $x$-Achse für $x \geq 1$ keinen endlichen Inhalt hat. Verwenden Sie dabei $\mathrm{e}^2 > 4$. *(2 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Polstelle im Inneren (7 BE, ohne Hilfsmittel)

Ein Schüler rechnet:

$$\int_0^3 \frac{1}{(x - 1)^2}\,\mathrm{d}x = \left[-\frac{1}{x - 1}\right]_0^3 = -\frac{1}{2} - 1 = -\frac{3}{2}$$

**a)** Begründen Sie ohne weitere Rechnung, dass das Ergebnis nicht stimmen kann. *(1 BE)*

**b)** Erläutern Sie den Fehler und zeigen Sie, dass das Integral divergiert. Untersuchen Sie dazu das Integral von $0$ bis $u$ für $u \to 1^-$. *(3 BE)*

**c)** Auch der Integrand von $\displaystyle\int_0^5 \frac{1}{\sqrt{\lvert x - 1 \rvert}}\,\mathrm{d}x$ hat bei $1$ eine Polstelle. Berechnen Sie den Wert dieses Integrals. *(3 BE)*

### Aufgabe 10: Potenzfunktionen im Vergleich (6 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}^+$ definierten Funktionen $f_p$ mit $f_p(x) = \dfrac{1}{x^p}$ und $p > 0$.

**a)** Bestimmen Sie den Wert von $p > 1$, für den $\displaystyle\int_1^{\infty} f_p(x)\,\mathrm{d}x = 4$ gilt. *(3 BE)*

**b)** Beurteilen Sie die folgende Aussage: „Es gibt einen Wert von $p$, für den das Flächenstück zwischen dem Graphen von $f_p$ und der $x$-Achse sowohl über $]0;1]$ als auch über $[1;\infty[$ einen endlichen Inhalt hat." *(3 BE)*

### Aufgabe 11: Aussagen beurteilen (4 BE, ohne Hilfsmittel)

Die Funktion $f$ ist in $[0;\infty[$ definiert, stetig und hat nur positive Funktionswerte. Beurteilen Sie jeweils, ob die Aussage wahr ist.

**a)** Konvergiert $\displaystyle\int_0^{\infty} f(x)\,\mathrm{d}x$, so konvergiert auch $\displaystyle\int_{100}^{\infty} f(x)\,\mathrm{d}x$. *(2 BE)*

**b)** Ist $f$ streng monoton fallend und gilt $f(x) < 0{,}001$ für alle $x \geq 1000$, so konvergiert $\displaystyle\int_0^{\infty} f(x)\,\mathrm{d}x$. *(2 BE)*
