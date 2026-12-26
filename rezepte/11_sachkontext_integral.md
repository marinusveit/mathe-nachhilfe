# Rezept: Integrale im Sachkontext

> In Anwendungen: Momentan- vs. Gesamtänderung, Bestand aus Rate rekonstruieren, Mittelwert einer Funktion über einem Intervall. Einheiten und Antwortsatz nicht vergessen.

## Typische Aufgabenstellung
> „Berechnen Sie die Gesamtänderung im Zeitraum $[a;\,b]$."
> „Bestimmen Sie den Bestand zum Zeitpunkt $t$."
> „Berechnen Sie den durchschnittlichen Funktionswert."

## Schritt-für-Schritt: Gesamtänderung

Wenn $f'(t)$ die Änderungsrate beschreibt:
1. $$\int_a^b f'(t)\,dt = f(b) - f(a) = \text{Gesamtänderung im Intervall } [a;\,b]$$
2. **Einheit**: Das Integral hat die **Einheit von $f$**; anschaulich kürzt sich bei „Einheit von $f$ pro Zeit" mal „Zeit" die Zeiteinheit weg
3. **Deutung**: „Im Zeitraum von $a$ bis $b$ hat sich … um … verändert."

## Schritt-für-Schritt: Bestandsrekonstruktion

Wenn Anfangsbestand $f(a)$ und Änderungsrate $f'(t)$ gegeben:
1. $$f(b) = f(a) + \int_a^b f'(t)\,dt$$
2. **Deutung**: „Zum Zeitpunkt $b$ beträgt der Bestand …"

## Schritt-für-Schritt: Mittlere Änderungsrate

- $$\text{mittlere Änderungsrate} = \frac{f(b) - f(a)}{b - a}$$
- Das ist die Steigung der Sekante. Kennst du den **Bestand** $f$, brauchst du nur zwei Funktionswerte und kein Integral.
- Kennst du nur die **Rate** $f'$, berechnest du zuerst die Gesamtänderung mit dem Integral und teilst dann durch $b - a$.

## Schritt-für-Schritt: Durchschnittlicher Funktionswert

- $$\bar{f} = \frac{1}{b - a} \cdot \int_a^b f(x)\,dx$$
- **Deutung**: „Im Durchschnitt betrug … im Zeitraum $[a;\,b]$ den Wert …"

## Häufige Fehler
- Änderungsrate mit Bestand verwechselt: $f'(t)$ sagt, wie schnell sich der Bestand gerade ändert. Erst das Integral über $f'$ liefert die Änderung, zusammen mit dem Anfangsbestand den Bestand $f(t)$.
- Einheiten falsch: „Liter pro Stunde" integriert → „Liter", nicht „Liter pro Stunde mal Stunden"
- Mittlere Änderungsrate und durchschnittlicher Funktionswert verwechselt
- Vorzeichen: negatives Integral $=$ Abnahme, nicht Fehler
