# Lösungen zu Rezept 02: Tangente und Normale

> Lösungen zum [Übungssatz 02](../02_tangente_normale.md). Verfahren: [Rezept 02: Tangente und Normale](../../rezepte/02_tangente_normale.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Tangente an einer gegebenen Stelle (5 BE, ohne Hilfsmittel)

**a)** Berührpunkt: $f(2) = 8 - 2 = 6$.

Ableitung und Steigung:

$$f'(x) = 4x + \frac{4}{x^2}$$

$$f'(2) = 8 + 1 = 9$$

Tangente: $y = 9 \cdot (x - 2) + 6 = 9x - 12$

**Ergebnis a):** $y = 9x - 12$

**b)** Berührpunkt: $g(4) = \sqrt{9} = 3$.

Ableitung mit der Kettenregel und Steigung:

$$g'(x) = \frac{1}{2 \cdot \sqrt{2x + 1}} \cdot 2 = \frac{1}{\sqrt{2x + 1}}$$

$$g'(4) = \frac{1}{\sqrt{9}} = \frac{1}{3}$$

Tangente: $y = \frac{1}{3} \cdot (x - 4) + 3 = \frac{1}{3}x + \frac{5}{3}$

**Ergebnis b):** $y = \frac{1}{3}x + \frac{5}{3}$

**Typischer Fehler:** In der Punkt-Steigungs-Form wird der Abzug der Berührstelle vergessen und in a) fälschlich $y = 9x + 6$ notiert. Probe: Beim Einsetzen von $2$ muss die $y$-Koordinate $6$ des Berührpunkts herauskommen. In b) wird die innere Ableitung $2$ vergessen.

### Aufgabe 2: Tangente und Normale (5 BE, ohne Hilfsmittel)

**a)** Ableitung:

$$f'(x) = \frac{2}{x - 1}$$

$$f'(2) = \frac{2}{1} = 2$$

Tangente durch $P(2 \mid 0)$: $y = 2 \cdot (x - 2) = 2x - 4$

Die Normale hat die Steigung $-\frac{1}{2}$, denn das Produkt der Steigungen muss $-1$ ergeben: $y = -\frac{1}{2} \cdot (x - 2) = -\frac{1}{2}x + 1$

**Ergebnis a):** Tangente $y = 2x - 4$, Normale $y = -\frac{1}{2}x + 1$

**b)** Die Tangente schneidet die $y$-Achse bei $-4$, die Normale bei $1$. Die Dreiecksseite auf der $y$-Achse hat also die Länge $1 - (-4) = 5$. Die dritte Ecke ist $P$, die zugehörige Höhe ist der Abstand von $P$ zur $y$-Achse, also $2$.

$$A = \frac{1}{2} \cdot 5 \cdot 2 = 5$$

**Ergebnis b):** $A = 5$

**Typischer Fehler:** Für die Normale wird nur das Vorzeichen geändert (Steigung $-2$) oder nur der Kehrwert gebildet (Steigung $\frac{1}{2}$). Kontrolle: Das Produkt der beiden Steigungen muss $-1$ sein.

### Aufgabe 3: Tangenten mit gegebener Steigung (6 BE, ohne Hilfsmittel)

**a)** Ableitung: $f'(x) = 3x^2 - 6x - 5$.

Bedingung $f'(x) = 4$:

$$3x^2 - 6x - 9 = 0$$

Division durch $3$ ergibt $x^2 - 2x - 3 = 0$, faktorisiert $(x + 1) \cdot (x - 3) = 0$. Die Berührstellen sind $x = -1$ und $x = 3$.

Berührpunkte: $f(-1) = -1 - 3 + 5 = 1$ und $f(3) = 27 - 27 - 15 = -15$.

Tangente im Punkt $(-1 \mid 1)$: $y = 4 \cdot (x + 1) + 1 = 4x + 5$

Tangente im Punkt $(3 \mid -15)$: $y = 4 \cdot (x - 3) - 15 = 4x - 27$

**Ergebnis a):** $y = 4x + 5$, $y = 4x - 27$

**b)** Quadratische Ergänzung:

$$f'(x) = 3x^2 - 6x - 5 = 3 \cdot (x - 1)^2 - 8$$

Wegen $3 \cdot (x - 1)^2 \geq 0$ ist $f'(x) \geq -8$ für alle $x \in \mathbb{R}$. Der Wert $-9$ wird von $f'$ nicht angenommen.

**Ergebnis b):** Die Werte der Ableitung sind nie kleiner als minus acht, also kommt die angegebene Steigung nicht vor.

**Typischer Fehler:** In a) wird $f(x) = 4$ statt $f'(x) = 4$ gelöst, oder die $y$-Koordinaten der Berührpunkte werden mit $f'$ berechnet. Den zweiten Fehler erkennt man daran, dass beide Berührpunkte dann dieselbe $y$-Koordinate $4$ haben.

### Aufgabe 4: Waagrechte Tangente (4 BE, ohne Hilfsmittel)

**a)** Ableitung:

$$f'(x) = 1 - \frac{4}{x^2}$$

$$f'(2) = 1 - \frac{4}{4} = 0$$

Die Tangente im Punkt $P(2 \mid 4)$ hat die Steigung null, verläuft also parallel zur $x$-Achse. Alle ihre Punkte haben dieselbe $y$-Koordinate wie $P$.

**Ergebnis a):** $y = 4$

**b)** Die Normale steht senkrecht auf einer waagrechten Geraden, verläuft also parallel zur $y$-Achse durch $P$. Alle ihre Punkte haben die $x$-Koordinate $2$. Eine solche Gerade hat keine Steigung. In der Formel zeigt sich das daran, dass durch $f'(2) = 0$ geteilt werden müsste.

**Ergebnis b):** $x = 2$. Die Formel würde eine Division durch null verlangen, denn eine zur $y$-Achse parallele Gerade besitzt keine Steigung.

**Typischer Fehler:** Es wird behauptet, dass es keine Normale gibt, oder die Steigung der Normale wird mit null angegeben. Eine Gerade mit Steigung null wäre aber die Tangente selbst.

## Stufe 2: Abiturniveau

### Aufgabe 5: Tangenten von einem Punkt außerhalb des Graphen (6 BE, ohne Hilfsmittel)

**a)** $f(2) = 4 - 4 + 3 = 3$, und dieser Wert ist von $-1$ verschieden.

**Ergebnis a):** Der Funktionswert an der Stelle zwei stimmt nicht mit der $y$-Koordinate von $P$ überein.

**b)** Die Berührstelle heißt $a$. Mit $f'(x) = 2x - 2$ lautet die Tangente an der Stelle $a$:

$$y = (2a - 2) \cdot (x - a) + a^2 - 2a + 3$$

Einsetzen von $P(2 \mid -1)$:

$$-1 = (2a - 2) \cdot (2 - a) + a^2 - 2a + 3$$

Ausmultiplizieren: $(2a - 2) \cdot (2 - a) = -2a^2 + 6a - 4$. Damit wird die Bedingung zu

$$-1 = -a^2 + 4a - 1$$

Also ist $a^2 - 4a = 0$, faktorisiert $a \cdot (a - 4) = 0$. Die Berührstellen sind $a = 0$ und $a = 4$.

Berührstelle $0$: $f(0) = 3$ und $f'(0) = -2$, also $y = -2x + 3$.

Berührstelle $4$: $f(4) = 16 - 8 + 3 = 11$ und $f'(4) = 8 - 2 = 6$, also $y = 6 \cdot (x - 4) + 11 = 6x - 13$.

Probe mit $P$: $-2 \cdot 2 + 3 = -1$ und $6 \cdot 2 - 13 = -1$.

**Ergebnis b):** Berührpunkt $B_1(0 \mid 3)$ mit der Tangente $y = -2x + 3$, Berührpunkt $B_2(4 \mid 11)$ mit der Tangente $y = 6x - 13$

**Typischer Fehler:** $P$ wird als Berührpunkt behandelt und die Steigung $f'(2) = 2$ verwendet. Die Gerade durch $P$ mit dieser Steigung berührt den Graphen nicht. Teil a) ist der Hinweis darauf, dass die Berührstelle erst berechnet werden muss.

### Aufgabe 6: Tangenten an den Graphen einer e-Funktion (7 BE, ohne Hilfsmittel)

**a)** Kettenregel:

$$f'(x) = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}x}$$

Tangente im Punkt $(a \mid f(a))$ mit der Steigung $f'(a) = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a}$:

$$y = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot (x - a) + \mathrm{e}^{\frac{1}{2}a}$$

Im zweiten Summanden wird der Faktor $\frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a}$ sichtbar gemacht, denn $\mathrm{e}^{\frac{1}{2}a} = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot 2$. Ausklammern ergibt

$$y = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot (x - a) + \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot 2 = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot (x - a + 2)$$

**Ergebnis a):** Berührpunkt und Ableitung in die Punkt-Steigungs-Form eingesetzt ergeben nach dem Ausklammern die angegebene Gleichung.

**b)** Einsetzen von $(0 \mid 0)$ in die Gleichung aus a):

$$0 = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot (-a + 2)$$

Wegen $\mathrm{e}^{\frac{1}{2}a} > 0$ muss $-a + 2 = 0$ gelten, also $a = 2$. Einsetzen von $a = 2$ in die Gleichung aus a) liefert $y = \frac{1}{2} \cdot \mathrm{e} \cdot x$.

**Ergebnis b):** $y = \frac{\mathrm{e}}{2} \cdot x$

**c)** Schnitt mit der $x$-Achse: $y = 0$. Der Faktor $\frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a}$ ist positiv, also muss $x - a + 2 = 0$ gelten. Der Punkt $S$ hat somit die $x$-Koordinate $a - 2$. Der Berührpunkt hat die $x$-Koordinate $a$. Der Unterschied ist

$$a - (a - 2) = 2$$

und hängt nicht von $a$ ab.

**Ergebnis c):** Die Tangente schneidet die $x$-Achse stets zwei Einheiten links von der Berührstelle, unabhängig vom Parameter.

**Typischer Fehler:** In b) wird $x = 0$ als Berührstelle eingesetzt. Die Tangente soll zwar durch den Ursprung verlaufen, der Ursprung liegt aber nicht auf dem Graphen, denn $f(0) = 1$.

### Aufgabe 7: Rampe am Hang (11 BE, mit Hilfsmitteln)

**a)** Kettenregel:

$$h'(x) = 10 \cdot (-0{,}01x) \cdot \mathrm{e}^{-0{,}005x^2} = -0{,}1x \cdot \mathrm{e}^{-0{,}005x^2}$$

$$h'(20) = -2 \cdot \mathrm{e}^{-2} \approx -0{,}271$$

Für die Größe $\alpha$ des Neigungswinkels zählt der Betrag der Steigung: $\tan(\alpha) = 2 \cdot \mathrm{e}^{-2}$. Mit dem Taschenrechner ergibt sich $\alpha \approx 15{,}1^\circ$.

**Ergebnis a):** $\alpha \approx 15{,}1^\circ$

**b)** „Ohne Knick" bedeutet, dass die Gerade die Tangente im Punkt $B$ ist.

$$h(10) = 10 \cdot \mathrm{e}^{-0{,}5} \approx 6{,}07$$

$$h'(10) = -1 \cdot \mathrm{e}^{-0{,}5} = -\mathrm{e}^{-0{,}5} \approx -0{,}61$$

Gleichung der Geraden:

$$y = -\mathrm{e}^{-0{,}5} \cdot (x - 10) + 10 \cdot \mathrm{e}^{-0{,}5} = -\mathrm{e}^{-0{,}5} \cdot x + 20 \cdot \mathrm{e}^{-0{,}5}$$

Ausgeklammert ist $y = \mathrm{e}^{-0{,}5} \cdot (20 - x)$. Die Gerade schneidet die $x$-Achse also bei $20$.

**Ergebnis b):** $y = -\mathrm{e}^{-0{,}5} \cdot x + 20 \cdot \mathrm{e}^{-0{,}5}$, Ende der Rampe bei $x = 20$

**c)** Zweite Ableitung mit der Produktregel:

$$h''(x) = -0{,}1 \cdot \mathrm{e}^{-0{,}005x^2} - 0{,}1x \cdot (-0{,}01x) \cdot \mathrm{e}^{-0{,}005x^2} = (0{,}001x^2 - 0{,}1) \cdot \mathrm{e}^{-0{,}005x^2}$$

Für $x > 10$ ist $0{,}001x^2 - 0{,}1 > 0$, also $h''(x) > 0$. Der Graph von $h$ ist für $x \geq 10$ linksgekrümmt und verläuft deshalb rechts von $B$ oberhalb der Tangente in $B$. Die Rampe liegt also zwischen $x = 10$ und $x = 20$ tiefer als die Oberfläche des Hügels.

**Ergebnis c):** Rechts von $B$ ist der Graph linksgekrümmt und verläuft oberhalb seiner Tangente. Die Rampe liegt dort unter der Hügeloberfläche, also muss Erde abgetragen werden.

**d)** Die Stange liegt auf der Normale in $B$. Deren Steigung ist der negative Kehrwert von $h'(10)$, also

$$\frac{1}{\mathrm{e}^{-0{,}5}} = \mathrm{e}^{0{,}5}$$

Geht man vom Punkt $B$ um $d$ nach rechts, so geht man auf der Normale um $\mathrm{e}^{0{,}5} \cdot d$ nach oben. Nach dem Satz des Pythagoras gilt für die Länge $2$:

$$d^2 + \mathrm{e} \cdot d^2 = 4$$

Mit $d > 0$ (oberes Ende) folgt $d = \frac{2}{\sqrt{1 + \mathrm{e}}} \approx 1{,}037$.

Koordinaten des Endpunkts:

$$10 + \frac{2}{\sqrt{1 + \mathrm{e}}} \approx 11{,}04$$

$$10 \cdot \mathrm{e}^{-0{,}5} + \mathrm{e}^{0{,}5} \cdot \frac{2}{\sqrt{1 + \mathrm{e}}} \approx 7{,}78$$

**Ergebnis d):** $E(\approx 11{,}04 \mid \approx 7{,}78)$

**Typischer Fehler:** In d) werden die $2\,\mathrm{m}$ senkrecht nach oben statt senkrecht zum Hang abgetragen, dann bleibt die $x$-Koordinate fälschlich bei $10$. In a) liefert der Taschenrechner im Bogenmaß den Wert $0{,}26$ statt der Gradzahl.

### Aufgabe 8: Gemeinsame Tangente zweier Graphen (5 BE, ohne Hilfsmittel)

**a)** Berühren verlangt gleiche Funktionswerte und gleiche Ableitungen.

Funktionswerte: $f(1) = 1 - 1 + 2 = 2$ und $g(1) = 1 - 1 + 2 = 2$.

Ableitungen: $f'(x) = 3x^2 - 2x$ und $g'(x) = 2x - 1$. Damit ist $f'(1) = 3 - 2 = 1$ und $g'(1) = 2 - 1 = 1$.

Beides stimmt überein, die Graphen berühren sich im Punkt $(1 \mid 2)$. Gemeinsame Tangente: $y = 1 \cdot (x - 1) + 2 = x + 1$

**Ergebnis a):** $y = x + 1$. An der Stelle eins stimmen die Funktionswerte und die Ableitungen überein.

**b)** Gleichsetzen der Terme:

$$x^3 - x^2 + 2 = x^2 - x + 2$$

$$x^3 - 2x^2 + x = 0$$

$$x \cdot (x - 1)^2 = 0$$

Neben der Berührstelle $1$ gibt es die Schnittstelle $0$ mit $f(0) = g(0) = 2$.

Dort gilt $f'(0) = 0$ und $g'(0) = -1$. Die Steigungen sind verschieden, also schneiden sich die Graphen dort, ohne sich zu berühren.

**Ergebnis b):** $S(0 \mid 2)$. Dort berühren sich die Graphen nicht, weil die Ableitungen verschieden sind.

**Typischer Fehler:** In a) wird nur die Gleichheit der Funktionswerte oder nur die der Ableitungen geprüft. Gleiche Ableitungen allein bedeuten parallele Tangenten, gleiche Funktionswerte allein nur einen gemeinsamen Punkt.

## Stufe 3: Knifflig

### Aufgabe 9: Senkrechte Tangenten an eine Parabel (6 BE, ohne Hilfsmittel)

**a)** Mit $f'(x) = \frac{1}{2}x$ lautet die Tangente an der Stelle $u$:

$$y = \frac{u}{2} \cdot (x - u) + \frac{u^2}{4} = \frac{u}{2} \cdot x - \frac{u^2}{4}$$

Ebenso ist $y = \frac{v}{2} \cdot x - \frac{v^2}{4}$ die Tangente an der Stelle $v$. Gleichsetzen:

$$\frac{u}{2} \cdot x - \frac{u^2}{4} = \frac{v}{2} \cdot x - \frac{v^2}{4}$$

Sortieren und Multiplizieren mit $4$:

$$2ux - 2vx = u^2 - v^2$$

Links lässt sich $2 \cdot (u - v)$ ausklammern, rechts gilt die dritte binomische Formel $u^2 - v^2 = (u - v) \cdot (u + v)$. Wegen $u \neq v$ darf durch $2 \cdot (u - v)$ geteilt werden, und es bleibt $x = \frac{u + v}{2}$.

**Ergebnis a):** Gleichsetzen der beiden Tangentengleichungen liefert genau die angegebene Stelle. Geteilt werden darf, weil die beiden Berührstellen verschieden sind.

**b)** Die $y$-Koordinate des Schnittpunkts erhält man durch Einsetzen in die Tangente an der Stelle $u$:

$$\frac{u}{2} \cdot \frac{u + v}{2} - \frac{u^2}{4} = \frac{u^2 + u \cdot v - u^2}{4} = \frac{u \cdot v}{4}$$

Die Tangenten stehen genau dann senkrecht aufeinander, wenn das Produkt ihrer Steigungen $-1$ ist:

$$\frac{u}{2} \cdot \frac{v}{2} = -1$$

Links steht $\frac{u \cdot v}{4}$, also genau die $y$-Koordinate des Schnittpunkts. Sie hat somit immer den Wert $-1$.

**Ergebnis b):** Das Produkt der beiden Steigungen ist gleich der $y$-Koordinate des Schnittpunkts, und bei senkrechten Tangenten hat dieses Produkt den Wert minus eins.

**Typischer Fehler:** Es wird nur ein Zahlenbeispiel gerechnet, etwa mit den Stellen $2$ und $-2$. „Zeigen Sie" verlangt den Nachweis für alle passenden Paare. In a) fehlt oft der Hinweis, warum durch $u - v$ geteilt werden darf.

### Aufgabe 10: Anzahl der Tangenten durch einen Punkt (6 BE, ohne Hilfsmittel)

**a)** Mit $f'(x) = 3x^2 - 6x$ lautet die Tangente an der Stelle $a$:

$$y = (3a^2 - 6a) \cdot (x - a) + a^3 - 3a^2$$

Sie verläuft genau dann durch $P_c(0 \mid c)$, wenn die Gleichung für $x = 0$ den Wert $c$ liefert:

$$c = (3a^2 - 6a) \cdot (-a) + a^3 - 3a^2 = -3a^3 + 6a^2 + a^3 - 3a^2 = -2a^3 + 3a^2$$

**Ergebnis a):** Einsetzen der Koordinaten des Punkts in die Tangentengleichung und Zusammenfassen liefert die angegebene Bedingung.

**b)** Gesucht sind die Werte $c$, für die die Gleichung aus a) genau drei Lösungen $a$ hat. Dazu untersucht man die Funktion $k$ mit $k(a) = -2a^3 + 3a^2$ und zählt, wie oft sie den Wert $c$ annimmt.

$$k'(a) = -6a^2 + 6a = -6a \cdot (a - 1)$$

$k'(a) = 0$ liefert $a = 0$ oder $a = 1$. Vorzeichen von $k'$: negativ für $a < 0$, positiv für $0 < a < 1$, negativ für $a > 1$. Also hat der Graph von $k$ einen Tiefpunkt bei $0$ und einen Hochpunkt bei $1$ mit $k(0) = 0$ und $k(1) = -2 + 3 = 1$.

Außerdem gilt $k(a) \to \infty$ für $a \to -\infty$ und $k(a) \to -\infty$ für $a \to \infty$.

- Für $c$ zwischen $0$ und $1$ wird der Wert $c$ in jedem der drei Monotoniebereiche genau einmal angenommen, das sind drei Berührstellen.
- Für $c = 0$ und für $c = 1$ sind es genau zwei Berührstellen.
- Für alle anderen Werte von $c$ ist es genau eine Berührstelle.

Verschiedene Berührstellen gehören zu verschiedenen Tangenten, also ist die Anzahl der Berührstellen gleich der Anzahl der Tangenten.

**Ergebnis b):** $c \in ]0;1[$

**Typischer Fehler:** Es wird versucht, die Gleichung dritten Grades nach $a$ aufzulösen. Gefragt ist nur die Anzahl der Lösungen, und die liest man an den Extremwerten von $k$ ab. Oft werden auch die Randwerte $0$ und $1$ mitgezählt, dort gibt es aber nur zwei Tangenten.

### Aufgabe 11: Aussagen beurteilen (4 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $p(x) = x^3 - x^2$ mit $p'(x) = 3x^2 - 2x$. Wegen $p(0) = 0$ und $p'(0) = 0$ ist die $x$-Achse die Tangente im Ursprung. Der Graph trifft die $x$-Achse aber auch bei $1$, denn $p(1) = 1 - 1 = 0$. Die Tangente hat also zwei Punkte mit dem Graphen gemeinsam.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Ist die Ableitung an der betrachteten Stelle null, so verläuft die Tangente waagrecht und die Normale parallel zur $y$-Achse. Ist die Ableitung dort eine Zahl $m \neq 0$, so hat die Normale die Steigung $-\frac{1}{m}$, und dieser Bruch ist nie null. In beiden Fällen ist die Normale nicht parallel zur $x$-Achse. Anders gesagt: Zu einer waagrechten Normale würde eine senkrechte Tangente gehören, und die gibt es bei einer überall differenzierbaren Funktion nicht.

**Ergebnis b):** Die Aussage ist wahr.

**Typischer Fehler:** In a) wird die Tangente als Gerade verstanden, die den Graphen „nur einmal trifft". Das gilt beim Kreis. Bei Funktionsgraphen beschreibt die Tangente nur das Verhalten in der Nähe des Berührpunkts.
