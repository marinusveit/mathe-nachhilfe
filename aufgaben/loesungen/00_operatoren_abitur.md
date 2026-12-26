# Lösungen zu Rezept 00: Operatoren im Abitur

> Lösungen zum [Übungssatz 00](../00_operatoren_abitur.md). Verfahren: [Rezept 00: Operatoren im Abitur](../../rezepte/00_operatoren_abitur.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Angeben und Begründen (4 BE, ohne Hilfsmittel)

**a)** Bei „Angeben" genügt das Ergebnis. Zur Kontrolle der Weg: Der Radikand darf nicht negativ sein, also $x \geq -4$. Die Gleichung $3 - \sqrt{x + 4} = 0$ führt auf $\sqrt{x + 4} = 3$, also $x + 4 = 9$ und $x = 5$.

**Ergebnis a):** $D = [-4;\infty[$, Nullstelle $x = 5$

**b)** Wird $x$ größer, so wird auch der Radikand $x + 4$ größer. Die Wurzelfunktion ist streng monoton steigend, also wird $\sqrt{x + 4}$ größer. Von der festen Zahl $3$ wird somit ein immer größerer Wert abgezogen, und $f(x)$ wird kleiner.

**Ergebnis b):** Von einer festen Zahl wird ein mit wachsendem Argument zunehmender Wurzelwert abgezogen, daher werden die Funktionswerte immer kleiner.

**Typischer Fehler:** In b) wird nur ein Beispiel genannt, etwa zwei Funktionswerte, von denen der zweite kleiner ist. Das zeigt nur, dass $f$ zwischen diesen zwei Stellen abnimmt, nicht das Verhalten in ganz $D$.

### Aufgabe 2: Angeben, Zeigen und Bestimmen (6 BE, ohne Hilfsmittel)

**a)** Aus $f(x) = x^2 \cdot (x - 6)$ liest man die Nullstellen ab.

**Ergebnis a):** $x_1 = 0$, $x_2 = 6$

**b)** Ableitungen:

$$f'(x) = 3x^2 - 12x$$

$$f''(x) = 6x - 12 = 6 \cdot (x - 2)$$

Es ist $f''(2) = 12 - 12 = 0$. Für $x < 2$ ist $f''(x)$ negativ, für $x > 2$ positiv. Also wechselt $f''$ bei $2$ das Vorzeichen, und $2$ ist eine Wendestelle.

Zum Nachweis gehört auch die $y$-Koordinate: $f(2) = 8 - 24 = -16$.

**Ergebnis b):** Die zweite Ableitung hat an der Stelle zwei eine Nullstelle mit Vorzeichenwechsel, und der Funktionswert stimmt mit der angegebenen $y$-Koordinate überein.

**c)** Steigung: $f'(2) = 12 - 24 = -12$. Punkt-Steigungs-Form mit $W(2 \mid -16)$:

$$y = -12 \cdot (x - 2) - 16 = -12x + 8$$

**Ergebnis c):** $y = -12x + 8$

**Typischer Fehler:** In b) wird nur $f''(2) = 0$ nachgerechnet. Das ist die notwendige Bedingung, der Vorzeichenwechsel und der Funktionswert $f(2)$ fehlen. Bei „Zeigen" kosten solche Lücken Punkte, obwohl das Ergebnis schon in der Aufgabe steht.

### Aufgabe 3: Beschreiben und Deuten (5 BE, ohne Hilfsmittel)

**a)** Beschrieben werden die drei Abschnitte mit Anfangs- und Endwerten aus der Abbildung. Zu Beginn enthält das Becken $1000\,\mathrm{m}^3$ Wasser. In den ersten beiden Stunden nimmt das Volumen auf $5000\,\mathrm{m}^3$ zu. Danach nimmt es bis zum Zeitpunkt sechs Stunden nach Beobachtungsbeginn auf $1000\,\mathrm{m}^3$ ab. In den letzten beiden Stunden nimmt es wieder auf $5000\,\mathrm{m}^3$ zu.

**Ergebnis a):** Das Volumen nimmt zwei Stunden lang von 1000 auf 5000 Kubikmeter zu, dann vier Stunden lang auf 1000 Kubikmeter ab und in den letzten beiden Stunden wieder auf 5000 Kubikmeter zu.

**b)** Die Ableitung ist die momentane Änderungsrate. Ihre Einheit ist $1000\,\mathrm{m}^3$ pro Stunde. Das negative Vorzeichen bedeutet eine Abnahme.

**Ergebnis b):** Vier Stunden nach Beobachtungsbeginn nimmt das Wasservolumen momentan um $1500$ Kubikmeter pro Stunde ab.

**c)** Mittlere Änderungsrate als Differenzenquotient mit $H(2 \mid 5)$ und $T(6 \mid 1)$:

$$\frac{1 - 5}{6 - 2} = \frac{-4}{4} = -1$$

**Ergebnis c):** $\frac{1 - 5}{6 - 2} = -1$. Zwischen der zweiten und der sechsten Stunde nimmt das Volumen im Mittel um $1000$ Kubikmeter pro Stunde ab.

**Typischer Fehler:** In b) wird $V'(4)$ als Volumen gedeutet („es fehlen 1500 Kubikmeter"). Dass etwas nicht stimmt, merkt man an der Einheit: Eine Ableitung nach der Zeit hat immer eine Einheit „pro Stunde".

### Aufgabe 4: Vorgehen beschreiben (4 BE, ohne Hilfsmittel)

**a)** Berühren bedeutet: gemeinsamer Punkt und gemeinsame Tangente. Man berechnet die Funktionswerte $u(3)$ und $v(3)$ und prüft, ob sie übereinstimmen. Dann bildet man die Ableitungen $u'$ und $v'$, berechnet $u'(3)$ und $v'(3)$ und prüft, ob auch diese Werte übereinstimmen. Stimmen beide Paare überein, so berühren sich die Graphen an dieser Stelle.

**Ergebnis a):** Man weist nach, dass an der Stelle drei sowohl die Funktionswerte als auch die Werte der ersten Ableitungen von $u$ und $v$ übereinstimmen.

**b)** Das Argument $x - 3$ bewirkt eine Verschiebung um $3$ in positive $x$-Richtung. Der Faktor $2$ vor dem Funktionsterm bewirkt eine Streckung in $y$-Richtung. Die Reihenfolge der beiden Schritte ist hier beliebig.

**Ergebnis b):** Der Graph wird um $3$ Einheiten in positive $x$-Richtung verschoben und mit dem Faktor $2$ in $y$-Richtung gestreckt.

**Typischer Fehler:** In a) wird nur die Gleichheit der Funktionswerte genannt. Dann könnten sich die Graphen auch schneiden. In b) wird wegen des Minuszeichens nach links verschoben. Kontrolle: Der Wert $f(0)$ geht bei $g$ in die Stelle $3$ ein, also rechts davon.

## Stufe 2: Abiturniveau

### Aufgabe 5: Ermitteln und Berechnen (5 BE, ohne Hilfsmittel)

**a)** Einsetzen der Punkte: $P$ liefert $a + b = 7$, $Q$ liefert $\frac{a}{3} + b = 3$.

Die Differenz der beiden Gleichungen ist $\frac{2}{3}a = 4$, also $a = 6$. Damit folgt $b = 7 - 6 = 1$.

**Ergebnis a):** $a = 6$, $b = 1$

**b)** Einsetzen der Werte aus a). Für $x > 0$ ist $6 \cdot \ln(x)$ eine Stammfunktion zum ersten Summanden:

$$\int_1^3 \left(\frac{6}{x} + 1\right) \,\mathrm{d}x = \left[6 \cdot \ln(x) + x\right]_1^3 = (6 \cdot \ln(3) + 3) - (6 \cdot \ln(1) + 1) = 6 \cdot \ln(3) + 2$$

**Ergebnis b):** $6 \cdot \ln(3) + 2$

**Typischer Fehler:** In b) wird die untere Grenze weggelassen, weil $\ln(1) = 0$ ist. Der Summand $1$ aus der unteren Grenze bleibt aber und muss abgezogen werden. Bei „Berechnen" gehört außerdem die Stammfunktion in die Lösung, der Wert allein genügt nicht.

### Aufgabe 6: Schülerlösung zu „Zeigen Sie" (5 BE, ohne Hilfsmittel)

**a)** Die Behauptung betrifft alle $x > 2$, geprüft wurde nur die Stelle $3$. Auch viele andere Terme haben an dieser Stelle den Wert $\frac{5}{2}$, zum Beispiel $x - \frac{1}{2}$. Eine Übereinstimmung an einer Stelle zeigt deshalb nicht, dass die Terme gleich sind.

**Ergebnis a):** Die Übereinstimmung an einer einzelnen Stelle beweist die Gleichheit der Terme nicht, denn die Behauptung gilt für alle Stellen im angegebenen Bereich.

**b)** Man beginnt bei $f$ und rechnet vorwärts. Produktregel und Kettenregel:

$$f'(x) = 1 \cdot \sqrt{x - 2} + x \cdot \frac{1}{2 \cdot \sqrt{x - 2}}$$

Den ersten Summanden mit $2 \cdot \sqrt{x - 2}$ erweitern und zusammenfassen:

$$f'(x) = \frac{2 \cdot (x - 2)}{2 \cdot \sqrt{x - 2}} + \frac{x}{2 \cdot \sqrt{x - 2}} = \frac{2x - 4 + x}{2 \cdot \sqrt{x - 2}} = \frac{3x - 4}{2 \cdot \sqrt{x - 2}}$$

Das ist der angegebene Term.

**Ergebnis b):** Produktregel, Kettenregel und Zusammenfassen auf dem gemeinsamen Nenner liefern den angegebenen Term.

**Typischer Fehler:** Nach dem Ergebnis der Produktregel wird sofort der angegebene Term hingeschrieben, das Erweitern auf den gemeinsamen Nenner fehlt. Genau dieser Schritt ist der Kern des Nachweises. Wer nur Zahlen einsetzt, hat eine Kontrolle, aber keinen Nachweis.

### Aufgabe 7: Schülerlösung zu „Begründen Sie" (4 BE, ohne Hilfsmittel)

**a)** Es ist $f(-1) = \frac{1}{\mathrm{e}} - 2 < 0$ und $f(0) = 1 > 0$. Wegen des Vorzeichenwechsels und der Stetigkeit gibt es zwischen $-1$ und $0$ mindestens eine Nullstelle. Ob es dort oder außerhalb dieses Intervalls weitere Nullstellen gibt, bleibt offen.

**Ergebnis a):** Begründet ist, dass es mindestens eine Nullstelle gibt. Nicht begründet ist, dass es keine weitere gibt.

**b)** Ableitung: $f'(x) = \mathrm{e}^x + 2$. Wegen $\mathrm{e}^x > 0$ ist $f'(x) > 0$ für alle $x \in \mathbb{R}$. Also ist $f$ in $\mathbb{R}$ streng monoton steigend und nimmt jeden Wert höchstens einmal an. Zusammen mit der Schülerlösung gibt es genau eine Nullstelle.

**Ergebnis b):** Die Ableitung ist überall positiv, also ist die Funktion streng monoton steigend und hat höchstens eine Nullstelle. Mit dem Vorzeichenwechsel folgt genau eine Nullstelle.

**Typischer Fehler:** „Genau eine" wird wie „mindestens eine" behandelt. Das Wort „genau" verlangt immer zwei Argumente: Existenz (Vorzeichenwechsel und Stetigkeit) und Eindeutigkeit (Monotonie).

### Aufgabe 8: Begründen, Bestimmen und Zeichnen (7 BE, ohne Hilfsmittel)

**a)** Es gilt für alle $x \in \mathbb{R}$:

$$f(-x) = \frac{6}{(-x)^2 + 2} = \frac{6}{x^2 + 2} = f(x)$$

Also ist der Graph symmetrisch bezüglich der $y$-Achse. Für $x \to \infty$ wächst der Nenner unbeschränkt, der Zähler bleibt konstant.

**Ergebnis a):** Der Funktionsterm ändert sich beim Ersetzen von $x$ durch die Gegenzahl nicht. $\lim_{x \to \infty} f(x) = 0$

**b)** Quotientenregel:

$$f'(x) = \frac{0 \cdot (x^2 + 2) - 6 \cdot 2x}{(x^2 + 2)^2} = \frac{-12x}{(x^2 + 2)^2}$$

Der Nenner ist stets positiv. $f'(x) = 0$ liefert $x = 0$. Für $x < 0$ ist $f'(x) > 0$, für $x > 0$ ist $f'(x) < 0$. Der Wechsel von Plus nach Minus bedeutet einen Hochpunkt. Funktionswert: $f(0) = \frac{6}{2} = 3$.

**Ergebnis b):** Hochpunkt $H(0 \mid 3)$

**c)** Funktionswerte: $f(1) = \frac{6}{3} = 2$ und $f(2) = \frac{6}{6} = 1$. Wegen der Symmetrie sind damit auch $f(-1) = 2$ und $f(-2) = 1$ bekannt. Am Rand ist $f(4) = \frac{6}{18} = \frac{1}{3}$.

![Lösung zu Aufgabe 8: Graph von f mit Hochpunkt auf der y-Achse](../assets/00_8.png){width=60%}

**Ergebnis c):** $f(1) = 2$, $f(2) = 1$. Der Graph verläuft symmetrisch zur $y$-Achse und nähert sich außen der $x$-Achse, ohne sie zu erreichen.

**Typischer Fehler:** Beim Zeichnen wird der Hochpunkt spitz statt mit waagrechter Tangente dargestellt, oder der Graph trifft am Rand die $x$-Achse. Der Zähler $6$ ist nie null, also gibt es keine Nullstelle.

### Aufgabe 9: Tee kühlt ab (11 BE, mit Hilfsmitteln)

**a)** Kettenregel:

$$T'(t) = 60 \cdot (-0{,}05) \cdot \mathrm{e}^{-0{,}05t} = -3 \cdot \mathrm{e}^{-0{,}05t}$$

$$T'(10) = -3 \cdot \mathrm{e}^{-0{,}5} \approx -1{,}82$$

**Ergebnis a):** $T'(10) = -3 \cdot \mathrm{e}^{-0{,}5} \approx -1{,}82$

**b)** Der Schüler beschreibt die Differenz $T(10) - T(0)$, also die gesamte Änderung in zehn Minuten. Diese beträgt rund $-23{,}6$ Grad Celsius. Die Ableitung $T'(10)$ ist dagegen die momentane Änderungsrate zum Zeitpunkt zehn Minuten nach Beobachtungsbeginn. Ihre Einheit ist Grad Celsius pro Minute.

**Ergebnis b):** Der Schüler verwechselt die momentane Änderungsrate mit der gesamten Änderung. Richtig ist: Zehn Minuten nach Beobachtungsbeginn nimmt die Temperatur momentan um etwa 1,82 Grad Celsius pro Minute ab.

**c)** Ansatz: $20 + 60 \cdot \mathrm{e}^{-0{,}05t} = 50$. Umformen ergibt $\mathrm{e}^{-0{,}05t} = \frac{1}{2}$, also $-0{,}05t = -\ln(2)$ und

$$t = 20 \cdot \ln(2) \approx 13{,}9$$

**Ergebnis c):** $t = 20 \cdot \ln(2) \approx 13{,}9$. Etwa 13,9 Minuten nach Beobachtungsbeginn hat der Tee die gesuchte Temperatur.

**d)** Für $t \to \infty$ strebt $\mathrm{e}^{-0{,}05t}$ gegen null.

**Ergebnis d):** $\lim_{t \to \infty} T(t) = 20$. Langfristig nähert sich die Temperatur des Tees dem Wert 20 Grad Celsius, der im Modell als Umgebungstemperatur gedeutet werden kann.

**e)** Zum Widerlegen genügen zwei gleich lange Zeitspannen mit verschiedenen Prozentsätzen. Man wählt als Länge die Zeit aus c):

$$T(0) = 20 + 60 = 80$$

$$T(20 \cdot \ln(2)) = 20 + 60 \cdot \frac{1}{2} = 50$$

$$T(40 \cdot \ln(2)) = 20 + 60 \cdot \frac{1}{4} = 35$$

In der ersten Zeitspanne sinkt die Temperatur um den Anteil $\frac{30}{80} = 0{,}375$, also um 37,5 Prozent. In der zweiten sinkt sie um den Anteil $\frac{15}{50} = 0{,}3$, also nur um 30 Prozent. Um denselben Prozentsatz nimmt nur der Unterschied zur Temperatur von $20$ Grad Celsius ab, also der Summand $60 \cdot \mathrm{e}^{-0{,}05t}$.

**Ergebnis e):** Die Aussage ist falsch.

**Typischer Fehler:** In e) wird aus der e-Funktion sofort auf eine prozentual gleiche Abnahme geschlossen und der Summand $20$ übersehen. Kontrolle: Bei stets gleichem Prozentsatz müsste die Temperatur langfristig gegen null streben, das widerspricht dem Ergebnis von d).

## Stufe 3: Knifflig

### Aufgabe 10: Zeigen mithilfe einer Skizze (6 BE, ohne Hilfsmittel)

**a)** Für $0 \leq x \leq 2$ folgt aus $y = \sqrt{4 - x^2}$ durch Quadrieren $x^2 + y^2 = 4$ mit $y \geq 0$. Der Graph des Integranden ist also in diesem Bereich ein Viertel des Kreises um den Ursprung mit Radius $2$.

![Lösung zu Aufgabe 10: Viertelkreis mit Radius 2 im ersten Quadranten, Fläche getönt](../assets/00_10.png){width=45%}

Der Integrand ist nirgends negativ. Das Integral ist daher der Inhalt der Fläche zwischen Graph und $x$-Achse, also der Inhalt des Viertelkreises:

$$\int_0^2 \sqrt{4 - x^2} \,\mathrm{d}x = \frac{1}{4} \cdot \pi \cdot 2^2 = \pi$$

**Ergebnis a):** Das Integral ist der Flächeninhalt eines Viertelkreises mit Radius zwei, und dieser hat den angegebenen Wert.

**b)** Ausmultiplizieren und Aufteilen des Integrals:

$$\int_{-2}^2 (x^3 + 1) \cdot \sqrt{4 - x^2} \,\mathrm{d}x = \int_{-2}^2 x^3 \cdot \sqrt{4 - x^2} \,\mathrm{d}x + \int_{-2}^2 \sqrt{4 - x^2} \,\mathrm{d}x$$

Erster Summand: Der Integrand ändert beim Ersetzen von $x$ durch $-x$ nur das Vorzeichen, denn $x^3$ wechselt das Vorzeichen und $\sqrt{4 - x^2}$ bleibt gleich. Sein Graph ist punktsymmetrisch zum Ursprung. Die Flächenstücke links und rechts der $y$-Achse sind gleich groß und liegen auf verschiedenen Seiten der $x$-Achse, das Integral hat den Wert $0$.

Zweiter Summand: Der Graph ist symmetrisch zur $y$-Achse. Das Integral ist also doppelt so groß wie das aus a) und hat den Wert $2\pi$.

Die Summe ist $0 + 2\pi = 2\pi$.

**Ergebnis b):** Der Anteil mit der dritten Potenz ist punktsymmetrisch und liefert den Wert null, der übrige Anteil ist der Flächeninhalt des Halbkreises.

**Typischer Fehler:** In a) wird nur der Viertelkreis gezeichnet, ohne zu begründen, dass der Graph wirklich ein Kreisbogen ist. Eine Skizze allein zeigt das nicht, erst die Gleichung $x^2 + y^2 = 4$. In b) wird vergeblich eine Stammfunktion gesucht.

### Aufgabe 11: Schülerlösung zu „Beurteilen Sie" (5 BE, ohne Hilfsmittel)

**a)** Die Aussage betrifft alle Paare streng monoton steigender Funktionen. Ein passendes Beispiel zeigt nur, dass sie für dieses eine Paar zutrifft.

**Ergebnis a):** Ein einzelnes Beispiel kann eine Aussage über alle solchen Funktionen nicht beweisen.

**b)** Gegenbeispiel: Beide Funktionen haben den Term $x$. Sie sind in $\mathbb{R}$ streng monoton steigend. Das Produkt hat den Term $x \cdot x = x^2$. An der Stelle $-1$ hat es den Wert $1$, an der Stelle $0$ den kleineren Wert $0$. Also ist das Produkt in $\mathbb{R}$ nicht streng monoton steigend.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Jetzt braucht es ein allgemeines Argument. Die beiden Funktionen heißen $u$ und $v$. Für beliebige Stellen $x_1 < x_2$ gilt nach Voraussetzung $u(x_1) < u(x_2)$ und $v(x_1) < v(x_2)$. Addieren der Ungleichungen ergibt

$$u(x_1) + v(x_1) < u(x_2) + v(x_2)$$

Also ist die Summe streng monoton steigend.

**Ergebnis c):** Die Aussage ist wahr.

**Typischer Fehler:** In c) wird mit $u'(x) > 0$ und $v'(x) > 0$ argumentiert. Von Ableitungen ist aber keine Rede, und auch bei differenzierbaren Funktionen kann die Ableitung einer streng monoton steigenden Funktion an einzelnen Stellen null sein, zum Beispiel bei $x^3$ an der Stelle $0$.
