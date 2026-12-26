# Gutachten zum Abitur-Trainer

**Gesamturteil vorweg:** Die meisten gemeldeten Fehler sind behoben. Vor der Freigabe würde ich insbesondere die Transformationsregeln, das Abbruchkriterium beim Newton-Verfahren und die widersprüchlichen Aussagen im Cheatsheet korrigieren. Der neue Übungssatz ist rechnerisch stimmig. Alle sechs geprüften allgemeinen Aussagen sind wahr und ihre Beweise für das Abiturniveau tragfähig.

Ich habe ausschließlich lesend gearbeitet, keine Testsuite ausgeführt und die ausgeschlossenen Verzeichnisse sowie die Newton-Nachrechnung nicht eingesehen.

## Teil 1 – Befunde nach Schwere

### Hohe Priorität – mathematisch falsche oder irreführende Regeln

**1. [Rezept 04, Z. 30–34 und 46–48](../../rezepte/04_graphentransformationen.md) – Die Reihenfolge stimmt, die allgemeine Transformationsregel noch nicht.**

Die Formulierung „dann stauchen mit dem Faktor $\frac1b$“ versagt bei mehreren zulässigen Parameterwerten.

- $b=\frac12$ ergibt eine Streckung mit Faktor $2$.
- $b=-2$ ergibt zusätzlich eine Spiegelung an der $y$-Achse.
- $b=0$ macht die angegebene Koordinatenformel undefiniert.
- Auch $a=0$ zerstört die behauptete Erhaltung von Wendepunkten.

Das neue Beispiel $f(2x-6)$ ist korrekt.

**Vorschlag für die Regel:**

> Für $a,b\neq0$ gilt:
>
> - Bei $f(bx+c)$ zuerst von jeder $x$-Koordinate $c$ abziehen, dann durch $b$ teilen.
> - Bei $f(b(x-e))$ zuerst durch $b$ teilen, dann $e$ addieren.
> - Jede $y$-Koordinate mit $a$ multiplizieren, dann $d$ addieren.
>
> Negative Faktoren spiegeln zusätzlich. Der Betrag des jeweiligen Faktors entscheidet über Streckung oder Stauchung.

**2. [Rezept 19, Z. 27](../../rezepte/19_newton_verfahren.md) – Gleichbleibende Dezimalstellen garantieren keine Genauigkeit.**

Gegenbeispiel mit $f(x)=x^3$ und $x_0=0{,}014$:

$$x_1=\frac23x_0=0{,}009333\ldots$$

Beide Werte ergeben auf zwei Dezimalstellen gerundet $0{,}01$. Die tatsächliche Nullstelle ist $0{,}00$.

Auch ein kleiner Funktionswert allein garantiert keine gute Näherung der Stelle.

**Vorschlag:**

> Führe die verlangte Anzahl von Schritten aus. Sind keine Schritte vorgegeben, rechne weiter, bis sich die gerundeten Werte stabilisieren. Das ist eine Faustregel, kein Beweis für die Genauigkeit. Runde Zwischenwerte nicht.

**3. [Rezept 19, Z. 23–24](../../rezepte/19_newton_verfahren.md) – Zwei notwendige Prüfungen fehlen.**

- Eine Nullstelle von $f'$ ist zunächst ein Kandidat für eine Extremstelle. Bei $f(x)=x^3$ findet man $x=0$, aber keine Extremstelle.
- Ein Vorzeichenwechsel zwischen zwei Stellen liefert nur bei Stetigkeit eine sichere Nullstelle. Bei $f(x)=1/x$ haben $f(-1)$ und $f(1)$ verschiedene Vorzeichen, trotzdem existiert keine Nullstelle.

**Vorschlag:**

> Extremstelle gesucht? Wende Newton auf $f'$ an und prüfe anschließend die Art der Stelle.
>
> Bei einer stetigen Funktion kannst du über einen Vorzeichenwechsel zunächst ein Intervall mit einer Nullstelle finden.

**4. [Cheatsheet Analysis, Z. 364](../../cheatsheets/analysis.md) – Widerspruch zu Rezept 13.**

Das Cheatsheet nennt strenge Monotonie weiterhin als Voraussetzung der Umkehrbarkeit. Genau das korrigiert das neue Rezept.

Das dortige Gegenbeispiel $f(x)=1/x$ ist überzeugend. Die Funktion ist auf ihrem gesamten Definitionsbereich umkehrbar, obwohl sie dort weder streng steigt noch streng fällt.

Auch das Ableitungskriterium braucht ein Intervall.

**Vorschlag:**

> Umkehrbar ist $f$, wenn jeder Funktionswert höchstens einmal vorkommt. Ein einfacher Nachweis ist strenge Monotonie. Auf einem Intervall genügt dafür $f'>0$ oder $f'<0$.

**5. [Rezept 18, Z. 56–57 und 62](../../rezepte/18_wertebereich.md) – Eine Asymptote bedeutet keine offene Intervallgrenze.**

Die neue Klammerbezeichnung stimmt. Die Anweisung „Asymptoten → offene Klammern“ bleibt falsch.

Beispiel:

$$f(x)=\frac{x^2}{x^2+1}\cdot\frac1{x^2+1}$$

Die waagrechte Asymptote ist $y=0$. Wegen $f(0)=0$ gehört dieser Wert trotzdem zum Wertebereich. Tatsächlich ist $W_f=[0;\frac14]$.

Eine Polstelle ist ebenfalls zunächst eine Information über eine $x$-Stelle. Ob ein bestimmter $y$-Wert fehlt, muss getrennt geprüft werden.

**Vorschlag:**

> Prüfe für jeden Grenzwert, ob der Graph diese Höhe irgendwo erreicht. Nur tatsächlich fehlende Werte ausschließen. Bei $\pm\infty$ ist die Klammer immer offen.

Zusätzlich steht in der [Checkliste des Cheatsheets, Z. 442](../../cheatsheets/analysis.md) weiterhin „eckig = angenommen, rund = nur Grenzwert“. Diese Zeile ebenfalls auf „geschlossen/offen“ umstellen.

**6. [Rezept 03, Z. 17, 20, 42 und 47–53](../../rezepte/03_graphen_zuordnen.md) – Die Stufenrichtung ist repariert, die Zuordnungsstrategie widerspricht sich.**

Zeile 48 behauptet, Nullstellen würden eine Stufe höher zu Extrema. Zeile 52 warnt unmittelbar danach vor genau dieser Schlussfolgerung.

Gegenbeispiel: $f'(x)=3x^2$ hat bei $0$ eine Nullstelle, aber $f(x)=x^3$ besitzt dort kein Extremum.

Außerdem gilt die Zuordnung „Extremum → Wendepunkt“ nicht für beliebige Randextrema. Auf $[0;1]$ hat $f(x)=x$ bei $1$ ein Maximum, die Stammfunktion $F(x)=\frac12x^2$ dort keinen Wendepunkt.

**Vorschlag:**

> - Nullstelle mit Vorzeichenwechsel → Extremstelle eine Stufe höher.
> - Wechsel von Steigen zu Fallen oder umgekehrt → Wendestelle eine Stufe höher.
> - Ohne Vorzeichenwechsel genauer prüfen.

Im [Cheatsheet, Z. 267–268](../../cheatsheets/analysis.md) steht zudem die zu starke Umkehrung „steigt → $f'>0$“. Bei $x^3$ ist $f'(0)=0$. Hier genügt $f'\geq0$ beziehungsweise $f'\leq0$.

### Mittlere Priorität – fehlende Voraussetzungen und missverständliche Anwendungen

**7. [Rezept 10, Z. 22–24](../../rezepte/10_sekanten_tangenten_vergleich.md) – Gleiche Krümmung braucht ein zusammenhängendes Intervall.**

Die neue Prüfung auf einen weiteren gemeinsamen Punkt ist richtig, ebenso das neue kubische Gegenbeispiel.

Die zusätzliche Garantie „wenn der Graph durchgehend gleich gekrümmt ist“ braucht eine Einschränkung. Für

$$f(x)=x^2+\frac1{x^2}$$

gilt überall im Definitionsbereich $f''(x)=2+6/x^4>0$. Trotzdem trifft die Tangente $y=2$ bei $x=1$ den anderen Graphenast bei $x=-1$.

**Vorschlag:**

> Auf einem Intervall mit durchgehend $f''>0$ oder durchgehend $f''<0$ trifft die Tangente den Graphen nur im Berührpunkt.

Bei Aufgaben mit eingeschränktem Bereich sollte außerdem der weitere Schnittpunkt zum erlaubten Bereich gehören.

**8. [Rezept 06, Z. 41–43](../../rezepte/06_funktionenschar.md) – Gemeinsamer Definitionsbereich fehlt.**

Der neue Lösungsweg und das Beispiel $(1\mid1)$ sind korrekt. Das Wegfallen des Parameters allein reicht jedoch bei parameterabhängigen Definitionslücken nicht.

Beispiel:

$$f_k(x)=\frac{x-k}{x-k}+kx,\qquad k\in\mathbb R.$$

Für $k\neq0$ ist $f_k(0)=1$. Für $k=0$ ist die Funktion dort nicht definiert. Der vermeintliche gemeinsame Punkt $(0\mid1)$ gehört nicht zu allen Graphen.

**Vorschlag:**

> Prüfe zuerst, ob die gefundene Stelle für alle erlaubten $k$ definiert ist. Setze sie dann in $f_k$ ein. Ist das Ergebnis unabhängig von $k$, hast du einen gemeinsamen Punkt.

**9. [Rezept 14, Z. 8–9 und 30–37](../../rezepte/14_rotationsvolumen.md) – Der Rechenweg für die $y$-Achse ist allgemeiner formuliert, als er gilt.**

Die Sortierung der Grenzen behebt den Fehler bei fallenden Funktionen. Der allgemeine Weg setzt aber voraus, dass ein geeigneter umkehrbarer Randast gewählt wurde.

Das eigene Beispiel A6 zeigt, warum das wichtig ist. Nähme man für die ganze Parabel die beiden Schnittstellen $a=-2$ und $b=2$, ergäbe die allgemeine Grenzregel $f(a)=f(b)=1$ und damit fälschlich das Volumen null.

Die Beispielrechnung selbst wählt richtigerweise den rechten Ast.

**Vorschlag:**

> Wähle den Graphenast, der den Radius der Kreisscheiben beschreibt. Löse dort nach $x$ auf. Bestimme anschließend die kleinste und größte Höhe des Flächenstücks.

In den typischen Aufgabenstellungen ebenfalls „Flächenstück“ verwenden. Die Rotation des Graphen allein erzeugt eine Oberfläche.

**10. [Rezept 15, Z. 38, 42, 46, 50 und 64](../../rezepte/15_uneigentliche_integrale.md) – Die Potenzregel stimmt, die allgemeinen Erklärungen zu Polstellen sind noch unvollständig.**

- Für $\int_0^1x^{-p}\,dx$ lautet das vollständige Konvergenzkriterium $p<1$. Bei $p\leq0$ gibt es keine unbeschränkte Polstelle. Die aktuelle Aussage für $0<p<1$ ist in ihrem Kontext richtig.
- Die Formulierung mit einem beidseitigen Grenzwert in Zeile 42 erfasst $1/x$ bei $0$ nicht sauber. Dort sind die beiden einseitigen Grenzwerte verschieden.
- Bei einer inneren Polstelle müssen **beide** Teilintegrale getrennt konvergieren. Sonst könnte man bei $\int_{-1}^1\frac1x\,dx$ durch symmetrisches Kürzen fälschlich null erhalten.
- Die Deutung in Zeile 64 passt nicht zum eigenen Beispiel $\int_0^1 1/\sqrt{x}\,dx$. Das Intervall hat endliche Länge und die Funktion wächst am Rand unbeschränkt.

**Vorschlag:**

> Bei einer Polstelle im Inneren musst du links und rechts getrennt den Grenzwert bilden. Das gesamte Integral konvergiert nur, wenn beide Grenzwerte endlich sind.

Für die Deutung:

> Auch ein unendlich langer oder unendlich hoher Bereich kann einen endlichen Flächeninhalt haben.

**11. [Rezept 19, Z. 41 und 49](../../rezepte/19_newton_verfahren.md) – Die Ausnahmefälle widersprechen teilweise Aufgabe 11.**

„Es ist nur ein Näherungswert“ ist zu absolut. Bei $f(x)=2x-4$ liefert jeder Startwert sofort die exakte Nullstelle $2$. Genau das behandelt Aufgabe 11a.

Ist außerdem $f(x_0)=f'(x_0)=0$, hat man bereits eine Nullstelle gefunden. Ein anderer Startwert ist dann unnötig.

**Vorschlag:**

> Prüfe vor jedem Schritt: Ist $f(x_n)=0$, bist du fertig. Ist nur $f'(x_n)=0$, kannst du den Schritt nicht durchführen.
>
> $x_1$ ist im Allgemeinen eine Näherung. Exakt ist die gefundene Nullstelle, wenn $f(x_1)=0$ gilt.

**12. [Rezept 13, Z. 19](../../rezepte/13_umkehrfunktion.md) – „Monoton“ muss hier „streng monoton“ heißen.**

Eine konstante Funktion ist monoton, aber auf einem Intervall mit mehreren Stellen nicht umkehrbar.

**Vorschlag:**

> Schränke den Definitionsbereich bei Bedarf so ein, dass $f$ dort streng monoton ist.

Die neue Injektivitätsregel, das Beispiel $1/x$, die Kehrwertformel und die Unterscheidung zwischen fallenden und steigenden Funktionen sind für die üblichen Abiturfunktionen korrekt.

**13. [Rezept 16, Z. 110–113](../../rezepte/16_kettenregel_verschachtelt.md) – Die falsche Einordnung einer doppelten Verkettung bleibt im Drill bestehen.**

Die neue Erklärung zu $g(2x)-1$ ist richtig. Die Aufgaben $\sqrt{\ln x}$ und $e^{\sqrt{x}}$ bestehen nach der Definition in Zeile 77 aber ebenfalls aus jeweils nur zwei Funktionen. Erst $\ln(e^{2x}+1)$ verlangt die zusätzliche innere Ableitung von $2x$.

Die angegebenen Ableitungen stimmen.

**Vorschlag:** Die Überschrift durch „Level 3 – Verschachtelte Funktionen“ ersetzen oder für die ersten beiden Aufgaben tatsächlich dreistufige Beispiele verwenden.

### Kleinere, konkrete Verbesserungen

- **[Rezept 02, Z. 25–32](../../rezepte/02_tangente_normale.md):** Die neue Erklärung ist korrekt. Die Voraussetzung $f'(a)\neq0$ direkt vor die Normalenformel setzen. Im [Cheatsheet, Z. 248–249](../../cheatsheets/analysis.md) fehlt der Sonderfall vollständig.
- **[Rezept 08, Z. 26–35](../../rezepte/08_integrale_flaeche.md):** Bei unbekanntem Vorzeichen des Parameters kann eine Fallunterscheidung nötig sein. Ohne $k>0$ ergäbe das eigene Beispiel $A(k)=\frac{32}{3}\lvert k\rvert$ und somit zwei Lösungen $k=\pm\frac34$. Das Beispiel mit seiner tatsächlichen Voraussetzung ist richtig.
- **[Rezept 11, Z. 36](../../rezepte/11_sachkontext_integral.md):** „Liter pro Stunde mal Stunden“ ist dimensionsmäßig korrekt. Besser: „$\frac{\mathrm l}{\mathrm h}\cdot\mathrm h=\mathrm l$. Die Zeiteinheit kürzt sich heraus.“
- **[Rezept 16b, Z. 132](../../rezepte/16b_kettenregel_abituraufgaben.md):** Der Beweis in der Musterlösung ist repariert. Der Bewertungshinweis verkürzt wieder zu stark. Besser: „Entscheidend ist, dass $f'$ außer bei $0$ überall positiv ist. Deshalb steigt $f$ streng monoton.“ Ein fehlender Vorzeichenwechsel allein bestimmt die Richtung nicht.

### Kontrolle der übrigen Änderungen

| Stelle | Urteil |
|---|---|
| [02, Z. 32](../../rezepte/02_tangente_normale.md) | Waagrechte Tangente und Normale $x=a$ korrekt erklärt. |
| [03, Z. 11–13](../../rezepte/03_graphen_zuordnen.md) | Stufenrichtung jetzt richtig, auch in [Sitzung 02](../../sitzung_02/graphen_drill.ipynb) und im Cheatsheet. |
| [08, Z. 37–47](../../rezepte/08_integrale_flaeche.md) | Integralfunktion einschließlich $x<a$, Nullstellen und Minimum korrekt. |
| [10, Z. 28–35](../../rezepte/10_sekanten_tangenten_vergleich.md) | Wurzelbeispiel und Steigungsmenge korrekt. Durch Rationalisieren erhält man $m(q)=1/(\sqrt{q-2}+1)$. |
| [11, Z. 25–27](../../rezepte/11_sachkontext_integral.md) | Unterscheidung zwischen gegebenem Bestand und gegebener Rate korrekt. |
| [12, Z. 13–16](../../rezepte/12_gebrochen_rational.md) | Vollständiges Kürzen korrekt erklärt, auch im Cheatsheet. |
| [13, Z. 37–57](../../rezepte/13_umkehrfunktion.md) | Beide neuen Abschnitte und sämtliche Zahlenbeispiele korrekt. |
| [14, Z. 41–46](../../rezepte/14_rotationsvolumen.md) | Entspricht der [amtlichen IlluPA A6, S. 4](../../pruefungen/isb_illupa/IlluPA_Mathematik_Beispielaufgaben_A.pdf). Volumen $2\pi$ korrekt. Die Hinweise zu $\pi$ sind jetzt konsistent. |
| [15, Z. 31–38](../../rezepte/15_uneigentliche_integrale.md) | Die beiden Konvergenzregeln sind für die angegebenen Fälle richtig. |
| [16b, Z. 103–114](../../rezepte/16b_kettenregel_abituraufgaben.md) | Der ursprüngliche Fehlschluss in der Musterlösung ist behoben. |
| [18, Z. 20–22 und 46–51](../../rezepte/18_wertebereich.md) | Klammernotation und Beispiel $e^{-x^2}$ korrekt. |
| [19, Z. 29–37](../../rezepte/19_newton_verfahren.md) | $x_1=\frac34$, $x_2=\frac{59}{86}\approx0{,}686$, $f(0{,}686)\approx0{,}008829$. Die [Abbildung](../../rezepte/assets/newton_verfahren.png) stimmt mit der Rechnung überein. |

## Teil 2 – Unabhängige Nachrechnung des Übungssatzes 19

Geprüft wurde das [Aufgabenblatt](../../aufgaben/19_newton_verfahren.md). Die Ergebnisse stammen aus eigener Rechnung.

| Aufgabe | Ergebnis und entscheidender Rechenschritt |
|---|---|
| **1a** | $f(2)=2$, $f'(2)=10$, somit $x_1=\frac95$. |
| **1b** | $x_1=2-\frac14=\frac74$, $x_2=\frac{97}{56}$. |
| **2a** | $f(3)=3$, $f'(3)=5$, Tangente $t(x)=5x-12$. |
| **2b** | $x=\frac{12}{5}$. |
| **2c** | Aus $0=f'(x_0)(x-x_0)+f(x_0)$ folgt wegen $f'(x_0)\neq0$ unmittelbar $x=x_0-\frac{f(x_0)}{f'(x_0)}=x_1$. |
| **3a** | $f(1)=-2$, $f(2)=6$. Stetigkeit liefert Existenz, $f'(x)=3x^2+1>0$ Eindeutigkeit. |
| **3b** | $x_1=\frac32$, $x_2=\frac{43}{31}\approx1{,}387$. |
| **4a** | Funktionswert und Ableitungswert vertauscht. $f(4)=1$, $f'(4)=3$, also $x_1=\frac{11}{3}$. |
| **4b** | $f(3{,}6)=-\frac1{25}$ und $f(\frac{11}{3})=\frac19$. Zwischenwertsatz. |
| **5a** | $d(x)=\ln(x)+x-3$, $d(2)=\ln2-1<0$, $d(3)=\ln3>0$, $d'(x)=1+\frac1x>0$. Genau eine Schnittstelle. |
| **5b** | $x_1\approx2{,}204568546$, $x_2\approx2{,}207939228$, gerundet $2{,}208$. |
| **5c** | $y=3-x_2\approx0{,}79$. |
| **6a** | $B'(t)=600e^{-0{,}5t}(1-0{,}5t)$. Maximum nach $2\,\mathrm h$, $B(2)=1200/e\approx441$ Personen. |
| **6b** | $B(7)\approx126{,}83$ und $B(8)\approx87{,}92$. Die Funktion fällt dort streng monoton. |
| **6c** | Newton für $B(t)-100$. $t_1=7-\frac{B(7)-100}{B'(7)}\approx7{,}592303203$, gerundet $7{,}59\,\mathrm h$. |
| **6d** | $B(7{,}59)\approx102{,}39>100$. Wegen der fallenden Funktion wird der Wert **später** erreicht. |
| **7a** | $f'(x)=e^x+2x$, $f''(x)=e^x+2>0$. Wegen $f'(-1)<0<f'(0)$ genau eine Extremstelle, ein globales Minimum. |
| **7b** | Newton für $f'$. $x_1=-\frac13$, $x_2\approx-0{,}351689332$, gerundet $-0{,}352$. |
| **8a** | $x_1=x_0-\frac{x_0^2-a}{2x_0}=\frac12(x_0+\frac a{x_0})$. |
| **8b** | $x_1=\frac12(3+\frac{10}{3})=\frac{19}{6}$. |
| **8c** | $(\frac{19}{6})^2=\frac{361}{36}>10$. Beide Seiten positiv, daher $\frac{19}{6}>\sqrt{10}$. |
| **9a** | $x_1=1$, $x_2=0$. Danach wiederholt sich der Zweierzyklus $0,1,0,1,\dots$. |
| **9b** | $f'(x_0)=3x_0^2-2=0$, also $x_0=\pm\sqrt{\frac23}$. |
| **9c** | $f(-2)=-2$, $f(-1)=3$. Eine Nullstelle liegt in $[-2;-1]$. |
| **10a** | Für die Tangente $t$ gilt $t(z)<f(z)=0$. Da $t$ streng steigt und $t(x_1)=0$, folgt $x_1>z$. |
| **10b** | $x_1=0-\frac{-1}{1}=1$, $z=\ln2<1$, weil $e>2$. |
| **11a** | **Wahr.** Für $f(x)=mx+b$ mit $m\neq0$ ist $x_1=-b/m$. |
| **11b** | **Falsch.** $f(x)=1-x$, $x_0=0$ liefert $f(0)=1>0$ und $x_1=1>0$. |
| **11c** | **Wahr.** $x_1=x_0$ bedeutet $\frac{f(x_0)}{f'(x_0)}=0$. Der Nenner ist ungleich null, also $f(x_0)=0$. |

### Qualität des Aufgabenblatts

**Eindeutigkeit:** Alle elf Aufgaben sind lösbar. Keine mathematisch unlösbare oder widersprüchliche Teilaufgabe gefunden.

Drei kleine Präzisierungen würde ich vornehmen:

- [Aufgabe 3b, Z. 29](../../aufgaben/19_newton_verfahren.md): „Geben Sie $x_2$ auf drei Dezimalen gerundet an.“ Die tatsächliche Nullstelle liegt ungefähr bei $1{,}378797$. Die geforderten zwei Schritte liefern noch keine auf drei Dezimalen genaue Nullstelle.
- [Aufgabe 6d, Z. 61](../../aufgaben/19_newton_verfahren.md): „in Wirklichkeit“ durch „nach dem Modell“ ersetzen. Das Modell erlaubt keine Aussage über die tatsächliche Besucherzahl des Festes.
- [Aufgabe 8b, Z. 77](../../aufgaben/19_newton_verfahren.md): „Führen Sie mit $x_0=3$ genau einen Schritt durch.“ Die gegenwärtige Formulierung lässt theoretisch mehrere Schritte zu.

**Lehrplan:** Passend. Der bayerische [LehrplanPLUS für Mathematik 11, Lernbereich 4.2](https://www.lehrplanplus.bayern.de/serviceinformation/l336738) nennt die Erläuterung und Anwendung des Newton-Verfahrens ausdrücklich. Die späteren Aufgaben verbinden diesen Stoff sinnvoll mit Exponentialfunktionen, Extremstellen und geometrischer Argumentation. Aufgabe 10 ist anspruchsvoll, durch die vorgegebene Tangenteneigenschaft aber gut zugänglich.

**Bewertungseinheiten:** Alle Teilaufgabensummen stimmen.

| Stufe | BE |
|---|---:|
| Grundlagen | 20 |
| Abiturniveau | 30 |
| Knifflig | 19 |
| **Gesamt** | **69** |

Die Verteilung ist plausibel. Das entspricht nach der [Projektkonvention](../../aufgaben/README.md) etwa 207 Minuten. Der Satz eignet sich damit als Aufgabensammlung über mehrere Einheiten.

**Hilfsmittel:** Die Zuordnung ist sachgerecht. Sämtliche hilfsmittelfreien Aufgaben lassen sich mit überschaubarer Bruchrechnung, bekannten Funktionswerten und Argumentation bearbeiten. Die umfangreicheren hilfsmittelfreien Aufgaben entsprechen den vereinbarten Trainingsblöcken. Aufgabe 4 hat 4 BE und wäre als einzelne echte Teil-A-Aufgabe entsprechend zu ergänzen.

## Teil 3 – Prüfung der sechs allgemeinen Beweise

| Lösungsblatt | Urteil | Begründung |
|---|---|---|
| [03, Aufgabe 9a, Z. 176](../../aufgaben/loesungen/03_graphen_zuordnen.md) | **Tragfähig** | Die Einschränkung auf ein Polynom vierten Grades ist entscheidend. Bei der kubischen Ableitung bewirkt ein lokales Maximum tatsächlich den behaupteten Vorzeichenwechsel von $f''$. |
| [08, Aufgabe 10b, Z. 261–263](../../aufgaben/loesungen/08_integrale_flaeche.md) | **Vollständig** | Stetigkeit der Differenz, Zwischenwertsatz und striktes Vorzeichen des Integrals bei $a<b$ ergeben einen gültigen Widerspruch. |
| [09, Aufgabe 11c, Z. 248–252](../../aufgaben/loesungen/09_grenzwerte.md) | **Vollständig** | Korrekte Betragsabschätzung und Einschließungsargument. Ein Grenzwert von $g$ wird richtigerweise nicht vorausgesetzt. |
| [10, Aufgabe 11b, Z. 267](../../aufgaben/loesungen/10_sekanten_tangenten_vergleich.md) | **Vollständig** | Die Differenzfunktion besitzt wegen des Vorzeichens ihrer Ableitung ein eindeutiges globales Minimum mit Wert null. Der Definitionsbereich $\mathbb R$ sichert das Argument auf beiden Seiten. |
| [12, Aufgabe 10c, Z. 249](../../aufgaben/loesungen/12_gebrochen_rational.md) | **Vollständig** | Der endliche Grenzwert $3\neq0$ erzwingt gleiche Polynomgrade. Division durch die höchste Potenz ergibt in beiden Richtungen denselben Quotienten. |
| [15, Aufgabe 11a, Z. 255–259](../../aufgaben/loesungen/15_uneigentliche_integrale.md) | **Vollständig** | Additivität und Subtraktion eines festen endlichen Integrals liefern den behaupteten Grenzwert. Die Positivität wird dafür nicht benötigt. |

Bei **03 Aufgabe 9a** wäre eine kurze Ergänzung besonders lehrreich, weil sie verdeutlicht, warum der Schluss in dieser Aufgabe sicher ist:

> $f''$ ist quadratisch. Eine doppelte Nullstelle von $f''$ hätte keinen Vorzeichenwechsel. Dann könnte $f'$ dort kein lokales Maximum besitzen. Also wechselt $f''$ bei $x_0$ von positiv zu negativ.

Das ist eine mögliche Verstärkung des vorhandenen Beweises. Eine grundlegende Beweislücke sehe ich bei keiner der sechs Aufgaben.

## Gesamturteil

**Die Rezeptänderungen sind überwiegend gelungen, aber noch nicht vollständig freigabereif.** Besonders wichtig sind die verbleibenden allgemeinen Regeln in 03, 04, 10, 18 und 19 sowie die Widersprüche im Cheatsheet. Hier könnten Schülerinnen trotz sorgfältiger Anwendung des Materials falsche Ergebnisse erhalten.

**Der neue Newton-Übungssatz ist fachlich gelungen.** Alle 29 Teilaufgaben sind unabhängig nachgerechnet, die BE stimmen und die Steigerung bis zu den geometrischen und allgemeinen Aussagen ist sinnvoll. Die drei vorgeschlagenen Präzisierungen reichen aus meiner Sicht für das Aufgabenblatt aus.

**Die sechs geprüften Beweise können bestehen bleiben.**

---

# Entscheidungen der Hauptsession

| Befund | Entscheidung |
|---|---|
| 1 bis 5, 7, 9 bis 13 und kleinere Verbesserungen | Umgesetzt, teils kürzer als vorgeschlagen |
| 6 (Rezept 03) | Umgesetzt: Nullstelle nur mit Vorzeichenwechsel, Extrema nicht am Rand, Cheatsheet mit `\geq` und `\leq` |
| 8 (Rezept 06, Definitionsbereich hängt vom Parameter ab) | Abgelehnt: Das Gegenbeispiel ist konstruiert, in Abituraufgaben zu gemeinsamen Punkten sind die Terme überall definiert, wo man sie braucht. |
| 1, Sonderfälle $a = 0$ und $b = 0$ (Rezept 04) | Abgelehnt: Dann ist die Funktion konstant, das ist keine Transformationsaufgabe. |
| 7, Hinweis auf eingeschränkten Bereich (Rezept 10) | Abgelehnt: Welche Punkte erlaubt sind, steht in der Aufgabe. |
| Satz 19, Aufgabe 3b | Vor dem Eingang des Gutachtens geändert („Runden Sie ihn auf drei Dezimalen“) |
| Satz 19, Aufgaben 6d und 8b | Umgesetzt |
| Satz 03, Aufgabe 9a | Kurze Ergänzung statt der vorgeschlagenen langen Fassung |
