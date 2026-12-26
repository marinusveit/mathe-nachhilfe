# Aufgaben zu Rezept 07: Extremwertprobleme

> Übungssatz zu [Rezept 07: Extremwertprobleme](../rezepte/07_extremwertprobleme.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/07_extremwertprobleme.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Produkt mit Nebenbedingung (5 BE, ohne Hilfsmittel)

Für zwei nicht negative reelle Zahlen $x$ und $y$ gilt $x + y = 12$. Betrachtet wird das Produkt $x^2 \cdot y$.

**a)** Stellen Sie das Produkt als Term $p(x)$ einer Funktion $p$ dar, die nur von $x$ abhängt, und geben Sie den Definitionsbereich von $p$ an. *(2 BE)*

**b)** Bestimmen Sie die Zahlen $x$ und $y$, für die das Produkt am größten ist, und geben Sie den größten Wert des Produkts an. *(3 BE)*

### Aufgabe 2: Rechteck unter einer Parabel (5 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = 12 - x^2$. Der Punkt $P(u \mid f(u))$ mit $0 < u < 2\sqrt{3}$ ist Eckpunkt eines Rechtecks, das symmetrisch zur $y$-Achse liegt. Eine Seite des Rechtecks liegt auf der $x$-Achse (vgl. Abbildung).

![Abbildung zu Aufgabe 2: Graph der Funktion und ein mögliches Rechteck](assets/07_2.png){width=60%}

**a)** Zeigen Sie, dass der Flächeninhalt des Rechtecks durch $A(u) = 24u - 2u^3$ beschrieben wird. *(2 BE)*

**b)** Bestimmen Sie den Wert von $u$, für den der Flächeninhalt am größten ist, und geben Sie den größten Flächeninhalt an. *(3 BE)*

### Aufgabe 3: Größter Wert auf einem Intervall (5 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = x^3 - 12x + 5$.

**a)** Bestimmen Sie den größten und den kleinsten Funktionswert von $f$ im Intervall $[-3;5]$. *(3 BE)*

**b)** Betrachtet wird nun $f$ im Intervall $[-3;b]$ mit $b > -2$. Bestimmen Sie den größten Wert von $b$, für den der Funktionswert $f(-2)$ der größte Funktionswert in diesem Intervall ist. *(2 BE)*

### Aufgabe 4: Offenes Aquarium (5 BE, ohne Hilfsmittel)

Ein quaderförmiges Aquarium ohne Deckel hat eine quadratische Grundfläche mit der Seitenlänge $a$ und die Höhe $h$ (jeweils in $\mathrm{dm}$). Es soll das Volumen $32\,\mathrm{dm}^3$ haben. Die Dicke der Glasscheiben wird vernachlässigt.

**a)** Zeigen Sie, dass für die gesamte Glasfläche in $\mathrm{dm}^2$ gilt: $O(a) = a^2 + \dfrac{128}{a}$ mit $a > 0$. *(2 BE)*

**b)** Bestimmen Sie die Maße des Aquariums, für das am wenigsten Glas benötigt wird. *(3 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Beschädigte Glasscheibe (9 BE, mit Hilfsmitteln)

Von einer rechteckigen Glasscheibe mit der Breite $80\,\mathrm{cm}$ und der Höhe $60\,\mathrm{cm}$ ist eine Ecke abgebrochen. In einem Koordinatensystem mit der Einheit $1\,\mathrm{cm}$ liegt die linke untere Ecke der Scheibe im Ursprung. Die Bruchkante ist die Strecke vom Punkt $(60 \mid 60)$ zum Punkt $(80 \mid 50)$. Aus der Scheibe wird ein Rechteck geschnitten, von dem eine Ecke im Ursprung und die gegenüberliegende Ecke $P$ auf der Bruchkante liegt (vgl. Abbildung).

![Abbildung zu Aufgabe 5: Glasscheibe mit Bruchkante und ein mögliches Rechteck](assets/07_5.png){width=60%}

**a)** Zeigen Sie, dass der Flächeninhalt des Rechtecks in $\mathrm{cm}^2$ durch $A(x) = 90x - \frac{1}{2}x^2$ mit $60 \leq x \leq 80$ beschrieben wird. Dabei ist $x$ die $x$-Koordinate von $P$. *(3 BE)*

**b)** Bestimmen Sie die Maße des Rechtecks mit dem größten Flächeninhalt und geben Sie diesen Flächeninhalt an. *(3 BE)*

**c)** Bei einer zweiten Scheibe mit gleichen Maßen verläuft die Bruchkante vom Punkt $(50 \mid 60)$ zum Punkt $(80 \mid 30)$. Bestimmen Sie auch hier die Maße des größten Rechtecks, von dem eine Ecke im Ursprung und die gegenüberliegende Ecke auf der Bruchkante liegt. *(3 BE)*

### Aufgabe 6: Kürzester Abstand (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = \sqrt{x}$ und dem Definitionsbereich $[0;\infty[$. Der Punkt $P(u \mid f(u))$ mit $u \geq 0$ liegt auf dem Graphen von $f$.

**a)** Zeigen Sie, dass der Abstand von $P$ zum Punkt $Q(4 \mid 0)$ durch $d(u) = \sqrt{u^2 - 7u + 16}$ beschrieben wird. *(2 BE)*

**b)** Bestimmen Sie die Koordinaten des Punkts auf dem Graphen von $f$, der von $Q$ den kleinsten Abstand hat, und berechnen Sie diesen Abstand. *(3 BE)*

**c)** Betrachtet wird nun statt $Q$ der Punkt $Q_c(c \mid 0)$ mit $c > 0$. Bestimmen Sie alle Werte von $c$, für die der Koordinatenursprung derjenige Punkt des Graphen von $f$ ist, der von $Q_c$ den kleinsten Abstand hat. *(2 BE)*

### Aufgabe 7: Eintrittspreis (9 BE, mit Hilfsmitteln)

Ein Veranstalter plant ein Konzert. Bei einem Eintrittspreis von $p$ Euro rechnet er mit $n(p) = 1000 \cdot \mathrm{e}^{-0{,}05p}$ Besuchern. Je Besucher entstehen Kosten von $4$ Euro. Als Überschuss wird die Differenz aus den Einnahmen durch den Eintritt und diesen Kosten bezeichnet. Das Modell gilt für $4 \leq p \leq 60$.

**a)** Begründen Sie, dass der Überschuss in Euro durch $G(p) = 1000 \cdot (p - 4) \cdot \mathrm{e}^{-0{,}05p}$ beschrieben wird. *(1 BE)*

**b)** Bestimmen Sie den Eintrittspreis, bei dem der Überschuss am größten ist, und berechnen Sie diesen Überschuss auf ganze Euro genau. *(5 BE)*

**c)** Die Gemeinde fördert das Konzert nur, wenn der Eintrittspreis höchstens $20$ Euro beträgt. Geben Sie mit Begründung den Preis an, bei dem der Überschuss unter dieser Bedingung am größten ist. Berechnen Sie auf ganze Euro genau, um wie viel der Überschuss dadurch kleiner ist als in Aufgabe b. *(3 BE)*

### Aufgabe 8: Zylinder im Kegel (7 BE, ohne Hilfsmittel)

Einem geraden Kreiskegel mit dem Grundkreisradius $6\,\mathrm{cm}$ und der Höhe $12\,\mathrm{cm}$ wird ein Zylinder mit dem Radius $r$ und der Höhe $h$ (jeweils in $\mathrm{cm}$) einbeschrieben. Die Grundfläche des Zylinders liegt in der Grundfläche des Kegels, beide Körper haben dieselbe Achse, und der obere Rand des Zylinders liegt auf der Mantelfläche des Kegels. Die Abbildung zeigt einen Querschnitt durch die gemeinsame Achse.

![Abbildung zu Aufgabe 8: Querschnitt des Kegels mit einbeschriebenem Zylinder](assets/07_8.png){width=45%}

**a)** Begründen Sie, dass $h = 12 - 2r$ mit $0 < r < 6$ gilt. *(2 BE)*

**b)** Bestimmen Sie Radius und Höhe des Zylinders mit dem größten Volumen und geben Sie dieses Volumen an. *(4 BE)*

**c)** Geben Sie an, welchen Anteil des Kegelvolumens dieser Zylinder einnimmt. *(1 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Dreieck aus Tangente und Achsen (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = \mathrm{e}^{-x}$. Die Tangente an den Graphen von $f$ im Punkt $P(u \mid f(u))$ mit $u \geq 0$ schließt mit den Koordinatenachsen ein Dreieck ein.

**a)** Zeigen Sie, dass der Flächeninhalt des Dreiecks durch $A(u) = \frac{1}{2} \cdot (u + 1)^2 \cdot \mathrm{e}^{-u}$ beschrieben wird. *(3 BE)*

**b)** Bestimmen Sie den Wert von $u$, für den der Flächeninhalt am größten ist, und geben Sie den größten Flächeninhalt an. *(2 BE)*

**c)** Untersuchen Sie, ob es unter allen diesen Dreiecken eines mit kleinstem Flächeninhalt gibt. *(2 BE)*

### Aufgabe 10: Aussagen beurteilen (5 BE, ohne Hilfsmittel)

Beurteilen Sie jeweils, ob die Aussage wahr ist.

**a)** Hat eine differenzierbare Funktion $f$ im Intervall $[a;b]$ an der Stelle $x_0$ ihren größten Funktionswert, so gilt $f'(x_0) = 0$. *(2 BE)*

**b)** Unter allen Rechtecken mit derselben Diagonalenlänge $d$ hat das Quadrat den größten Flächeninhalt. *(3 BE)*
