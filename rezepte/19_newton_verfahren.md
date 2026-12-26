# Rezept: Newton-Verfahren

> Manche Gleichungen wie $x^3 + x - 1 = 0$ lassen sich mit den Mitteln der Schule nicht nach $x$ auflösen. Das Newton-Verfahren liefert dann Näherungswerte: Man ersetzt den Graphen durch seine Tangente und nimmt deren Nullstelle.

**Voraussetzung:** [Rezept 02: Tangente und Normale](02_tangente_normale.md) (die Formel ist nichts anderes als die Nullstelle einer Tangente).

![Zwei Schritte des Newton-Verfahrens für $f(x) = x^3 + x - 1$ mit dem Startwert $1$](assets/newton_verfahren.png)

## Typische Aufgabenstellung
> „Bestimmen Sie einen Näherungswert für die Nullstelle von $f$, indem Sie den ersten Schritt des Newton-Verfahrens mit dem Startwert $x_0 = 1$ durchführen."

## Formel

$$x_{1} = x_0 - \frac{f(x_0)}{f'(x_0)} \qquad\text{und genauso weiter:}\qquad x_{2} = x_1 - \frac{f(x_1)}{f'(x_1)}$$

**Auswendig lernen**, im Formeldokument steht sie nicht. Zum Herleiten: Die Tangente an der Stelle $x_0$ ist $t(x) = f'(x_0) \cdot (x - x_0) + f(x_0)$. Setze $t(x) = 0$ und löse nach $x$ auf.

## Schritt-für-Schritt

1. **Auf null bringen**: Gesucht ist immer eine Nullstelle.
   - Schnittstelle von $f$ und $g$: $d(x) = f(x) - g(x)$ verwenden
   - Stelle mit $f(x) = 2$: $g(x) = f(x) - 2$ verwenden
   - Extremstelle von $f$: Nullstelle von $f'$ suchen, in der Formel stehen dann $f'$ und $f''$. Danach Vorzeichenwechsel von $f'$ prüfen.
2. **Startwert $x_0$**: aus der Aufgabe, aus der Zeichnung oder über einen Vorzeichenwechsel zwischen zwei Stellen (gilt für stetige Funktionen)
3. **Ableiten** und $f(x_0)$ und $f'(x_0)$ berechnen
4. **Einsetzen** → $x_1$. Für den nächsten Schritt mit $x_1$ genauso.
5. **Aufhören**, wenn die verlangte Zahl von Schritten erreicht ist oder sich die verlangten Dezimalen nicht mehr ändern (Faustregel, kein Beweis). Erst am Ende runden.

## Beispiel

$f(x) = x^3 + x - 1$, Startwert $x_0 = 1$, $f'(x) = 3x^2 + 1$

$$x_1 = 1 - \frac{f(1)}{f'(1)} = 1 - \frac{1}{4} = 0{,}75$$

$$x_2 = 0{,}75 - \frac{f(0{,}75)}{f'(0{,}75)} = 0{,}75 - \frac{0{,}171875}{2{,}6875} \approx 0{,}686$$

Zur Kontrolle: $f(0{,}686) \approx 0{,}009$ ist schon fast null.

## Wann es schiefgeht

- **$f'(x_0) = 0$**: Die Tangente ist waagrecht und schneidet die $x$-Achse nicht, es gibt kein $x_1$. Anderen Startwert wählen. (Ist auch $f(x_0) = 0$, hast du die Nullstelle schon gefunden.)
- **Startwert zu weit weg**: Die Näherungswerte können bei einer anderen Nullstelle landen, hin- und herspringen oder sich immer weiter entfernen.

## Häufige Fehler
- Bruch umgedreht: Im Zähler steht $f(x_0)$, im Nenner $f'(x_0)$
- Minuszeichen verloren: Ist der Bruch negativ, wird $x_1$ **größer** als $x_0$
- Gleichung nicht auf null gebracht: Bei $f(x) = 2$ gehört $f(x_0) - 2$ in den Zähler
- Zwischenwert $x_1$ gerundet und damit weitergerechnet. Mit dem Taschenrechner-Speicher arbeiten.
- $x_1$ als exakte Nullstelle angegeben. Es ist fast immer nur ein Näherungswert. Exakt ist er nur, wenn $f(x_1) = 0$ ist.
