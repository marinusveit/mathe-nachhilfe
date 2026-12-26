# Lösungen zu Rezept 18: Wertebereich bestimmen

> Lösungen zum [Übungssatz 18](../18_wertebereich.md). Verfahren: [Rezept 18: Wertebereich bestimmen](../../rezepte/18_wertebereich.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Bekannte Funktionen (5 BE, ohne Hilfsmittel)

**a)** Quadratische Ergänzung:

$$f(x) = x^2 - 4x + 7 = (x - 2)^2 - 4 + 7 = (x - 2)^2 + 3$$

Das Quadrat nimmt genau die Werte ab $0$ an. Der kleinste Funktionswert ist $f(2) = 3$, nach oben ist $f$ unbeschränkt.

**Ergebnis a):** $W_f = [3;\infty[$

**b)** $\mathrm{e}^x$ nimmt genau die Werte in $]0;\infty[$ an. Durch das Minuszeichen und den Summanden $5$ entstehen alle Werte unterhalb von $5$. Der Wert $5$ selbst wird nicht angenommen.

**Ergebnis b):** $W_g = ]-\infty;5[$

**c)** $\sin(x)$ nimmt die Werte in $[-1;1]$ an. Kleinster Wert: $3 \cdot (-1) - 1 = -4$. Größter Wert: $3 \cdot 1 - 1 = 2$.

**Ergebnis c):** $W_h = [-4;2]$

**d)** $\ln(x)$ nimmt auf der Menge der positiven Zahlen jeden reellen Wert an. Die Verschiebung um $2$ nach oben ändert daran nichts.

**Ergebnis d):** $W_k = \mathbb{R}$

**Typischer Fehler:** In b) wird die Klammer bei $5$ geschlossen. Dazu müsste $\mathrm{e}^x = 0$ sein, und das ist für kein $x$ der Fall. In d) wird der Definitionsbereich mit dem Wertebereich verwechselt.

### Aufgabe 2: Wertebereich am Graphen ablesen (4 BE, ohne Hilfsmittel)

**a)** Der tiefste Punkt $(1 \mid -3)$ gehört zum Graphen, also ist $-3$ der kleinste Funktionswert. Nach oben kommen die Funktionswerte dem Wert $5$ beliebig nahe. Er wird aber nicht angenommen, weil $(-3 \mid 5)$ nicht zum Graphen gehört.

**Ergebnis a):** $W_f = [-3;5[$

**b)** Der fallende Teil des Graphen links von der Stelle $1$ nimmt jeden Wert aus $]-3;5[$ genau einmal an. Der steigende Teil rechts davon nimmt jeden Wert aus $]-3;-1]$ genau einmal an, denn der Randpunkt $(3 \mid -1)$ gehört dazu.

Zwei Lösungen gibt es für die Werte, die in beiden Teilen vorkommen. Für $c = -3$ gibt es nur die Lösung $1$.

**Ergebnis b):** $c \in ]-3;-1]$

**Typischer Fehler:** Als obere Grenze des Wertebereichs wird $-1$ genommen, weil das der Funktionswert am rechten Rand ist. Es zählen alle Punkte des Graphen, auch die am linken Rand.

### Aufgabe 3: Ränder des Definitionsbereichs (5 BE, ohne Hilfsmittel)

**a)** Ableitung:

$$f'(x) = 3x^2 - 6x - 9 = 3 \cdot (x + 1) \cdot (x - 3)$$

$f'(x) = 0$ liefert $x = -1$ oder $x = 3$. Beide Stellen liegen in $[-4;4]$.

Auf einem abgeschlossenen Intervall liegen größter und kleinster Wert an diesen Stellen oder am Rand. Funktionswerte:

- $f(-4) = -64 - 48 + 36 + 5 = -71$
- $f(-1) = -1 - 3 + 9 + 5 = 10$
- $f(3) = 27 - 27 - 27 + 5 = -22$
- $f(4) = 64 - 48 - 36 + 5 = -15$

Der kleinste Wert ist $-71$, der größte ist $10$. Da $f$ stetig ist, werden auch alle Werte dazwischen angenommen.

**Ergebnis a):** $W_f = [-71;10]$

**b)** Für $x \to -\infty$ gilt $g(x) \to -\infty$, für $x \to \infty$ gilt $g(x) \to \infty$. Da $g$ stetig ist, wird jeder reelle Wert angenommen.

**Ergebnis b):** $W_g = \mathbb{R}$

**Typischer Fehler:** In a) werden nur die lokalen Extrempunkte verglichen, das ergibt fälschlich $[-22;10]$. Der Randwert $f(-4) = -71$ liegt deutlich tiefer als der Tiefpunkt.

### Aufgabe 4: Verkettete Funktionen (6 BE, ohne Hilfsmittel)

**a)** Innere Funktion: $x^2 - 2$ nimmt genau die Werte in $[-2;\infty[$ an, den kleinsten bei $x = 0$.

Die e-Funktion ist streng monoton steigend, die Reihenfolge der Grenzen bleibt also erhalten. Aus $-2$ wird $\mathrm{e}^{-2}$, und dieser Wert wird angenommen. Nach oben sind die Werte unbeschränkt.

**Ergebnis a):** $W_f = [\mathrm{e}^{-2};\infty[$

**b)** Innere Funktion: $9 - x^2$ nimmt für $-3 \leq x \leq 3$ genau die Werte in $[0;9]$ an, den kleinsten an den Rändern $-3$ und $3$, den größten bei $x = 0$.

Die Wurzelfunktion ist streng monoton steigend: $\sqrt{0} = 0$ und $\sqrt{9} = 3$.

**Ergebnis b):** $W_g = [0;3]$

**c)** Innere Funktion: $x^2 + 2$ nimmt genau die Werte in $[2;\infty[$ an, den kleinsten bei $x = 0$.

Der Kehrwert ist für positive Zahlen streng monoton fallend, die Grenzen vertauschen sich also. Aus dem kleinsten Wert $2$ wird der größte Wert $\frac{1}{2}$, der angenommen wird. Wächst der Nenner unbeschränkt, so strebt der Bruch gegen $0$. Dieser Wert wird nicht angenommen.

**Ergebnis c):** $W_h = \left]0;\frac{1}{2}\right]$

**Typischer Fehler:** In a) wird der Wertebereich $]0;\infty[$ der e-Funktion übernommen. Das gilt nur, wenn die innere Funktion alle reellen Werte annimmt. In c) werden die Grenzen nicht vertauscht.

## Stufe 2: Abiturniveau

### Aufgabe 5: Wertebereich und Anzahl der Lösungen (7 BE, ohne Hilfsmittel)

**a)** Produkt- und Kettenregel:

$$f'(x) = 1 \cdot \mathrm{e}^{-x} + (x + 1) \cdot (-1) \cdot \mathrm{e}^{-x} = -x \cdot \mathrm{e}^{-x}$$

$f'(x) = 0$ liefert $x = 0$. Für $x < 0$ ist $f'(x) > 0$, für $x > 0$ ist $f'(x) < 0$. Also steigt $f$ bis zur Stelle $0$ und fällt danach. Der größte Funktionswert ist $f(0) = 1 \cdot \mathrm{e}^0 = 1$.

Randverhalten: Für $x \to -\infty$ gilt $x + 1 \to -\infty$ und $\mathrm{e}^{-x} \to \infty$, also $f(x) \to -\infty$. Für $x \to \infty$ gilt $f(x) \to 0$, weil die e-Funktion schneller fällt, als $x + 1$ wächst.

Da $f$ stetig ist, werden schon links von der Stelle $0$ alle Werte unterhalb von $1$ angenommen.

**Ergebnis a):** $W_f = ]-\infty;1]$

**b)** In $]-\infty;0]$ steigt $f$ streng monoton und nimmt jeden Wert aus $]-\infty;1]$ genau einmal an.

In $]0;\infty[$ fällt $f$ streng monoton von $1$ gegen $0$ und nimmt jeden Wert aus $]0;1[$ genau einmal an.

Die Anzahl der Lösungen ergibt sich aus beiden Teilen zusammen.

**Ergebnis b):** keine Lösung für $c > 1$, genau eine Lösung für $c = 1$ und für $c \leq 0$, genau zwei Lösungen für $0 < c < 1$

**Typischer Fehler:** Der Grenzwert $0$ für $x \to \infty$ wird als untere Grenze des Wertebereichs genommen, das ergibt fälschlich $]0;1]$. Der Funktionswert $f(-2) = -\mathrm{e}^2$ zeigt, dass auch negative Werte vorkommen.

### Aufgabe 6: Lücke im Wertebereich (7 BE, ohne Hilfsmittel)

**a)** Quotientenregel:

$$f'(x) = \frac{2x \cdot (x - 1) - (x^2 + 3) \cdot 1}{(x - 1)^2} = \frac{x^2 - 2x - 3}{(x - 1)^2} = \frac{(x + 1) \cdot (x - 3)}{(x - 1)^2}$$

$f'(x) = 0$ liefert $x = -1$ oder $x = 3$.

Der Nenner ist positiv, das Vorzeichen bestimmt der Zähler: positiv für $x < -1$, negativ für $-1 < x < 3$ mit Ausnahme der Definitionslücke $1$, positiv für $x > 3$. Bei $-1$ wechselt $f'$ von plus nach minus, bei $3$ von minus nach plus.

Funktionswerte: $f(-1) = \frac{4}{-2} = -2$ und $f(3) = \frac{12}{2} = 6$.

**Ergebnis a):** Hochpunkt $H(-1 \mid -2)$, Tiefpunkt $T(3 \mid 6)$

**b)** Der Zähler ist stets positiv und strebt für $x \to 1$ gegen $4$. Das Vorzeichen des Nenners entscheidet:

- $f(x) \to -\infty$ für $x \to 1^-$ und $f(x) \to \infty$ für $x \to 1^+$
- $f(x) \to -\infty$ für $x \to -\infty$ und $f(x) \to \infty$ für $x \to \infty$, weil der Zählergrad um eins größer ist als der Nennergrad

Für $x < 1$ steigt $f$ bis zum Wert $-2$ und fällt danach. Dort werden genau die Werte in $]-\infty;-2]$ angenommen.

Für $x > 1$ fällt $f$ bis zum Wert $6$ und steigt danach. Dort werden genau die Werte in $[6;\infty[$ angenommen.

Zwischen $-2$ und $6$ liegen keine Funktionswerte.

**Ergebnis b):** $f(x) \to -\infty$ für $x \to -\infty$, $f(x) \to -\infty$ für $x \to 1^-$, $f(x) \to \infty$ für $x \to 1^+$, $f(x) \to \infty$ für $x \to \infty$, $W_f = ]-\infty;-2] \cup [6;\infty[$

**Typischer Fehler:** Weil $f$ gegen $-\infty$ und gegen $\infty$ strebt, wird $\mathbb{R}$ als Wertebereich angegeben. Dieser Schluss gilt nur für stetige Funktionen auf einem Intervall. Hier trennt die Definitionslücke zwei Äste, die getrennt untersucht werden müssen. Dass der Hochpunkt tiefer liegt als der Tiefpunkt, ist kein Rechenfehler.

### Aufgabe 7: Jeder Wert genau einmal (5 BE, ohne Hilfsmittel)

**a)** Funktionswerte an den Rändern: $f(1) = 1 + \ln(1) = 1$ und $f(\mathrm{e}) = \mathrm{e} + \ln(\mathrm{e}) = \mathrm{e} + 1$.

Mindestens einmal: $f$ ist stetig, nach dem Zwischenwertsatz wird jeder Wert zwischen $1$ und $\mathrm{e} + 1$ angenommen.

Höchstens einmal: $f'(x) = 1 + \frac{1}{x}$ ist für $x > 0$ positiv, also ist $f$ streng monoton steigend. Kein Wert kann zweimal vorkommen.

**Ergebnis a):** Die Funktion ist stetig und streng monoton steigend, und ihre Randwerte sind die Grenzen des angegebenen Intervalls.

**b)** Für $x \to 0^+$ gilt $\ln(x) \to -\infty$ und damit $f(x) \to -\infty$. Für $x \to \infty$ wachsen beide Summanden unbeschränkt, also $f(x) \to \infty$. Da $f$ stetig ist, wird jeder reelle Wert angenommen.

**Ergebnis b):** $W_f = \mathbb{R}$

**Typischer Fehler:** In a) wird nur die Monotonie genannt. Sie zeigt, dass kein Wert doppelt vorkommt, aber nicht, dass jeder Wert vorkommt. Dafür braucht man Stetigkeit und Randwerte.

### Aufgabe 8: Fallschirmsprung (8 BE, mit Hilfsmitteln)

**a)** Kettenregel:

$$v'(t) = 50 \cdot 0{,}2 \cdot \mathrm{e}^{-0{,}2t} = 10 \cdot \mathrm{e}^{-0{,}2t}$$

Die e-Funktion hat nur positive Werte, also ist $v'(t) > 0$ für alle $t \geq 0$, und $v$ steigt streng monoton.

Kleinster Wert am linken Rand: $v(0) = 50 \cdot (1 - 1) = 0$.

Für $t \to \infty$ gilt $\mathrm{e}^{-0{,}2t} \to 0$, also $v(t) \to 50$. Dieser Wert wird wegen der strengen Monotonie nicht angenommen.

**Ergebnis a):** Die Ableitung ist überall positiv, also steigt $v$ streng monoton. $W_v = [0;50[$

**b)** Aus $v(t) = 50$ würde $1 - \mathrm{e}^{-0{,}2t} = 1$ folgen, also $\mathrm{e}^{-0{,}2t} = 0$. Diese Gleichung hat keine Lösung. Der Wert $50$ ist nur Grenzwert: Die Geschwindigkeit kommt ihm im Modell beliebig nahe, erreicht ihn aber nicht.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Da $v$ stetig ist und streng monoton steigt, werden genau die Werte von $v(0)$ bis $v(15)$ angenommen. Beide Grenzen gehören dazu.

$$v(15) = 50 \cdot \left(1 - \mathrm{e}^{-3}\right) = 50 - 50\mathrm{e}^{-3} \approx 47{,}5$$

**Ergebnis c):** Es treten die Geschwindigkeiten in $\left[0;50 - 50\mathrm{e}^{-3}\right]$ auf, angegeben in Metern pro Sekunde. Der größte Wert ist $v(15) = 50 - 50\mathrm{e}^{-3} \approx 47{,}5$ Meter pro Sekunde.

**Typischer Fehler:** Die Klammer bei $50$ wird in a) geschlossen, weil der Taschenrechner für große $t$ den Wert $50$ anzeigt. Das ist eine Rundung des Geräts. In c) ist die Klammer dagegen geschlossen, weil der Zeitpunkt $15$ zum Zeitraum gehört.

## Stufe 3: Knifflig

### Aufgabe 9: Wertebereich in Abhängigkeit von einem Parameter (6 BE, ohne Hilfsmittel)

**a)** Quadratische Ergänzung:

$$f_a(x) = x^2 - 2ax + 3a = (x - a)^2 + 3a - a^2$$

Die Parabel ist nach oben geöffnet, ihr Scheitelpunkt ist $(a \mid 3a - a^2)$. Der kleinste Wert ist $3a - a^2$, nach oben sind die Werte unbeschränkt.

**Ergebnis a):** $W = [3a - a^2;\infty[$

**b)** Der kleinste Wert muss $2$ sein: $3a - a^2 = 2$, also $a^2 - 3a + 2 = 0$. Faktorisieren liefert $(a - 1) \cdot (a - 2) = 0$.

**Ergebnis b):** $a_1 = 1$, $a_2 = 2$

**c)** Der kleinste Wert müsste $3$ sein: $3a - a^2 = 3$, also $a^2 - 3a + 3 = 0$. Die Diskriminante ist $(-3)^2 - 4 \cdot 1 \cdot 3 = -3 < 0$. Die Gleichung hat keine reelle Lösung.

Ebenso möglich: Der Term $3a - a^2$ beschreibt in Abhängigkeit von $a$ eine nach unten geöffnete Parabel mit den Nullstellen $0$ und $3$. Ihr größter Wert liegt bei $a = \frac{3}{2}$ und beträgt $\frac{9}{2} - \frac{9}{4} = \frac{9}{4} < 3$.

**Ergebnis c):** Die Bedingung für den kleinsten Funktionswert führt auf eine quadratische Gleichung mit negativer Diskriminante, also gibt es keinen solchen Parameterwert.

**Typischer Fehler:** Als kleinster Wert wird $3a$ abgelesen, also der Funktionswert bei $x = 0$. Der Scheitelpunkt liegt aber bei $x = a$, erst die quadratische Ergänzung zeigt den kleinsten Wert.

### Aufgabe 10: Aussagen beurteilen (4 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $f(x) = \left(\sin(x)\right)^2$ und $g(x) = \left(\cos(x)\right)^2$ haben beide den Wertebereich $[0;1]$. Für jedes $x$ gilt aber $\left(\sin(x)\right)^2 + \left(\cos(x)\right)^2 = 1$. Die Funktion $s$ hat also nur den einen Wert $1$.

Der Wert $2$ wird nur angenommen, wenn $f$ und $g$ ihren größten Wert an derselben Stelle haben.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Die Funktion $f$ nimmt genau die Werte von $-2$ bis $3$ an. Der Betrag lässt die Werte aus $[0;3]$ unverändert, also kommen alle diese Werte bei $b$ vor. Aus den Werten in $[-2;0[$ werden die Werte in $]0;2]$. Diese liegen bereits in $[0;3]$. Weitere Werte gibt es nicht.

**Ergebnis b):** Die Aussage ist wahr.

**Typischer Fehler:** In b) wird der Betrag nur auf die Grenzen angewendet, das ergibt fälschlich $[2;3]$. Der Betrag ist auf $[-2;3]$ nicht monoton, deshalb genügt es nicht, die Grenzen einzusetzen.

### Aufgabe 11: Welche Steigungen kommen vor? (7 BE, ohne Hilfsmittel)

**a)** Produkt- und Kettenregel:

$$f'(x) = 2x \cdot \mathrm{e}^{-x} - (x^2 + 1) \cdot \mathrm{e}^{-x} = -(x^2 - 2x + 1) \cdot \mathrm{e}^{-x} = -(x - 1)^2 \cdot \mathrm{e}^{-x}$$

Das Quadrat ist nie negativ und die e-Funktion stets positiv, also ist $f'(x) \leq 0$ für alle $x$. Der größte Wert ist $f'(1) = 0$, er wird angenommen.

Für $x \to -\infty$ wachsen $(x - 1)^2$ und $\mathrm{e}^{-x}$ unbeschränkt, also gilt $f'(x) \to -\infty$. Da $f'$ stetig ist, werden alle Werte bis $0$ angenommen.

**Ergebnis a):** Ableiten und Ausklammern liefert den angegebenen Term. $W_{f'} = ]-\infty;0]$

**b)** Gesucht sind die Werte $m$, die $f'$ genau dreimal annimmt. Dazu wird die Monotonie von $f'$ mit $f''(x) = (x - 1) \cdot (x - 3) \cdot \mathrm{e}^{-x}$ untersucht. $f''$ ist positiv für $x < 1$, negativ für $1 < x < 3$ und positiv für $x > 3$.

- In $]-\infty;1]$ steigt $f'$ von $-\infty$ bis $f'(1) = 0$.
- In $[1;3]$ fällt $f'$ von $0$ bis $f'(3) = -(3 - 1)^2 \cdot \mathrm{e}^{-3} = -4\mathrm{e}^{-3}$.
- In $[3;\infty[$ steigt $f'$ wieder und strebt für $x \to \infty$ gegen $0$, ohne diesen Wert anzunehmen.

Alle drei Teile nehmen genau die Werte zwischen $-4\mathrm{e}^{-3}$ und $0$ gemeinsam an. Für $m = -4\mathrm{e}^{-3}$ gibt es nur zwei Stellen, weil sich der zweite und der dritte Teil an der Stelle $3$ treffen. Für $m = 0$ gibt es nur die Stelle $1$.

**Ergebnis b):** $m \in ]-4\mathrm{e}^{-3};0[$

**Typischer Fehler:** Es wird die Anzahl der Lösungen von $f(x) = m$ statt von $f'(x) = m$ untersucht. Außerdem wird oft übersehen, dass $f'$ sich für $x \to \infty$ wieder der $0$ nähert, und deshalb nur mit zwei Stellen gerechnet.
