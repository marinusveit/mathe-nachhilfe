# Aufgaben zu Rezept 09: Grenzwerte und Asymptoten

> Übungssatz zu [Rezept 09: Grenzwerte und Asymptoten](../rezepte/09_grenzwerte.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/09_grenzwerte.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Verhalten im Unendlichen (5 BE, ohne Hilfsmittel)

Untersuchen Sie jeweils das Verhalten der Funktion für $x \to \infty$.

**a)** $f(x) = \dfrac{6x^2 - x}{2x^2 + 5}$ *(1 BE)*

**b)** $g(x) = 100x^2 - x^3$ *(1 BE)*

**c)** $h(x) = (x^2 + 7) \cdot \mathrm{e}^{-x}$ *(1 BE)*

**d)** $k(x) = \dfrac{\ln(x) - 4x}{2x}$ *(2 BE)*

### Aufgabe 2: Einseitige Grenzwerte (5 BE, ohne Hilfsmittel)

Untersuchen Sie das Verhalten der Funktion bei Annäherung an die angegebene Stelle.

**a)** $f(x) = \dfrac{x + 1}{x - 4}$ für $x \to 4^-$ und für $x \to 4^+$ *(2 BE)*

**b)** $g(x) = \dfrac{x - 5}{(x + 1)^2}$ für $x \to -1^-$ und für $x \to -1^+$ *(2 BE)*

**c)** $h(x) = \ln(3 - x)$ für $x \to 3^-$ *(1 BE)*

### Aufgabe 3: Asymptoten angeben (4 BE, ohne Hilfsmittel)

**a)** Gegeben ist die in $\mathbb{R} \setminus \{-3\}$ definierte Funktion $f$ mit $f(x) = 2 - \dfrac{5}{x + 3}$. Geben Sie Gleichungen aller Asymptoten des Graphen von $f$ an. *(2 BE)*

**b)** Gegeben ist die in $\mathbb{R}$ definierte Funktion $g$ mit $g(x) = 4\mathrm{e}^{-x} - 1$. Geben Sie eine Gleichung der waagrechten Asymptote des Graphen von $g$ an und begründen Sie, dass sich der Graph dieser Geraden nur für $x \to \infty$ und nicht für $x \to -\infty$ nähert. *(2 BE)*

### Aufgabe 4: Bekannte Grenzwerte nutzen (5 BE, ohne Hilfsmittel)

Es gilt $\left(1 + \dfrac{1}{x}\right)^x \to \mathrm{e}$ für $x \to \infty$ und $\dfrac{\sin(x)}{x} \to 1$ für $x \to 0$.

**a)** Bestimmen Sie den Grenzwert von $f(x) = \left(1 + \dfrac{1}{x}\right)^{2x}$ für $x \to \infty$. *(2 BE)*

**b)** Bestimmen Sie den Grenzwert von $g(x) = \dfrac{\sin(x)}{4x}$ für $x \to 0$. *(1 BE)*

**c)** Bestimmen Sie den Grenzwert von $g(x) = \dfrac{\sin(x)}{4x}$ für $x \to \infty$ und begründen Sie Ihre Angabe. *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Zwei waagrechte Asymptoten (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = \dfrac{6\mathrm{e}^x}{\mathrm{e}^x + 2}$.

**a)** Bestimmen Sie die Grenzwerte von $f$ für $x \to -\infty$ und für $x \to \infty$. *(3 BE)*

**b)** Zeigen Sie, dass $f$ streng monoton steigt, und geben Sie die Wertemenge von $f$ an. *(4 BE)*

### Aufgabe 6: Verhalten an allen Rändern (7 BE, ohne Hilfsmittel)

Gegeben ist die Funktion $f$ mit $f(x) = \dfrac{4}{1 - \ln(x)}$ und maximalem Definitionsbereich $D$.

**a)** Bestimmen Sie $D$. *(1 BE)*

**b)** Untersuchen Sie das Verhalten von $f$ für $x \to 0^+$, für $x \to \mathrm{e}^-$, für $x \to \mathrm{e}^+$ und für $x \to \infty$. *(4 BE)*

**c)** Geben Sie Gleichungen der waagrechten und der senkrechten Asymptote des Graphen von $f$ an. Begründen Sie, dass der Graph die waagrechte Asymptote nicht schneidet. *(2 BE)*

### Aufgabe 7: Freier Fall mit Luftwiderstand (10 BE, mit Hilfsmitteln)

Eine Fallschirmspringerin springt aus einem Flugzeug. Bis zum Öffnen des Schirms wird ihre Fallgeschwindigkeit modellhaft durch die Funktion $v$ mit $v(t) = 54 \cdot \left(1 - \mathrm{e}^{-0{,}18t}\right)$ beschrieben. Dabei ist $t \geq 0$ die Zeit in Sekunden nach dem Absprung und $v(t)$ die Geschwindigkeit in Metern pro Sekunde.

**a)** Geben Sie $v(0)$ an, bestimmen Sie $\lim_{t \to \infty} v(t)$ und deuten Sie beide Werte im Sachzusammenhang. *(3 BE)*

**b)** Berechnen Sie den Zeitpunkt, zu dem die Geschwindigkeit $95\,\%$ des Grenzwerts aus Teilaufgabe a) beträgt, auf eine Dezimale genau. *(3 BE)*

**c)** Bestimmen Sie $\lim_{t \to \infty} v'(t)$ und deuten Sie das Ergebnis im Sachzusammenhang. *(2 BE)*

**d)** Beurteilen Sie die folgende Aussage: „Dauert der Fall lange genug, so nimmt die Geschwindigkeit im Modell irgendwann genau den Grenzwert aus Teilaufgabe a) an." *(2 BE)*

### Aufgabe 8: Tunnelquerschnitt (5 BE, ohne Hilfsmittel)

Die obere Begrenzung eines Tunnelquerschnitts wird modellhaft durch den Graphen der Funktion $f$ mit $f(x) = \dfrac{4}{5} \cdot \sqrt{25 - x^2}$ und $x \in [-5;5]$ beschrieben. Der horizontale Boden des Tunnels liegt auf der $x$-Achse. Eine Längeneinheit entspricht einem Meter.

**a)** Zeigen Sie, dass $f'(x) = -\dfrac{4x}{5 \cdot \sqrt{25 - x^2}}$ für $-5 < x < 5$ gilt. *(2 BE)*

**b)** Bestimmen Sie das Verhalten von $f'$ für $x \to 5^-$ und deuten Sie das Ergebnis im Sachzusammenhang. *(3 BE)*

### Aufgabe 9: Schräge Asymptote (5 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R} \setminus \{-2\}$ definierte Funktion $f$ mit $f(x) = \dfrac{2x^2 + 3x - 4}{x + 2}$.

**a)** Bestimmen Sie Gleichungen der senkrechten und der schrägen Asymptote des Graphen von $f$. *(3 BE)*

**b)** Untersuchen Sie, für welche Werte von $x$ der Graph von $f$ unterhalb der schrägen Asymptote verläuft. *(2 BE)*

## Stufe 3: Knifflig

### Aufgabe 10: Wer wächst schneller? (5 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierten Funktionen $f_a$ mit $f_a(x) = \dfrac{3\mathrm{e}^x + 1}{\mathrm{e}^{ax} + 1}$ und $a > 0$.

**a)** Bestimmen Sie die Grenzwerte von $f_1$ und von $f_2$ für $x \to \infty$. *(2 BE)*

**b)** Bestimmen Sie alle Werte von $a > 0$, für die $f_a(x) \to \infty$ für $x \to \infty$ gilt. *(3 BE)*

### Aufgabe 11: Aussagen beurteilen (7 BE, ohne Hilfsmittel)

Die Funktionen $f$ und $g$ sind in $\mathbb{R}^+$ definiert und dort differenzierbar. Beurteilen Sie jeweils, ob die Aussage wahr ist.

**a)** Ist die Gerade mit der Gleichung $y = 2$ waagrechte Asymptote des Graphen von $f$, so nimmt $f$ den Wert $2$ nicht an. *(2 BE)*

**b)** Gilt $f'(x) \to 0$ für $x \to \infty$, so hat der Graph von $f$ eine waagrechte Asymptote. *(2 BE)*

**c)** Gilt $f(x) \to 0$ für $x \to \infty$ und $-5 \leq g(x) \leq 5$ für alle $x > 0$, so gilt auch $f(x) \cdot g(x) \to 0$ für $x \to \infty$. *(3 BE)*
