# -*- coding: utf-8 -*-
"""Přesná aritmetika pro kvadratické rovnice s parametrem.

Bez závislostí (sympy není potřeba). Vše počítá ve zlomcích,
nikde se neobjeví plovoucí čárka.

P    – polynom v parametru (koeficienty Fraction, index = mocnina)
kv() – rozbor rovnice a(p)x² + b(p)x + c(p) = 0
"""
from fractions import Fraction as F
import math


class P:
    """Polynom v jedné proměnné (parametru) nad Q."""

    def __init__(self, *coef):
        c = [F(x) for x in coef]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c

    # --- algebra ---
    def __add__(s, o):
        o = P.mk(o)
        n = max(len(s.c), len(o.c))
        return P(*[s[i] + o[i] for i in range(n)])

    def __sub__(s, o):
        return s + P.mk(o) * -1

    def __rsub__(s, o):
        return P.mk(o) - s

    def __mul__(s, o):
        o = P.mk(o)
        r = [F(0)] * (len(s.c) + len(o.c) - 1)
        for i, a in enumerate(s.c):
            for j, b in enumerate(o.c):
                r[i + j] += a * b
        return P(*r)

    __radd__ = __add__
    __rmul__ = __mul__

    def __getitem__(s, i):
        return s.c[i] if i < len(s.c) else F(0)

    @staticmethod
    def mk(o):
        return o if isinstance(o, P) else P(o)

    def deg(s):
        return len(s.c) - 1

    def at(s, p):
        p = F(p)
        return sum(a * p ** i for i, a in enumerate(s.c))

    def __eq__(s, o):
        return s.c == P.mk(o).c

    def __repr__(s):
        if s.c == [F(0)]:
            return "0"
        out = []
        for i in range(len(s.c) - 1, -1, -1):
            a = s.c[i]
            if a == 0:
                continue
            m = "" if i == 0 else ("p" if i == 1 else "p^%d" % i)
            if a == 1 and m:
                t = m
            elif a == -1 and m:
                t = "-" + m
            else:
                t = ("%s" % a) + m
            out.append(t if not out else (("+" + t) if not t.startswith("-") else t))
        return "".join(out)

    def roots(s):
        """Racionální/kvadratické kořeny polynomu stupně ≤ 2. Vrací seznam."""
        if s.deg() <= 0:
            return None if s.c == [F(0)] else []          # None = identicky nula
        if s.deg() == 1:
            return [-s[0] / s[1]]
        a, b, c = s[2], s[1], s[0]
        d = b * b - 4 * a * c
        if d < 0:
            return []
        if d == 0:
            return [-b / (2 * a)]
        r = _isqrt_exact(d)
        if r is None:
            return [("irr", -b, d, 2 * a)]                # (-b ± √d)/(2a), iracionální
        return sorted([(-b - r) / (2 * a), (-b + r) / (2 * a)])


def _isqrt_exact(x):
    """Přesná odmocnina zlomku, nebo None když je iracionální."""
    if x < 0:
        return None
    n, d = x.numerator, x.denominator
    rn, rd = math.isqrt(n), math.isqrt(d)
    return F(rn, rd) if rn * rn == n and rd * rd == d else None


def _sgn_intervals(poly):
    """Kde je polynom (stupně ≤2) kladný/nulový/záporný. Textově."""
    r = poly.roots()
    if r is None:
        return "identicky nula"
    if poly.deg() == 0:
        v = poly[0]
        return "konstanta %s (%s)" % (v, "kladná" if v > 0 else ("nula" if v == 0 else "záporná"))
    if any(isinstance(x, tuple) for x in r):
        return "kořeny iracionální: %s" % (r,)
    if poly.deg() == 1:
        k = poly[1]
        z = r[0]
        return ">0 pro p%s%s ; =0 pro p=%s ; <0 pro p%s%s" % (
            ">" if k > 0 else "<", z, z, "<" if k > 0 else ">", z)
    lead = poly[2]
    if not r:
        return "bez reálných kořenů, %s pro všechna p" % (">0" if lead > 0 else "<0")
    if len(r) == 1:
        z = r[0]
        return ("=0 jen pro p=%s, jinak %s" % (z, ">0" if lead > 0 else "<0"))
    a, b = r
    if lead > 0:
        return ">0 pro p<%s nebo p>%s ; =0 pro p∈{%s,%s} ; <0 pro %s<p<%s" % (a, b, a, b, a, b)
    return "<0 pro p<%s nebo p>%s ; =0 pro p∈{%s,%s} ; >0 pro %s<p<%s" % (a, b, a, b, a, b)


def kv(name, a, b, c, checks=()):
    """Kompletní rozbor rovnice a(p)x² + b(p)x + c(p) = 0."""
    a, b, c = P.mk(a), P.mk(b), P.mk(c)
    print("=" * 72)
    print("%s :   (%s)x^2 + (%s)x + (%s) = 0" % (name, a, b, c))

    # 1) kdy degeneruje
    if a.deg() == 0:
        print("  a je konstanta %s -> rovnice je vzdy kvadraticka" % a[0])
        deg = []
    else:
        deg = a.roots() or []
        print("  a=0 pro p =", deg)
        for p0 in deg:
            bb, cc = b.at(p0), c.at(p0)
            if bb == 0:
                print("    p=%s -> %sx + %s = 0  ->  %s" % (
                    p0, bb, cc, "K=R (nekonecne mnoho)" if cc == 0 else "K=prazdna"))
            else:
                print("    p=%s -> linearni %sx + %s = 0  ->  x = %s" % (p0, bb, cc, -cc / bb))

    # 2) diskriminant jako polynom v p
    D = b * b - P(4) * a * c
    print("  D(p) =", D)
    print("  D:", _sgn_intervals(D))

    # 3) kontrolní dosazení konkrétních p
    for p0 in checks:
        p0 = F(p0)
        A, B, C = a.at(p0), b.at(p0), c.at(p0)
        if A == 0:
            r = "K=R" if (B == 0 and C == 0) else ("K=prazdna" if B == 0 else [-C / B])
            print("    p=%-6s -> linearni: %sx+%s=0 -> %s" % (p0, B, C, r))
            continue
        d = B * B - 4 * A * C
        rt = P(C, B, A).roots()
        print("    p=%-6s -> %sx^2+%sx+%s ; D=%s ; koreny=%s" % (p0, A, B, C, d, rt))
    return D
