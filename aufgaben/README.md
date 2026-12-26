# Aufgaben zu den Rezepten

Zu jedem Rezept 00 bis 18 gibt es einen Übungssatz `NN_name.md` in drei Stufen (Grundlagen, Abiturniveau, Knifflig) und ein getrenntes Lösungsblatt `loesungen/NN_name.md`. Alle Aufgaben sind selbst erstellt. Die Blätter `17_termumformung_drill.md` und `17_termumformung_drill_2.md` sind kurze Aufwärmübungen zu Rezept 17. Die Aufgabensammlung 16b liegt bei den Rezepten und ergänzt Satz 16.

- Reihenfolge und Zeitplan: [Lernplan](../lernplan.md)
- Zeit: 1 BE entspricht etwa 3 Minuten, wie in der Prüfung (300 Minuten für 100 BE).
- Aufgaben ohne Hilfsmittel mit mehr als 5 BE sind Trainingsblöcke. In Prüfungsteil A hat jede Aufgabe genau 5 BE.
- „Ohne Hilfsmittel" entspricht Prüfungsteil A, „mit Hilfsmitteln" Prüfungsteil B (Formeldokument und WTR).

## Druck und Prüfung

`just pdf` baut die Druckfassungen nach `dist/`. `just verify` rechnet alle Ergebnisse nach.

## Schreibweise der Blätter

Das Prüfskript liest die Blätter, deshalb ist die Form fest.

Aufgabenblatt:

- Aufgabenkopf: `### Aufgabe 3: Titel (5 BE, ohne Hilfsmittel)` oder `(5 BE, mit Hilfsmitteln)`.
- Teilaufgaben beginnen am Zeilenanfang mit `**a)** ` und enden mit `*(2 BE)*`. Die Summe ergibt die BE im Kopf.

Lösungsblatt:

- Gleicher Aufgabenkopf, je Teilaufgabe `**a)** ` mit vollständigem Rechenweg.
- Danach eine Zeile `**Ergebnis a):** ...` (ohne Teilaufgaben `**Ergebnis:** ...`). Alle Werte darin werden mit der Rechnung verglichen, in beide Richtungen. Namen und Einheiten prüft das Skript nur, wo die Rechnung sie mit `Als(...)` verlangt. Es stehen dort nur die gefragten Ergebnisse. Bei Begründungen genügt ein Satz ohne Formel.
- Am Ende jeder Aufgabe ein Absatz `**Typischer Fehler:** ...`.
- Gleichungen werden Glied für Glied geprüft, auch gegen den Funktionsterm der Aufgabe: `f'(x) = ...`, `f(3) = ...`, `F(b) - F(a)`. Ein Term mit Variable gegen eine Zahl (`f'(x) = 2x - 4 = 0`) gilt als Bestimmungsgleichung.
- In einer Aufgabe steht jeder Funktionsname für genau einen Term, sofern ihn nicht eine Teilaufgabe selbst neu einführt.

Formeln in der Ergebniszeile:

| Inhalt | Schreibweise |
|---|---|
| Zahl, gerundet | `$x_1 = \frac{2}{3} \approx 0{,}67$` |
| Punkt | `$H(1 \mid 4)$` |
| Menge | `$D = [0;3[$`, `$]-\infty;1] \cup ]2;\infty[$`, `$\mathbb{R} \setminus \{1; 2\}$` |
| Term, Gerade | `$f'(x) = 2x \cdot \mathrm{e}^{x^2}$`, `$y = 2x + 1$` |
| Grenzwert | `$\lim_{x \to \infty} f(x) = 0$` oder `$f(x) \to -\infty$ für $x \to 0^+$` |
| Art, Verhalten | Bezeichnung direkt vor dem Wert: `Hochpunkt $H(1 \mid 4)$`, `streng monoton fallend in $]-\infty;1]$` |
| Urteil | genau eines der Wörter wahr oder falsch |
| Beide Vorzeichen | `$x_{1/2} = \pm\sqrt{3}$` |

Eulersche Zahl als `\mathrm{e}`, Differential als `\,\mathrm{d}x`, Dezimalkomma als `{,}`, Einheiten als `\,\mathrm{cm}^2`.

## Rechnungen (`pruefung/rechnung_NN.py`)

Jede Rechnung liest ihre Angaben aus dem Aufgabenblatt und rechnet selbst. Das Lösungsblatt wird dafür nicht geöffnet, Ergebnisse stehen nicht als Zahlen im Skript. Hilfen stehen in `pruefung/rechnen.py`:

- `blatt.gegeben("5", "f")` liest den Funktionsterm, `blatt.enthaelt("7", r"T(2 \mid -8)")` bindet jede andere Angabe. Eine Formel mit Zahlen, die keine Rechnung liest, macht den Lauf rot.
- Rückgabe: Werte, Terme, Punkte als Tupel, Mengen. Mit Bedeutung: `hoch(p)`, `tief(p)`, `steigt(menge)`, `Grenzfall(r"-\infty", 0)` (für $f'$ mit `1` als drittem Wert), `Gerundet(wert, 2)`, `Als(wert, davor="...", danach="...")`, `Aussage(True)`.
- `Begruendung()` steht für reinen Text. Das Skript prüft dann nur die Fakten dahinter, den Wortlaut prüft ein Mensch.
