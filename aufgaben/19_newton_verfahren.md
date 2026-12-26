# Aufgaben zu Rezept 19: Newton-Verfahren

> Übungssatz zu [Rezept 19: Newton-Verfahren](../rezepte/19_newton_verfahren.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/19_newton_verfahren.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Die ersten Schritte (5 BE, ohne Hilfsmittel)

**a)** Gegeben ist die Funktion $f$ mit $f(x) = x^3 - 2x - 2$. Führen Sie den ersten Schritt des Newton-Verfahrens mit dem Startwert $x_0 = 2$ durch. *(2 BE)*

**b)** Gegeben ist die Funktion $g$ mit $g(x) = x^2 - 3$. Führen Sie die ersten beiden Schritte des Newton-Verfahrens mit dem Startwert $x_0 = 2$ durch. Geben Sie $x_1$ und $x_2$ als Brüche an. *(3 BE)*

### Aufgabe 2: Tangente und Näherungswert (5 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = x^2 - x - 3$.

**a)** Bestimmen Sie eine Gleichung der Tangente an den Graphen von $f$ an der Stelle $3$. *(2 BE)*

**b)** Berechnen Sie die Stelle, an der diese Tangente die $x$-Achse schneidet. *(1 BE)*

**c)** Begründen Sie allgemein, dass die Nullstelle der Tangente an der Stelle $x_0$ mit dem Wert $x_1$ des Newton-Verfahrens übereinstimmt, falls $f'(x_0) \neq 0$ gilt. *(2 BE)*

### Aufgabe 3: Genau eine Nullstelle (6 BE, mit Hilfsmitteln)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^3 + x - 4$.

**a)** Zeigen Sie, dass $f$ genau eine Nullstelle hat und dass diese zwischen $1$ und $2$ liegt. *(3 BE)*

**b)** Berechnen Sie mit zwei Schritten des Newton-Verfahrens und dem Startwert $1$ einen Näherungswert für diese Nullstelle. Runden Sie ihn auf drei Dezimalen. *(3 BE)*

### Aufgabe 4: Fehler finden (4 BE, ohne Hilfsmittel)

Für die Funktion $f$ mit $f(x) = x^2 - 5x + 5$ soll der erste Schritt des Newton-Verfahrens mit dem Startwert $x_0 = 4$ durchgeführt werden. Ein Schüler rechnet $x_1 = 4 - \frac{3}{1} = 1$.

**a)** Beschreiben Sie den Fehler und berechnen Sie den richtigen Wert von $x_1$. *(2 BE)*

**b)** Zeigen Sie, dass $f$ zwischen $3{,}6$ und dem richtigen Wert von $x_1$ eine Nullstelle hat. *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Schnittstelle zweier Graphen (7 BE, mit Hilfsmitteln)

Gegeben sind die in $\mathbb{R}^+$ definierten Funktionen $f$ mit $f(x) = \ln(x)$ und $g$ mit $g(x) = 3 - x$.

**a)** Begründen Sie, dass sich die Graphen von $f$ und $g$ in genau einem Punkt schneiden und dass dessen $x$-Koordinate zwischen $2$ und $3$ liegt. *(3 BE)*

**b)** Berechnen Sie mit zwei Schritten des Newton-Verfahrens und dem Startwert $2$ einen Näherungswert für die Schnittstelle. Runden Sie ihn auf drei Dezimalen. *(3 BE)*

**c)** Geben Sie mithilfe des Ergebnisses aus b) einen Näherungswert für die $y$-Koordinate des Schnittpunkts auf zwei Dezimalen genau an. *(1 BE)*

### Aufgabe 6: Straßenfest (10 BE, mit Hilfsmitteln)

Die Anzahl der Personen auf einem Straßenfest wird für $0 \leq t \leq 10$ modellhaft durch die Funktion $B$ mit $B(t) = 600t \cdot \mathrm{e}^{-0{,}5t}$ beschrieben. Dabei ist $t$ die Zeit in Stunden seit Beginn des Fests.

**a)** Bestimmen Sie den Zeitpunkt, zu dem die meisten Personen auf dem Fest sind, und geben Sie deren Anzahl auf ganze Personen gerundet an. *(4 BE)*

**b)** Zeigen Sie, dass die Anzahl der Personen zwischen dem Zeitpunkt $t = 7$ und dem Zeitpunkt $t = 8$ auf den Wert $100$ sinkt. *(2 BE)*

**c)** Bestimmen Sie für diesen Zeitpunkt einen Näherungswert, indem Sie den ersten Schritt des Newton-Verfahrens mit dem Startwert $7$ durchführen. Runden Sie ihn auf zwei Dezimalen. *(3 BE)*

**d)** Entscheiden Sie durch Einsetzen des Näherungswerts aus c), ob der Wert $100$ im Modell früher oder später erreicht wird. *(1 BE)*

### Aufgabe 7: Näherung für eine Extremstelle (7 BE, mit Hilfsmitteln)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = \mathrm{e}^x + x^2$.

**a)** Zeigen Sie, dass $f$ genau eine Extremstelle hat, und geben Sie deren Art an. *(4 BE)*

**b)** Berechnen Sie mit zwei Schritten des Newton-Verfahrens und dem Startwert $0$ einen Näherungswert für die Extremstelle. Runden Sie ihn auf drei Dezimalen. *(3 BE)*

### Aufgabe 8: Wurzeln ohne Taschenrechner (6 BE, ohne Hilfsmittel)

Für $a > 0$ ist die Funktion $f_a$ mit $f_a(x) = x^2 - a$ gegeben. Ihre positive Nullstelle ist $\sqrt{a}$.

**a)** Zeigen Sie, dass ein Schritt des Newton-Verfahrens mit dem Startwert $x_0 > 0$ den Wert $x_1 = \frac{1}{2} \cdot \left(x_0 + \frac{a}{x_0}\right)$ liefert. *(3 BE)*

**b)** Berechnen Sie damit einen Näherungswert für $\sqrt{10}$ als Bruch. Führen Sie dazu einen Schritt mit dem Startwert $3$ durch. *(1 BE)*

**c)** Weisen Sie ohne Taschenrechner nach, dass der Näherungswert aus b) größer als $\sqrt{10}$ ist. *(2 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Wenn das Verfahren scheitert (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = x^3 - 2x + 2$.

**a)** Berechnen Sie mit dem Startwert $x_0 = 0$ die Werte $x_1$ und $x_2$ des Newton-Verfahrens und beschreiben Sie, wie sich die weiteren Werte verhalten. *(3 BE)*

**b)** Bestimmen Sie alle Startwerte, mit denen sich der erste Schritt nicht durchführen lässt. *(2 BE)*

**c)** Zeigen Sie, dass $f$ trotzdem eine Nullstelle hat, und geben Sie ein Intervall der Länge $1$ mit ganzzahligen Grenzen an, in dem sie liegt. *(2 BE)*

### Aufgabe 10: Immer auf der sicheren Seite (6 BE, ohne Hilfsmittel)

Eine in $\mathbb{R}$ differenzierbare Funktion $f$ hat die Nullstelle $z$. Für alle $x$ gilt $f'(x) > 0$, und der Graph von $f$ ist linksgekrümmt. Er verläuft deshalb überall oberhalb jeder seiner Tangenten, abgesehen vom jeweiligen Berührpunkt.

**a)** Begründen Sie, dass für jeden Startwert $x_0 \neq z$ der Wert $x_1$ des Newton-Verfahrens größer als $z$ ist. *(3 BE)*

**b)** Bestätigen Sie die Aussage aus a) für die Funktion $h$ mit $h(x) = \mathrm{e}^x - 2$ und den Startwert $0$. Berechnen Sie dazu $x_1$ und die exakte Nullstelle von $h$. *(3 BE)*

### Aufgabe 11: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

Die Funktion $f$ ist in $\mathbb{R}$ definiert und differenzierbar, und es gilt $f'(x_0) \neq 0$. Mit $x_1$ wird der Wert bezeichnet, den der erste Schritt des Newton-Verfahrens mit dem Startwert $x_0$ liefert. Beurteilen Sie jeweils, ob die Aussage für jede solche Funktion und jeden solchen Startwert wahr ist.

**a)** Ist der Graph von $f$ eine Gerade, so ist $x_1$ die exakte Nullstelle von $f$. *(2 BE)*

**b)** Gilt $f(x_0) > 0$, so ist $x_1$ kleiner als $x_0$. *(2 BE)*

**c)** Gilt $x_1 = x_0$, so ist $x_0$ eine Nullstelle von $f$. *(2 BE)*
