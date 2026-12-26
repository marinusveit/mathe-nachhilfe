"""Liest Zahlen, Terme, Punkte und Mengen aus den LaTeX-Formeln der Lösungsblätter.

Unterstützt nur die Schreibweisen aus aufgaben/README.md. Was nicht lesbar ist, führt zu
`Unlesbar`, nie zu einem stillen Überspringen.
"""
from __future__ import annotations

import functools
import random
import re
from dataclasses import dataclass

import sympy as sp


class Unlesbar(ValueError):
    """Die Formel liegt außerhalb der vereinbarten Schreibweise."""


def sym(name: str) -> sp.Symbol:
    return sp.Symbol(name, real=True)


@dataclass(frozen=True)
class Naeherung:
    """Gerundeter Wert mit der Genauigkeit der angegebenen Stellen."""

    wert: sp.Expr
    halbe_stelle: float


@dataclass(frozen=True)
class Teil:
    """Ein Intervall; links/rechts sagt, ob die Grenze dazugehört."""

    links: sp.Expr
    rechts: sp.Expr
    links_zu: bool = False
    rechts_zu: bool = False


@dataclass(frozen=True)
class Menge:
    teile: tuple[Teil, ...]

    def __or__(self, other: "Menge") -> "Menge":
        return Menge(self.teile + other.teile)


def offen(a, b) -> Menge:
    return Menge((Teil(sp.sympify(a), sp.sympify(b)),))


def abgeschlossen(a, b) -> Menge:
    return Menge((Teil(sp.sympify(a), sp.sympify(b), True, True),))


def intervall(a, b, links_zu: bool, rechts_zu: bool) -> Menge:
    return Menge((Teil(sp.sympify(a), sp.sympify(b), links_zu, rechts_zu),))


def reell_ohne(*luecken) -> Menge:
    grenzen = [-sp.oo, *sorted((sp.sympify(p) for p in luecken), key=lambda p: float(p)), sp.oo]
    return Menge(tuple(Teil(a, b) for a, b in zip(grenzen, grenzen[1:])))


# --------------------------------------------------------------------------- Vorverarbeitung

FUNKTIONSNAMEN = set("fghpFGHJ")
GRIECHISCH = {"alpha", "beta", "gamma", "varphi", "lambda", "mu", "sigma", "omega", "tau"}


def saeubern(s: str) -> str:
    s = s.replace("{,}", ".")
    s = re.sub(r"\\(?:left|right|bigl|bigr|Bigl|Bigr|big|Big|displaystyle|mathopen|mathclose)(?![a-zA-Z])", " ", s)
    s = re.sub(r"\\(?:text|mathrm|operatorname)\{\s*(?!(?:e|d)\s*\})[^{}]*\}(?:\^\{?-?\d\}?)?", " ", s)
    s = re.sub(r"\\mathrm\{\s*e\s*\}", r"\\EULER ", s)
    s = re.sub(r"\\mathrm\{\s*d\s*\}\s*", r"\\DIFF ", s)
    s = re.sub(r"\\[,;:!%]|\\(?:quad|qquad|limits)(?![a-zA-Z])", " ", s)
    s = s.replace(r"\circ", " ").replace("^{ }", " ")
    s = re.sub(r"\^\s*(?=$|[,;)])", " ", s)
    s = s.replace(r"\dfrac", r"\frac").replace(r"\tfrac", r"\frac").replace(r"\cfrac", r"\frac")
    s = s.replace(r"\le ", r"\leq ").replace(r"\ge ", r"\geq ").replace("&", " ").replace(r"\\", " ")
    return s


def teile_oben(s: str, trenner: list[str]) -> list[tuple[str, str]]:
    """Trennt auf Klammerebene 0. Liefert [(Trenner davor, Teilstück), ...]."""
    out, tiefe, start, letzter, i = [], 0, 0, "", 0
    while i < len(s):
        if s[i] in "{(":
            tiefe += 1
        elif s[i] in "})":
            tiefe -= 1
        elif tiefe == 0:
            for t in trenner:
                if s.startswith(t, i) and not (t[-1].isalpha() and s[i + len(t):i + len(t) + 1].isalpha()):
                    out.append((letzter, s[start:i]))
                    letzter, start = t, i + len(t)
                    i = start - 1
                    break
        i += 1
    out.append((letzter, s[start:]))
    return out


# --------------------------------------------------------------------------- Termleser

TOKEN = re.compile(r"\s*(\d+(?:\.\d+)?|\\[a-zA-Z]+|\\[{}]|[a-zA-Z]|.)")


class _Leser:
    def __init__(self, s: str, vorzeichen: int = 1, variable: str = "x", bekannt: dict | None = None):
        self.t = [m.group(1) for m in TOKEN.finditer(s) if m.group(1).strip()]
        self.i = 0
        self.vz = vorzeichen
        self.variable = variable
        self.bekannt = bekannt or {}

    def da(self) -> str:
        return self.t[self.i] if self.i < len(self.t) else ""

    def nimm(self, erwartet: str | None = None) -> str:
        tok = self.da()
        if not tok or (erwartet is not None and tok != erwartet):
            raise Unlesbar(f"erwartet {erwartet!r}, gefunden {tok!r} in {' '.join(self.t)}")
        self.i += 1
        return tok

    def alles(self):
        if not self.t:
            raise Unlesbar("leer")
        w = self.summe()
        if self.da():
            raise Unlesbar(f"Rest ab {self.da()!r} in {' '.join(self.t)}")
        return w

    def summe(self):
        vor = 1
        while self.da() in ("+", "-", r"\pm", r"\mp"):
            vor *= self._vorzeichen(self.nimm())
        w = vor * self.produkt()
        while self.da() in ("+", "-", r"\pm", r"\mp"):
            v = self._vorzeichen(self.nimm())
            w = w + v * self.produkt()
        return w

    def _vorzeichen(self, tok: str) -> int:
        return {"+": 1, "-": -1, r"\pm": self.vz, r"\mp": -self.vz}[tok]

    def produkt(self):
        w = self.potenz()
        while True:
            tok = self.da()
            if tok in (r"\cdot", r"\times", "*"):
                self.nimm()
                w = w * (-self.potenz() if self.da() == "-" and self.nimm() else self.potenz())
            elif tok in ("/", ":"):
                self.nimm()
                w = w / self.potenz()
            elif self._faktor_beginnt(tok):
                w = w * self.potenz()
            else:
                return w

    @staticmethod
    def _faktor_beginnt(tok: str) -> bool:
        return bool(tok) and (
            tok[0].isalnum() or tok in ("(", "{", "[", r"\frac", r"\sqrt", r"\ln", r"\sin", r"\cos", r"\tan", r"\pi",
                                        r"\EULER", r"\lvert", r"\int", r"\infty") or tok[1:] in GRIECHISCH)

    def exponent(self):
        if self.da() == "{":
            return self.gruppe()
        tok = self.nimm()
        if len(tok) > 1 and tok.isdigit():  # x^12 setzt nur die 1 hoch
            raise Unlesbar(f"Exponent {tok} braucht geschweifte Klammern")
        return sp.Rational(tok) if tok[0].isdigit() else self._name(tok)

    def potenz(self):
        w = self.atom()
        while self.da() == "^":
            self.nimm()
            w = w ** self.exponent()
        return w

    def gruppe(self):
        self.nimm("{")
        w = self.summe()
        self.nimm("}")
        return w

    def argument(self):
        """Argument von ln, sin, ... mit oder ohne Klammer (ln x, ln 2x)."""
        if self.da() in ("(", "{", r"\lvert"):
            return self.atom()
        w = self.potenz()
        while self.da() and (self.da()[0].isalnum() or self.da() in (r"\pi", r"\frac")):
            w = w * self.potenz()
        return w

    def _name(self, tok: str):
        if tok == r"\pi":
            return sp.pi
        if tok == r"\EULER":
            return sp.E
        if tok == r"\infty":
            return sp.oo
        name = tok.lstrip("\\")
        if len(name) == 1 and name.isalpha() or name in GRIECHISCH:
            if self.da() == "_":
                self.nimm()
                if self.da() == "{":
                    self.nimm()
                    teile = []
                    while self.da() != "}":
                        teile.append(self.nimm())
                    self.nimm("}")
                    name += "_" + "".join(teile)
                else:
                    name += "_" + self.nimm()
            if self._ist_aufruf(name):
                return self._aufruf(name)
            return sym(name)
        raise Unlesbar(f"unbekanntes Zeichen {tok!r}")

    def _aufruf(self, name: str):
        """f(3), f_a'(x), F(b): einsetzen, wenn der Term der Funktion bekannt ist."""
        ordnung = 0
        while self.da() == "'":
            self.nimm()
            ordnung += 1
        if name not in self.bekannt or self.da() != "(":
            raise Unlesbar(f"Funktion {name} ohne bekannten Term")
        self.nimm("(")
        stelle = self.summe()
        self.nimm(")")
        var, ausdruck = self.bekannt[name]
        return sp.diff(ausdruck, var, ordnung).subs(var, stelle)

    def _ist_aufruf(self, name: str) -> bool:
        """f(...), A(...), f' immer; andere Buchstaben nur bei einem einzelnen Argument wie k(t), t(2)."""
        if self.da() == "'":
            return True
        if self.da() != "(":
            return False
        einzeln = len(self.t) > self.i + 2 and self.t[self.i + 2] == ")"
        return name[0] in FUNKTIONSNAMEN or name[0].isupper() or einzeln

    def atom(self):
        tok = self.nimm()
        if tok[0].isdigit():
            return sp.Rational(tok)
        if tok == "(":
            w = self.summe()
            self.nimm(")")
            return w
        if tok == "{":
            self.i -= 1
            return self.gruppe()
        if tok == "[":
            w = self.summe()
            self.nimm("]")
            if self.da() not in ("_", "^"):
                return w
            unten = oben = None
            for _ in range(2):
                art = self.nimm()
                wert = self.exponent()
                unten, oben = (wert, oben) if art == "_" else (unten, wert)
            v = sym(self.variable)
            if v not in w.free_symbols and len(w.free_symbols) == 1:
                (v,) = w.free_symbols
            return _grenze(w, v, oben) - _grenze(w, v, unten)
        if tok == r"\lvert":
            w = self.summe()
            self.nimm(r"\rvert")
            return sp.Abs(w)
        if tok == r"\frac":
            return self.gruppe() / self.gruppe()
        if tok == r"\sqrt":
            n = sp.Integer(2)
            if self.da() == "[":
                self.nimm()
                n = self.summe()
                self.nimm("]")
            rad = self.gruppe()
            return sp.sqrt(rad) if n == 2 else sp.sign(rad) * sp.Abs(rad) ** (1 / n) if n % 2 else rad ** (1 / n)
        if tok in (r"\ln", r"\sin", r"\cos", r"\tan"):
            hoch = None
            if self.da() == "^":
                self.nimm()
                hoch = self.exponent()
            w = getattr(sp, tok[1:])(self.argument())
            return w if hoch is None else w ** hoch
        if tok == r"\int":
            self.nimm("_")
            unten = self.exponent()
            self.nimm("^")
            oben = self.exponent()
            anfang, tiefe = self.i, 0
            while self.da() and not (self.da() == r"\DIFF" and tiefe == 0):
                tiefe += {"(": 1, "{": 1, ")": -1, "}": -1}.get(self.da(), 0)
                self.nimm()
            innen = self.t[anfang:self.i]
            self.nimm(r"\DIFF")
            v = self.nimm()
            sub = _Leser("", self.vz, v, self.bekannt)
            sub.t = innen or ["1"]
            self.variable = v
            return sp.Integral(sub.alles(), (sym(v), unten, oben))
        return self._name(tok)


def _grenze(w, v, stelle):
    """F(stelle) in [F]_a^b; an unendlichen Grenzen und Lücken als Grenzwert."""
    if stelle in (sp.oo, -sp.oo):
        return sp.limit(w, v, stelle)
    ergebnis = w.subs(v, stelle)
    return sp.limit(w, v, stelle, "+") if ergebnis.has(sp.nan, sp.zoo, sp.oo) else ergebnis


def term(s: str, variable: str = "x", bekannt: dict | None = None):
    """Ein Term als SymPy-Ausdruck; bei ± eine Liste mit beiden Werten."""
    s = saeubern(s)
    if r"\pm" in s:
        return [_Leser(s, v, variable, bekannt).alles() for v in (1, -1)]
    return _Leser(s, 1, variable, bekannt).alles()


# --------------------------------------------------------------------------- Werte aus Ergebniszeilen

RELATIONEN = [r"\approx", r"\neq", r"\leq", r"\geq", "=", "<", ">"]


def _menge(s: str) -> Menge | list | None:
    s = s.strip()
    if r"\cup" in s:
        gesamt = None
        for _, stueck in teile_oben(s, [r"\cup"]):
            m = _menge(stueck)
            if not isinstance(m, Menge):
                raise Unlesbar(f"Vereinigung {s!r}")
            gesamt = m if gesamt is None else gesamt | m
        return gesamt
    if m := re.fullmatch(r"\\mathbb\{?\s*R\s*\}?\s*(.*)", s):
        rest = m.group(1).strip()
        if not rest:
            return offen(-sp.oo, sp.oo)
        if re.fullmatch(r"\^\{?\+\}?", rest):
            return offen(0, sp.oo)
        if re.fullmatch(r"(_\{?0\}?\s*\^\{?\+\}?|\^\{?\+\}?\s*_\{?0\}?)", rest):
            return intervall(0, sp.oo, True, False)
        if k := re.fullmatch(r"\\setminus\s*\\\{(.*)\\\}", rest):
            return reell_ohne(*_liste(k.group(1)))
        raise Unlesbar(f"Menge {s!r}")
    if m := re.fullmatch(r"\\\{(.*)\\\}", s):
        return _liste(m.group(1))
    if m := re.fullmatch(r"([\[\]])(.*);(.*)([\[\]])", s):
        return intervall(term(m.group(2)), term(m.group(3)), m.group(1) == "[", m.group(4) == "]")
    return None


def _liste(s: str) -> list:
    aus = []
    for _, stueck in teile_oben(s, [";", ","]):
        w = term(stueck)
        aus.extend(w if isinstance(w, list) else [w])
    return aus


def _naeherung(s: str) -> Naeherung:
    roh = saeubern(s).strip()
    m = re.fullmatch(r"(-?)\s*(\d+)(?:\.(\d+))?", roh)
    if not m:
        raise Unlesbar(f"nach \\approx muss eine Dezimalzahl stehen, gefunden {s!r}")
    return Naeherung(sp.Rational(roh.replace(" ", "")), 0.5 * 10 ** -len(m.group(3) or ""))


def _wert(s: str) -> list:
    m = _menge(s)
    if m is not None:
        return m if isinstance(m, list) else [m]
    if p := re.fullmatch(r"\s*[A-Z]?(?:_(?:\{[^{}]*\}|\w))?'?\s*\((.*)\\mid(.*)\)\s*", s):
        return [tuple(_koordinate(k) for k in p.groups())]
    w = term(s)
    return w if isinstance(w, list) else [w]


def _koordinate(s: str):
    t = s.strip()
    if t.startswith(r"\approx"):
        return _naeherung(t[len(r"\approx"):])
    return term(s)


def werte(formel: str) -> list:
    """Alle Aussagen einer Ergebnisformel als vergleichbare Werte."""
    if re.fullmatch(r"\s*[a-zA-Z](?:_(?:\w|\{[^{}]*\}))?'*\s*", formel):
        return []  # nur ein Name wie $y$-Achse oder $f'$, keine Aussage
    aus: list = []
    for stueck in [t for _, t in teile_oben(_schuetze_mengen(formel), [","])]:
        stueck = _entschuetze(stueck).strip().rstrip(".")
        if stueck:
            aus.extend(_aussage(stueck))
    return aus


def _schuetze_mengen(s: str) -> str:
    s = saeubern(s)
    return re.sub(r"\\\{(.*?)\\\}", lambda m: m.group(0).replace(",", "\x00"), s)


def _entschuetze(s: str) -> str:
    return s.replace("\x00", ",")


def _vorderglied(s: str, op: str) -> list:
    """In „$24 - 72e^{-3} \\approx 20{,}4$" ist schon das erste Glied eine Aussage, in „$V = ...$" nicht."""
    if op != r"\approx":
        return []
    try:
        w = term(s)
    except Unlesbar:
        return []
    return [w] if isinstance(w, sp.Expr) and not w.free_symbols else []


def _aussage(s: str) -> list:
    if re.match(r"[a-z]\s*\\to(?![a-zA-Z])", s):
        return []  # Bedingung wie $x \to \infty$, das Ergebnis steht in einer eigenen Formel
    if re.search(r"\\(?:in|to)(?![a-zA-Z])", s):
        teile = teile_oben(s, [r"\in", r"\to"])
        if len(teile) > 1:
            return _wert(teile[-1][1])
    teile = teile_oben(s, RELATIONEN)
    if len(teile) == 1:
        return _wert(s)
    ops = [op for op, _ in teile[1:]]
    if set(ops) <= {"=", r"\approx"}:
        return _vorderglied(teile[0][1], ops[0]) + [w for op, t in teile[1:] for w in ([_naeherung(t)] if op == r"\approx" else _wert(t))]
    if ops == [r"\neq"]:
        return [reell_ohne(*_wert(teile[1][1]))]
    seite = teile[1 if len(ops) == 2 else 0][1].strip()
    if not re.fullmatch(r"\\?[a-zA-Z]+(?:_(?:\w|\{[^{}]*\}))?", seite):
        raise Unlesbar(f"Ungleichung nicht nach einer Variablen aufgelöst: {s!r}")
    zu = {r"\leq": True, r"\geq": True, "<": False, ">": False}
    if len(ops) == 1:
        g = term(teile[1][1])
        return [intervall(-sp.oo, g, False, zu[ops[0]]) if ops[0] in ("<", r"\leq") else intervall(g, sp.oo, zu[ops[0]], False)]
    if len(ops) == 2 and set(ops) <= {"<", r"\leq"}:
        return [intervall(term(teile[0][1]), term(teile[2][1]), zu[ops[0]], zu[ops[1]])]
    raise Unlesbar(f"Aussage {s!r}")


# --------------------------------------------------------------------------- Vergleich

_PROBEN = random.Random(20270505)


def _zahl(w, ersetzung) -> complex:
    w = w.subs(ersetzung)
    return complex(w.evalf(20)) if w not in (sp.oo, -sp.oo) else complex(float(w))


@functools.lru_cache(maxsize=None)
def _ausgerechnet(w):
    return w.doit()


def gleich(a, b) -> bool:
    """Wertgleichheit: Zahlen numerisch, Terme an Zufallsstellen."""
    if isinstance(a, Naeherung) or isinstance(b, Naeherung):
        n, w = (a, b) if isinstance(a, Naeherung) else (b, a)
        if isinstance(w, Naeherung):
            return n == w
        w = sp.sympify(w)
        if w.free_symbols or w in (sp.oo, -sp.oo) or isinstance(w, (Menge, tuple)):
            return False
        return abs(float(w) - float(n.wert)) <= n.halbe_stelle * (1 + 1e-9)
    if isinstance(a, tuple) or isinstance(b, tuple):
        return isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and all(map(gleich, a, b))
    if isinstance(a, Menge) or isinstance(b, Menge):
        if not (isinstance(a, Menge) and isinstance(b, Menge)) or len(a.teile) != len(b.teile):
            return False
        return all(p.links_zu == q.links_zu and p.rechts_zu == q.rechts_zu and gleich(p.links, q.links)
                   and gleich(p.rechts, q.rechts) for p, q in zip(a.teile, b.teile))
    a, b = sp.sympify(a), sp.sympify(b)
    if any(w.has(sp.nan, sp.zoo) for w in (a, b)):
        return False
    if a == b:
        return True
    if any(w in (sp.oo, -sp.oo) for w in (a, b)):
        return False
    # Stammfunktionen einmal symbolisch bilden, sonst wird an jeder Probestelle numerisch integriert.
    a, b = (_ausgerechnet(w) if w.has(sp.Integral) else w for w in (a, b))
    symbole = sorted(a.free_symbols | b.free_symbols, key=str)
    if not symbole:
        return _nah(_zahl(a, {}), _zahl(b, {}))
    reell, komplex = [], []
    for k in range(36):
        stelle = {s: sp.Rational(_PROBEN.randint(1, 320), 101) * (1, -1, 4, -4, 1, 9)[(k + i) % 6] for i, s in enumerate(symbole)}
        try:
            u, v = _zahl(a, stelle), _zahl(b, stelle)
        except (TypeError, ValueError, ZeroDivisionError, OverflowError):
            continue
        (reell if abs(u.imag) < 1e-12 and abs(v.imag) < 1e-12 else komplex).append(_nah(u, v))
        if len(reell) >= 12:
            break
    proben = reell if len(reell) >= 3 else reell + komplex
    if len(proben) < 3:
        raise Unlesbar(f"zu wenige auswertbare Stellen für {a} und {b}")
    return all(proben)


def _nah(u: complex, v: complex) -> bool:
    return abs(u - v) <= 1e-9 * max(1.0, abs(u), abs(v))


# --------------------------------------------------------------------------- Rechenketten

AUFRUF = re.compile(r"\s*([a-zA-Z](?:_(?:\w|\{\w+\}))?)('*)\s*\(\s*([a-z])\s*\)\s*")
FOLGERT = [r"\Rightarrow", r"\Longrightarrow", r"\Leftrightarrow", r"\Longleftrightarrow", r"\iff", r"\implies"]


def definitionen(formeln: list[str], bekannt: dict | None = None) -> dict:
    """Funktionsterme `f(x) = ...` aus Formeln; schon bekannte Namen bleiben unverändert.

    Steht eine neue Funktion erst als Ansatz da (f(x) = ax^3 + cx) und später mit Zahlen, gilt der
    Term mit den wenigsten Buchstaben.
    """
    vorher = dict(bekannt or {})
    bekannt = dict(vorher)
    for formel in formeln:
        for _, stueck in teile_oben(saeubern(formel), [",", *FOLGERT]):
            teile = teile_oben(stueck, ["=", r"\approx"])
            m = AUFRUF.fullmatch(teile[0][1])
            if not m or m.group(2) or len(teile) < 2:
                continue
            name = re.sub(r"[{}]", "", m.group(1))
            if name in vorher:
                continue
            try:
                w = term(teile[1][1].strip().rstrip("."), m.group(3), bekannt)
            except Unlesbar:
                continue
            if isinstance(w, sp.Expr) and sym(m.group(3)) in w.free_symbols and (
                    name not in bekannt or len(w.free_symbols) < len(bekannt[name][1].free_symbols)):
                bekannt[name] = (sym(m.group(3)), w)
    return bekannt


ORDNUNG = {r"\neq": lambda d: abs(d) > 1e-12, r"\leq": lambda d: d <= 1e-12, r"\geq": lambda d: d >= -1e-12,
           "<": lambda d: d < 0, ">": lambda d: d > 0}


def _ordnung(stueck: str, bekannt: dict | None) -> tuple[int, list[str]]:
    """f''(1) = -6 < 0: alle Vergleiche zwischen festen Zahlen."""
    teile, geprueft, fehler = teile_oben(stueck, [*ORDNUNG, r"\approx", "="]), 0, []
    for (_, ta), (op, tb) in zip(teile, teile[1:]):
        try:
            a, b = term(ta, "x", bekannt), term(tb, "x", bekannt)
        except (Unlesbar, IndexError):
            continue
        if isinstance(a, list) or isinstance(b, list) or not (_fest(a) and _fest(b)) or op == r"\approx" or sp.oo in (abs(a), abs(b)):
            continue
        geprueft += 1
        if not (gleich(a, b) if op == "=" else ORDNUNG[op](float(a - b))):
            fehler.append(f"{ta.strip()} {op} {tb.strip()} stimmt nicht")
    return geprueft, fehler


def loesungsfehler(satz_formeln: list[str], bekannt: dict | None = None) -> tuple[int, list[str]]:
    """„$f'(x) = 0$ liefert $x = 1$ oder $x = 3$": die Werte eines Satzes müssen seine Gleichung erfüllen."""
    gleichung, geprueft, fehler = None, 0, []
    for formel in satz_formeln:
        s = saeubern(formel)
        if any(r in s for r in (*ORDNUNG, r"\to", r"\in ", r"\mid", r"\approx", ",")):
            continue
        teile = [t for _, t in teile_oben(s, ["="])]
        if len(teile) < 2:
            continue
        try:
            links, rechts = term(teile[0], "x", bekannt), term(teile[-1], "x", bekannt)
        except (Unlesbar, IndexError):
            continue
        rechts = rechts if isinstance(rechts, list) else [rechts]
        if isinstance(links, list):
            continue
        if isinstance(links, sp.Symbol) and all(_fest(w) for w in rechts):
            if gleichung is not None and gleichung.free_symbols == {links}:
                for w in rechts:
                    geprueft += 1
                    if not gleich(gleichung.subs(links, w), 0):
                        fehler.append(f"{formel} löst die Gleichung davor nicht")
        elif len(rechts) == 1:
            differenz = links - rechts[0]
            gleichung = None if isinstance(links, sp.Symbol) or not differenz.free_symbols or gleich(differenz, 0) else differenz
    return geprueft, fehler


def _ansatz(text: str, a, b, bekannt: dict | None) -> bool:
    """f(x) = ax^3 + cx, obwohl der fertige Term von f nur noch x enthält."""
    m = AUFRUF.fullmatch(text)
    return bool(m) and bool(b.free_symbols - a.free_symbols) and not (bekannt or {}).get(re.sub(r"[{}]", "", m.group(1)), (0, a))[1].free_symbols - {sym(m.group(3))}


def _fest(w) -> bool:
    return isinstance(w, Naeherung) or not w.free_symbols


def kettenfehler(formel: str, bekannt: dict | None = None) -> tuple[int, list[str], list[str]]:
    """Prüft Gleichungen Glied für Glied. Rückgabe: (geprüfte Vergleiche, Fehler, ungeprüfte Stücke).

    Mit `bekannt` werden auch f'(x) = ..., f(3) = ... und F(b) - F(a) gegen den Funktionsterm
    geprüft. Bestimmungsgleichungen sind keine Aussagen: ein Term mit Variable gegen eine Zahl am
    Ende (f'(x) = 2x - 4 = 0) und zweigliedrige Gleichungen ohne Funktionsnamen (2x = x + 1).
    """
    geprueft, fehler, offen_ = 0, [], []
    s = saeubern(formel)
    s = re.sub(r"\\(?:tag|begin|end)\{[^{}]*\}", " ", s)
    s = re.sub(r"\\(?:checkmark|dots|ldots)", " ", s)
    for _, stueck in teile_oben(s, [",", *FOLGERT]):
        if any(r in stueck for r in (r"\to", r"\in ", r"\mid")):
            continue
        if any(r in stueck for r in ORDNUNG):
            n, f = _ordnung(stueck, bekannt)
            geprueft += n
            fehler += f
            continue
        teile = teile_oben(stueck, ["=", r"\approx"])
        if len(teile) < 2:
            continue
        variable = m.group(1) if (m := re.search(r"\\DIFF\s*([a-z])", stueck)) else "x"
        glieder, unlesbar = [], []
        for op, t in teile:
            t = t.strip().rstrip(".;")
            try:
                w = _naeherung(t) if op == r"\approx" else term(t, variable, bekannt)
            except (Unlesbar, IndexError):
                unlesbar.append(t)
                continue
            if not isinstance(w, list):
                glieder.append((t, w))
        # Ein einzelner Buchstabe ist ein Name ($A = 3$), außer die anderen Glieder hängen von ihm ab ($f'(x) = x$).
        glieder = [(t, w) for t, w in glieder if not isinstance(w, sp.Symbol)
                   or t != glieder[0][0] and any(w in v.free_symbols for _, v in glieder if v != w and not isinstance(v, Naeherung))]
        aufruf = [bool(re.search(r"[a-zA-Z]'*\s*(?:_\w)?'*\s*\(", t)) for t, _ in glieder]
        davor = geprueft
        for i, ((ta, a), (tb, b)) in enumerate(zip(glieder, glieder[1:])):
            if isinstance(a, Naeherung):
                continue
            if not _fest(a) and all(_fest(w) for _, w in glieder[i + 1:]):
                continue  # Term mit Variable gegen Zahl: Bestimmungsgleichung
            if i == 0 and aufruf[0] and not _fest(b) and _ansatz(ta, a, b, bekannt):
                continue
            if len(teile) == 2 and not (_fest(a) and _fest(b)) and not aufruf[0]:
                continue
            geprueft += 1
            if not gleich(a, b):
                fehler.append(f"{ta}  ≠  {tb}")
        zuweisung = re.fullmatch(r"\s*\\?[a-zA-Z]+(?:_(?:\w|\{[^{}]*\}))?\s*", teile[0][1])
        if geprueft == davor and unlesbar and not (len(teile) == 2 and zuweisung):
            offen_.append(stueck.strip())
    return geprueft, fehler, offen_
