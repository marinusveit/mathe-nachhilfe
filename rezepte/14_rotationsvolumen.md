# Rezept: Rotationsvolumen

> Dreht man das Flächenstück zwischen dem Graphen von $f$ und der $x$- oder $y$-Achse um diese Achse, entsteht ein dreidimensionaler Rotationskörper. Sein Volumen ergibt sich als Integral — anschaulich als Summe dünner Kreisscheiben.

![Graph von $\sqrt{x}$ (links) und zugehöriger Rotationskörper um die $x$-Achse (rechts)](assets/rotationsvolumen.png)

## Typische Aufgabenstellung
> „Berechnen Sie das Volumen des Rotationskörpers, der durch Rotation des Flächenstücks zwischen dem Graphen von $f$ und der $x$-Achse um die $x$-Achse entsteht."
> „Das Flächenstück rotiert um die $y$-Achse. Bestimmen Sie das Volumen des Körpers."

## Rotation um die x-Achse

$$V = \pi \cdot \int_a^b [f(x)]^2 \, dx$$

### Schritt-für-Schritt

1. **Grenzen** $a$ und $b$ ablesen (aus Aufgabe oder Nullstellen)
2. **Funktionsterm quadrieren**: $[f(x)]^2$ ausrechnen und vereinfachen
3. **Integrieren**: Stammfunktion von $[f(x)]^2$ bestimmen
4. **Einsetzen**: Grenzen einsetzen, Differenz bilden
5. **Mit $\pi$ multiplizieren**: Das $\pi$ steht von der ersten Zeile an vor dem Integral. Ausmultipliziert wird es erst hier.

### Beispiel
$f(x) = \sqrt{x}$ auf $[0;\,4]$:

$$V = \pi \cdot \int_0^4 (\sqrt{x})^2\,dx = \pi \cdot \int_0^4 x\,dx = \pi \cdot \left[\tfrac{x^2}{2}\right]_0^4 = \pi \cdot (8 - 0) = 8\pi$$

## Rotation um die y-Achse

Hier muss die Funktion nach $x$ aufgelöst werden (= Umkehrfunktion).

$$V = \pi \cdot \int_c^d [f^{-1}(y)]^2 \, dy$$

### Schritt-für-Schritt

1. **Umkehrfunktion** bestimmen: $f(x) = y \;\Rightarrow\; x = f^{-1}(y)$. Liegt der Graph symmetrisch zur $y$-Achse, nur die rechte Hälfte nehmen.
2. **Grenzen als $y$-Werte**: kleinste und größte Höhe des Flächenstücks
3. **$[f^{-1}(y)]^2$ integrieren** nach $dy$
4. **Mit $\pi$ multiplizieren**

### Beispiel (Musterabitur 2026, Aufgabe A6)
Der Graph von $f(x) = \tfrac{1}{4}x^2$ und die Gerade $y = 1$ schließen ein Flächenstück ein, das um die $y$-Achse rotiert.

Für $x \geq 0$ gilt $x = f^{-1}(y) = 2\sqrt{y}$, also $[f^{-1}(y)]^2 = 4y$. Die Grenzen sind $f(0) = 0$ und die Gerade $y = 1$.

$$V = \pi \cdot \int_0^1 4y\,dy = \pi \cdot \left[2y^2\right]_0^1 = 2\pi$$

## Hohlkörper (Rotation zwischen zwei Kurven)

Wenn der Bereich zwischen $f$ und $g$ (mit $f(x) \geq g(x) \geq 0$) rotiert wird:

$$V = \pi \cdot \int_a^b \left([f(x)]^2 - [g(x)]^2\right) dx$$

**Achtung:** Nicht $(f - g)^2$ verwenden! Die Quadrate werden einzeln gebildet.

## Häufige Fehler

- **$\pi$ vergessen**: Schreib es in jeder Zeile mit, dann geht es nicht verloren.
- **Quadrat vergessen**: $V = \pi \int f(x)\,dx$ ist FALSCH, es muss $[f(x)]^2$ sein
- **Falsche Achse**: Bei Rotation um die $y$-Achse braucht man die Umkehrfunktion und $y$-Grenzen
- **$(f - g)^2$ statt $f^2 - g^2$**: Beim Hohlkörper werden die Quadrate EINZELN gebildet
- **Negative Funktionswerte**: Kein Problem! Durch das Quadrieren wird alles positiv
- **Einheiten im Sachkontext**: Wenn $f$ in cm und $x$ in cm, dann ist $V$ in $\mathrm{cm}^3$
