# Lösungen zu Rezept 06: Funktionenschar und Ortskurve

> Lösungen zum [Übungssatz 06](../06_funktionenschar.md). Verfahren: [Rezept 06: Funktionenschar und Ortskurve](../../rezepte/06_funktionenschar.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Tiefpunkte einer Parabelschar (5 BE, ohne Hilfsmittel)

**a)** Der Parameter $k$ wird beim Ableiten wie eine Zahl behandelt:

$$f_k'(x) = 2x + 2k$$

$f_k'(x) = 0$ liefert $x = -k$. Wegen $f_k''(x) = 2 > 0$ liegt dort ein Tiefpunkt vor. Funktionswert:

$$f_k(-k) = (-k)^2 + 2k \cdot (-k) + 9 = k^2 - 2k^2 + 9 = 9 - k^2$$

**Ergebnis a):** Tiefpunkt $T_k(-k \mid 9 - k^2)$

**b)** Aus $x = -k$ folgt $k = -x$. Einsetzen in $y = 9 - k^2$ ergibt $y = 9 - (-x)^2 = 9 - x^2$. Da $k$ alle reellen Zahlen durchläuft, kommt jede reelle Zahl als $x$-Koordinate vor.

**Ergebnis b):** $y = 9 - x^2$

**c)** Der Graph ist eine nach oben geöffnete Parabel. Sie hat genau dann einen einzigen Punkt mit der $x$-Achse gemeinsam, wenn ihr Tiefpunkt auf der $x$-Achse liegt: $9 - k^2 = 0$, also $k = 3$ oder $k = -3$.

**Ergebnis c):** $k_{1/2} = \pm 3$

**Typischer Fehler:** Beim Ableiten wird $2kx$ zu $2x$ oder $0$, weil $k$ als Variable behandelt wird. Kontrolle: Für $k = 1$ muss die Ableitung von $x^2 + 2x + 9$ entstehen, also $2x + 2$. In c) geht häufig der negative Wert von $k$ verloren.

### Aufgabe 2: Gemeinsame Punkte (5 BE, ohne Hilfsmittel)

**a)** Für zwei verschiedene Parameterwerte $a$ und $b$ werden die Funktionsterme gleichgesetzt:

$$x^3 + ax^2 - 4ax = x^3 + bx^2 - 4bx$$

Alles auf eine Seite bringen und ausklammern:

$$(a - b) \cdot x^2 - 4 \cdot (a - b) \cdot x = 0$$

$$(a - b) \cdot x \cdot (x - 4) = 0$$

Wegen $a \neq b$ ist der erste Faktor nicht null. Es bleiben $x = 0$ und $x = 4$.

Funktionswerte: $f_a(0) = 0$ und $f_a(4) = 64 + 16a - 16a = 64$. Beide Werte hängen nicht von $a$ ab, also liegen die Punkte auf jedem Graphen der Schar.

**Ergebnis a):** $P_1(0 \mid 0)$, $P_2(4 \mid 64)$

**b)** $f_a'(x) = 3x^2 + 2ax - 4a$, also $f_a'(0) = -4a$. Die Bedingung $-4a = 8$ ergibt $a = -2$.

**Ergebnis b):** $a = -2$

**Typischer Fehler:** Beim Gleichsetzen wird durch $x$ geteilt, dadurch fehlt der Punkt im Ursprung. Oft werden auch nur zwei Zahlen für $a$ eingesetzt, ohne zu prüfen, dass der Funktionswert an der gefundenen Stelle für alle $a$ gleich ist.

### Aufgabe 3: Fallunterscheidung (5 BE, ohne Hilfsmittel)

**a)** Die Gleichung $x + \frac{k}{x} = 0$ wird mit $x \neq 0$ multipliziert: $x^2 + k = 0$, also $x^2 = -k$.

- Für $k < 0$ ist $-k > 0$, also gibt es die zwei Lösungen $\sqrt{-k}$ und $-\sqrt{-k}$. Beide sind von null verschieden und liegen im Definitionsbereich.
- Für $k > 0$ ist $-k < 0$, also gibt es keine Lösung.

**Ergebnis a):** zwei Nullstellen für $k < 0$, keine Nullstelle für $k > 0$

**b)** Ableitungen:

$$f_k'(x) = 1 - \frac{k}{x^2}$$

$$f_k''(x) = \frac{2k}{x^3}$$

Für $k < 0$ ist $-\frac{k}{x^2} > 0$ und damit $f_k'(x) > 1$ für alle $x \neq 0$. Die Ableitung hat keine Nullstelle, es gibt also keinen Extrempunkt.

Für $k > 0$ führt $f_k'(x) = 0$ auf $x^2 = k$, also auf die Stellen $\sqrt{k}$ und $-\sqrt{k}$. An der Stelle $\sqrt{k}$ ist $f_k''$ positiv, dort liegt ein Tiefpunkt. An der Stelle $-\sqrt{k}$ ist $f_k''$ negativ, dort liegt ein Hochpunkt.

Funktionswerte mit $\frac{k}{\sqrt{k}} = \sqrt{k}$ für $k > 0$: Der Funktionswert an der Stelle $\sqrt{k}$ ist $\sqrt{k} + \sqrt{k} = 2\sqrt{k}$. An der Stelle $-\sqrt{k}$ ist er $-\sqrt{k} - \sqrt{k} = -2\sqrt{k}$.

**Ergebnis b):** Für negative Parameterwerte hat die Ableitung keine Nullstelle, also gibt es keinen Extrempunkt. Für positive Parameterwerte: Hochpunkt $H_k\left(-\sqrt{k} \mid -2\sqrt{k}\right)$, Tiefpunkt $T_k\left(\sqrt{k} \mid 2\sqrt{k}\right)$

**Typischer Fehler:** Aus $x^2 = -k$ wird „keine Lösung“ geschlossen, weil ein Minuszeichen dasteht. Ob $-k$ negativ ist, hängt aber von $k$ ab. Kontrolle mit $k = -1$: $x^2 = 1$ hat zwei Lösungen.

### Aufgabe 4: Parameterwerte ablesen (4 BE, ohne Hilfsmittel)

**a)** Der Schnittpunkt mit der $y$-Achse liefert die Bedingung: $f_a(0) = 1 - 4a$.

- Graph I schneidet die $y$-Achse bei $3$: $1 - 4a = 3$, also $a = -\frac{1}{2}$.
- Graph II schneidet die $y$-Achse bei $-1$: $1 - 4a = -1$, also $a = \frac{1}{2}$.
- Graph III schneidet die $y$-Achse bei $-3$: $1 - 4a = -3$, also $a = 1$.

Kontrolle: Graph I ist nach unten geöffnet, passend zu $a < 0$. Graph III ist enger als Graph II.

**Ergebnis a):** Graph I: $a = -\frac{1}{2}$, Graph II: $a = \frac{1}{2}$, Graph III: $a = 1$

**b)** Der quadratische Summand entfällt genau für $a = 0$. Dann bleibt der konstante Term $1$.

**Ergebnis b):** $a = 0$, $y = 1$

**Typischer Fehler:** Der abgelesene $y$-Achsenabschnitt wird direkt als $a$ angegeben. Hier hängt er aber über $1 - 4a$ von $a$ ab. Die Öffnungsrichtung zeigt den Fehler sofort: Zu Graph I muss ein negativer Wert gehören.

## Stufe 2: Abiturniveau

### Aufgabe 5: Ortskurve der Wendepunkte (7 BE, ohne Hilfsmittel)

**a)** $f_a'(x) = 4x^3 - 4ax = 4x \cdot (x^2 - a)$

- Für $a \leq 0$ ist $x^2 - a \geq 0$ und höchstens an der Stelle $0$ gleich null. Das Vorzeichen von $f_a'$ stimmt für $x \neq 0$ mit dem von $x$ überein. Es gibt also genau einen Vorzeichenwechsel, und zwar bei $0$.
- Für $a > 0$ hat $f_a'$ die drei verschiedenen einfachen Nullstellen $0$, $\sqrt{a}$ und $-\sqrt{a}$, jeweils mit Vorzeichenwechsel.

**Ergebnis a):** eine Extremstelle für $a \leq 0$, drei Extremstellen für $a > 0$

**b)** $f_a''(x) = 12x^2 - 4a = 4 \cdot (3x^2 - a)$

$f_a''(x) = 0$ bedeutet $x^2 = \frac{a}{3}$. Für $a > 0$ sind das die zwei einfachen Nullstellen $\sqrt{\frac{a}{3}}$ und $-\sqrt{\frac{a}{3}}$ mit Vorzeichenwechsel von $f_a''$, also Wendestellen.

Für den Funktionswert wird $x^2 = \frac{a}{3}$ und $x^4 = \frac{a^2}{9}$ eingesetzt:

$$y = \frac{a^2}{9} - 2a \cdot \frac{a}{3} + 1 = \frac{a^2}{9} - \frac{6a^2}{9} + 1 = 1 - \frac{5a^2}{9}$$

**Ergebnis b):** $W_1\left(-\sqrt{\frac{a}{3}} \mid 1 - \frac{5a^2}{9}\right)$, $W_2\left(\sqrt{\frac{a}{3}} \mid 1 - \frac{5a^2}{9}\right)$

**c)** Aus $x^2 = \frac{a}{3}$ folgt $a = 3x^2$. Einsetzen:

$$y = 1 - \frac{5 \cdot (3x^2)^2}{9} = 1 - \frac{45x^4}{9} = 1 - 5x^4$$

Für $a > 0$ nimmt $\sqrt{\frac{a}{3}}$ alle positiven Werte an und $-\sqrt{\frac{a}{3}}$ alle negativen. Nur der Wert $0$ kommt nicht vor.

**Ergebnis c):** $y = 1 - 5x^4$ mit $x \neq 0$

**Typischer Fehler:** Die Ortskurve wird ohne Einschränkung angegeben. Der Punkt $(0 \mid 1)$ gehört nicht dazu, denn er würde $a = 0$ erfordern. Für $a = 0$ hat $x^4 + 1$ aber keinen Wendepunkt.

### Aufgabe 6: Logarithmusschar (9 BE, mit Hilfsmitteln)

**a)** $f_a'(x) = \frac{1}{x} - 2ax$

Für $x > 0$ ist $\frac{1}{x} > 0$. Für $a \leq 0$ ist außerdem $-2ax \geq 0$. Die Summe ist also positiv, $f_a'$ hat keine Nullstelle, und $f_a$ ist streng monoton steigend.

**Ergebnis a):** Die Ableitung ist im ganzen Definitionsbereich positiv, also gibt es keinen Extrempunkt.

**b)** Die Gleichung $\frac{1}{x} - 2ax = 0$ wird mit $x$ multipliziert: $1 - 2ax^2 = 0$, also $x^2 = \frac{1}{2a}$. Wegen $x > 0$ kommt nur die positive Lösung infrage:

$$x_E = \frac{1}{\sqrt{2a}}$$

$f_a''(x) = -\frac{1}{x^2} - 2a$ ist für $a > 0$ überall negativ, also liegt ein Hochpunkt vor.

Funktionswert mit $\ln\left(\frac{1}{\sqrt{2a}}\right) = -\frac{1}{2}\ln(2a)$ und $a \cdot \frac{1}{2a} = \frac{1}{2}$:

$$y_E = -\frac{1}{2}\ln(2a) - \frac{1}{2}$$

**Ergebnis b):** Hochpunkt $H_a\left(\frac{1}{\sqrt{2a}} \mid -\frac{1}{2}\ln(2a) - \frac{1}{2}\right)$

**c)** Aus $x^2 = \frac{1}{2a}$ folgt $a = \frac{1}{2x^2}$. Einsetzen in den Funktionsterm:

$$y = \ln(x) - \frac{1}{2x^2} \cdot x^2 = \ln(x) - \frac{1}{2}$$

Durchläuft $a$ alle positiven Zahlen, so nimmt $\frac{1}{\sqrt{2a}}$ alle positiven Werte an.

**Ergebnis c):** $y = \ln(x) - \frac{1}{2}$ mit $x > 0$

**d)** Berühren bedeutet: gemeinsamer Punkt mit der $x$-Achse und dort waagrechte Tangente. Eine waagrechte Tangente gibt es nur im Hochpunkt, dessen $y$-Koordinate muss also null sein:

$$-\frac{1}{2}\ln(2a) - \frac{1}{2} = 0$$

Daraus folgt $\ln(2a) = -1$, also $2a = \mathrm{e}^{-1}$ und

$$a = \frac{1}{2\mathrm{e}} \approx 0{,}18$$

**Ergebnis d):** $a = \frac{1}{2\mathrm{e}} \approx 0{,}18$

**Typischer Fehler:** Beim Vereinfachen von $\ln\left(\frac{1}{\sqrt{2a}}\right)$ geht das Minuszeichen oder der Faktor $\frac{1}{2}$ verloren. Einfacher ist es für die Ortskurve, $a$ direkt in den Funktionsterm einzusetzen. Damit lässt sich b) auch kontrollieren.

### Aufgabe 7: Wasserstrahl (9 BE, mit Hilfsmitteln)

**a)** Am Auftreffpunkt ist die Höhe null:

$$x \cdot \left(m - \frac{1 + m^2}{20} \cdot x\right) = 0$$

Die Lösung $x = 0$ gehört zur Düse. Der zweite Faktor ist null für $\frac{1 + m^2}{20} \cdot x = m$. Multiplikation mit $20$ und Division durch $1 + m^2$ ergeben $x = \frac{20m}{1 + m^2}$. Dieser Wert ist für $m > 0$ positiv.

**Ergebnis a):** Die von null verschiedene Nullstelle der Höhe ist die angegebene Entfernung.

**b)** Zu untersuchen ist $w(m) = \frac{20m}{1 + m^2}$ für $m > 0$. Quotientenregel nach der Variablen $m$:

$$w'(m) = \frac{20 \cdot (1 + m^2) - 20m \cdot 2m}{(1 + m^2)^2} = \frac{20 - 20m^2}{(1 + m^2)^2} = \frac{20 \cdot (1 - m^2)}{(1 + m^2)^2}$$

$w'(m) = 0$ liefert wegen $m > 0$ nur $m = 1$. Der Nenner ist positiv, also gilt $w'(m) > 0$ für $0 < m < 1$ und $w'(m) < 0$ für $m > 1$. Damit ist das Maximum global.

$$w(1) = \frac{20}{1 + 1} = 10$$

**Ergebnis b):** Für $m = 1$ ist die Entfernung am größten und beträgt $10\,\mathrm{m}$.

**c)** Bedingung: Für $x = 8$ ist die Höhe $1$. Mit $\frac{64}{20} = 3{,}2$ ergibt sich

$$8m - 3{,}2 \cdot (1 + m^2) = 1$$

$$3{,}2m^2 - 8m + 4{,}2 = 0$$

$$m_{1/2} = \frac{8 \pm \sqrt{64 - 4 \cdot 3{,}2 \cdot 4{,}2}}{2 \cdot 3{,}2} = \frac{8 \pm \sqrt{10{,}24}}{6{,}4} = \frac{8 \pm 3{,}2}{6{,}4}$$

Beide Werte sind positiv: $m_1 = \frac{4{,}8}{6{,}4} = 0{,}75$ und $m_2 = \frac{11{,}2}{6{,}4} = 1{,}75$. Der flachere und der steilere Strahl erfüllen beide die Bedingung.

**Ergebnis c):** $m_1 = 0{,}75$, $m_2 = 1{,}75$

**Typischer Fehler:** In b) wird $h_m$ nach $x$ abgeleitet. Das liefert die Stelle des höchsten Strahlpunkts, nicht den günstigsten Parameterwert. Gesucht ist das Maximum von $w$, die Variable ist hier $m$.

### Aufgabe 8: Zueinander senkrechte Graphen (5 BE, ohne Hilfsmittel)

**a)** Für $a \neq b$ wird gleichgesetzt: $\mathrm{e}^{ax} = \mathrm{e}^{bx}$. Die e-Funktion nimmt jeden Wert nur einmal an, also gilt $ax = bx$ und damit $(a - b) \cdot x = 0$. Wegen $a \neq b$ folgt $x = 0$. Der Funktionswert ist $f_a(0) = \mathrm{e}^0 = 1$, unabhängig von $a$.

**Ergebnis a):** $S(0 \mid 1)$

**b)** $f_a'(x) = a \cdot \mathrm{e}^{ax}$, also $f_a'(0) = a$. Der Graph $G_b$ hat im gemeinsamen Punkt entsprechend die Steigung $b$. Die Graphen schneiden sich senkrecht, wenn das Produkt der Steigungen $-1$ ist: $a \cdot b = -1$. Wegen $a \neq 0$ gibt es dafür genau eine Lösung.

**Ergebnis b):** $b = -\frac{1}{a}$

**c)** Es gilt $f_{-a}(x) = \mathrm{e}^{-ax} = f_a(-x)$. Das Ersetzen von $x$ durch $-x$ entspricht einer Spiegelung an der $y$-Achse.

**Ergebnis c):** Der Graph wird an der $y$-Achse gespiegelt.

**Typischer Fehler:** In b) wird $b = -a$ angegeben. Dann liegen die Graphen symmetrisch zur $y$-Achse, schneiden sich aber nur für $a = 1$ und $a = -1$ senkrecht. Entscheidend ist das Produkt der Steigungen, nicht ihr Vorzeichen.

## Stufe 3: Knifflig

### Aufgabe 9: Gemeinsamer Punkt und Ortskurve (7 BE, ohne Hilfsmittel)

**a)** Der Parameter wird ausgeklammert:

$$f_a(x) = x^2 + a \cdot (x + 1)$$

Für $x = -1$ entfällt $a$, der Funktionswert ist $f_a(-1) = 1 - a + a = 1$.

Nun sei $P(u \mid v)$ ein Punkt mit $u \neq -1$. Er liegt genau dann auf dem Graphen von $f_a$, wenn $u^2 + a \cdot (u + 1) = v$ gilt. Wegen $u + 1 \neq 0$ lässt sich diese Gleichung eindeutig nach $a$ auflösen:

$$a = \frac{v - u^2}{u + 1}$$

Es gibt also genau einen passenden Parameterwert.

**Ergebnis a):** $S(-1 \mid 1)$. Für jeden Punkt mit anderer $x$-Koordinate ist die Bedingung eine lineare Gleichung für den Parameter mit genau einer Lösung.

**b)** $f_a'(x) = 2x + a$ ist null für $x = -\frac{a}{2}$. Wegen $f_a''(x) = 2 > 0$ liegt dort der Tiefpunkt. Aus $x = -\frac{a}{2}$ folgt $a = -2x$. Einsetzen in den Funktionsterm:

$$y = x^2 + (-2x) \cdot x + (-2x) = -x^2 - 2x$$

Da $a$ alle reellen Zahlen durchläuft, kommt jede reelle Zahl als $x$-Koordinate vor.

**Ergebnis b):** $y = -x^2 - 2x$

**c)** Jeder Graph der Schar verläuft durch $S$. Sein Tiefpunkt ist der tiefste Punkt des Graphen und liegt deshalb höchstens so hoch wie $S$. Kein Punkt der Ortskurve liegt also höher als $S$.

Außerdem gehört $S$ selbst zur Ortskurve: Der Tiefpunkt hat die $x$-Koordinate $-\frac{a}{2}$, und für $a = 2$ ist das $-1$. Der einzige Punkt dieses Graphen mit der $x$-Koordinate $-1$ ist $S$, also ist $S$ dort der Tiefpunkt.

**Ergebnis c):** Kein Tiefpunkt liegt höher als der gemeinsame Punkt aller Graphen, und für einen Parameterwert ist dieser Punkt selbst der Tiefpunkt.

**Typischer Fehler:** In c) wird nur gezeigt, dass die Tiefpunkte nicht höher als $S$ liegen. Es fehlt der Nachweis, dass $S$ selbst ein Tiefpunkt ist. Ohne ihn könnte die Ortskurve ganz unterhalb von $S$ verlaufen.

### Aufgabe 10: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

**a)** Es gilt $h(x_0) = 0$. Einsetzen von $x_0$ ergibt für jeden Wert von $a$ den Funktionswert $g(x_0) + a \cdot 0 = g(x_0)$. Er hängt nicht von $a$ ab, also liegt der Punkt $(x_0 \mid g(x_0))$ auf jedem Graphen der Schar.

**Ergebnis a):** Die Aussage ist wahr.

**b)** Der Term $p_a(x)$ steht in Scheitelform. Der Graph ist eine nach unten geöffnete Parabel mit dem Hochpunkt $(a^2 \mid a^2)$. Dieser liegt zwar auf der Geraden, wegen $a^2 \geq 0$ kommen aber nur Punkte mit nicht negativen Koordinaten vor. Der Punkt $(-1 \mid -1)$ der Geraden ist zum Beispiel kein Hochpunkt.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Gegenbeispiel: die Schar $k_a$ mit $k_a(x) = (x - a)^2$. Für $a = 0$ und $a = 2$ schneiden sich die Graphen im Punkt $(1 \mid 1)$, denn $(1 - 0)^2 = 1$ und $(1 - 2)^2 = 1$. Für $a = 1$ ist der Funktionswert an der Stelle $1$ aber $(1 - 1)^2 = 0$. Dieser Graph verläuft nicht durch den Punkt.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** In b) wird der Parameter eliminiert, die Gleichung $y = x$ gefunden und die Aussage für wahr gehalten. Die Gleichung sagt nur, auf welcher Kurve die Hochpunkte liegen, nicht, dass jeder Punkt der Kurve erreicht wird.
