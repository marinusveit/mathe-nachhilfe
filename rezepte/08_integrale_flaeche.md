# Rezept: Integrale und Flächenberechnung

> Flächeninhalte zwischen Graph und $x$-Achse (oder zwischen zwei Graphen) per bestimmtem Integral berechnen. Kernpunkt: Vorzeichenwechsel beachten, bei Flächen immer Betrag.

## Typische Aufgabenstellung
> „Berechnen Sie den Flächeninhalt, den der Graph von $f$ mit der $x$-Achse einschließt."
> „Berechnen Sie die Fläche zwischen den Graphen von $f$ und $g$."

## Schritt-für-Schritt: Fläche zwischen Graph und $x$-Achse

1. **Nullstellen** von $f$ bestimmen → Integrationsgrenzen
2. **Vorzeichen prüfen**: Wo ist $f$ positiv, wo negativ?
3. **Betragsmäßig integrieren**: Fläche unter $x$-Achse wird negativ → Betrag nehmen
4. $$A = \left| \int_a^b f(x)\,dx \right| \quad\text{(nur ohne VZW!)} \quad\text{oder intervallweise:}\quad A = \left| \int_a^c f(x)\,dx \right| + \left| \int_c^b f(x)\,dx \right| \quad\text{(VZW bei $c$)}$$

## Schritt-für-Schritt: Fläche zwischen zwei Graphen

1. **Schnittstellen** berechnen: $f(x) = g(x)$ lösen
2. **Prüfen, welche Funktion oben liegt** (Wert einsetzen zwischen den Schnittstellen)
3. $$A = \int_a^b \bigl|f(x) - g(x)\bigr|\,dx = \int_a^b \bigl(\text{oben} - \text{unten}\bigr)\,dx$$

## Schritt-für-Schritt: Parameter aus einem Flächeninhalt

> „Bestimmen Sie $k$ so, dass das Flächenstück den Inhalt $8$ hat."

1. **Grenzen** bestimmen. Sie können von $k$ abhängen.
2. **Flächeninhalt $A(k)$** berechnen, $k$ dabei wie eine Zahl behandeln
3. **Gleichung** $A(k) = 8$ nach $k$ auflösen
4. **Prüfen**, ob $k$ zur Vorgabe passt (z.B. $k > 0$). Darf $k$ auch negativ sein, beide Fälle getrennt rechnen.

**Beispiel:** $f_k(x) = k \cdot (4 - x^2)$ mit $k > 0$ hat die Nullstellen $-2$ und $2$ und verläuft dazwischen oberhalb der $x$-Achse.

$$A(k) = \int_{-2}^2 k \cdot (4 - x^2)\,dx = k \cdot \left[4x - \tfrac{1}{3}x^3\right]_{-2}^2 = \tfrac{32}{3}k$$

Aus $\tfrac{32}{3}k = 8$ folgt $k = \tfrac{3}{4}$.

## Integralfunktion

Bei einer Integralfunktion ist die obere Grenze variabel:

$$J(x) = \int_a^x f(t)\,dt = F(x) - F(a)$$

- **$J(a) = 0$**: Die untere Grenze ist immer eine Nullstelle.
- **$J'(x) = f(x)$** (für stetiges $f$): $J$ ist eine Stammfunktion von $f$. Wo $f$ positiv ist, steigt $J$. Wo $f$ das Vorzeichen wechselt, hat $J$ ein Extremum.
- **Am Graphen von $f$ ablesen** (für $x > a$): Flächen oberhalb der $x$-Achse zählen positiv, Flächen unterhalb negativ. Für $x < a$ dreht sich das Vorzeichen um.

**Beispiel:** $J(x) = \int_1^x (2t - 4)\,dt = \left[t^2 - 4t\right]_1^x = x^2 - 4x + 3$. Die Nullstellen sind $1$ (untere Grenze) und $3$. Bei $x = 2$ wechselt $f$ von minus nach plus, dort hat $J$ ein Minimum.

## Wichtige Stammfunktionen

| $f(x)$ | $F(x)$ |
|---|---|
| $x^n$ | $\dfrac{x^{n+1}}{n+1}$ für $n \neq -1$ |
| $e^{ax}$ | $\dfrac{1}{a} \cdot e^{ax}$ |
| $\dfrac{1}{x}$ | $\ln\lvert x\rvert$ |
| $\sin(ax)$ | $-\dfrac{1}{a} \cdot \cos(ax)$ |
| $\cos(ax)$ | $\dfrac{1}{a} \cdot \sin(ax)$ |

## Häufige Fehler
- Vorzeichen ignoriert: $\int$ kann negativ sein, Fläche ist aber immer $\geq 0$
- Falsches Intervall: Nullstellen vergessen → Flächen heben sich auf
- Fläche zwischen Kurven: $(\text{oben} - \text{unten})$ vertauscht → negatives Ergebnis
- Stammfunktion von $e^{2x}$ ist $\tfrac{1}{2} e^{2x}$, NICHT $e^{2x}$
