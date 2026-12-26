# Rezept: Umkehrfunktion

> Die Umkehrfunktion $f^{-1}$ macht aus $y$ wieder $x$. Ihr Graph entsteht durch Spiegelung des Graphen von $f$ an der Geraden $y = x$. Umkehrbar ist $f$, wenn jeder $y$-Wert höchstens einmal vorkommt.

**Voraussetzung:** [Rezept 18: Wertebereich bestimmen](18_wertebereich.md) — $D_{f^{-1}} = W_f$ und $W_{f^{-1}} = D_f$, ohne sicheren Wertebereich geht Schritt 4+5 unten schief.

![Umkehrfunktion am Beispiel $e^x$ und $\ln(x)$ als Spiegelung an $y = x$](assets/umkehrfunktion.png)

## Typische Aufgabenstellung
> „Bestimmen Sie die Umkehrfunktion $f^{-1}$."
> „Begründen Sie, dass $f$ umkehrbar ist."
> „Skizzieren Sie den Graphen von $f^{-1}$."

## Schritt-für-Schritt: Umkehrbarkeit begründen

1. Der übliche Weg: Zeige, dass $f$ auf einem **Intervall** **streng monoton** ist. Dann ist $f$ dort umkehrbar.
2. Nachweis: $f'(x) > 0$ im ganzen Intervall (streng monoton steigend)
   ODER $f'(x) < 0$ im ganzen Intervall (streng monoton fallend). Einzelne Nullstellen von $f'$ stören nicht, siehe $x^3$.
3. Ggf. Definitionsbereich **einschränken**, damit $f$ streng monoton ist

**Nicht umkehrbar** zeigst du mit zwei Stellen, die denselben Funktionswert haben, z.B. $(-1)^2 = 1^2$.

**Vorsicht bei Lücken:** $f(x) = \tfrac{1}{x}$ hat überall $f'(x) < 0$, ist aber wegen der Lücke bei $0$ nicht auf ganz $D$ streng monoton. Umkehrbar ist $f$ trotzdem. Strenge Monotonie reicht also aus, ist aber nicht nötig.

## Schritt-für-Schritt: Umkehrfunktion berechnen

1. $y = f(x)$ aufschreiben
2. Nach $x$ auflösen → $x = \dots$ (Ausdruck mit $y$)
3. $x$ und $y$ tauschen → $f^{-1}(x) = \dots$
4. **Definitionsbereich** von $f^{-1}$ $=$ Wertebereich von $f$
5. **Wertebereich** von $f^{-1}$ $=$ Definitionsbereich von $f$

## Graph
- Graph von $f^{-1}$ $=$ Spiegelung des Graphen von $f$ an der Geraden $y = x$
- Aus dem Punkt $(a \mid b)$ wird $(b \mid a)$.

## Schritt-für-Schritt: Schnittpunkte mit $y = x$

1. $f(x) = x$ lösen
2. Jede Lösung $x_S$ gibt einen Punkt $(x_S \mid x_S)$, der auf **beiden** Graphen liegt.

- Ist $f$ **streng monoton steigend**, sind das alle gemeinsamen Punkte von $f$ und $f^{-1}$.
- Ist $f$ streng monoton fallend, kann es weitere geben: $f(x) = 3 - x$ ist seine eigene Umkehrfunktion, da stimmen sogar alle Punkte überein.

**Beispiel:** $f(x) = x^2$ für $x \geq 0$: Aus $x^2 = x$ folgt $x = 0$ oder $x = 1$. Die Graphen von $x^2$ und $\sqrt{x}$ treffen sich in $(0 \mid 0)$ und $(1 \mid 1)$.

## Schritt-für-Schritt: Steigung der Umkehrfunktion

Den Term von $f^{-1}$ braucht man dafür nicht. Beim Spiegeln an $y = x$ wird aus der Steigung $m$ die Steigung $\tfrac{1}{m}$:

$$\left(f^{-1}\right)'(b) = \frac{1}{f'(a)} \quad\text{mit } f(a) = b \text{ und } f'(a) \neq 0$$

1. **$a$ finden**: $f(a) = b$ lösen, oft durch Probieren
2. **$f'(a)$** berechnen
3. **Kehrwert** bilden

**Beispiel:** $f(x) = x^3 + x$, gesucht ist die Steigung von $f^{-1}$ an der Stelle $2$. Es ist $f(1) = 2$, also $a = 1$. Mit $f'(x) = 3x^2 + 1$ ist $f'(1) = 4$, also $\left(f^{-1}\right)'(2) = \tfrac{1}{4}$.

## Wichtige Umkehrfunktionen

| $f(x)$ | $f^{-1}(x)$ |
|---|---|
| $e^x$ | $\ln(x)$ |
| $\ln(x)$ | $e^x$ |
| $x^2$ ($x \geq 0$) | $\sqrt{x}$ |
| $x^3$ | $\sqrt[3]{x}$ |

## Häufige Fehler
- Umkehrbarkeit behauptet, ohne sie zu begründen
- Steigung der Umkehrfunktion: $b$ statt $a$ in $f'$ eingesetzt. In $f'$ gehört der $x$-Wert von $f$.
- Definitionsbereich von $f^{-1}$ vergessen ($=$ Wertebereich von $f$!)
- $x^2$ ist NICHT umkehrbar auf ganz $\mathbb{R}$ → Einschränkung nötig
- Beim Auflösen: $\pm\sqrt{\,}$ vergessen und dann falsche Lösung gewählt
