# Lösungen zu Rezept 09: Grenzwerte und Asymptoten

> Lösungen zum [Übungssatz 09](../09_grenzwerte.md). Verfahren: [Rezept 09: Grenzwerte und Asymptoten](../../rezepte/09_grenzwerte.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Verhalten im Unendlichen (5 BE, ohne Hilfsmittel)

**a)** Zähler und Nenner durch die höchste Potenz $x^2$ teilen:

$$f(x) = \frac{6x^2 - x}{2x^2 + 5} = \frac{6 - \frac{1}{x}}{2 + \frac{5}{x^2}}$$

Die Brüche $\frac{1}{x}$ und $\frac{5}{x^2}$ streben gegen null, also strebt $f(x)$ gegen $\frac{6}{2} = 3$.

**Ergebnis a):** $\lim_{x \to \infty} f(x) = 3$

**b)** Die höchste Potenz ausklammern:

$$g(x) = 100x^2 - x^3 = x^3 \cdot \left(\frac{100}{x} - 1\right)$$

Der erste Faktor wächst unbeschränkt, die Klammer strebt gegen $-1$.

**Ergebnis b):** $g(x) \to -\infty$ für $x \to \infty$

**c)** Es gilt $h(x) = \frac{x^2 + 7}{\mathrm{e}^x}$. Der Nenner wächst schneller als jede Potenz von $x$, also strebt der Bruch gegen null.

**Ergebnis c):** $\lim_{x \to \infty} h(x) = 0$

**d)** Den Bruch aufteilen:

$$k(x) = \frac{\ln(x) - 4x}{2x} = \frac{1}{2} \cdot \frac{\ln(x)}{x} - 2$$

Da $x$ schneller wächst als $\ln(x)$, strebt $\frac{\ln(x)}{x}$ gegen null.

**Ergebnis d):** $\lim_{x \to \infty} k(x) = -2$

**Typischer Fehler:** In b) wird nur auf den großen Koeffizienten $100$ geschaut und $+\infty$ notiert. Für große $x$ entscheidet aber die höchste Potenz. Probe: $g(200) = 200^2 \cdot (100 - 200)$ ist bereits negativ.

### Aufgabe 2: Einseitige Grenzwerte (5 BE, ohne Hilfsmittel)

**a)** Für $x \to 4$ strebt der Zähler gegen $5$, also gegen eine positive Zahl. Der Nenner strebt gegen null. Links von $4$ ist $x - 4$ negativ, rechts davon positiv.

**Ergebnis a):** $f(x) \to -\infty$ für $x \to 4^-$, $f(x) \to \infty$ für $x \to 4^+$

**b)** Für $x \to -1$ strebt der Zähler gegen $-6$. Der Nenner $(x + 1)^2$ strebt gegen null und ist als Quadrat auf beiden Seiten positiv. Der Quotient ist also auf beiden Seiten negativ und unbeschränkt.

**Ergebnis b):** $g(x) \to -\infty$ für $x \to -1^-$, $g(x) \to -\infty$ für $x \to -1^+$

**c)** Für $x \to 3^-$ strebt das Argument $3 - x$ von rechts gegen null. Der Logarithmus fällt dabei unbeschränkt.

**Ergebnis c):** $h(x) \to -\infty$ für $x \to 3^-$

**Typischer Fehler:** An jeder Nullstelle des Nenners wird ein Vorzeichenwechsel angenommen. Bei $(x + 1)^2$ gibt es keinen, das Vorzeichen bestimmt hier allein der Zähler.

### Aufgabe 3: Asymptoten angeben (4 BE, ohne Hilfsmittel)

**a)** Für $x \to -3$ strebt der Nenner $x + 3$ gegen null, der Bruch ist dort unbeschränkt. Für $x \to \pm\infty$ strebt $\frac{5}{x + 3}$ gegen null, also $f(x)$ gegen $2$.

**Ergebnis a):** senkrechte Asymptote $x = -3$, waagrechte Asymptote $y = 2$

**b)** Für $x \to \infty$ strebt $\mathrm{e}^{-x}$ gegen null, also $g(x)$ gegen $-1$. Für $x \to -\infty$ wächst $\mathrm{e}^{-x}$ dagegen unbeschränkt, also auch $g(x)$. Der Graph entfernt sich dort beliebig weit von der Geraden.

**Ergebnis b):** waagrechte Asymptote $y = -1$. Auf der anderen Seite wachsen die Funktionswerte unbeschränkt, daher nähert sich der Graph der Geraden dort nicht.

**Typischer Fehler:** $\mathrm{e}^{-x}$ wird mit $\mathrm{e}^x$ verwechselt und die Asymptote der falschen Seite zugeordnet. Kontrolle mit einem Wert: $\mathrm{e}^{-(-10)} = \mathrm{e}^{10}$ ist sehr groß.

### Aufgabe 4: Bekannte Grenzwerte nutzen (5 BE, ohne Hilfsmittel)

**a)** Potenzgesetz anwenden:

$$f(x) = \left(1 + \frac{1}{x}\right)^{2x} = \left(\left(1 + \frac{1}{x}\right)^x\right)^2$$

Die innere Klammer strebt gegen $\mathrm{e}$, ihr Quadrat also gegen $\mathrm{e}^2$.

**Ergebnis a):** $\lim_{x \to \infty} f(x) = \mathrm{e}^2$

**b)** Den konstanten Faktor abspalten: $g(x) = \frac{1}{4} \cdot \frac{\sin(x)}{x}$. Der zweite Faktor strebt für $x \to 0$ gegen $1$.

**Ergebnis b):** $\lim_{x \to 0} g(x) = \frac{1}{4}$

**c)** Der Zähler bleibt stets zwischen $-1$ und $1$. Für $x > 0$ gilt deshalb

$$-\frac{1}{4x} \leq \frac{\sin(x)}{4x} \leq \frac{1}{4x}$$

Beide Schranken streben für $x \to \infty$ gegen null, also auch $g(x)$.

**Ergebnis c):** $\lim_{x \to \infty} g(x) = 0$, denn der Zähler ist beschränkt und der Nenner wächst unbeschränkt.

**Typischer Fehler:** In a) wird argumentiert, dass die Klammer gegen $1$ strebt und $1$ hoch irgendetwas $1$ bleibt. Der Exponent wächst aber gleichzeitig mit. In c) wird der Grenzwert für $x \to 0$ auf $x \to \infty$ übertragen.

## Stufe 2: Abiturniveau

### Aufgabe 5: Zwei waagrechte Asymptoten (7 BE, ohne Hilfsmittel)

**a)** Für $x \to -\infty$ strebt $\mathrm{e}^x$ gegen null. Der Zähler strebt gegen $0$, der Nenner gegen $2$, also der Bruch gegen $0$.

Für $x \to \infty$ wachsen Zähler und Nenner unbeschränkt. Deshalb durch $\mathrm{e}^x$ teilen:

$$f(x) = \frac{6\mathrm{e}^x}{\mathrm{e}^x + 2} = \frac{6}{1 + 2\mathrm{e}^{-x}}$$

Wegen $\mathrm{e}^{-x} \to 0$ strebt der Nenner gegen $1$ und der Bruch gegen $6$.

**Ergebnis a):** $\lim_{x \to -\infty} f(x) = 0$, $\lim_{x \to \infty} f(x) = 6$

**b)** Quotientenregel:

$$f'(x) = \frac{6\mathrm{e}^x \cdot (\mathrm{e}^x + 2) - 6\mathrm{e}^x \cdot \mathrm{e}^x}{(\mathrm{e}^x + 2)^2} = \frac{12\mathrm{e}^x}{(\mathrm{e}^x + 2)^2}$$

Zähler und Nenner sind für alle $x \in \mathbb{R}$ positiv, also ist $f'(x) > 0$, und $f$ steigt streng monoton in ganz $\mathbb{R}$.

Da $f$ stetig ist und streng monoton steigt, nimmt $f$ genau die Werte zwischen den beiden Grenzwerten an. Die Grenzwerte selbst werden nicht angenommen.

**Ergebnis b):** Die Ableitung ist überall positiv. Wertemenge $W = ]0;6[$

**Typischer Fehler:** Für $x \to \infty$ wird „unendlich durch unendlich" zu $1$ gekürzt. Erst nach dem Teilen durch $\mathrm{e}^x$ ist der Grenzwert $6$ ablesbar. In b) werden $0$ und $6$ zur Wertemenge gezählt, obwohl sie nur Grenzwerte sind.

### Aufgabe 6: Verhalten an allen Rändern (7 BE, ohne Hilfsmittel)

**a)** Der Logarithmus verlangt $x > 0$. Der Nenner ist null für $\ln(x) = 1$, also für $x = \mathrm{e}$. Diese Stelle ist auszuschließen.

**Ergebnis a):** $D = ]0;\mathrm{e}[ \cup ]\mathrm{e};\infty[$

**b)** Jeweils zuerst den Nenner $1 - \ln(x)$ betrachten:

- Für $x \to 0^+$ strebt $\ln(x)$ gegen $-\infty$, der Nenner also gegen $+\infty$. Der Bruch strebt gegen null.
- Für $x \to \mathrm{e}^-$ ist $\ln(x) < 1$. Der Nenner strebt mit positiven Werten gegen null.
- Für $x \to \mathrm{e}^+$ ist $\ln(x) > 1$. Der Nenner strebt mit negativen Werten gegen null.
- Für $x \to \infty$ strebt der Nenner gegen $-\infty$. Der Bruch strebt gegen null.

**Ergebnis b):** $f(x) \to 0$ für $x \to 0^+$, $f(x) \to \infty$ für $x \to \mathrm{e}^-$, $f(x) \to -\infty$ für $x \to \mathrm{e}^+$, $f(x) \to 0$ für $x \to \infty$

**c)** Die Asymptoten folgen aus b). Ein Schnittpunkt mit der waagrechten Asymptote wäre eine Nullstelle von $f$. Ein Bruch ist aber nur null, wenn sein Zähler null ist, und der Zähler ist konstant $4$.

**Ergebnis c):** waagrechte Asymptote $y = 0$, senkrechte Asymptote $x = \mathrm{e}$. Der Zähler ist nie null, daher hat die Funktion keine Nullstelle.

**Typischer Fehler:** Für $x \to 0^+$ wird wegen $\ln(x) \to -\infty$ sofort eine senkrechte Asymptote $x = 0$ notiert. Der Logarithmus steht aber im Nenner, deshalb strebt $f(x)$ dort gegen null.

### Aufgabe 7: Freier Fall mit Luftwiderstand (10 BE, mit Hilfsmitteln)

**a)** $v(0) = 54 \cdot (1 - 1) = 0$. Für $t \to \infty$ strebt $\mathrm{e}^{-0{,}18t}$ gegen null, die Klammer also gegen $1$.

**Ergebnis a):** $v(0) = 0$ und $\lim_{t \to \infty} v(t) = 54$. Beim Absprung ist die Fallgeschwindigkeit null. Bei langem Fall nähert sie sich im Modell der Grenzgeschwindigkeit in Metern pro Sekunde an.

**b)** Bedingung:

$$54 \cdot \left(1 - \mathrm{e}^{-0{,}18t}\right) = 0{,}95 \cdot 54$$

Division durch $54$ und Umstellen ergibt $\mathrm{e}^{-0{,}18t} = 0{,}05$. Logarithmieren ergibt $-0{,}18t = \ln(0{,}05)$, also

$$t = -\frac{\ln(0{,}05)}{0{,}18} = \frac{\ln(20)}{0{,}18} \approx 16{,}6$$

**Ergebnis b):** $t = \frac{\ln(20)}{0{,}18} \approx 16{,}6$ Sekunden nach dem Absprung

**c)** Kettenregel:

$$v'(t) = 54 \cdot 0{,}18 \cdot \mathrm{e}^{-0{,}18t} = 9{,}72 \cdot \mathrm{e}^{-0{,}18t}$$

Der Faktor $\mathrm{e}^{-0{,}18t}$ strebt gegen null. Die Ableitung der Geschwindigkeit ist die Beschleunigung.

**Ergebnis c):** $\lim_{t \to \infty} v'(t) = 0$. Die Beschleunigung geht gegen null, die Geschwindigkeit ändert sich also mit der Zeit kaum noch.

**d)** Der Grenzwert würde genau dann angenommen, wenn $\mathrm{e}^{-0{,}18t} = 0$ wäre. Die e-Funktion hat aber nur positive Werte. Also gilt $v(t) < 54$ für jeden Zeitpunkt $t \geq 0$.

**Ergebnis d):** Die Aussage ist falsch.

**Typischer Fehler:** Der Grenzwert wird als Wert gedeutet, der „am Ende erreicht" wird. Die Geschwindigkeit kommt ihm beliebig nahe, bleibt aber darunter. In c) wird $v'$ als Geschwindigkeit statt als Beschleunigung gedeutet.

### Aufgabe 8: Tunnelquerschnitt (5 BE, ohne Hilfsmittel)

**a)** Kettenregel mit der inneren Funktion $25 - x^2$ und deren Ableitung $-2x$:

$$f'(x) = \frac{4}{5} \cdot \frac{1}{2 \cdot \sqrt{25 - x^2}} \cdot (-2x) = -\frac{4x}{5 \cdot \sqrt{25 - x^2}}$$

**Ergebnis a):** Die Kettenregel liefert den angegebenen Term.

**b)** Für $x \to 5^-$ strebt der Zähler $-4x$ gegen $-20$. Der Nenner $5 \cdot \sqrt{25 - x^2}$ strebt mit positiven Werten gegen null. Der Quotient fällt also unbeschränkt.

Der Graph wird bei Annäherung an den Randpunkt $(5 \mid 0)$ beliebig steil, seine Tangente dort ist senkrecht.

**Ergebnis b):** $f'(x) \to -\infty$ für $x \to 5^-$. Die Tunnelwand trifft am rechten Rand senkrecht auf den Boden.

**Typischer Fehler:** Die Stelle $5$ wird in $f$ statt in $f'$ betrachtet. Der Wert $f(5) = 0$ sagt nur, dass die Wand dort den Boden erreicht, nicht unter welchem Winkel. Ein zweiter Fehler ist, $-\infty$ als „unendlich tief" statt als Steigung zu deuten.

### Aufgabe 9: Schräge Asymptote (5 BE, ohne Hilfsmittel)

**a)** Für $x \to -2$ strebt der Zähler gegen $8 - 6 - 4 = -2$ und der Nenner gegen null. Also liegt dort eine Polstelle vor.

Polynomdivision: $2x^2 : x = 2x$ und $2x \cdot (x + 2) = 2x^2 + 4x$. Abziehen ergibt $-x - 4$. Weiter ist $-x : x = -1$ und $-1 \cdot (x + 2) = -x - 2$. Abziehen ergibt den Rest $-2$.

$$f(x) = \frac{2x^2 + 3x - 4}{x + 2} = 2x - 1 - \frac{2}{x + 2}$$

Der letzte Summand strebt für $x \to \pm\infty$ gegen null.

**Ergebnis a):** senkrechte Asymptote $x = -2$, schräge Asymptote $y = 2x - 1$

**b)** Die Differenz zwischen Funktionsterm und Asymptotenterm ist

$$f(x) - (2x - 1) = -\frac{2}{x + 2}$$

Sie ist genau dann negativ, wenn $x + 2$ positiv ist, also für $x > -2$. Für $x < -2$ ist sie positiv, dort verläuft der Graph oberhalb.

**Ergebnis b):** unterhalb der schrägen Asymptote für $x > -2$

**Typischer Fehler:** Beim Abziehen in der Polynomdivision wird nur das erste Vorzeichen umgedreht. Kontrolle: Das Produkt $(2x - 1) \cdot (x + 2)$ muss zusammen mit dem Rest $-2$ wieder den Zähler ergeben.

## Stufe 3: Knifflig

### Aufgabe 10: Wer wächst schneller? (5 BE, ohne Hilfsmittel)

**a)** Für $a = 1$ Zähler und Nenner durch $\mathrm{e}^x$ teilen:

$$f_1(x) = \frac{3\mathrm{e}^x + 1}{\mathrm{e}^x + 1} = \frac{3 + \mathrm{e}^{-x}}{1 + \mathrm{e}^{-x}}$$

Dieser Bruch strebt gegen $\frac{3}{1} = 3$.

Für $a = 2$ Zähler und Nenner durch $\mathrm{e}^{2x}$ teilen:

$$f_2(x) = \frac{3\mathrm{e}^x + 1}{\mathrm{e}^{2x} + 1} = \frac{3\mathrm{e}^{-x} + \mathrm{e}^{-2x}}{1 + \mathrm{e}^{-2x}}$$

Der Zähler strebt gegen $0$, der Nenner gegen $1$.

**Ergebnis a):** $\lim_{x \to \infty} f_1(x) = 3$, $\lim_{x \to \infty} f_2(x) = 0$

**b)** Allgemein durch $\mathrm{e}^{ax}$ teilen:

$$f_a(x) = \frac{3\mathrm{e}^x + 1}{\mathrm{e}^{ax} + 1} = \frac{3\mathrm{e}^{(1 - a) \cdot x} + \mathrm{e}^{-ax}}{1 + \mathrm{e}^{-ax}}$$

Wegen $a > 0$ strebt $\mathrm{e}^{-ax}$ gegen null, der Nenner also gegen $1$. Entscheidend ist der Summand $3\mathrm{e}^{(1 - a) \cdot x}$ im Zähler:

- $0 < a < 1$: Der Exponent $(1 - a) \cdot x$ wächst unbeschränkt, also auch $f_a(x)$.
- $a = 1$: Der Summand ist konstant $3$, der Grenzwert ist $3$.
- $a > 1$: Der Exponent fällt unbeschränkt, der Grenzwert ist $0$.

**Ergebnis b):** $a \in ]0;1[$

**Typischer Fehler:** Es wird nur festgestellt, dass Zähler und Nenner gegen unendlich streben, und daraus ein Grenzwert geraten. Entscheidend ist der Vergleich der Exponenten $x$ und $ax$. Beim Fall $a = 1$ entsteht eine endliche Zahl, deshalb gehört er nicht zur Lösungsmenge.

### Aufgabe 11: Aussagen beurteilen (7 BE, ohne Hilfsmittel)

**a)** Gegenbeispiel: $f(x) = 2 + (x - 1) \cdot \mathrm{e}^{-x}$. Der zweite Summand strebt für $x \to \infty$ gegen null, also ist $y = 2$ waagrechte Asymptote. Trotzdem gilt $f(1) = 2 + 0 = 2$.

**Ergebnis a):** Die Aussage ist falsch.

**b)** Gegenbeispiel: die Logarithmusfunktion mit dem Term $\ln(x)$ und der Ableitung $\frac{1}{x}$. Die Ableitung strebt für $x \to \infty$ gegen null, die Funktionswerte wachsen aber unbeschränkt. Der Graph wird immer flacher, ohne sich einer waagrechten Geraden zu nähern.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Aus $-5 \leq g(x) \leq 5$ folgt $\lvert g(x) \rvert \leq 5$ und damit

$$\lvert f(x) \cdot g(x) \rvert = \lvert f(x) \rvert \cdot \lvert g(x) \rvert \leq 5 \cdot \lvert f(x) \rvert$$

Wegen $f(x) \to 0$ strebt auch $5 \cdot \lvert f(x) \rvert$ gegen null. Der Betrag des Produkts liegt zwischen null und einem Term, der gegen null strebt. Also strebt das Produkt gegen null, auch wenn $g$ selbst keinen Grenzwert besitzt.

**Ergebnis c):** Die Aussage ist wahr.

**Typischer Fehler:** In c) wird mit „null mal irgendetwas ist null" begründet. Das genügt nicht, denn $\frac{1}{x} \cdot x^2$ strebt nicht gegen null, obwohl der erste Faktor es tut. Entscheidend ist, dass $g$ beschränkt ist.
