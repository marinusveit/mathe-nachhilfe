# Lösungen zu Rezept 03: Graphen zuordnen

> Lösungen zum [Übungssatz 03](../03_graphen_zuordnen.md). Verfahren: [Rezept 03: Graphen zuordnen](../../rezepte/03_graphen_zuordnen.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Vom Graphen der Ableitung zur Funktion (6 BE, ohne Hilfsmittel)

**a)** Extremstellen von $f$ sind Nullstellen von $f'$ mit Vorzeichenwechsel.

An der Stelle $1$ verläuft der Graph von $f'$ links oberhalb und rechts unterhalb der $x$-Achse. $f'$ wechselt dort das Vorzeichen von plus nach minus, also hat $f$ dort ein lokales Maximum.

An der Stelle $-2$ berührt der Graph von $f'$ die $x$-Achse nur. Auf beiden Seiten ist $f'$ positiv. Ohne Vorzeichenwechsel liegt keine Extremstelle vor, der Graph von $f$ hat dort einen Terrassenpunkt.

**Ergebnis a):** Maximalstelle $x = 1$. An der anderen Nullstelle wechselt die Ableitung das Vorzeichen nicht, also liegt dort keine Extremstelle vor.

**b)** $f$ steigt, wo der Graph von $f'$ oberhalb der $x$-Achse verläuft. Das ist für $x < 1$ der Fall, mit der einzelnen Ausnahme $-2$. Eine einzelne Stelle mit waagrechter Tangente ändert an der strengen Monotonie nichts. Für $x > 1$ verläuft der Graph von $f'$ unterhalb der $x$-Achse.

**Ergebnis b):** streng monoton steigend in $]-\infty;1]$, streng monoton fallend in $[1;\infty[$

**c)** Wendestellen von $f$ sind die Extremstellen von $f'$, denn dort wechselt $f'$ zwischen Steigen und Fallen, also $f''$ das Vorzeichen. Der Graph von $f'$ hat bei $-2$ einen Tiefpunkt und bei $0$ einen Hochpunkt.

**Ergebnis c):** $x_1 = -2$, $x_2 = 0$

**Typischer Fehler:** Jede Nullstelle von $f'$ wird als Extremstelle gezählt. Man merkt es daran, dass $f$ bei $-2$ auf beiden Seiten steigt, was zu keinem Extremum passt.

### Aufgabe 2: Drei Graphen in einem Koordinatensystem (5 BE, ohne Hilfsmittel)

**a)** Man vergleicht Nullstellen mit Extremstellen und Vorzeichen mit Monotonie.

- C hat die Nullstellen $0$ und $4$. B hat genau dort waagrechte Tangenten: einen Tiefpunkt bei $0$ und einen Hochpunkt bei $4$. Zwischen $0$ und $4$ verläuft C oberhalb der $x$-Achse, und B steigt. Außerhalb verläuft C unterhalb der $x$-Achse, und B fällt. Also gehört C zur Ableitung der Funktion mit dem Graphen B.
- A hat die Nullstelle $2$. C hat dort einen Hochpunkt, steigt links davon und fällt rechts davon. A verläuft links von $2$ oberhalb und rechts von $2$ unterhalb der $x$-Achse. Also gehört A zur Ableitung der Funktion mit dem Graphen C.

Die Reihenfolge beim Ableiten ist somit B, C, A. Das entspricht $F$, $f$, $f'$.

**Ergebnis a):** A gehört zu $f'$, B gehört zu $F$, C gehört zu $f$.

**b)** Die Wendestelle von $F$ ist die Extremstelle von $f$. Der Graph C hat seinen Hochpunkt bei $(2 \mid 2)$.

Die Steigung des Graphen von $F$ ist der Funktionswert von $f$: $F'(2) = f(2) = 2$.

**Ergebnis b):** Wendestelle $x = 2$, Steigung $F'(2) = 2$

**Typischer Fehler:** Die Zuordnung wird nur mit dem Grad begründet. Das zeigt noch nicht, dass Nullstellen und Vorzeichen zusammenpassen. In b) wird die $y$-Koordinate von Graph B abgelesen statt der von Graph C.

### Aufgabe 3: Aussagen aus der zweiten Ableitung (4 BE, ohne Hilfsmittel)

**a)** Zwischen $-2$ und $2$ verläuft der Graph von $f''$ oberhalb der $x$-Achse, dort ist der Graph von $f$ linksgekrümmt. Links von $-2$ und rechts von $2$ ist $f''$ negativ, dort ist der Graph von $f$ rechtsgekrümmt.

An beiden Nullstellen wechselt $f''$ das Vorzeichen, also liegen dort Wendestellen.

**Ergebnis a):** linksgekrümmt in $[-2;2]$, rechtsgekrümmt in $]-\infty;-2]$ und rechtsgekrümmt in $[2;\infty[$, Wendestellen $x_1 = -2$, $x_2 = 2$

**b)** $f''$ ist die Ableitung von $f'$. Im Intervall $[-1;1]$ verläuft der Graph von $f''$ oberhalb der $x$-Achse, also ist $f'$ dort streng monoton steigend. Damit ist $f'$ am linken Rand des Intervalls kleiner als am rechten.

**Ergebnis b):** Zwischen den beiden Stellen ist die zweite Ableitung positiv, also nimmt die erste Ableitung dort streng monoton zu.

**Typischer Fehler:** Der abgebildete Graph wird wie der von $f$ gelesen und der Hochpunkt bei $0$ als Wendestelle oder Extremstelle von $f$ gedeutet. Zur Krümmung von $f$ gehört das Vorzeichen von $f''$, nicht die Form des Graphen von $f''$.

### Aufgabe 4: Von der Funktion zur Ableitung (6 BE, ohne Hilfsmittel)

**a)** An den Extremstellen $-1$ und $3$ hat $G_f$ waagrechte Tangenten. Eine ganzrationale Funktion dritten Grades hat eine Ableitung zweiten Grades, weitere Nullstellen gibt es also nicht. Zwischen Hochpunkt und Tiefpunkt fällt $G_f$, dort ist $f'$ negativ.

**Ergebnis a):** Nullstellen $x_1 = -1$, $x_2 = 3$, negative Werte in $]-1;3[$

**b)** Die Steigung der Tangente ergibt sich aus den Punkten $(1 \mid 1)$ und $(3 \mid -2)$:

$$f'(1) = \frac{-2 - 1}{3 - 1} = -\frac{3}{2}$$

Links von $W$ ist $G_f$ rechtsgekrümmt, dort nimmt $f'$ ab. Rechts von $W$ ist $G_f$ linksgekrümmt, dort nimmt $f'$ zu. Also hat $f'$ an der Wendestelle den kleinsten Wert.

**Ergebnis b):** $f'(1) = -\frac{3}{2}$. Bis zur Wendestelle nimmt die Steigung ab, danach nimmt sie zu.

**c)** Der Graph von $f'$ ist eine nach oben geöffnete Parabel, denn $f'$ ist außerhalb der beiden Nullstellen positiv. Sie schneidet die $x$-Achse bei $-1$ und $3$. Der Scheitelpunkt liegt in der Mitte zwischen den Nullstellen, also bei $1$, und hat nach b) die $y$-Koordinate $-\frac{3}{2}$.

**Ergebnis c):** Die Skizze zeigt eine nach oben geöffnete Parabel durch die beiden Nullstellen mit dem Scheitelpunkt $S\left(1 \mid -\frac{3}{2}\right)$.

**Typischer Fehler:** Als $f'(1)$ wird die $y$-Koordinate $1$ des Wendepunkts angegeben. Gefragt ist die Steigung, und die muss negativ sein, weil $G_f$ dort fällt.

## Stufe 2: Abiturniveau

### Aufgabe 5: Welcher Graph gehört zur Ableitung? (6 BE, ohne Hilfsmittel)

**a)** Der Graph von $f$ steigt für $x < 2$ und fällt für $x > 2$. Der Graph von $f'$ muss also links von $2$ oberhalb und rechts von $2$ unterhalb der $x$-Achse verlaufen.

- A verläuft links von $2$ unterhalb der $x$-Achse. Dann müsste $f$ dort fallen. A scheidet aus.
- C hat zwar die passenden Vorzeichen. Der Graph C ist aber eine fallende Gerade, die Steigung von $f$ würde also rechts von $2$ immer weiter abnehmen und $f$ immer schneller fallen. Der Graph von $f$ wird dagegen für große $x$ immer flacher, weil er sich der $x$-Achse annähert. C scheidet aus.
- B hat die passenden Vorzeichen und nähert sich für große $x$ der $x$-Achse an.

**Ergebnis a):** B ist der Graph von $f'$. A hat die falschen Vorzeichen, und C passt nicht dazu, dass der Graph von $f$ rechts immer flacher wird.

**b)** Es gilt $F' = f$. Die einzige Nullstelle von $f$ ist $0$, also kommt nur diese Stelle infrage. Links davon ist $f$ negativ und $F$ fällt, rechts davon ist $f$ positiv und $F$ steigt. Der Vorzeichenwechsel von minus nach plus zeigt ein Minimum.

**Ergebnis b):** Die Funktion $f$ hat genau eine Nullstelle und wechselt dort das Vorzeichen von minus nach plus. Also hat $F$ genau eine Extremstelle, und zwar eine Minimalstelle.

**c)** Wendestellen von $F$ sind Extremstellen von $f$.

**Ergebnis c):** $x = 2$

**Typischer Fehler:** Es wird nur die Nullstelle $2$ geprüft. Diese Nullstelle haben alle drei Graphen, sie entscheidet also nichts. Erst Vorzeichen und Verhalten für große $x$ trennen die Graphen.

### Aufgabe 6: Integralfunktion und Flächeninhalte (6 BE, ohne Hilfsmittel)

**a)** Flächenstücke oberhalb der $x$-Achse zählen positiv, unterhalb negativ.

Von $0$ bis $2$ liegt ein Quadrat mit der Seitenlänge $2$: $J(2) = 2 \cdot 2 = 4$.

Die zweite Strecke hat die Steigung $\frac{-2 - 2}{4 - 2} = -2$ und schneidet die $x$-Achse bei $3$. Von $2$ bis $3$ kommt ein Dreieck mit den Katheten $1$ und $2$ dazu: $J(3) = 4 + \frac{1}{2} \cdot 1 \cdot 2 = 5$.

Von $3$ bis $6$ liegt ein Dreieck unterhalb der $x$-Achse mit der Grundseite $3$ und der Höhe $2$: $J(6) = 5 - \frac{1}{2} \cdot 3 \cdot 2 = 2$.

**Ergebnis a):** $J(2) = 4$, $J(3) = 5$, $J(6) = 2$

**b)** Es gilt $J' = f$. Für $0 \leq x < 3$ ist $f$ positiv, also steigt $J$. Für $3 < x < 6$ ist $f$ negativ, also fällt $J$. Der größte Wert wird deshalb an der Stelle $3$ angenommen.

**Ergebnis b):** größter Wert $J(3) = 5$. Links davon ist $f$ positiv, rechts davon bis zum Rand negativ.

**c)** Für $0 \leq x \leq 2$ liegt zwischen $G_f$ und der $x$-Achse ein Rechteck mit der Breite $x$ und der Höhe $2$.

**Ergebnis c):** $J(x) = 2x$

**Typischer Fehler:** Das Dreieck unterhalb der $x$-Achse wird addiert. Dann ergibt sich für $J(6)$ der Wert $8$, obwohl $J$ ab der Stelle $3$ fallen muss.

### Aufgabe 7: Regenwasserspeicher (9 BE, mit Hilfsmitteln)

**a)** $r$ ist die Ableitung der Wassermenge. Die Wassermenge nimmt dort am stärksten zu, wo $r$ den größten Wert hat. Der Hochpunkt des Graphen liegt bei $(2 \mid 4)$.

Bis $t = 6$ ist $r$ positiv, die Wassermenge nimmt also zu. Danach ist $r$ negativ, die Wassermenge nimmt ab. Sie ist deshalb bei $t = 6$ am größten.

**Ergebnis a):** Die Wassermenge nimmt zum Zeitpunkt $t = 2$ am stärksten zu, denn dort ist die Änderungsrate am größten. Die Wassermenge erreicht ihr Maximum zum Zeitpunkt $t = 6$, denn dort wechselt die Änderungsrate das Vorzeichen von plus nach minus.

**b)** Zwischen $2$ und $6$ fällt zwar der Graph von $r$, er verläuft aber oberhalb der $x$-Achse. Die Änderungsrate ist positiv, die Wassermenge nimmt also weiter zu, nur immer langsamer.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Eine Stammfunktion von $r$ ist $R$ mit $R(t) = -\frac{1}{12}t^3 + \frac{1}{2}t^2 + 3t$. Zur Anfangsmenge wird das Integral der Änderungsrate addiert.

Größte Wassermenge nach a) bei $t = 6$:

$$20 + \int_0^6 r(t)\,\mathrm{d}t = 20 + R(6) - R(0) = 20 + (-18 + 18 + 18) - 0 = 38$$

Wassermenge am Ende bei $t = 8$:

$$20 + \int_0^8 r(t)\,\mathrm{d}t = 20 + R(8) - R(0) = 20 - \frac{128}{3} + 32 + 24 = \frac{100}{3} \approx 33{,}3$$

**Ergebnis c):** Die größte Wassermenge beträgt $38\,\mathrm{m}^3$, am Ende der Beobachtung sind es $\frac{100}{3}\,\mathrm{m}^3 \approx 33{,}3\,\mathrm{m}^3$.

**Typischer Fehler:** Fallende Änderungsrate und fallende Wassermenge werden verwechselt. Entscheidend ist das Vorzeichen von $r$, nicht die Monotonie. In c) wird die Anfangsmenge vergessen.

### Aufgabe 8: Funktion, erste und zweite Ableitung (6 BE, ohne Hilfsmittel)

**a)** C hat die einzige Nullstelle $0$ und wechselt dort das Vorzeichen von plus nach minus. B steigt links von $0$, hat bei $0$ einen Hochpunkt und fällt rechts davon. Also gehört C zur Ableitung der Funktion mit dem Graphen B.

A hat die Nullstellen $-1$ und $1$. C hat bei $-1$ einen Hochpunkt und bei $1$ einen Tiefpunkt. Zwischen diesen Stellen fällt C, und A verläuft dort unterhalb der $x$-Achse. Außerhalb steigt C, und A verläuft oberhalb. Also gehört A zur Ableitung der Funktion mit dem Graphen C.

Die Reihenfolge beim Ableiten ist B, C, A.

**Ergebnis a):** A gehört zu $f''$, B gehört zu $f$, C gehört zu $f'$.

**b)** $f''$ hat die Nullstellen $-1$ und $1$ und wechselt dort jeweils das Vorzeichen.

**Ergebnis b):** $x_1 = -1$, $x_2 = 1$

**c)** $f$ ist eine Stammfunktion von $f'$, also hat das Integral den Wert $f(3) - f(-3)$. Der Graph B von $f$ ist symmetrisch bezüglich der $y$-Achse, also sind $f(3)$ und $f(-3)$ gleich groß. Die Differenz ist null.

Ebenso möglich: Der Graph C von $f'$ ist symmetrisch bezüglich des Koordinatenursprungs. Die Flächenstücke links und rechts der $y$-Achse sind gleich groß und liegen auf verschiedenen Seiten der $x$-Achse.

**Ergebnis c):** Der Graph der Ableitung ist punktsymmetrisch zum Ursprung, deshalb heben sich die Flächenstücke links und rechts der $y$-Achse auf.

**Typischer Fehler:** A und B werden vertauscht, weil beide achsensymmetrisch sind und beide bei $0$ eine Extremstelle haben. Die Gegenprobe hilft: Bei $0$ wechselt C von plus nach minus, also braucht $f$ dort einen Hochpunkt. A hat dort einen Tiefpunkt.

## Stufe 3: Knifflig

### Aufgabe 9: Aussagen beurteilen (6 BE, ohne Hilfsmittel)

**a)** $f'$ ist ganzrational vom Grad drei, also nirgends auf einem Intervall konstant. Hat $f'$ bei $x_0$ ein lokales Maximum, so steigt $f'$ unmittelbar links von $x_0$ und fällt unmittelbar rechts davon. Also wechselt $f''$ bei $x_0$ das Vorzeichen von plus nach minus. Der Graph von $f$ geht dort von einer Linkskrümmung in eine Rechtskrümmung über, und $x_0$ ist eine Wendestelle.

**Ergebnis a):** Die Aussage ist wahr.

**b)** Aus $f'(x) > 0$ folgt, dass $f$ streng monoton steigt. Damit hat $f$ höchstens eine Nullstelle, es muss aber keine geben. Gegenbeispiel: $f(x) = \mathrm{e}^x$ hat die Ableitung $f'(x) = \mathrm{e}^x > 0$ und keine Nullstelle.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Aus $f(x) > 0$ folgt nur, dass jede Stammfunktion streng monoton steigt. Über deren Vorzeichen sagt das nichts. Gegenbeispiel: Der Graph der Funktion $f$ mit $f(x) = \mathrm{e}^x$ verläuft oberhalb der $x$-Achse. Die Funktion $F$ mit $F(x) = \mathrm{e}^x - 5$ ist eine Stammfunktion von $f$, und es gilt $F(0) = 1 - 5 = -4 < 0$.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** Vorzeichen und Monotonie werden derselben Funktion zugeordnet. Das Vorzeichen einer Funktion bestimmt die Monotonie eine Stufe höher, also das Steigen oder Fallen der Stammfunktion, nicht deren Vorzeichen.

### Aufgabe 10: Nullstellen aus dem Graphen der Ableitung (6 BE, ohne Hilfsmittel)

**a)** Zwischen $0$ und $2$ verläuft der Graph von $f'$ unterhalb der $x$-Achse. Das Integral von $f'$ über $[0;2]$ ist deshalb der negative Flächeninhalt, also $-4$. Da $f$ eine Stammfunktion von $f'$ ist, gilt

$$f(2) - f(0) = \int_0^2 f'(x)\,\mathrm{d}x = -4$$

und damit $f(2) = f(0) - 4$.

**Ergebnis a):** Das Flächenstück liegt unterhalb der $x$-Achse, also nimmt $f$ zwischen den beiden Stellen um den Flächeninhalt ab.

**b)** Vorzeichen von $f'$: positiv für $x < 0$, negativ für $0 < x < 2$, positiv für $x > 2$. Also steigt $f$ bis zur Stelle $0$, fällt bis zur Stelle $2$ und steigt danach wieder. Der Graph von $f$ hat den Hochpunkt $(0 \mid c)$ und nach a) den Tiefpunkt $(2 \mid c - 4)$.

Als ganzrationale Funktion dritten Grades, die außen steigt, strebt $f$ für $x \to -\infty$ gegen $-\infty$ und für $x \to \infty$ gegen $\infty$.

In jedem der drei Monotoniebereiche kann höchstens eine Nullstelle liegen. Drei verschiedene Nullstellen gibt es genau dann, wenn der Hochpunkt oberhalb und der Tiefpunkt unterhalb der $x$-Achse liegt:

- Hochpunkt oberhalb: $c > 0$
- Tiefpunkt unterhalb: $c - 4 < 0$, also $c < 4$

Für $c = 0$ und für $c = 4$ berührt der Graph die $x$-Achse in einem Extrempunkt, dann gibt es nur zwei Nullstellen.

**Ergebnis b):** $c \in ]0;4[$

**Typischer Fehler:** Aus den zwei Nullstellen von $f'$ wird auf die Nullstellen von $f$ geschlossen. Der Graph von $f'$ legt $f$ nur bis auf eine Verschiebung in $y$-Richtung fest, deshalb hängt die Zahl der Nullstellen von $f(0)$ ab.
