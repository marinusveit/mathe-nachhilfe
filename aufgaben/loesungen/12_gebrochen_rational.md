# Lösungen zu Rezept 12: Gebrochen-rationale Funktionen

> Lösungen zum [Übungssatz 12](../12_gebrochen_rational.md). Verfahren: [Rezept 12: Gebrochen-rationale Funktionen](../../rezepte/12_gebrochen_rational.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Lücke oder Polstelle (5 BE, ohne Hilfsmittel)

**a)** Der Nenner $x^2 - 9 = (x - 3) \cdot (x + 3)$ ist null für $x = -3$ und für $x = 3$.

**Ergebnis a):** $D = \mathbb{R} \setminus \{-3; 3\}$

**b)** Zähler und Nenner faktorisieren und kürzen:

$$f(x) = \frac{x^2 - x - 6}{x^2 - 9} = \frac{(x - 3) \cdot (x + 2)}{(x - 3) \cdot (x + 3)} = \frac{x + 2}{x + 3}$$

An der Stelle $3$ kürzt sich der Faktor $x - 3$ vollständig aus dem Nenner. Der gekürzte Term strebt für $x \to 3$ gegen $\frac{5}{6}$, die Lücke ist also hebbar.

An der Stelle $-3$ bleibt der Nenner des gekürzten Terms null, während der Zähler dort den Wert $-1$ hat. Also liegt eine Polstelle vor.

**Ergebnis b):** Polstelle $x = -3$, Grenzwert $\lim_{x \to 3} f(x) = \frac{5}{6}$

**c)** Der gekürzte Zähler $x + 2$ ist null für $x = -2$, und diese Stelle gehört zum Definitionsbereich.

**Ergebnis c):** $x = -2$

**Typischer Fehler:** Der Zähler $x^2 - x - 6$ wird ungekürzt null gesetzt und $3$ als zweite Nullstelle genannt. Diese Stelle gehört aber nicht zu $D$.

### Aufgabe 2: Vorzeichen an Polstellen (6 BE, ohne Hilfsmittel)

**a)** Nenner faktorisieren: $x^2 - 2x = x \cdot (x - 2)$. Der Zähler $x + 1$ ist in der Nähe von $0$ und in der Nähe von $2$ positiv. Das Vorzeichen von $f(x)$ ist dort also das Vorzeichen des Nenners.

- $x \to 0^-$: Beide Faktoren $x$ und $x - 2$ sind negativ, der Nenner ist positiv.
- $x \to 0^+$: $x$ ist positiv und $x - 2$ negativ, der Nenner ist negativ.
- $x \to 2^-$: $x$ ist positiv und $x - 2$ negativ, der Nenner ist negativ.
- $x \to 2^+$: Beide Faktoren sind positiv, der Nenner ist positiv.

**Ergebnis a):** $f(x) \to \infty$ für $x \to 0^-$, $f(x) \to -\infty$ für $x \to 0^+$, $f(x) \to -\infty$ für $x \to 2^-$, $f(x) \to \infty$ für $x \to 2^+$

**b)** Der Nenner $(x + 1)^2$ ist als Quadrat auf beiden Seiten von $-1$ positiv. Der Zähler $2 - x$ hat in der Nähe von $-1$ Werte nahe $3$ und ist ebenfalls positiv. Also ist $g(x)$ auf beiden Seiten positiv, und wegen des gegen null strebenden Nenners wachsen die Werte unbeschränkt.

**Ergebnis b):** $g(x) \to \infty$ für $x \to -1$. Zähler und Nenner sind auf beiden Seiten der Polstelle positiv.

**Typischer Fehler:** In a) wird nur der Faktor betrachtet, der null wird. Nahe $0$ ist aber auch $x - 2$ negativ und dreht das Vorzeichen um. Ein Testwert zeigt den Fehler: $f(-0{,}1)$ hat einen positiven Zähler und einen positiven Nenner.

### Aufgabe 3: Verhalten im Unendlichen am Term erkennen (4 BE, ohne Hilfsmittel)

**a)** Der Zählergrad $1$ ist kleiner als der Nennergrad $2$, also strebt $f(x)$ für $x \to \pm\infty$ gegen null.

**Ergebnis a):** $y = 0$

**b)** Zählergrad und Nennergrad sind beide $2$. Der Grenzwert ist der Quotient der führenden Koeffizienten: $\frac{-6}{3} = -2$.

**Ergebnis b):** $y = -2$

**c)** Der Zählergrad $3$ ist um $2$ größer als der Nennergrad $1$. Die Polynomdivision ergibt deshalb einen quadratischen Term und einen Rest, der gegen null strebt:

$$h(x) = \frac{x^3 + 1}{x - 2} = x^2 + 2x + 4 + \frac{9}{x - 2}$$

Für $x \to \pm\infty$ nähert sich der Graph also einer Parabel. Der Abstand zu jeder Geraden wächst dabei unbeschränkt.

**Ergebnis c):** Der Zählergrad ist um zwei größer als der Nennergrad, daher nähert sich der Graph einer Parabel und keiner Geraden.

**Typischer Fehler:** In b) wird der Quotient der zuerst stehenden Zahlen gebildet, also $\frac{4}{3}$. Der führende Koeffizient gehört zur höchsten Potenz, hier zu $-6x^2$.

### Aufgabe 4: Polynomdivision (4 BE, ohne Hilfsmittel)

**a)** $x^2 : x = x$ und $x \cdot (x - 3) = x^2 - 3x$. Abziehen von $x^2 - 5x + 7$ ergibt $-2x + 7$.

$-2x : x = -2$ und $-2 \cdot (x - 3) = -2x + 6$. Abziehen ergibt den Rest $1$.

**Ergebnis a):** $f(x) = x - 2 + \frac{1}{x - 3}$

**b)** An der Stelle $3$ ist der Rest $\frac{1}{x - 3}$ unbeschränkt. Für $x \to \pm\infty$ strebt er gegen null, übrig bleibt der lineare Term.

**Ergebnis b):** $x = 3$ und $y = x - 2$

**c)** Der Graph verläuft oberhalb der schrägen Asymptote, wenn $\frac{1}{x - 3}$ positiv ist.

**Ergebnis c):** $x > 3$

**Typischer Fehler:** Beim Abziehen von $x^2 - 3x$ wird $-5x - 3x = -8x$ gerechnet. Richtig ist $-5x + 3x = -2x$. Kontrolle durch Ausmultiplizieren: $(x - 2) \cdot (x - 3) + 1$ muss den Zähler ergeben.

## Stufe 2: Abiturniveau

### Aufgabe 5: Vom Term zum Graphen (11 BE, mit Hilfsmitteln)

**a)** Der Nenner ist nur für $x = 1$ null.

Eine Nullstelle von $f$ wäre eine Nullstelle des Zählers. Es gilt aber $x^2 + 3 \geq 3$ für alle $x \in \mathbb{R}$.

Der Zähler hat an der Stelle $1$ den Wert $4$, also liegt dort eine Polstelle vor. Polynomdivision:

$$f(x) = \frac{x^2 + 3}{x - 1} = x + 1 + \frac{4}{x - 1}$$

Der letzte Summand strebt für $x \to \pm\infty$ gegen null.

**Ergebnis a):** $D = \mathbb{R} \setminus \{1\}$, Asymptoten $x = 1$ und $y = x + 1$. Der Zähler ist stets positiv, daher gibt es keine Nullstelle.

**b)** Ableitung mit der Quotientenregel:

$$f'(x) = \frac{2x \cdot (x - 1) - (x^2 + 3) \cdot 1}{(x - 1)^2} = \frac{x^2 - 2x - 3}{(x - 1)^2} = \frac{(x + 1) \cdot (x - 3)}{(x - 1)^2}$$

$f'(x) = 0$ liefert $x = -1$ oder $x = 3$.

Der Nenner ist positiv, das Vorzeichen von $f'(x)$ ist also das des Zählers: positiv für $x < -1$, negativ für $-1 < x < 1$ und für $1 < x < 3$, positiv für $x > 3$. Bei $-1$ liegt ein Hochpunkt, bei $3$ ein Tiefpunkt.

$f(-1) = \frac{1 + 3}{-1 - 1} = -2$ und $f(3) = \frac{9 + 3}{3 - 1} = 6$.

**Ergebnis b):** Hochpunkt $H(-1 \mid -2)$, Tiefpunkt $T(3 \mid 6)$

**c)** Zuerst die Asymptoten zeichnen, dann die Extrempunkte und einige weitere Punkte eintragen:

| $x$ | $-5$ | $-3$ | $-1$ | $0$ | $2$ | $3$ | $5$ | $7$ |
|---|---|---|---|---|---|---|---|---|
| $f(x)$ | $-\frac{14}{3}$ | $-3$ | $-2$ | $-3$ | $7$ | $6$ | $7$ | $\frac{26}{3}$ |

An der Polstelle fällt $f(x)$ für $x \to 1^-$ unbeschränkt und wächst für $x \to 1^+$ unbeschränkt.

![Lösung zu Aufgabe 5: Graph von f mit gestrichelten Asymptoten](../assets/12_5.png){width=60%}

**Ergebnis c):** Der Graph besteht aus zwei Ästen. Der linke verläuft unterhalb der schrägen Asymptote durch den Hochpunkt $H(-1 \mid -2)$, der rechte oberhalb durch den Tiefpunkt $T(3 \mid 6)$.

**Typischer Fehler:** Weil der Hochpunkt tiefer liegt als der Tiefpunkt, werden die beiden Bezeichnungen vertauscht. Zwischen den Punkten liegt aber die Polstelle, deshalb ist die Lage kein Widerspruch. Beim Zeichnen werden die Äste über die Polstelle hinweg verbunden.

### Aufgabe 6: Vom Graphen zum Term (7 BE, ohne Hilfsmittel)

**a)** Die gestrichelten Geraden lassen sich an den Gitterlinien ablesen.

**Ergebnis a):** senkrechte Asymptote $x = -2$, waagrechte Asymptote $y = 2$

**b)** Die Polstelle $-2$ ist Nullstelle des Nenners $x + c$, also $c = 2$.

Zählergrad und Nennergrad sind gleich. Der Grenzwert für $x \to \pm\infty$ ist der Quotient der führenden Koeffizienten, also $a = 2$.

Einsetzen von $S(0 \mid -1)$ ergibt $\frac{b}{2} = -1$, also $b = -2$.

Der Term lautet damit $f(x) = \frac{2x - 2}{x + 2}$. Kontrolle mit $N(1 \mid 0)$: $f(1) = \frac{2 - 2}{1 + 2} = 0$.

**Ergebnis b):** $a = 2$, $b = -2$, $c = 2$

**c)** Der linke Ast verläuft vollständig oberhalb der $x$-Achse. Der rechte Ast liegt bis zum Punkt $N$ unterhalb und danach oberhalb der $x$-Achse. Die Nullstelle gehört wegen des Zeichens $\geq$ dazu, die Polstelle nicht.

**Ergebnis c):** $]-\infty;-2[ \cup [1;\infty[$

**Typischer Fehler:** Aus der Polstelle $-2$ wird $c = -2$ abgelesen. Der Nenner muss an der Stelle $-2$ null werden, also $x + 2$ lauten. In c) wird der linke Ast vergessen.

### Aufgabe 7: Funktionsterm aus Eigenschaften (5 BE, ohne Hilfsmittel)

**a)** Bei der Polynomdivision durch $x - 3$ entsteht der Asymptotenterm $2x + 1$ und ein konstanter Rest $r$. Der Funktionsterm hat also die Form

$$2x + 1 + \frac{r}{x - 3}$$

Einsetzen der Nullstelle $2$ ergibt $5 + \frac{r}{-1} = 0$, also $r = 5$.

$$f(x) = 2x + 1 + \frac{5}{x - 3} = \frac{(2x + 1) \cdot (x - 3) + 5}{x - 3} = \frac{2x^2 - 5x + 2}{x - 3}$$

**Ergebnis a):** $f(x) = \frac{2x^2 - 5x + 2}{x - 3}$

**b)** Der Zähler wird null gesetzt: $2x^2 - 5x + 2 = 0$. Die Lösungsformel ergibt

$$x_{1/2} = \frac{5 \pm \sqrt{25 - 16}}{4} = \frac{5 \pm 3}{4}$$

Das sind die bekannte Nullstelle $2$ und die Stelle $\frac{1}{2}$. Der Nenner ist dort nicht null.

**Ergebnis b):** $x = \frac{1}{2}$

**Typischer Fehler:** Der Zähler wird als $(2x + 1) \cdot (x - 3)$ angesetzt. Dann kürzt sich der Nenner, und der Graph wäre eine Gerade mit Loch. Der Rest $r$ darf nicht fehlen.

### Aufgabe 8: Scharfstellen einer Kamera (10 BE, mit Hilfsmitteln)

**a)** Für $x \to 5^+$ strebt der Zähler gegen $25$ und der Nenner mit positiven Werten gegen null.

Für $x \to \infty$ sind Zählergrad und Nennergrad gleich, der Grenzwert ist $\frac{5}{1} = 5$.

**Ergebnis a):** $b(x) \to \infty$ für $x \to 5^+$ und $\lim_{x \to \infty} b(x) = 5$. Nähert sich der Gegenstand der Brennweite, so entsteht das Bild in beliebig großer Entfernung. Sehr weit entfernte Gegenstände werden ungefähr im Abstand der Brennweite hinter der Linse scharf abgebildet.

**b)** Umrechnen: $1{,}2\,\mathrm{m}$ sind $120\,\mathrm{cm}$.

$$b(120) = \frac{5 \cdot 120}{120 - 5} = \frac{600}{115} \approx 5{,}22$$

**Ergebnis b):** Die Bildentfernung beträgt $b(120) = \frac{120}{23} \approx 5{,}22$ Zentimeter.

**c)** Gesucht ist die Lösung von $\frac{5x}{x - 5} = x$ mit $x > 5$. Multiplikation mit dem Nenner:

$$5x = x \cdot (x - 5)$$

Umstellen ergibt $x \cdot (x - 10) = 0$. Die Lösung $0$ liegt außerhalb des Bereichs $x > 5$, es bleibt nur $10$. Probe: $b(10) = \frac{50}{5} = 10$.

**Ergebnis c):** Der Gegenstand ist $x = 10$ Zentimeter von der Linse entfernt.

**d)** Quotientenregel:

$$b'(x) = \frac{5 \cdot (x - 5) - 5x \cdot 1}{(x - 5)^2} = \frac{-25}{(x - 5)^2}$$

Für $x > 5$ ist der Nenner positiv und der Zähler negativ, also ist $b'(x) < 0$. Die Funktion $b$ fällt streng monoton.

**Ergebnis d):** Die Ableitung ist im gesamten Bereich negativ, daher nimmt die Bildentfernung mit wachsender Gegenstandsentfernung ab.

**Typischer Fehler:** In b) wird $1{,}2$ statt $120$ eingesetzt. Das Ergebnis ist dann negativ, was als Entfernung nicht möglich ist. In a) wird der Grenzwert $5$ berechnet, aber nicht mit der Brennweite in Verbindung gebracht.

## Stufe 3: Knifflig

### Aufgabe 9: Schar mit Sonderfall (7 BE, ohne Hilfsmittel)

**a)** Der Nenner hat bei $2$ eine einfache Nullstelle. Die Lücke ist genau dann hebbar, wenn auch der Zähler dort null ist:

$$2^2 - 2a + 8 = 0$$

Also $12 - 2a = 0$ und damit $a = 6$. In diesem Fall gilt

$$f_6(x) = \frac{x^2 - 6x + 8}{x - 2} = \frac{(x - 2) \cdot (x - 4)}{x - 2} = x - 4$$

Für $x \to 2$ strebt dieser Term gegen $-2$.

**Ergebnis a):** $a = 6$, $\lim_{x \to 2} f_6(x) = -2$

**b)** $x^2 : x = x$ und $x \cdot (x - 2) = x^2 - 2x$. Abziehen ergibt $(2 - a) \cdot x + 8$. Der nächste Summand ist $2 - a$, und der Rest beträgt $8 + 2 \cdot (2 - a) = 12 - 2a$.

$$f_a(x) = \frac{x^2 - ax + 8}{x - 2} = x + 2 - a + \frac{12 - 2a}{x - 2}$$

Der letzte Summand strebt für $x \to \pm\infty$ gegen null.

**Ergebnis b):** $y = x + 2 - a$

**c)** Mit der Darstellung aus b):

$$f_a'(x) = 1 - \frac{12 - 2a}{(x - 2)^2} = \frac{(x - 2)^2 - (12 - 2a)}{(x - 2)^2}$$

Das Vorzeichen bestimmt der Zähler $(x - 2)^2 - (12 - 2a)$.

- $a < 6$: Dann ist $12 - 2a > 0$. Der Zähler beschreibt eine nach oben geöffnete Parabel mit zwei einfachen Nullstellen $2 \pm \sqrt{12 - 2a}$. Beide sind von $2$ verschieden, und $f_a'$ wechselt dort das Vorzeichen. Also gibt es zwei Extremstellen.
- $a \geq 6$: Dann ist $12 - 2a \leq 0$. Für alle $x \neq 2$ ist der Zähler positiv, also gibt es keine Extremstelle.

**Ergebnis c):** $a < 6$

**Typischer Fehler:** In c) wird auch $a = 6$ genannt, weil der Zähler von $f_a'$ dann die Nullstelle $2$ hat. Diese Stelle gehört aber nicht zum Definitionsbereich, und der Graph ist in diesem Fall eine Gerade mit Loch.

### Aufgabe 10: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $f(x) = \frac{x}{x^2 + 1}$. Wegen $x^2 + 1 \geq 1$ wird der Nenner nie null, die Funktion ist in ganz $\mathbb{R}$ definiert.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Gegenbeispiel: $g(x) = \frac{x}{x^2}$ mit $x_0 = 0$. Zähler und Nenner sind dort beide null. Nach dem Kürzen bleibt $\frac{1}{x}$, und dieser Term ist in der Nähe von $0$ unbeschränkt. Die Stelle ist also eine Polstelle. Hebbar ist eine Lücke nur, wenn sich der Faktor $x - x_0$ vollständig aus dem Nenner kürzen lässt.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Ein endlicher Grenzwert ungleich null für $x \to \infty$ tritt nur auf, wenn Zählergrad und Nennergrad gleich sind. Der Grenzwert ist dann der Quotient der führenden Koeffizienten. Teilt man Zähler und Nenner durch die höchste Potenz von $x$, so streben alle übrigen Summanden für $x \to \infty$ und ebenso für $x \to -\infty$ gegen null. In beiden Richtungen ergibt sich derselbe Quotient, hier also $3$.

**Ergebnis c):** Die Aussage ist wahr.

**Typischer Fehler:** In b) wird „gemeinsame Nullstelle" mit „hebbare Lücke" gleichgesetzt. Erst nach vollständigem Kürzen zeigt der verbleibende Nenner, welche Art von Lücke vorliegt.
