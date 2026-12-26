# Aufgaben zu Rezept 18: Wertebereich bestimmen

> Übungssatz zu [Rezept 18: Wertebereich bestimmen](../rezepte/18_wertebereich.md). Rechenwege und typische Fehler stehen im [Lösungsblatt](loesungen/18_wertebereich.md).

## Stufe 1: Grundlagen

### Aufgabe 1: Bekannte Funktionen (5 BE, ohne Hilfsmittel)

Geben Sie jeweils den Wertebereich der Funktion an. Bringen Sie in Teilaufgabe a den Term dazu zuerst auf Scheitelpunktform.

**a)** $f(x) = x^2 - 4x + 7$ mit $x \in \mathbb{R}$ *(2 BE)*

**b)** $g(x) = 5 - \mathrm{e}^x$ mit $x \in \mathbb{R}$ *(1 BE)*

**c)** $h(x) = 3 \cdot \sin(x) - 1$ mit $x \in \mathbb{R}$ *(1 BE)*

**d)** $k(x) = \ln(x) + 2$ mit $x \in \mathbb{R}^+$ *(1 BE)*

### Aufgabe 2: Wertebereich am Graphen ablesen (4 BE, ohne Hilfsmittel)

Die Abbildung zeigt den Graphen $G_f$ einer Funktion $f$ mit dem Definitionsbereich $]-3;3]$. Der Punkt $(-3 \mid 5)$ gehört nicht zu $G_f$, der Punkt $(3 \mid -1)$ gehört dazu. Der tiefste Punkt von $G_f$ ist $(1 \mid -3)$. Links davon fällt $G_f$, rechts davon steigt $G_f$.

![Abbildung zu Aufgabe 2: Graph von f mit offenem linken Rand](assets/18_2.png){width=50%}

**a)** Geben Sie den Wertebereich von $f$ an. *(2 BE)*

**b)** Bestimmen Sie alle Werte von $c \in \mathbb{R}$, für die die Gleichung $f(x) = c$ genau zwei Lösungen hat. *(2 BE)*

### Aufgabe 3: Ränder des Definitionsbereichs (5 BE, ohne Hilfsmittel)

Gegeben ist der Term $x^3 - 3x^2 - 9x + 5$.

**a)** Die Funktion $f$ mit $f(x) = x^3 - 3x^2 - 9x + 5$ hat den Definitionsbereich $[-4;4]$. Bestimmen Sie den Wertebereich von $f$. *(4 BE)*

**b)** Die Funktion $g$ mit $g(x) = x^3 - 3x^2 - 9x + 5$ hat den Definitionsbereich $\mathbb{R}$. Geben Sie den Wertebereich von $g$ an. *(1 BE)*

### Aufgabe 4: Verkettete Funktionen (6 BE, ohne Hilfsmittel)

Bestimmen Sie jeweils den Wertebereich, indem Sie zuerst die Werte der inneren Funktion untersuchen.

**a)** $f(x) = \mathrm{e}^{x^2 - 2}$ mit $x \in \mathbb{R}$ *(2 BE)*

**b)** $g(x) = \sqrt{9 - x^2}$ mit $x \in [-3;3]$ *(2 BE)*

**c)** $h(x) = \dfrac{1}{x^2 + 2}$ mit $x \in \mathbb{R}$ *(2 BE)*

## Stufe 2: Abiturniveau

### Aufgabe 5: Wertebereich und Anzahl der Lösungen (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = (x + 1) \cdot \mathrm{e}^{-x}$.

**a)** Bestimmen Sie den Wertebereich von $f$. *(4 BE)*

**b)** Bestimmen Sie in Abhängigkeit von $c \in \mathbb{R}$ die Anzahl der Lösungen der Gleichung $f(x) = c$. *(3 BE)*

### Aufgabe 6: Lücke im Wertebereich (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R} \setminus \{1\}$ definierte Funktion $f$ mit $f(x) = \dfrac{x^2 + 3}{x - 1}$.

**a)** Bestimmen Sie Lage und Art der Extrempunkte des Graphen von $f$. *(4 BE)*

**b)** Untersuchen Sie das Verhalten von $f$ an den Rändern des Definitionsbereichs und geben Sie den Wertebereich von $f$ an. *(3 BE)*

### Aufgabe 7: Jeder Wert genau einmal (5 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}^+$ definierte Funktion $f$ mit $f(x) = x + \ln(x)$.

**a)** Begründen Sie, dass $f$ im Intervall $[1;\mathrm{e}]$ jeden Wert aus $[1;\mathrm{e} + 1]$ genau einmal annimmt. *(3 BE)*

**b)** Bestimmen Sie den Wertebereich von $f$. *(2 BE)*

### Aufgabe 8: Fallschirmsprung (8 BE, mit Hilfsmitteln)

Die Fallgeschwindigkeit bei einem Fallschirmsprung vor dem Öffnen des Schirms wird für $t \geq 0$ modellhaft durch die Funktion $v$ mit $v(t) = 50 \cdot \left(1 - \mathrm{e}^{-0{,}2t}\right)$ beschrieben. Dabei ist $t$ die Zeit in Sekunden seit dem Absprung und $v(t)$ die Geschwindigkeit in Metern pro Sekunde.

**a)** Zeigen Sie, dass $v$ streng monoton steigt, und bestimmen Sie den Wertebereich von $v$. *(4 BE)*

**b)** Beurteilen Sie die folgende Aussage: Bleibt der Schirm lange genug geschlossen, so beträgt die Geschwindigkeit im Modell irgendwann genau $50\,\frac{\mathrm{m}}{\mathrm{s}}$. *(2 BE)*

**c)** Der Schirm wird $15$ Sekunden nach dem Absprung geöffnet. Geben Sie die Menge aller Geschwindigkeiten, die im Zeitraum $0 \leq t \leq 15$ auftreten, mit exakten Grenzen an. Berechnen Sie die höchste dieser Geschwindigkeiten auf eine Dezimale genau. *(2 BE)*

## Stufe 3: Knifflig

### Aufgabe 9: Wertebereich in Abhängigkeit von einem Parameter (6 BE, ohne Hilfsmittel)

Gegeben sind die in $\mathbb{R}$ definierten Funktionen $f_a$ mit $f_a(x) = x^2 - 2ax + 3a$ und $a \in \mathbb{R}$.

**a)** Bestimmen Sie den Wertebereich von $f_a$ in Abhängigkeit von $a$. *(2 BE)*

**b)** Bestimmen Sie alle Werte von $a$, für die $f_a$ den Wertebereich $[2;\infty[$ hat. *(2 BE)*

**c)** Begründen Sie, dass es keinen Wert von $a$ gibt, für den $f_a$ den Wertebereich $[3;\infty[$ hat. *(2 BE)*

### Aufgabe 10: Aussagen beurteilen (4 BE, ohne Hilfsmittel)

Beurteilen Sie jeweils, ob die Aussage wahr ist.

**a)** Haben zwei in $\mathbb{R}$ definierte Funktionen $f$ und $g$ beide den Wertebereich $[0;1]$, so hat die Funktion $s$ mit $s(x) = f(x) + g(x)$ den Wertebereich $[0;2]$. *(2 BE)*

**b)** Hat eine in $\mathbb{R}$ definierte Funktion $f$ den Wertebereich $[-2;3]$, so hat die Funktion $b$ mit $b(x) = \lvert f(x) \rvert$ den Wertebereich $[0;3]$. *(2 BE)*

### Aufgabe 11: Welche Steigungen kommen vor? (7 BE, ohne Hilfsmittel)

Gegeben ist die in $\mathbb{R}$ definierte Funktion $f$ mit $f(x) = (x^2 + 1) \cdot \mathrm{e}^{-x}$. Der Graph von $f$ wird mit $G_f$ bezeichnet.

**a)** Zeigen Sie, dass $f'(x) = -(x - 1)^2 \cdot \mathrm{e}^{-x}$ gilt, und bestimmen Sie den Wertebereich von $f'$. *(4 BE)*

**b)** Bestimmen Sie alle Werte von $m \in \mathbb{R}$, für die $G_f$ an genau drei Stellen die Steigung $m$ hat. Verwenden Sie dabei, dass $f''(x) = (x - 1) \cdot (x - 3) \cdot \mathrm{e}^{-x}$ gilt. *(3 BE)*
