"""Lesehilfen für Prüfskripte: gezeichnete Terme, verkettete Angaben und der Wortlaut der Ergebniszeile.

Die Bildmodule werden nur als Quelltext gelesen, matplotlib wird dafür nicht geladen.
"""
from __future__ import annotations

import ast
import re

import mpmath
import sympy as sp

import blatt as bl
from rechnen import E, Menge, abgeschlossen, definitionen, intervall, oo, sym, term, x


# --------------------------------------------------------------------------- Abbildungen

def _quelle(nr: str) -> ast.Module:
    return ast.parse((bl.WURZEL / f"aufgaben/assets/bilder_{nr}.py").read_text(encoding="utf-8"))


def _term(text: str):
    return sp.sympify(text, {"x": x, "t": sym("t"), "exp": sp.exp}, rational=True)


def bildkonstante(nr: str, name: str):
    """Konstante eines Bildmoduls, etwa ECKEN_6 oder D_2."""
    for knoten in _quelle(nr).body:
        if isinstance(knoten, ast.Assign) and knoten.targets[0].id == name:
            return ast.literal_eval(knoten.value)
    raise AssertionError(f"bilder_{nr}.py enthält kein {name}")


def kurven(nr: str) -> dict:
    return {name: _term(text) for name, text in bildkonstante(nr, "KURVEN").items()}


def gezeichnet(nr: str) -> list[tuple]:
    """Argumente (x, y) aller ax.plot-Aufrufe: Terme als SymPy-Ausdruck, Punktlisten als Liste."""
    aus = []
    for k in ast.walk(_quelle(nr)):
        if isinstance(k, ast.Call) and isinstance(k.func, ast.Attribute) and k.func.attr == "plot":
            y = k.args[1]
            aus.append(tuple(ast.literal_eval(a) for a in k.args[:2]) if isinstance(y, ast.List) else (None, _term(ast.unparse(y).replace("np.", ""))))
    return aus


# --------------------------------------------------------------------------- Angaben

def aus_text(blatt, stelle: str, latex: str, bekannt: dict | None = None):
    """Vorgegebener Term, der wörtlich so im Aufgabentext steht."""
    blatt.enthaelt(stelle, latex)
    return term(latex, "x", bekannt)


def verkettet(blatt, stelle: str, name: str, f):
    """Term einer Funktion, die im Text über f erklärt ist, etwa g(x) = 2 f(x - 3), für ein bestimmtes f(x)."""
    for formel in bl.formeln(blatt.text(stelle)):
        gefunden = definitionen([formel], {"f": (x, sp.sympify(f))})
        if name in gefunden:
            blatt.enthaelt(stelle, f"${formel}$")
            return gefunden[name][1]
    raise AssertionError(f"kein Term {name} in Aufgabe {stelle}")


def abbildung(blatt, stelle: str, name: str) -> tuple:
    """(kx, dx, ky, dy): ein Punkt (p|q) des Graphen von f geht über in (kx p + dx | ky q + dy).

    Verfolgt wird der Scheitel (p|q) von f(x) = q - (x - p)^2.
    """
    p, q = sp.symbols("p_0 q_0", real=True)
    g = verkettet(blatt, stelle, name, q - (x - p) ** 2)
    (xs,) = sp.solve(g.diff(x), x)
    ys = sp.expand(sp.simplify(g.subs(x, xs)))
    xs = sp.expand(xs)
    aus = xs.coeff(p, 1), xs.coeff(p, 0), ys.coeff(q, 1), ys.coeff(q, 0)
    assert not any(w.free_symbols for w in aus)
    return aus


# --------------------------------------------------------------------------- Mengen

def als_menge(m) -> Menge:
    """SymPy-Intervall oder Vereinigung in der Schreibweise des Prüfgerüsts."""
    if m == sp.S.Reals:
        return intervall(-oo, oo, False, False)
    teile = m.args if isinstance(m, sp.Union) else (m,)
    aus = None
    for i in sorted(teile, key=lambda i: float(i.start)):
        assert isinstance(i, sp.Interval), f"kein Intervall: {i}"
        stueck = intervall(i.start, i.end, not i.left_open, not i.right_open)
        aus = stueck if aus is None else aus | stueck
    return aus


def wertemenge(f, bereich, var=x):
    """Wertebereich einer stetigen Funktion auf einem Intervall: Randwerte und Extremwerte, dazu Stichproben."""
    f = sp.sympify(f)
    kandidaten = []  # (Wert, wird angenommen)
    for rand, fehlt, seite in ((bereich.start, bereich.left_open, "+"), (bereich.end, bereich.right_open, "-")):
        kandidaten.append((sp.limit(f, var, rand, seite) if fehlt else sp.simplify(f.subs(var, rand)), not fehlt))
    stellen = sp.solveset(f.diff(var), var, bereich)
    assert isinstance(stellen, sp.FiniteSet) or stellen is sp.S.EmptySet, f"Extremstellen von {f}: {stellen}"
    kandidaten += [(sp.simplify(f.subs(var, s)), True) for s in stellen]
    unten = min((w for w, _ in kandidaten), key=float)
    oben = max((w for w, _ in kandidaten), key=float)
    zu = lambda g: any(da and w == g for w, da in kandidaten)
    ergebnis = sp.Interval(unten, oben, not zu(unten), not zu(oben))
    y = sp.lambdify(var, f, "mpmath")
    lo, ro = max(float(bereich.start), -40.0), min(float(bereich.end), 40.0)
    for i in range(1, 400):
        w = mpmath.re(y(mpmath.mpf(lo) + (mpmath.mpf(ro) - lo) * i / 400))
        assert float(unten) - 1e-9 <= w <= float(oben) + 1e-9, f"{f}: Wert {w} außerhalb {ergebnis}"
    return ergebnis


# --------------------------------------------------------------------------- Wortlaut der Ergebniszeile

def wortlaut(name: str, schluessel: str) -> str:
    """Ergebniszeile ohne Dollarzeichen. Erst nach der eigenen Rechnung aufrufen."""
    pfad = {n: loes for n, _, loes in bl.blattpaare()}[name]
    return re.sub(r"\s+", " ", bl.ergebnisse(pfad)[schluessel].replace("$", ""))


def zuordnung(zeile: str) -> dict[str, str]:
    """„A gehört zu f', B zu F" oder „f' ist A": je ein Buchstabe und eine Funktion in Folge."""
    zeichen = re.findall(r"(?<![a-zA-Z])([ABC]|[fF]'*)(?![a-zA-Z'])", zeile)
    assert len(zeichen) % 2 == 0, f"Zuordnung nicht lesbar: {zeile}"
    paare = [sorted(p, key=lambda s: s not in "ABC") for p in zip(zeichen[::2], zeichen[1::2])]
    assert all(b in "ABC" and f not in "ABC" for b, f in paare), f"Zuordnung nicht lesbar: {zeile}"
    return dict(paare)


def verschoben(zeile: str, achse: str, weite) -> None:
    """Die Zeile nennt zur Verschiebung in x- oder y-Richtung die Richtung, die zum Vorzeichen passt."""
    richtung = {("x", True): "rechts", ("x", False): "links", ("y", True): "oben", ("y", False): "unten"}[achse, weite > 0]
    art = "positive" if weite > 0 else "negative"
    assert re.search("schieb|schob", zeile) and re.search(rf"nach {richtung}|in {art}[rn]? {achse}-Richtung", zeile), \
        f"Verschiebung um {weite} in {achse}-Richtung fehlt: {zeile}"
    falsch = "negative" if weite > 0 else "positive"
    gegen = {"rechts": "links", "links": "rechts", "oben": "unten", "unten": "oben"}[richtung]
    assert not re.search(rf"nach {gegen}|{falsch}[rn]? {achse}-Richtung", zeile), f"falsche Richtung: {zeile}"


def gestreckt(zeile: str, achsen: str) -> None:
    """Richtungen der genannten Streckungen in der Reihenfolge des Textes, etwa "xy"."""
    genannt = re.findall(r"([xy])-Richtung (?:mit dem Faktor|gestreckt)", zeile)
    assert "".join(genannt) == achsen, f"Streckung in {achsen}-Richtung: {zeile}"


def gespiegelt(zeile: str, achse: str | None) -> None:
    """Spiegelung an der x- oder y-Achse; None: es darf keine genannt sein."""
    genannt = set(re.findall(r"([xy])-Achse", zeile)) if re.search("[Ss]piegel", zeile) else set()
    assert genannt == ({achse} if achse else set()), f"Spiegelung an {achse}: {zeile}"
