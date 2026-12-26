# Lösungen zu Rezept 11: Integrale im Sachkontext

> Lösungen zum [Übungssatz 11](../11_sachkontext_integral.md). Verfahren: [Rezept 11: Integrale im Sachkontext](../../rezepte/11_sachkontext_integral.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Wachstum eines Baums (4 BE, ohne Hilfsmittel)

**a)** Das Integral über die Wachstumsgeschwindigkeit ist die Gesamtänderung der Höhe. Die Einheit ist Zentimeter pro Jahr mal Jahr, also Zentimeter.

**Ergebnis a):** Vom Beginn des sechsten bis zum Ende des zehnten Jahres nach der Pflanzung wächst der Baum insgesamt um einhundertvierzig Zentimeter.

**b)** Neue Höhe gleich alte Höhe plus Änderung: $160 + 140 = 300$.

**Ergebnis b):** Der Baum ist dann $300\,\mathrm{cm}$ hoch.

**c)** $\frac{1}{5} \cdot 140 = 28$. Der Zeitraum dauert fünf Jahre, also ist der Term der durchschnittliche Funktionswert von $w$ im Intervall $[5;10]$. Er hat die Einheit von $w$.

**Ergebnis c):** In diesem Zeitraum wächst der Baum durchschnittlich um $28\,\mathrm{cm}$ pro Jahr.

**Typischer Fehler:** Der Integralwert in a) wird als Höhe des Baums gedeutet. Ein Integral über eine Änderungsrate liefert nur den Zuwachs, die Ausgangshöhe steckt nicht darin.

### Aufgabe 2: Getreidesilo (5 BE, ohne Hilfsmittel)

**a)** Bestand gleich Anfangsbestand plus Integral über die Füllrate:

$$B(t) = 20 + \int_0^t (24 - 6x)\,\mathrm{d}x = 20 + \left[24x - 3x^2\right]_0^t = 20 + 24t - 3t^2$$

**Ergebnis a):** $B(t) = 20 + 24t - 3t^2$

**b)** $B(4) = 20 + 96 - 48 = 68$

**Ergebnis b):** Am Ende enthält das Silo $68$ Tonnen Getreide.

**c)** Bedingung $B(t) = 56$:

$$20 + 24t - 3t^2 = 56$$

$$-3t^2 + 24t - 36 = 0$$

$$t^2 - 8t + 12 = 0$$

$$(t - 2) \cdot (t - 6) = 0$$

Lösungen der Gleichung sind $2$ und $6$. Der Wert $6$ liegt außerhalb des Zeitraums $0 \leq t \leq 4$ und entfällt.

**Ergebnis c):** Zum Zeitpunkt $t = 2$, also zwei Stunden nach Beginn, enthält das Silo die genannte Menge.

**Typischer Fehler:** Der Anfangsbestand von $20$ Tonnen wird vergessen. Eine Kontrolle mit $t = 0$ deckt das auf, denn $B(0)$ muss $20$ sein. In c) wird die zweite Lösung nicht am Definitionsbereich geprüft.

### Aufgabe 3: Temperatur in einer Kühlbox (5 BE, ohne Hilfsmittel)

**a)** Funktionswerte: $k(0) = 20$ und $k(2) = 12 - 24 + 20 = 8$.

$$\frac{k(2) - k(0)}{2 - 0} = \frac{8 - 20}{2} = -6$$

**Ergebnis a):** Die mittlere Änderungsrate beträgt $-6$ Grad Celsius pro Stunde.

**b)** Durchschnittlicher Funktionswert von $k$ im Intervall $[0;4]$:

$$\frac{1}{4} \cdot \int_0^4 (3t^2 - 12t + 20)\,\mathrm{d}t = \frac{1}{4} \cdot \left[t^3 - 6t^2 + 20t\right]_0^4 = \frac{1}{4} \cdot (64 - 96 + 80) = \frac{48}{4} = 12$$

**Ergebnis b):** Die durchschnittliche Temperatur beträgt $12$ Grad Celsius.

**c)** Es gilt $k(4) = 48 - 48 + 20 = 20$ und ebenso $k(0) = 20$. In die mittlere Änderungsrate gehen nur diese beiden Randwerte ein. Der Verlauf dazwischen, hier das Sinken und das anschließende Steigen, bleibt unberücksichtigt.

**Ergebnis c):** Die Temperatur ist am Anfang und am Ende gleich. Abnahme und Zunahme dazwischen gleichen sich aus.

**Typischer Fehler:** In b) wird die mittlere Änderungsrate berechnet oder nur der Mittelwert der Randwerte $20$ und $20$ gebildet. Gefragt ist der Durchschnitt aller Temperaturen, und dafür braucht es das Integral. Die Einheit hilft: Grad Celsius für den Durchschnitt, Grad Celsius pro Stunde für die Änderungsrate.

### Aufgabe 4: Zisterne (5 BE, ohne Hilfsmittel)

**a)** Die erste Strecke fällt von $4$ auf $-2$ über sechs Stunden, also mit der Steigung $-1$. Sie schneidet die $t$-Achse deshalb bei $4$.

Für $0 \leq t < 4$ ist die Änderungsrate positiv, das Volumen nimmt zu. Für $4 < t < 10$ ist sie negativ, das Volumen nimmt ab. Zum Zeitpunkt $4$ ist das Volumen also am größten.

Die Zunahme bis dahin ist der Inhalt des Dreiecks über der $t$-Achse: $\frac{1}{2} \cdot 4 \cdot 4 = 8$. Zusammen mit dem Anfangsvolumen: $5 + 8 = 13$.

**Ergebnis a):** Zum Zeitpunkt $t = 4$ ist das Volumen am größten, es beträgt dann $13\,\mathrm{m}^3$.

**b)** Zwischen $4$ und $10$ begrenzt der Graph mit der $t$-Achse ein Trapez unterhalb der Achse. Die parallelen Seiten haben die Längen $6$ und $2$, die Höhe ist $2$:

$$\frac{1}{2} \cdot (6 + 2) \cdot 2 = 8$$

In dieser Zeit nimmt das Volumen um $8\,\mathrm{m}^3$ ab: $13 - 8 = 5$.

**Ergebnis b):** Nach zehn Stunden enthält die Zisterne $5\,\mathrm{m}^3$ Wasser.

**Typischer Fehler:** Der Hochpunkt des dargestellten Graphen wird als Zeitpunkt des größten Volumens genannt. Der Graph zeigt aber die Änderungsrate. Das Volumen ist dort am größten, wo die Rate von positiv zu negativ wechselt.

## Stufe 2: Abiturniveau

### Aufgabe 5: Solaranlage (12 BE, mit Hilfsmitteln)

**a)** Die Energie ist das Integral über die Leistung. Eine Stammfunktion von $p$ ist $P(t) = -\frac{72}{\pi} \cdot \cos\left(\frac{\pi}{12} t\right)$, denn $6 : \frac{\pi}{12} = \frac{72}{\pi}$.

$$\int_0^{12} p(t)\,\mathrm{d}t = P(12) - P(0) = -\frac{72}{\pi} \cdot \cos(\pi) + \frac{72}{\pi} \cdot \cos(0) = \frac{144}{\pi} \approx 45{,}8$$

**Ergebnis a):** Die Anlage liefert $\frac{144}{\pi} \approx 45{,}8$ Kilowattstunden.

**b)** Durchschnittliche Leistung:

$$\frac{1}{12} \cdot \int_0^{12} p(t)\,\mathrm{d}t = \frac{1}{12} \cdot \frac{144}{\pi} = \frac{12}{\pi} \approx 3{,}8$$

Mittlere Änderungsrate der Leistung:

$$\frac{p(12) - p(0)}{12 - 0} = \frac{0 - 0}{12} = 0$$

**Ergebnis b):** Die durchschnittliche Leistung beträgt $\frac{12}{\pi} \approx 3{,}8$ Kilowatt, die mittlere Änderungsrate $0$ Kilowatt pro Stunde.

**c)** Bedingung:

$$6 \cdot \sin\left(\frac{\pi}{12} t\right) = 1{,}5$$

Also muss $\sin\left(\frac{\pi}{12} t\right) = 0{,}25$ gelten. Der Taschenrechner liefert im Bogenmaß für den Winkel den Wert $0{,}25268$. Daraus folgt $t_1 = \frac{12}{\pi} \cdot 0{,}25268 \approx 0{,}97$.

Der Graph von $p$ ist symmetrisch zur Geraden $t = 6$, denn $p$ beschreibt einen halben Sinusbogen zwischen $0$ und $12$. Also liegt die zweite Lösung bei $12 - t_1$, das ergibt $t_2 \approx 11{,}03$.

**Ergebnis c):** $t_1 \approx 0{,}97$, $t_2 \approx 11{,}03$

**d)** Zwischen den beiden Zeitpunkten liefert die Anlage mehr Leistung, als der Haushalt benötigt. Der Integrand ist die überschüssige Leistung, das Integral also die überschüssige Energie.

Mit $P$ aus a) und den gerundeten Zeitpunkten:

$$P(11{,}03) - P(0{,}97) \approx 44{,}37$$

$$1{,}5 \cdot (11{,}03 - 0{,}97) = 15{,}09$$

Die Differenz ist rund $29{,}28$, auf eine Dezimale also $29{,}3$. Die Rundung der Zeitpunkte wirkt sich hier kaum aus, weil der Integrand an den Grenzen fast null ist.

**Ergebnis d):** Das Integral gibt die Energie an, die zwischen den beiden Zeitpunkten über den Bedarf des Haushalts hinaus geliefert wird. Das sind $E \approx 29{,}3$ Kilowattstunden.

**Typischer Fehler:** In c) ist der Taschenrechner auf Grad eingestellt, oder die zweite Lösung fehlt. Beides fällt auf, wenn man sich den Sinusbogen zwischen $0$ und $12$ vorstellt: Die Höhe $1{,}5$ wird kurz nach dem Start und kurz vor dem Ende erreicht.

### Aufgabe 6: Fischbestand in einem See (10 BE, mit Hilfsmitteln)

**a)** Gleichsetzen und durch $100 \cdot \mathrm{e}^{-0{,}2t}$ teilen:

$$400 \cdot \mathrm{e}^{-0{,}2t} = 100 \cdot \mathrm{e}^{0{,}1t}$$

$$4 = \mathrm{e}^{0{,}3t}$$

Also ist $0{,}3t = \ln(4)$ und damit $t = \frac{\ln(4)}{0{,}3} \approx 4{,}62$.

Die Zuwachsrate fällt streng monoton, die Abgangsrate steigt streng monoton. Vor diesem Zeitpunkt ist der Zuwachs größer als der Abgang, der Bestand nimmt zu. Danach überwiegt der Abgang, der Bestand nimmt ab. Also ist der Bestand zu diesem Zeitpunkt am größten.

**Ergebnis a):** $t = \frac{\ln(4)}{0{,}3} \approx 4{,}62$. Vorher überwiegt der Zuwachs, nachher der Abgang.

**b)** Der Bestand ist der Anfangsbestand plus das Integral über die Differenz der Raten:

$$B(t) = 2000 + \int_0^t \left(400 \cdot \mathrm{e}^{-0{,}2x} - 100 \cdot \mathrm{e}^{0{,}1x}\right)\,\mathrm{d}x$$

Stammfunktion des Integranden: $-2000 \cdot \mathrm{e}^{-0{,}2x} - 1000 \cdot \mathrm{e}^{0{,}1x}$. Einsetzen der Grenzen:

$$B(t) = 2000 - 2000 \cdot \mathrm{e}^{-0{,}2t} - 1000 \cdot \mathrm{e}^{0{,}1t} + 2000 + 1000 = 5000 - 2000 \cdot \mathrm{e}^{-0{,}2t} - 1000 \cdot \mathrm{e}^{0{,}1t}$$

Mit dem Zeitpunkt aus a):

$$B\left(\frac{\ln(4)}{0{,}3}\right) \approx 2619$$

**Ergebnis b):** Der größte Bestand beträgt $B_{\max} \approx 2619$ Fische.

**c)** Einsetzen von $10$ in die Bestandsfunktion:

$$B(10) = 5000 - 2000 \cdot \mathrm{e}^{-2} - 1000 \cdot \mathrm{e} \approx 2011$$

Dieser Wert ist größer als der Anfangsbestand von $2000$ Fischen.

**Ergebnis c):** Die Aussage ist falsch.

**Typischer Fehler:** In c) wird argumentiert, der Bestand müsse kleiner sein, weil am Ende die Abgangsrate deutlich größer ist als die Zuwachsrate. Raten beschreiben nur, wie schnell der Bestand in diesem Moment steigt oder fällt. Für den Vergleich mit dem Anfang zählt die Bilanz über den ganzen Zeitraum.

### Aufgabe 7: Zwei Modellautos (6 BE, ohne Hilfsmittel)

**a)** Gleichsetzen:

$$12t - 3t^2 = 6t$$

$$3t \cdot (2 - t) = 0$$

Für $t > 0$ bleibt nur die Lösung $t = 2$.

**Ergebnis a):** $t = 2$

**b)** Die Differenz der Geschwindigkeiten ist $6t - 3t^2 = 3t \cdot (2 - t)$. Für $0 < t < 2$ ist sie positiv: Das erste Auto ist schneller, sein Vorsprung wächst. Für $t > 2$ ist sie negativ: Das zweite Auto ist schneller, der Vorsprung schrumpft. Also ist der Vorsprung zum Zeitpunkt $2$ am größten.

Der Vorsprung ist das Integral über die Differenz der Geschwindigkeiten:

$$\int_0^2 (6t - 3t^2)\,\mathrm{d}t = \left[3t^2 - t^3\right]_0^2 = 12 - 8 = 4$$

**Ergebnis b):** Bis dahin ist das erste Auto schneller, danach das zweite. Der Vorsprung beträgt $4\,\mathrm{dm}$.

**c)** Beim Einholen ist der Vorsprung wieder null:

$$\int_0^t (6x - 3x^2)\,\mathrm{d}x = 3t^2 - t^3 = t^2 \cdot (3 - t) = 0$$

Für $t > 0$ bleibt nur die Lösung $t = 3$. Sie liegt im betrachteten Zeitraum.

**Ergebnis c):** $t = 3$

**Typischer Fehler:** In c) wird wieder der Zeitpunkt gleicher Geschwindigkeit genannt. Eingeholt ist das erste Auto erst, wenn beide denselben Weg zurückgelegt haben, also bei gleichem Integralwert.

### Aufgabe 8: Schwimmbecken füllen (5 BE, ohne Hilfsmittel)

**a)** Das zugeflossene Volumen bis zum Zeitpunkt $t$ ist $Z(t) - Z(0) = 4 \cdot t \cdot \sqrt{t}$. Bedingung für das volle Becken:

$$4 \cdot t \cdot \sqrt{t} = 32$$

$$t \cdot \sqrt{t} = 8$$

Wegen $4 \cdot \sqrt{4} = 4 \cdot 2 = 8$ ist $t = 4$ eine Lösung. Weil $Z$ streng monoton steigt, ist sie die einzige.

**Ergebnis a):** Das Becken ist zum Zeitpunkt $t = 4$ voll, also nach vier Stunden.

**b)** Zugeflossenes Volumen geteilt durch die Dauer: $\frac{32}{4} = 8$.

**Ergebnis b):** Die durchschnittliche Zuflussrate beträgt $8$ Kubikmeter pro Stunde.

**c)** Die Zuflussrate $z$ steigt streng monoton. Zu jedem Zeitpunkt der zweiten Hälfte ist sie also größer als zu jedem Zeitpunkt der ersten Hälfte. Beide Hälften dauern gleich lang, also fließt in der ersten Hälfte weniger Wasser zu als in der zweiten. Zusammen füllen sie das Becken, die erste Hälfte trägt somit weniger als die halbe Füllmenge bei.

**Ergebnis c):** Die Zuflussrate nimmt ständig zu, deshalb fließt in der ersten Hälfte der Füllzeit weniger Wasser zu als in der gleich langen zweiten Hälfte.

**Typischer Fehler:** In b) wird das arithmetische Mittel aus der Rate am Anfang und der Rate am Ende gebildet, also $6$. Das ist nur bei linearem Verlauf richtig. In c) genügt der Satz „die Rate steigt" allein nicht, der Vergleich gleich langer Zeiträume gehört dazu.

## Stufe 3: Knifflig

### Aufgabe 9: Zwei Arten von Durchschnitt (7 BE, ohne Hilfsmittel)

**a)** Der durchschnittliche Funktionswert von $B'$ im Intervall $[a;b]$ ist

$$\frac{1}{b - a} \cdot \int_a^b B'(t)\,\mathrm{d}t$$

Da $B$ eine Stammfunktion von $B'$ ist, hat das Integral den Wert $B(b) - B(a)$. Der durchschnittliche Funktionswert ist also der Quotient aus $B(b) - B(a)$ und $b - a$. Das ist genau die mittlere Änderungsrate von $B$ in diesem Intervall.

**Ergebnis a):** Nach dem Hauptsatz ist das Integral der Änderungsrate die Differenz der Bestände. Nach Division durch die Länge des Intervalls steht die mittlere Änderungsrate da.

**b)** Gegenbeispiel: $f(t) = 3t^2$ im Intervall $[0;1]$.

Durchschnittlicher Funktionswert: $\frac{1}{1 - 0} \cdot \int_0^1 3t^2\,\mathrm{d}t = \left[t^3\right]_0^1 = 1$.

Mittel der Randwerte: $\frac{0 + 3}{2} = \frac{3}{2}$. Die beiden Werte sind verschieden.

**Ergebnis b):** Die Aussage ist falsch.

**c)** Berechnung des durchschnittlichen Funktionswerts:

$$\int_a^b (mt + n)\,\mathrm{d}t = \left[\frac{m}{2}t^2 + nt\right]_a^b = \frac{m}{2} \cdot (b^2 - a^2) + n \cdot (b - a)$$

Mit $b^2 - a^2 = (b - a) \cdot (b + a)$ lässt sich $b - a$ ausklammern und kürzen:

$$\frac{1}{b - a} \cdot \int_a^b (mt + n)\,\mathrm{d}t = \frac{m}{2} \cdot (b + a) + n$$

Mittel der Randwerte:

$$\frac{(ma + n) + (mb + n)}{2} = \frac{m \cdot (a + b) + 2n}{2} = \frac{m}{2} \cdot (a + b) + n$$

Beide Terme stimmen überein.

**Ergebnis c):** Beide Rechnungen führen für beliebige Koeffizienten und Grenzen auf denselben Term.

**Typischer Fehler:** In c) wird die Aussage nur für eine bestimmte lineare Funktion oder ein bestimmtes Intervall nachgerechnet. Verlangt ist der Nachweis mit allgemeinen Koeffizienten und Grenzen.

### Aufgabe 10: Undichter Behälter (6 BE, mit Hilfsmitteln)

**a)** Bis zum Zeitpunkt $t$ ausgelaufenes Volumen:

$$\int_0^t 50 \cdot \mathrm{e}^{-0{,}1x}\,\mathrm{d}x = \left[-500 \cdot \mathrm{e}^{-0{,}1x}\right]_0^t = 500 - 500 \cdot \mathrm{e}^{-0{,}1t}$$

Der Behälter ist leer, wenn $400$ Liter ausgelaufen sind:

$$500 - 500 \cdot \mathrm{e}^{-0{,}1t} = 400$$

$$\mathrm{e}^{-0{,}1t} = 0{,}2$$

Logarithmieren ergibt $-0{,}1t = \ln(0{,}2)$, also $t = -10 \cdot \ln(0{,}2) = 10 \cdot \ln(5) \approx 16{,}1$.

**Ergebnis a):** Der Behälter ist zum Zeitpunkt $t = 10 \cdot \ln(5) \approx 16{,}1$ leer, also nach rund sechzehn Stunden.

**b)** Nach a) laufen bis zum Zeitpunkt $t$ höchstens $500 - 500 \cdot \mathrm{e}^{-0{,}1t}$ Liter aus. Dieser Wert wächst mit $t$, bleibt wegen $\mathrm{e}^{-0{,}1t} > 0$ stets kleiner als $500$ und nähert sich für $t \to \infty$ dem Wert $500$ beliebig genau an.

- Für $V_0 < 500$ wird das Volumen $V_0$ irgendwann ausgelaufen sein, der Behälter wird leer.
- Für $V_0 \geq 500$ bleibt zu jedem Zeitpunkt ein Rest, der Behälter wird nie leer. Das gilt auch für $V_0 = 500$, denn dann sind zum Zeitpunkt $t$ noch $500 \cdot \mathrm{e}^{-0{,}1t}$ Liter vorhanden, und dieser Wert ist positiv.

**Ergebnis b):** $V_0 \in [500;\infty[$

**Typischer Fehler:** Es wird behauptet, der Behälter laufe immer leer, weil die Abflussrate nie null wird. Entscheidend ist aber die gesamte Abflussmenge, und die ist hier beschränkt. Außerdem wird der Grenzfall $500$ oft falsch zugeordnet.
