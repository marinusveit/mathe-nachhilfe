# Lösungen zu Rezept 17: Termumformung in der Analysis

> Lösungen zum [Übungssatz 17](../17_termumformung_analysis.md). Verfahren: [Rezept 17: Termumformung in der Analysis](../../rezepte/17_termumformung_analysis.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Negative Exponenten (4 BE, ohne Hilfsmittel)

**a)** Potenzschreibweise: $f(x) = 2x^{-3} - x^{-2}$. Potenzregel, dann zurück in die Bruchform:

$$f'(x) = -6x^{-4} + 2x^{-3} = -\frac{6}{x^4} + \frac{2}{x^3}$$

Der Hauptnenner ist $x^4$, der zweite Bruch wird mit $x$ erweitert:

$$f'(x) = -\frac{6}{x^4} + \frac{2x}{x^4} = \frac{2x - 6}{x^4}$$

**Ergebnis a):** $f'(x) = \frac{2x - 6}{x^4}$

**b)** Potenzschreibweise: $g(x) = 6x^{-\frac{1}{2}} + 2x^{\frac{1}{2}}$.

$$g'(x) = -3x^{-\frac{3}{2}} + x^{-\frac{1}{2}} = -\frac{3}{x \cdot \sqrt{x}} + \frac{1}{\sqrt{x}}$$

Dabei wurde $x^{\frac{3}{2}} = x \cdot \sqrt{x}$ verwendet. Der zweite Bruch wird mit $x$ erweitert:

$$g'(x) = \frac{-3 + x}{x \cdot \sqrt{x}} = \frac{x - 3}{x \cdot \sqrt{x}}$$

**Ergebnis b):** $g'(x) = \frac{x - 3}{x \cdot \sqrt{x}}$

**Typischer Fehler:** Der Exponent wird in die falsche Richtung verändert, etwa von $-3$ auf $-2$. Beim Ableiten wird der Exponent immer um $1$ kleiner, aus $-3$ wird also $-4$.

### Aufgabe 2: Hauptnenner nach dem Ableiten (5 BE, ohne Hilfsmittel)

**a)** Mit $\frac{5}{x^2} = 5x^{-2}$ folgt:

$$f'(x) = \frac{1}{x} - \frac{10}{x^3} = \frac{x^2}{x^3} - \frac{10}{x^3} = \frac{x^2 - 10}{x^3}$$

**Ergebnis a):** $f'(x) = \frac{x^2 - 10}{x^3}$

**b)** Die Zahl $1$ wird als Bruch mit dem Nenner $x + 3$ geschrieben:

$$g'(x) = 1 - \frac{1}{x + 3} = \frac{x + 3 - 1}{x + 3} = \frac{x + 2}{x + 3}$$

**Ergebnis b):** $g'(x) = \frac{x + 2}{x + 3}$

**c)** Mit $\frac{8}{x - 1} = 8 \cdot (x - 1)^{-1}$ und der Kettenregel (innere Ableitung $1$):

$$h'(x) = 2 - \frac{8}{(x - 1)^2} = \frac{2 \cdot (x - 1)^2 - 8}{(x - 1)^2}$$

Zähler ausmultiplizieren und zerlegen:

$$2 \cdot (x^2 - 2x + 1) - 8 = 2x^2 - 4x - 6 = 2 \cdot (x^2 - 2x - 3) = 2 \cdot (x + 1) \cdot (x - 3)$$

**Ergebnis c):** $h'(x) = \frac{2 \cdot (x + 1) \cdot (x - 3)}{(x - 1)^2}$

**Typischer Fehler:** Beim Erweitern wird nur der Nenner verändert. In a) entsteht dann $\frac{1 - 10}{x^3}$. Eine Probe mit $x = 1$ hilft hier nicht, weil Erweitern mit $1$ nichts ändert, mit $x = 2$ fällt der Fehler auf.

### Aufgabe 3: Wurzel im Nenner (4 BE, ohne Hilfsmittel)

**a)** Produktregel:

$$f'(x) = 1 \cdot \sqrt{x} + (x - 6) \cdot \frac{1}{2\sqrt{x}}$$

Den ersten Summanden mit $2\sqrt{x}$ erweitern, dabei $\sqrt{x} \cdot 2\sqrt{x} = 2x$ verwenden:

$$f'(x) = \frac{2x + x - 6}{2\sqrt{x}} = \frac{3x - 6}{2\sqrt{x}}$$

**Ergebnis a):** $f'(x) = \frac{3x - 6}{2\sqrt{x}}$

**b)** Zähler und Nenner werden mit $\sqrt{x}$ multipliziert:

$$f'(x) = \frac{(3x - 6) \cdot \sqrt{x}}{2\sqrt{x} \cdot \sqrt{x}} = \frac{(3x - 6) \cdot \sqrt{x}}{2x}$$

**Ergebnis b):** $f'(x) = \frac{(3x - 6) \cdot \sqrt{x}}{2x}$

**c)** Einsetzen in die Form aus b), mit $\sqrt{8} = 2\sqrt{2}$:

$$f'(8) = \frac{18 \cdot \sqrt{8}}{16} = \frac{18 \cdot 2\sqrt{2}}{16} = \frac{9\sqrt{2}}{4}$$

**Ergebnis c):** $f'(8) = \frac{9\sqrt{2}}{4}$

**Typischer Fehler:** In b) wird nur der Nenner mit $\sqrt{x}$ multipliziert. Dadurch ändert sich der Wert des Terms. Erweitern heißt immer, Zähler und Nenner mit demselben Faktor zu multiplizieren.

### Aufgabe 4: Doppelbrüche (4 BE, ohne Hilfsmittel)

**a)** Innere Funktion $1 + \frac{3}{x}$ mit der Ableitung $-\frac{3}{x^2}$. Kettenregel:

$$f'(x) = \frac{-\frac{3}{x^2}}{1 + \frac{3}{x}}$$

Zähler und Nenner mit $x^2$ multiplizieren:

$$f'(x) = \frac{-3}{x^2 + 3x} = -\frac{3}{x \cdot (x + 3)}$$

**Ergebnis a):** $f'(x) = -\frac{3}{x \cdot (x + 3)}$

**b)** Erster Schritt: Der Doppelbruch wird schon vor dem Ableiten aufgelöst, indem Zähler und Nenner mit $x$ multipliziert werden.

$$g(x) = \frac{x}{2x + 1}$$

Quotientenregel:

$$g'(x) = \frac{1 \cdot (2x + 1) - x \cdot 2}{(2x + 1)^2} = \frac{1}{(2x + 1)^2}$$

**Ergebnis b):** $g'(x) = \frac{1}{(2x + 1)^2}$

**Typischer Fehler:** In a) wird nur ein Summand des Nenners mit $x^2$ multipliziert, sodass $1 + 3x$ statt $x^2 + 3x$ entsteht. Beim Auflösen eines Doppelbruchs muss jeder Summand erweitert werden.

## Stufe 2: Abiturniveau

### Aufgabe 5: Produkt mit Wurzel (7 BE, ohne Hilfsmittel)

**a)** Der Faktor $\sqrt{10 - x}$ hat die innere Ableitung $-1$. Produktregel:

$$f'(x) = 2x \cdot \sqrt{10 - x} + x^2 \cdot \frac{-1}{2\sqrt{10 - x}}$$

Den ersten Summanden mit $2\sqrt{10 - x}$ erweitern:

$$f'(x) = \frac{4x \cdot (10 - x) - x^2}{2\sqrt{10 - x}} = \frac{40x - 5x^2}{2\sqrt{10 - x}} = \frac{5x \cdot (8 - x)}{2\sqrt{10 - x}}$$

**Ergebnis a):** $f'(x) = \frac{5x \cdot (8 - x)}{2\sqrt{10 - x}}$

**b)** Der Nenner ist für $x < 10$ positiv. Der Zähler $5x \cdot (8 - x)$ ist null für $x = 0$ und für $x = 8$. Er beschreibt eine nach unten geöffnete Parabel, ist also negativ für $x < 0$, positiv für $0 < x < 8$ und negativ für $8 < x < 10$.

Bei $0$ wechselt $f'$ von minus nach plus, dort liegt ein Tiefpunkt. Bei $8$ wechselt $f'$ von plus nach minus, dort liegt ein Hochpunkt.

Funktionswerte: $f(0) = 0$ und $f(8) = 64 \cdot \sqrt{2}$.

**Ergebnis b):** Tiefpunkt $T(0 \mid 0)$, Hochpunkt $H(8 \mid 64\sqrt{2})$

**Typischer Fehler:** Beim Erweitern wird $\sqrt{10 - x} \cdot 2\sqrt{10 - x}$ nicht zu $2 \cdot (10 - x)$ vereinfacht, sondern die Wurzel im Zähler stehen gelassen. Ein weiterer Fehler ist die innere Ableitung $1$ statt $-1$, dann steht im Zähler $+x^2$ und der vorgegebene Term wird nicht erreicht.

### Aufgabe 6: Kürzen nach der Quotientenregel (6 BE, ohne Hilfsmittel)

**a)** Der Nenner $(x^2 + 3)^2$ hat nach der Kettenregel die Ableitung $2 \cdot (x^2 + 3) \cdot 2x = 4x \cdot (x^2 + 3)$. Quotientenregel:

$$f'(x) = \frac{1 \cdot (x^2 + 3)^2 - x \cdot 4x \cdot (x^2 + 3)}{(x^2 + 3)^4}$$

Im Zähler den gemeinsamen Faktor $x^2 + 3$ ausklammern, dann kürzen:

$$f'(x) = \frac{(x^2 + 3) \cdot (x^2 + 3 - 4x^2)}{(x^2 + 3)^4} = \frac{3 - 3x^2}{(x^2 + 3)^3} = \frac{3 \cdot (1 - x^2)}{(x^2 + 3)^3}$$

**Ergebnis a):** $f'(x) = \frac{3 \cdot (1 - x^2)}{(x^2 + 3)^3}$

**b)** Der Nenner ist immer positiv. Der Zähler ist null für $x = -1$ und für $x = 1$. Er ist positiv für $-1 < x < 1$ und negativ für $x < -1$ und für $x > 1$.

Bei $-1$ wechselt $f'$ von minus nach plus (Tiefpunkt), bei $1$ von plus nach minus (Hochpunkt).

Funktionswerte: $f(-1) = \frac{-1}{4^2} = -\frac{1}{16}$ und $f(1) = \frac{1}{4^2} = \frac{1}{16}$.

**Ergebnis b):** Tiefpunkt $T(-1 \mid -\frac{1}{16})$, Hochpunkt $H(1 \mid \frac{1}{16})$

**Typischer Fehler:** Es wird aus nur einem Summanden des Zählers gekürzt. Kürzen darf man erst, wenn der Faktor $x^2 + 3$ aus dem ganzen Zähler ausgeklammert ist. Wer stattdessen alles ausmultipliziert, erhält einen Zähler vierten Grades und sieht den gemeinsamen Faktor nicht mehr.

### Aufgabe 7: Zwei Formen derselben Ableitung (7 BE, ohne Hilfsmittel)

**a)** Der Zähler $\left(\ln(x)\right)^2$ hat nach der Kettenregel die Ableitung $2 \cdot \ln(x) \cdot \frac{1}{x}$. Quotientenregel:

$$f'(x) = \frac{2 \cdot \ln(x) \cdot \frac{1}{x} \cdot x - \left(\ln(x)\right)^2 \cdot 1}{x^2} = \frac{2 \cdot \ln(x) - \left(\ln(x)\right)^2}{x^2}$$

Ausklammern von $\ln(x)$ im Zähler:

$$f'(x) = \frac{\ln(x) \cdot \left(2 - \ln(x)\right)}{x^2}$$

**Ergebnis a):** $f'(x) = \frac{\ln(x) \cdot \left(2 - \ln(x)\right)}{x^2}$

**b)** Das Quadrat des Bruchs wird in Zähler und Nenner gebildet, dann haben beide Brüche denselben Nenner:

$$\frac{2\ln(x)}{x^2} - \left(\frac{\ln(x)}{x}\right)^2 = \frac{2\ln(x)}{x^2} - \frac{\left(\ln(x)\right)^2}{x^2} = \frac{\ln(x) \cdot \left(2 - \ln(x)\right)}{x^2}$$

**Ergebnis b):** Zusammenfassen auf den gemeinsamen Nenner und Ausklammern führen auf den Term aus Teilaufgabe a, also ist der Term richtig.

**c)** Der Nenner ist positiv. Der Zähler ist null, wenn $\ln(x) = 0$ oder $\ln(x) = 2$ gilt, also an den Stellen $1$ und $\mathrm{e}^2$.

- Für $0 < x < 1$ ist $\ln(x) < 0$ und $2 - \ln(x) > 0$, also ist $f'(x) < 0$.
- Für $1 < x < \mathrm{e}^2$ sind beide Faktoren positiv, also ist $f'(x) > 0$.
- Für $x > \mathrm{e}^2$ ist $\ln(x) > 0$ und $2 - \ln(x) < 0$, also ist $f'(x) < 0$.

Damit liegt bei $1$ ein Tiefpunkt und bei $\mathrm{e}^2$ ein Hochpunkt.

Funktionswerte: $f(1) = \frac{0^2}{1} = 0$ und $f(\mathrm{e}^2) = \frac{2^2}{\mathrm{e}^2} = \frac{4}{\mathrm{e}^2}$.

**Ergebnis c):** Tiefpunkt $T(1 \mid 0)$, Hochpunkt $H\left(\mathrm{e}^2 \mid \frac{4}{\mathrm{e}^2}\right)$

**Typischer Fehler:** $\left(\ln(x)\right)^2$ wird mit $\ln(x^2)$ verwechselt und zu $2\ln(x)$ vereinfacht. Das ist nur bei $\ln(x^2)$ erlaubt. Der Vergleich an der Stelle $\mathrm{e}$ zeigt den Unterschied: Der erste Term hat dort den Wert $1$, der zweite den Wert $2$.

### Aufgabe 8: Der schnellste Weg zur Person im Wasser (9 BE, mit Hilfsmitteln)

**a)** Am Ufer läuft sie die Strecke $100 - x$. Bei $6$ Metern pro Sekunde dauert das $\frac{100 - x}{6}$ Sekunden.

Die Schwimmstrecke ist die Hypotenuse eines rechtwinkligen Dreiecks mit den Katheten $x$ und $20$. Ihre Länge ist nach dem Satz des Pythagoras $\sqrt{x^2 + 20^2} = \sqrt{x^2 + 400}$. Bei $1{,}5$ Metern pro Sekunde dauert das Schwimmen $\frac{\sqrt{x^2 + 400}}{1{,}5}$ Sekunden.

Die gesamte Zeit ist die Summe der beiden Zeiten.

**Ergebnis a):** Laufzeit und Schwimmzeit sind jeweils Strecke durch Geschwindigkeit, die Schwimmstrecke folgt aus dem Satz des Pythagoras. Ihre Summe ist der angegebene Term.

**b)** In $t(x) = \frac{100 - x}{6} + \frac{\sqrt{x^2 + 400}}{1{,}5}$ werden die Summanden einzeln abgeleitet, der zweite mit der Kettenregel:

$$t'(x) = -\frac{1}{6} + \frac{1}{1{,}5} \cdot \frac{2x}{2\sqrt{x^2 + 400}} = -\frac{1}{6} + \frac{x}{1{,}5 \cdot \sqrt{x^2 + 400}}$$

Der Hauptnenner ist $6\sqrt{x^2 + 400}$. Der erste Bruch wird mit $\sqrt{x^2 + 400}$ erweitert, der zweite mit $4$, denn $4 \cdot 1{,}5 = 6$:

$$t'(x) = \frac{-\sqrt{x^2 + 400}}{6\sqrt{x^2 + 400}} + \frac{4x}{6\sqrt{x^2 + 400}} = \frac{4x - \sqrt{x^2 + 400}}{6\sqrt{x^2 + 400}}$$

**Ergebnis b):** $t'(x) = \frac{4x - \sqrt{x^2 + 400}}{6\sqrt{x^2 + 400}}$

**c)** Der Zähler muss null sein: $4x = \sqrt{x^2 + 400}$. Für $x \geq 0$ sind beide Seiten nicht negativ, Quadrieren ändert die Lösungsmenge also nicht:

$16x^2 = x^2 + 400$, also $15x^2 = 400$ und $x^2 = \frac{80}{3}$.

Die einzige Lösung mit $x \geq 0$ ist

$$x = \sqrt{\frac{80}{3}} \approx 5{,}2$$

Art des Extremums: $t'$ hat im Intervall $[0;100]$ nur diese eine Nullstelle, und der Nenner ist positiv. Am linken Rand ist $t'(0) = \frac{-20}{120} < 0$, am rechten Rand ist $t'(100) = \frac{400 - \sqrt{10400}}{6\sqrt{10400}} > 0$. Also fällt $t$ zuerst und steigt danach, das Minimum ist das kleinste im ganzen Intervall.

$$t\left(\sqrt{\frac{80}{3}}\right) = \frac{100 - \sqrt{\frac{80}{3}}}{6} + \frac{\sqrt{\frac{80}{3} + 400}}{1{,}5} \approx 29{,}6$$

**Ergebnis c):** Die Zeit ist am kleinsten für $x = \sqrt{\frac{80}{3}} \approx 5{,}2$. Sie beträgt dann $t \approx 29{,}6$ Sekunden.

**Typischer Fehler:** In b) wird die $1{,}5$ im Nenner nicht mit der $6$ zusammengebracht, sondern die Nenner werden addiert. In c) wird beim Quadrieren der Faktor $4$ vergessen, dann steht $4x^2$ statt $16x^2$ da. Eine Probe in $4x = \sqrt{x^2 + 400}$ deckt das auf.

## Stufe 3: Knifflig

### Aufgabe 9: Nachweis einer Stammfunktion (6 BE, ohne Hilfsmittel)

**a)** Zu zeigen ist $F'(x) = f(x)$. Innere Funktion ist $x + \sqrt{x^2 + 9}$, ihre Ableitung ist

$$1 + \frac{2x}{2\sqrt{x^2 + 9}} = 1 + \frac{x}{\sqrt{x^2 + 9}} = \frac{\sqrt{x^2 + 9} + x}{\sqrt{x^2 + 9}}$$

Kettenregel und Auflösen des Doppelbruchs:

$$F'(x) = \frac{\frac{\sqrt{x^2 + 9} + x}{\sqrt{x^2 + 9}}}{x + \sqrt{x^2 + 9}} = \frac{\sqrt{x^2 + 9} + x}{\sqrt{x^2 + 9} \cdot \left(x + \sqrt{x^2 + 9}\right)} = \frac{1}{\sqrt{x^2 + 9}}$$

Gekürzt wurde der Faktor $x + \sqrt{x^2 + 9}$. Er ist nie null, denn wegen $\sqrt{x^2 + 9} > \sqrt{x^2} = \lvert x \rvert \geq -x$ ist er für alle $x$ positiv.

**Ergebnis a):** $F'(x) = \frac{1}{\sqrt{x^2 + 9}}$

**b)** Stammfunktion aus a) verwenden:

$F(4) = \ln(4 + \sqrt{25}) = \ln(9)$ und $F(0) = \ln(0 + \sqrt{9}) = \ln(3)$.

$$\int_0^4 f(x) \,\mathrm{d}x = F(4) - F(0) = \ln(9) - \ln(3) = \ln\left(\frac{9}{3}\right) = \ln(3)$$

**Ergebnis b):** $\int_0^4 f(x) \,\mathrm{d}x = \ln(3)$

**Typischer Fehler:** In a) wird die innere Ableitung nicht auf einen Bruch gebracht. Dann bleibt der gemeinsame Faktor in Zähler und Nenner unsichtbar, und die Rechnung bleibt stecken. In b) wird $\ln(9) - \ln(3)$ zu $\ln(6)$ zusammengefasst.

### Aufgabe 10: Umformungen beurteilen (6 BE, ohne Hilfsmittel)

**a)** Die Kettenregel liefert $f'(x) = \frac{2x}{2\sqrt{x^2 + 16}} = \frac{x}{\sqrt{x^2 + 16}}$. Der angegebene Term entsteht nur, wenn man $\sqrt{x^2 + 16}$ durch $x + 4$ ersetzt. Aus einer Summe darf die Wurzel aber nicht summandenweise gezogen werden.

Gegenbeispiel: An der Stelle $3$ ist $f'(3) = \frac{3}{\sqrt{25}} = \frac{3}{5}$, der angegebene Term hat dort den Wert $\frac{3}{3 + 4} = \frac{3}{7}$.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Für $x \geq 0$ gilt $x = \left(\sqrt{x}\right)^2$. Der Zähler lässt sich also mit der dritten binomischen Formel zerlegen:

$$\frac{x - 9}{\sqrt{x} + 3} = \frac{\left(\sqrt{x} - 3\right) \cdot \left(\sqrt{x} + 3\right)}{\sqrt{x} + 3} = \sqrt{x} - 3$$

Der gekürzte Faktor $\sqrt{x} + 3$ ist mindestens $3$, also nie null. Die Umformung gilt daher für jedes $x \geq 0$.

**Ergebnis b):** Die Aussage ist wahr.

**c)** Zuerst wird mit den Logarithmengesetzen vereinfacht. Das ist erlaubt, weil Zähler und Nenner positiv sind.

$$g(x) = \ln(\mathrm{e}^x) - \ln(\mathrm{e}^x + 1) = x - \ln(\mathrm{e}^x + 1)$$

$$g'(x) = 1 - \frac{\mathrm{e}^x}{\mathrm{e}^x + 1} = \frac{\mathrm{e}^x + 1 - \mathrm{e}^x}{\mathrm{e}^x + 1} = \frac{1}{\mathrm{e}^x + 1}$$

**Ergebnis c):** Die Aussage ist wahr.

**Typischer Fehler:** Es wird nur an einer Stelle eingesetzt und bei Übereinstimmung „wahr" geschlossen. In a) stimmen beide Terme für $x = 0$ sogar überein. Eine einzelne Stelle kann eine Umformung widerlegen, aber nicht beweisen.

### Aufgabe 11: Waagrechte Tangenten in einer Schar (6 BE, ohne Hilfsmittel)

**a)** Produktregel, der Parameter $a$ wird wie eine Zahl behandelt:

$$f_a'(x) = 1 \cdot \sqrt{x + 3} + (x + a) \cdot \frac{1}{2\sqrt{x + 3}}$$

Den ersten Summanden mit $2\sqrt{x + 3}$ erweitern:

$$f_a'(x) = \frac{2 \cdot (x + 3) + x + a}{2\sqrt{x + 3}} = \frac{3x + a + 6}{2\sqrt{x + 3}}$$

**Ergebnis a):** $f_a'(x) = \frac{3x + a + 6}{2\sqrt{x + 3}}$

**b)** Der Zähler ist null für $x = -\frac{a + 6}{3}$. Diese Stelle zählt nur, wenn sie größer als $-3$ ist:

$-\frac{a + 6}{3} > -3$, multipliziert mit $-3$: $a + 6 < 9$, also $a < 3$.

Für $a \geq 3$ liegt die Nullstelle des Zählers bei $-3$ oder links davon. Dann ist der Zähler für alle $x > -3$ positiv, und es gibt dort keine waagrechte Tangente.

**Ergebnis b):** $a < 3$

**Typischer Fehler:** Es wird nur der Zähler gleich null gesetzt und geschlossen, dass es für jeden Wert von $a$ eine waagrechte Tangente gibt. Ob die gefundene Stelle rechts von $-3$ liegt, wird nicht geprüft.
