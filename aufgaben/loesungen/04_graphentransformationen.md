# Lösungen zu Rezept 04: Graphentransformationen

> Lösungen zum [Übungssatz 04](../04_graphentransformationen.md). Verfahren: [Rezept 04: Graphentransformationen](../../rezepte/04_graphentransformationen.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Einen Hochpunkt transformieren (4 BE, ohne Hilfsmittel)

**a)** Der Graph wird um $3$ nach links und um $2$ nach unten verschoben. Neue Koordinaten: $4 - 3 = 1$ und $6 - 2 = 4$. Verschiebungen ändern die Art nicht.

**Ergebnis a):** Hochpunkt $(1 \mid 4)$

**b)** Alle $y$-Koordinaten werden mit $-\frac{1}{2}$ multipliziert: $-\frac{1}{2} \cdot 6 = -3$. Das negative Vorzeichen spiegelt den Graphen an der $x$-Achse, aus dem Hochpunkt wird ein Tiefpunkt.

**Ergebnis b):** Tiefpunkt $(4 \mid -3)$

**c)** Das Argument von $f$ muss den Wert $4$ haben: $2x + 6 = 4$, also $x = -1$.

Die $y$-Koordinate ist $3 \cdot 6 - 10 = 8$. Der Faktor $3$ ist positiv, die Art bleibt erhalten.

**Ergebnis c):** Hochpunkt $(-1 \mid 8)$

**Typischer Fehler:** In c) wird $4$ in $2x + 6$ eingesetzt, das ergibt fälschlich die $x$-Koordinate $14$. Gesucht ist die Stelle, an der das Argument den Wert $4$ annimmt. Eine Probe zeigt es: $2 \cdot (-1) + 6 = 4$.

### Aufgabe 2: Transformationen beschreiben (5 BE, ohne Hilfsmittel)

**a)** Es gilt $g(x) = f(x + 4) - 1$. Der Zusatz $+4$ im Argument verschiebt nach links, der Summand $-1$ nach unten.

Der Radikand darf nicht negativ sein: $x + 4 \geq 0$, also $x \geq -4$.

**Ergebnis a):** Verschiebung um vier nach links und um eins nach unten, $D_g = [-4;\infty[$

**b)** Es gilt $h(x) = -3 \cdot f(x)$. Alle $y$-Koordinaten werden mit $-3$ multipliziert.

**Ergebnis b):** Streckung in $y$-Richtung mit dem Faktor drei und Spiegelung an der $x$-Achse

**c)** Es gilt $k(x) = f(-x)$. Das Minuszeichen steht im Argument, also werden die $x$-Koordinaten mit $-1$ multipliziert.

Aus $-x \geq 0$ folgt $x \leq 0$.

**Ergebnis c):** Spiegelung an der $y$-Achse, $D_k = ]-\infty;0]$

**Typischer Fehler:** $-\sqrt{x}$ und $\sqrt{-x}$ werden verwechselt. Ein Minuszeichen vor der Wurzel ändert die $y$-Koordinaten, ein Minuszeichen im Radikanden die $x$-Koordinaten. Der Definitionsbereich zeigt den Unterschied.

### Aufgabe 3: Funktionsterm aus der Abbildung (5 BE, ohne Hilfsmittel)

**a)** Aus dem Scheitelpunkt $S(2 \mid 3)$ folgt der Ansatz $g(x) = a \cdot (x - 2)^2 + 3$.

Der Punkt $(3 \mid 1)$ liegt auf $G_g$: $a \cdot (3 - 2)^2 + 3 = 1$, also $a = -2$.

**Ergebnis a):** $g(x) = -2 \cdot (x - 2)^2 + 3$

**b)** Eine mögliche Reihenfolge:

1. Streckung in $y$-Richtung mit dem Faktor $2$
2. Spiegelung an der $x$-Achse
3. Verschiebung um $2$ nach rechts und um $3$ nach oben

**Ergebnis b):** Streckung in $y$-Richtung mit dem Faktor zwei, Spiegelung an der $x$-Achse, dann Verschiebung um zwei nach rechts und um drei nach oben

**Typischer Fehler:** Die Verschiebung nach oben wird vor der Spiegelung ausgeführt. Dann wird sie mitgespiegelt und mitgestreckt, und der Scheitelpunkt liegt bei $(2 \mid -6)$ statt bei $(2 \mid 3)$.

### Aufgabe 4: Auf die Reihenfolge achten (5 BE, ohne Hilfsmittel)

**a)** Das Argument von $f$ muss jeweils den Wert $6$ haben. Die $y$-Koordinate $5$ bleibt gleich.

Für $g$: $2x - 4 = 6$, also $x = 5$.

Für $h$: $2 \cdot (x - 4) = 6$, also $x - 4 = 3$ und $x = 7$.

**Ergebnis a):** $Q(5 \mid 5)$, $R(7 \mid 5)$

**b)** Ausklammern im Argument: $2x - 4 = 2 \cdot (x - 2)$, also $g(x) = f(2 \cdot (x - 2))$.

Die Stauchung mit dem Faktor $\frac{1}{2}$ führt auf $f(2x)$. Ersetzt man darin $x$ durch $x - 2$, so verschiebt das den Graphen um $2$ nach rechts.

Probe mit $P$: Die Stauchung macht aus der $x$-Koordinate $6$ den Wert $3$, die Verschiebung macht daraus $5$.

**Ergebnis b):** Verschiebung in positive $x$-Richtung um $2$

**Typischer Fehler:** Die Weite $4$ wird direkt aus $2x - 4$ abgelesen. Das stimmt nur, wenn zuerst verschoben und dann gestaucht wird. Bei der umgekehrten Reihenfolge muss der Faktor $2$ vorher ausgeklammert werden.

## Stufe 2: Abiturniveau

### Aufgabe 5: Transformationen und Integrale (5 BE, ohne Hilfsmittel)

**a)** Der Graph der Funktion mit dem Term $f(x - 3)$ entsteht durch Verschiebung um $3$ nach rechts. Die Integrationsgrenzen werden ebenso verschoben, aus $0$ und $4$ werden $3$ und $7$. Der Wert des Integrals bleibt gleich.

**Ergebnis a):** $6$

**b)** Summe und Faktor werden getrennt integriert:

$$\int_0^4 1\,\mathrm{d}x - 2 \cdot \int_0^4 f(x)\,\mathrm{d}x = 4 - 2 \cdot 6 = -8$$

**Ergebnis b):** $-8$

**c)** Wegen $f(x) \geq 0$ gibt das Integral von $0$ bis $4$ den Inhalt des Flächenstücks unter dem Graphen von $f$ an.

Der Graph der Funktion mit dem Term $f(2x)$ entsteht daraus durch Stauchung in $x$-Richtung mit dem Faktor $\frac{1}{2}$. Dabei geht das Intervall $[0;4]$ in das Intervall $[0;2]$ über. Alle Breiten werden halbiert, die Höhen bleiben gleich. Der Flächeninhalt wird also halbiert: $\frac{1}{2} \cdot 6 = 3$.

**Ergebnis c):** Die Stauchung in $x$-Richtung halbiert alle Breiten und lässt die Höhen unverändert, also halbiert sich der Flächeninhalt.

**Typischer Fehler:** In b) wird der Summand $1$ nicht integriert, das ergibt $1 - 12 = -11$. Der Summand gehört zu einem Rechteck mit der Breite $4$ und der Höhe $1$.

### Aufgabe 6: Extrempunkte, Wendetangente und Nullstellen (7 BE, ohne Hilfsmittel)

**a)** Der Graph von $g$ entsteht aus $G_f$ durch Verschiebung um $1$ nach rechts, Spiegelung an der $x$-Achse und anschließende Verschiebung um $2$ nach oben. Ein Punkt $(x_0 \mid y_0)$ geht über in $(x_0 + 1 \mid -y_0 + 2)$.

Aus $H(-2 \mid 3)$ wird $(-1 \mid -1)$, aus $T(2 \mid -1)$ wird $(3 \mid 3)$. Die Spiegelung vertauscht Hoch- und Tiefpunkt.

**Ergebnis a):** Tiefpunkt $(-1 \mid -1)$, Hochpunkt $(3 \mid 3)$

**b)** Aus $W(0 \mid 1)$ wird der Wendepunkt $(1 \mid 1)$.

Die Verschiebungen ändern die Steigung nicht, die Spiegelung an der $x$-Achse kehrt ihr Vorzeichen um. Die Tangente hat also die Steigung $\frac{3}{2}$.

$$y = \frac{3}{2} \cdot (x - 1) + 1 = \frac{3}{2}x - \frac{1}{2}$$

**Ergebnis b):** $y = \frac{3}{2}x - \frac{1}{2}$

**c)** Der verschobene Graph hat den Hochpunkt $(-2 \mid 3 + d)$ und den Tiefpunkt $(2 \mid -1 + d)$. Genau zwei gemeinsame Punkte mit der $x$-Achse gibt es, wenn einer der beiden Extrempunkte auf der $x$-Achse liegt: $3 + d = 0$ oder $-1 + d = 0$.

**Ergebnis c):** $d_1 = -3$, $d_2 = 1$

**Typischer Fehler:** Die $y$-Koordinaten werden zuerst um $2$ erhöht und dann gespiegelt. Aus $H$ würde so $(-1 \mid -5)$. Im Term $-f(x - 1) + 2$ wirkt das Minuszeichen nur auf $f(x - 1)$, der Summand $2$ kommt danach.

### Aufgabe 7: Symmetrie durch Verschieben erkennen (7 BE, ohne Hilfsmittel)

**a)** Einsetzen von $x - 1$ und Ausmultiplizieren:

$$h(x) = f(x - 1) = (x - 1)^3 + 3 \cdot (x - 1)^2 - 2 \cdot (x - 1) - 4$$

$$h(x) = x^3 - 3x^2 + 3x - 1 + 3x^2 - 6x + 3 - 2x + 2 - 4 = x^3 - 5x$$

**Ergebnis a):** Einsetzen und Ausmultiplizieren liefert den angegebenen Term.

**b)** Im Term von $h$ kommen nur ungerade Exponenten vor, also ist der Graph von $h$ symmetrisch bezüglich des Koordinatenursprungs.

Wegen $h(x) = f(x - 1)$ entsteht der Graph von $h$ aus dem Graphen von $f$ durch Verschiebung um $1$ nach rechts. Umgekehrt entsteht der Graph von $f$ aus dem Graphen von $h$ durch Verschiebung um $1$ nach links. Das Symmetriezentrum wird mitverschoben, aus $(0 \mid 0)$ wird $(-1 \mid 0)$.

Kontrolle: $f(-1) = -1 + 3 + 2 - 4 = 0$.

**Ergebnis b):** Der Graph von $f$ ist ein verschobener punktsymmetrischer Graph. Sein Symmetriezentrum ist $(-1 \mid 0)$.

**c)** Nullstellen von $h$: $x^3 - 5x = x \cdot (x^2 - 5) = 0$ liefert $x = 0$, $x = \sqrt{5}$ oder $x = -\sqrt{5}$.

Die Nullstellen von $f$ liegen jeweils um $1$ weiter links.

**Ergebnis c):** $x_1 = -1$, $x_2 = -1 - \sqrt{5}$, $x_3 = -1 + \sqrt{5}$

**Typischer Fehler:** Die Richtung wird verwechselt und das Zentrum bei $(1 \mid 0)$ angegeben. Der Graph von $h$ liegt rechts vom Graphen von $f$, also liegt der Graph von $f$ links vom Graphen von $h$. Die Probe $f(1) = 1 + 3 - 2 - 4 = -2$ zeigt den Fehler.

### Aufgabe 8: Tageslänge im Jahresverlauf (9 BE, mit Hilfsmitteln)

**a)** Von innen nach außen:

1. Der Faktor $\frac{2\pi}{365}$ im Argument streckt den Graphen in $x$-Richtung mit dem Kehrwert $\frac{365}{2\pi}$. Die Periode wächst dadurch von $2\pi$ auf $365$.
2. Der Term $t - 80$ verschiebt um $80$ nach rechts.
3. Der Faktor $4$ streckt in $y$-Richtung.
4. Der Summand $12$ verschiebt um $12$ nach oben.

**Ergebnis a):** Streckung in $x$-Richtung mit dem Faktor $\frac{365}{2\pi}$, Verschiebung um achtzig nach rechts, Streckung in $y$-Richtung mit dem Faktor vier, Verschiebung um zwölf nach oben

**b)** Der Sinus hat den größten Wert $1$, also ist $4 + 12 = 16$ der größte Funktionswert.

Er wird angenommen, wenn das Argument des Sinus $\frac{\pi}{2}$ ist, also eine Viertelperiode nach $t = 80$:

$$t = 80 + \frac{365}{4} = \frac{685}{4} \approx 171$$

Die nächsten Maximalstellen liegen eine volle Periode entfernt und damit außerhalb des Zeitraums.

**Ergebnis b):** Die größte Tageslänge beträgt $16\,\mathrm{h}$ und wird bei $t \approx 171$ erreicht.

**c)** Der Mittelwert ist $\frac{10 + 14}{2} = 12$, die Amplitude ist $\frac{14 - 10}{2} = 2$. Periode und Verschiebung in $x$-Richtung bleiben gleich, weil die Zeitpunkte übereinstimmen.

**Ergebnis c):** $M(t) = 2 \cdot \sin\left(\frac{2\pi}{365} \cdot (t - 80)\right) + 12$

**d)** Kettenregel:

$$L'(t) = 4 \cdot \frac{2\pi}{365} \cdot \cos\left(\frac{2\pi}{365} \cdot (t - 80)\right)$$

$$L'(80) = \frac{8\pi}{365} \cdot \cos(0) = \frac{8\pi}{365}$$

Das ist die Änderungsrate in Stunden pro Tag. Umrechnung in Minuten: $60 \cdot \frac{8\pi}{365} = \frac{96\pi}{73} \approx 4{,}1$.

**Ergebnis d):** Die Tageslänge nimmt zu diesem Zeitpunkt um $\frac{96\pi}{73} \approx 4{,}1$ Minuten pro Tag zu.

**Typischer Fehler:** In a) wird $\frac{2\pi}{365}$ als Streckfaktor angegeben. Der Graph würde damit schmaler statt breiter. In d) steht der Taschenrechner auf Gradmaß, oder die Umrechnung von Stunden in Minuten fehlt.

## Stufe 3: Knifflig

### Aufgabe 9: Strecken oder Verschieben? (6 BE, ohne Hilfsmittel)

**a)** Der gestreckte Graph gehört zum Term $5 \cdot \mathrm{e}^x$. Mit $5 = \mathrm{e}^{\ln(5)}$ gilt

$$5 \cdot \mathrm{e}^x = \mathrm{e}^{\ln(5)} \cdot \mathrm{e}^x = \mathrm{e}^{x + \ln(5)}$$

Das ist $f(x + \ln(5))$, also eine Verschiebung nach links.

**Ergebnis a):** Verschiebung nach links um $\ln(5)$

**b)** Der gestauchte Graph gehört zum Term $\ln(4x)$. Mit dem Logarithmusgesetz für Produkte gilt für $x > 0$

$$\ln(4x) = \ln(4) + \ln(x)$$

Das ist $g(x) + \ln(4)$, also eine Verschiebung nach oben.

**Ergebnis b):** Verschiebung nach oben um $\ln(4)$

**c)** Ein Gegenbeispiel genügt. Die Sinusfunktion nimmt genau die Werte von $-1$ bis $1$ an, der Unterschied zwischen größtem und kleinstem Wert ist also $2$. Nach der Streckung mit dem Faktor $2$ reichen die Werte von $-2$ bis $2$, der Unterschied ist $4$.

Eine Verschiebung ändert den Unterschied zwischen größtem und kleinstem Wert nicht. Also kann keine Verschiebung den gestreckten Graphen erzeugen.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** Die Ergebnisse aus a) und b) werden auf alle Funktionen verallgemeinert. Sie beruhen aber auf den Rechengesetzen für e-Funktion und Logarithmus, die andere Funktionen nicht erfüllen.

### Aufgabe 10: Spiegelung an einer senkrechten Geraden (7 BE, ohne Hilfsmittel)

**a)** Umformen des Arguments: $6 - x = -(x - 6)$, also $g(x) = f(-(x - 6))$.

Die Spiegelung an der $y$-Achse führt auf $f(-x)$. Ersetzt man darin $x$ durch $x - 6$, so wird der gespiegelte Graph um $6$ nach rechts verschoben.

**Ergebnis a):** Spiegelung an der $y$-Achse, dann Verschiebung um sechs nach rechts

**b)** Bei der Spiegelung an der Geraden $x = 3$ bleibt die $y$-Koordinate $v$ gleich. Die neue $x$-Koordinate $w$ liegt auf der anderen Seite im gleichen Abstand, $3$ ist also der Mittelwert von $u$ und $w$:

$$\frac{u + w}{2} = 3$$

Daraus folgt $w = 6 - u$. Der gespiegelte Punkt ist $(6 - u \mid v)$.

Einsetzen in $g$: $g(6 - u) = f(6 - (6 - u)) = f(u) = v$. Der gespiegelte Punkt liegt also auf dem Graphen von $g$.

**Ergebnis b):** Der gespiegelte Punkt erfüllt die Funktionsgleichung von $g$ und liegt damit auf dem Graphen von $g$.

**c)** Nach b) ist der Graph dieser Funktion symmetrisch bezüglich der Geraden $x = 3$. Mit $1$ ist auch $6 - 1 = 5$ eine Nullstelle.

Die dritte Nullstelle $z$ hat das Spiegelbild $6 - z$, das ebenfalls eine Nullstelle ist. Da es keine vierte Nullstelle gibt und $1$ und $5$ schon ein Paar bilden, muss $z$ mit seinem Spiegelbild übereinstimmen: $6 - z = z$, also $z = 3$.

**Ergebnis c):** $x_2 = 3$, $x_3 = 5$

**Typischer Fehler:** In a) wird eine Verschiebung um $6$ nach links angegeben, weil im Argument $+6$ steht. Nach dem Ausklammern des Minuszeichens steht dort $x - 6$. Eine Probe mit einem Punkt hilft: Aus der Stelle $0$ wird bei $g$ die Stelle $6$.
