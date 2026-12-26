# Rezept: Graphentransformationen

> Wie aus einem Grundgraphen durch Streckung, Spiegelung und Verschiebung ein neuer Graph entsteht — allgemein $g(x) = a \cdot f(bx + c) + d$.

### 🔗 Interaktiv in Desmos

**[Desmos-Graph öffnen](https://www.desmos.com/calculator/8mgborkxrg)** — Regler $a$, $b$, $c$, $d$ verschieben und beobachten, wie sich der Graph verformt.

## Typische Aufgabenstellung
> „Beschreiben Sie, wie der Graph von $g$ aus dem Graphen von $f$ hervorgeht."
> „Geben Sie die Koordinaten des Wendepunkts von $h(x) = f(2x) - 1$ an."

## Transformationsregeln

| Transformation | Gleichung | Wirkung |
|---|---|---|
| Verschiebung rechts um $e$ | $g(x) = f(x - e)$ | alle $x$-Werte $+\,e$ |
| Verschiebung links um $e$ | $g(x) = f(x + e)$ | alle $x$-Werte $-\,e$ |
| Verschiebung hoch um $d$ | $g(x) = f(x) + d$ | alle $y$-Werte $+\,d$ |
| Verschiebung runter um $d$ | $g(x) = f(x) - d$ | alle $y$-Werte $-\,d$ |
| Streckung in $y$-Richtung (Faktor $k$) | $g(x) = k \cdot f(x)$ | alle $y$-Werte $\cdot\,k$ |
| Stauchung in $x$-Richtung (Faktor $\tfrac{1}{k}$, für $k > 1$) | $g(x) = f(k \cdot x)$ | alle $x$-Werte $\div\,k$ |
| Spiegelung an $x$-Achse | $g(x) = -f(x)$ | alle $y$-Werte $\cdot\,(-1)$ |
| Spiegelung an $y$-Achse | $g(x) = f(-x)$ | alle $x$-Werte $\cdot\,(-1)$ |

## Schritt-für-Schritt: Besondere Punkte transformieren

**Gegeben:** $f$ hat einen besonderen Punkt $P(x_0 \mid y_0)$, gesucht: Punkt bei $g(x) = a \cdot f(bx + c) + d$

1. **$x$-Koordinate**: $x_{0,\text{neu}} = \dfrac{x_0 - c}{b}$
2. **$y$-Koordinate**: $y_{0,\text{neu}} = a \cdot y_0 + d$
3. **Neuer Punkt**: $P'(x_{0,\text{neu}} \mid y_{0,\text{neu}})$

**Merke:** Die Lage des Punktes ändert sich systematisch. Ein Wendepunkt bleibt ein Wendepunkt; ein Extrempunkt bleibt ein Extrempunkt, wobei sich bei Spiegelung an der $x$-Achse Maximum und Minimum vertauschen können.

## Beispiel (Abitur 2025 A2 2b)
$f$ hat Wendepunkt $W(2 \mid 3)$, gesucht: Wendepunkt von $h(x) = f(2x) - 1$
- $x$-Koordinate: $\tfrac{2}{2} = 1$
- $y$-Koordinate: $3 - 1 = 2$
- Neuer Wendepunkt: $W'(1 \mid 2)$

## Schritt-für-Schritt: Transformation beschreiben

1. Vergleiche $g(x)$ mit $f(x)$ — identifiziere $a$, $b$, $c$, $d$
2. $x$-Richtung (innen). Die Reihenfolge hängt davon ab, wie der Term dasteht:
   - $f(bx + c)$: **erst verschieben** (von jedem $x$-Wert $c$ abziehen), **dann stauchen** (durch $b$ teilen)
   - $f(b \cdot (x - e))$: **erst stauchen** (durch $b$ teilen), **dann verschieben** ($e$ addieren)
   - Für $0 < b < 1$ wird gestreckt statt gestaucht, bei negativem $b$ zusätzlich an der $y$-Achse gespiegelt.
3. $y$-Richtung (außen): **erst strecken** (mal $a$), **dann verschieben** ($d$ addieren). Bei negativem $a$ wird zusätzlich an der $x$-Achse gespiegelt.

**Beispiel:** $f(2x - 6) = f(2 \cdot (x - 3))$. Beide Wege führen zum selben Graphen: um $6$ nach rechts und dann stauchen, oder stauchen und dann um $3$ nach rechts. Probe mit dem Punkt $x_0 = 4$: $\tfrac{4 + 6}{2} = 5$ und $\tfrac{4}{2} + 3 = 5$.

## Häufige Fehler
- $f(x - 3)$ verschiebt nach RECHTS, nicht links (Vorzeichen-Falle)
- $f(2x)$ staucht um Faktor $\tfrac{1}{2}$, nicht streckt um $2$
- Reihenfolge bei Kombination: $f(2(x - 1)) = f(2x - 2)$, nicht $f(2x - 1)$. Wer zuerst staucht, muss die $2$ vorher ausklammern.
