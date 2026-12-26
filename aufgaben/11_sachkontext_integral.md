# Aufgaben zu Rezept 11: Integrale im Sachkontext

> Übungssatz zu [Rezept 11: Integrale im Sachkontext](../rezepte/11_sachkontext_integral.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/11_sachkontext_integral.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Wachstum eines Baums (4 BE, ohne Hilfsmittel)

Die Funktion $w$ beschreibt die Wachstumsgeschwindigkeit eines jungen Baums in Zentimetern pro Jahr. Dabei ist $t$ die Zeit in Jahren nach der Pflanzung. Fünf Jahre nach der Pflanzung ist der Baum $160\,\mathrm{cm}$ hoch. Es gilt $\int_5^{10} w(t)\,\mathrm{d}t = 140$.

**a)** Deuten Sie die Gleichung $\int_5^{10} w(t)\,\mathrm{d}t = 140$ im Sachzusammenhang. *(1 BE)*

**b)** Geben Sie die Höhe des Baums zehn Jahre nach der Pflanzung an. *(1 BE)*

**c)** Berechnen Sie den Wert des Terms $\frac{1}{5} \cdot \int_5^{10} w(t)\,\mathrm{d}t$ und deuten Sie ihn im Sachzusammenhang. *(2 BE)*

### Aufgabe 2: Getreidesilo (5 BE, ohne Hilfsmittel)

Ein Silo enthält zu Beginn $20$ Tonnen Getreide und wird vier Stunden lang befüllt. Die momentane Füllrate wird für $0 \leq t \leq 4$ modellhaft durch die Funktion $r$ mit $r(t) = 24 - 6t$ beschrieben. Dabei ist $t$ die Zeit in Stunden seit Beginn der Befüllung und $r(t)$ die Füllrate in Tonnen pro Stunde.

**a)** Bestimmen Sie einen Term der Funktion $B$, die für $0 \leq t \leq 4$ die Getreidemenge im Silo in Tonnen beschreibt. *(2 BE)*

**b)** Berechnen Sie die Getreidemenge im Silo am Ende der Befüllung. *(1 BE)*

**c)** Berechnen Sie den Zeitpunkt, zu dem das Silo $56$ Tonnen Getreide enthält. *(2 BE)*

### Aufgabe 3: Temperatur in einer Kühlbox (5 BE, ohne Hilfsmittel)

Die Temperatur in einer Kühlbox sinkt nach dem Einlegen der Kühlakkus zunächst und steigt später wieder. Sie wird für $0 \leq t \leq 4$ modellhaft durch die Funktion $k$ mit $k(t) = 3t^2 - 12t + 20$ beschrieben. Dabei ist $t$ die Zeit in Stunden nach dem Einlegen und $k(t)$ die Temperatur in Grad Celsius.

**a)** Berechnen Sie die mittlere Änderungsrate der Temperatur in den ersten zwei Stunden. *(1 BE)*

**b)** Berechnen Sie die durchschnittliche Temperatur in den ersten vier Stunden. *(3 BE)*

**c)** Die mittlere Änderungsrate der Temperatur in den ersten vier Stunden ist null. Erklären Sie, weshalb sich die Temperatur in dieser Zeit dennoch ändern kann. *(1 BE)*

### Aufgabe 4: Zisterne (5 BE, ohne Hilfsmittel)

In eine Zisterne fließt Regenwasser, gleichzeitig wird Wasser entnommen. Zu Beobachtungsbeginn enthält sie $5\,\mathrm{m}^3$ Wasser. Die Abbildung zeigt für $0 \leq t \leq 10$ den Graphen der momentanen Änderungsrate $r$ des Wasservolumens in Kubikmetern pro Stunde. Dabei ist $t$ die Zeit in Stunden seit Beobachtungsbeginn. Der Graph besteht aus drei Strecken mit den Eckpunkten $(0 \mid 4)$, $(6 \mid -2)$, $(8 \mid -2)$ und $(10 \mid 0)$.

![Abbildung zu Aufgabe 4: Graph der Änderungsrate r aus drei Strecken](assets/11_4.png){width=65%}

**a)** Bestimmen Sie den Zeitpunkt, zu dem die Zisterne am meisten Wasser enthält, und das zugehörige Wasservolumen. *(3 BE)*

**b)** Bestimmen Sie das Wasservolumen in der Zisterne zehn Stunden nach Beobachtungsbeginn. *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Solaranlage (12 BE, mit Hilfsmitteln)

Die Leistung einer Solaranlage an einem wolkenlosen Tag wird für $0 \leq t \leq 12$ modellhaft durch die Funktion $p$ mit $p(t) = 6 \cdot \sin\left(\frac{\pi}{12} t\right)$ beschrieben. Dabei ist $t$ die Zeit in Stunden seit Sonnenaufgang und $p(t)$ die Leistung in Kilowatt. Eine Leistung von einem Kilowatt liefert in einer Stunde die Energie von einer Kilowattstunde.

**a)** Berechnen Sie die Energie in Kilowattstunden, die die Anlage an diesem Tag liefert, auf eine Dezimale genau. *(3 BE)*

**b)** Berechnen Sie für den Zeitraum $0 \leq t \leq 12$ die durchschnittliche Leistung auf eine Dezimale genau sowie die mittlere Änderungsrate der Leistung. Geben Sie jeweils die Einheit an. *(3 BE)*

**c)** Der Haushalt benötigt durchgehend eine Leistung von $1{,}5$ Kilowatt. Berechnen Sie die beiden Zeitpunkte $t_1 < t_2$, zu denen die Anlage genau diese Leistung liefert, auf zwei Dezimalen genau. *(3 BE)*

**d)** Deuten Sie das Integral $\int_{t_1}^{t_2} (p(t) - 1{,}5)\,\mathrm{d}t$ mit den Zeitpunkten aus Teilaufgabe c im Sachzusammenhang und berechnen Sie seinen Wert auf eine Dezimale genau. *(3 BE)*

### Aufgabe 6: Fischbestand in einem See (10 BE, mit Hilfsmitteln)

In einem See leben zu Beobachtungsbeginn $2000$ Fische einer Art. Die Zuwachsrate durch Nachwuchs wird modellhaft durch $z(t) = 400 \cdot \mathrm{e}^{-0{,}2t}$ beschrieben, die Abgangsrate durch Tod und Fang durch $a(t) = 100 \cdot \mathrm{e}^{0{,}1t}$. Dabei ist $t$ die Zeit in Jahren seit Beobachtungsbeginn mit $0 \leq t \leq 10$, beide Raten sind in Fischen pro Jahr angegeben.

**a)** Berechnen Sie den Zeitpunkt, zu dem beide Raten gleich groß sind, auf zwei Dezimalen genau. Begründen Sie, dass der Fischbestand zu diesem Zeitpunkt am größten ist. *(4 BE)*

**b)** Berechnen Sie den größten Fischbestand auf ganze Fische genau. *(4 BE)*

**c)** Beurteilen Sie die folgende Aussage: Nach dem Modell leben zehn Jahre nach Beobachtungsbeginn weniger Fische im See als zu Beobachtungsbeginn. *(2 BE)*

### Aufgabe 7: Zwei Modellautos (6 BE, ohne Hilfsmittel)

Zwei Modellautos starten gleichzeitig nebeneinander und fahren geradeaus in dieselbe Richtung. Ihre Geschwindigkeiten werden für $0 \leq t \leq 4$ modellhaft durch $v_1(t) = 12t - 3t^2$ und $v_2(t) = 6t$ beschrieben. Dabei ist $t$ die Zeit in Sekunden nach dem Start, die Geschwindigkeiten sind in Dezimetern pro Sekunde angegeben.

**a)** Berechnen Sie den Zeitpunkt $t > 0$, zu dem beide Autos gleich schnell sind. *(1 BE)*

**b)** Begründen Sie, dass der Vorsprung des ersten Autos zum Zeitpunkt aus Teilaufgabe a am größten ist, und berechnen Sie diesen Vorsprung. *(3 BE)*

**c)** Bestimmen Sie den Zeitpunkt $t > 0$, zu dem das zweite Auto das erste einholt. *(2 BE)*

### Aufgabe 8: Schwimmbecken füllen (5 BE, ohne Hilfsmittel)

Ein leeres Becken mit $32\,\mathrm{m}^3$ Fassungsvermögen wird gefüllt. Die Leistung der Pumpe wird dabei allmählich erhöht. Die Zuflussrate wird bis zum vollständigen Füllen modellhaft durch die Funktion $z$ mit $z(t) = 6 \cdot \sqrt{t}$ beschrieben. Dabei ist $t \geq 0$ die Zeit in Stunden seit Füllbeginn und $z(t)$ die Zuflussrate in Kubikmetern pro Stunde. Verwenden Sie, dass die Funktion $Z$ mit $Z(t) = 4 \cdot t \cdot \sqrt{t}$ für $t > 0$ eine Stammfunktion von $z$ ist und $Z(0) = 0$ gilt.

**a)** Bestimmen Sie den Zeitpunkt, zu dem das Becken voll ist. *(2 BE)*

**b)** Berechnen Sie die durchschnittliche Zuflussrate während des Füllens. *(1 BE)*

**c)** Begründen Sie ohne weitere Integralberechnung, dass das Becken nach der Hälfte der Füllzeit weniger als halb voll ist. *(2 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Zwei Arten von Durchschnitt (7 BE, ohne Hilfsmittel)

**a)** Eine in $\mathbb{R}$ definierte Funktion $B$ beschreibt einen Bestand, ihre stetige Ableitung $B'$ dessen momentane Änderungsrate. Zeigen Sie, dass für $a < b$ die mittlere Änderungsrate von $B$ im Intervall $[a;b]$ mit dem durchschnittlichen Funktionswert von $B'$ in diesem Intervall übereinstimmt. *(2 BE)*

**b)** Beurteilen Sie die folgende Aussage: Für jede in $\mathbb{R}$ definierte und stetige Funktion $f$ ist der durchschnittliche Funktionswert im Intervall $[a;b]$ das arithmetische Mittel der beiden Randwerte $f(a)$ und $f(b)$. *(2 BE)*

**c)** Zeigen Sie, dass die Aussage aus Teilaufgabe b für alle linearen Funktionen $f$ mit $f(t) = mt + n$ und $m, n \in \mathbb{R}$ zutrifft. *(3 BE)*

### Aufgabe 10: Undichter Behälter (6 BE, mit Hilfsmitteln)

Aus einem Behälter läuft durch ein Leck Wasser aus. Weil sich das Leck langsam zusetzt, nimmt die Abflussrate ab. Solange sich Wasser im Behälter befindet, wird sie unabhängig von der Füllmenge modellhaft durch die Funktion $q$ mit $q(t) = 50 \cdot \mathrm{e}^{-0{,}1t}$ beschrieben. Dabei ist $t \geq 0$ die Zeit in Stunden seit Entstehen des Lecks und $q(t)$ die Abflussrate in Litern pro Stunde.

**a)** Der Behälter enthält beim Entstehen des Lecks $400$ Liter Wasser. Berechnen Sie den Zeitpunkt, zu dem er leer ist, auf eine Dezimale genau. *(3 BE)*

**b)** Nun enthält der Behälter beim Entstehen des Lecks $V_0$ Liter Wasser. Bestimmen Sie alle Werte von $V_0 > 0$, für die der Behälter nach dem Modell nie leer wird. *(3 BE)*
