# Rezept: Tangente und Normale

> Die Tangente ist die Gerade, die den Graphen an einem Punkt $P$ berührt. Die Normale steht senkrecht darauf — wichtig bei Berührpunkten und Winkelaufgaben.

## Typische Aufgabenstellung
> „Bestimmen Sie die Gleichung der Tangente an den Graphen von $f$ im Punkt $P(a \mid f(a))$."

## Schritt-für-Schritt

### Tangente an der Stelle $a$
1. **Berührpunkt** berechnen: $y_0 = f(a)$
2. **Steigung** berechnen: $m = f'(a)$
3. **Tangentengleichung**: $t(x) = f'(a) \cdot (x - a) + f(a)$

### Tangente mit gegebener Steigung $m$
1. $f'(x) = m$ lösen → Berührstelle(n) $x_0$
2. Berührpunkt: $(x_0 \mid f(x_0))$
3. Tangentengleichung aufstellen

### Tangente von einem externen Punkt $P(p \mid q)$
1. Tangente allgemein: $t(x) = f'(a) \cdot (x - a) + f(a)$, wobei $a$ unbekannt
2. $P$ einsetzen: $q = f'(a) \cdot (p - a) + f(a)$
3. Nach $a$ auflösen → Berührstelle(n)

### Normale
- Steigung für $f'(a) \neq 0$: $m_n = -\dfrac{1}{f'(a)}$ (senkrecht zur Tangente)
- $n(x) = -\dfrac{1}{f'(a)} \cdot (x - a) + f(a)$

## Häufige Fehler
- Punkt-Steigungsform falsch: $(x - a)$ vergessen, stattdessen nur $m \cdot x + f(a)$
- Externe Tangente: $P$ liegt NICHT auf dem Graphen — $P$ nicht als Berührpunkt verwenden
- $f'(a) = 0$ bei Normalen: Die Tangente ist dann waagrecht und die Normale parallel zur $y$-Achse. Ihre Gleichung ist $x = a$. Die Formel mit $-\dfrac{1}{f'(a)}$ geht hier nicht, weil man durch null teilen würde.

## Operatoren-Hinweis
- „Bestimmen Sie die Tangente" = Gleichung angeben
- „Zeigen Sie, dass die Tangente …" = Gleichung aufstellen und gewünschte Eigenschaft nachrechnen
