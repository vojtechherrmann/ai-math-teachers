# -*- coding: utf-8 -*-
"""Numerická geometrie pro ověřování konstrukčních úloh (náhrada za sympy,
který v prostředí není dostupný). Počítá se v plovoucí čárce s tolerancí
1e-9 -- u konstrukčních úloh (odmocniny, goniometrické funkce) nejde čekat
přesnou racionální aritmetiku jako u kvadratických rovnic, ale numerika
o dvojnásobné přesnosti je pro ověření "sedí to na 6 platných číslic" víc
než dost.

Používá se takto: postaví se trojúhelník podle rozboru (typicky jako
průsečík dvou množin bodů dané vlastnosti), a pak se numericky ověří, že
má přesně ty strany/úhly/poloměry, které byly zadány.
"""
import math

TOL = 1e-7


class Pt:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)

    def __repr__(self):
        return "(%.4f, %.4f)" % (self.x, self.y)

    def __sub__(s, o):
        return Pt(s.x - o.x, s.y - o.y)

    def __add__(s, o):
        return Pt(s.x + o.x, s.y + o.y)

    def __mul__(s, k):
        return Pt(s.x * k, s.y * k)

    __rmul__ = __mul__


def dist(A, B):
    return math.hypot(A.x - B.x, A.y - B.y)


def midpoint(A, B):
    return Pt((A.x + B.x) / 2, (A.y + B.y) / 2)


def angle_at(V, A, B):
    """Velikost úhlu AVB (ve vrcholu V), ve stupních, v intervalu (0,180)."""
    u = A - V
    v = B - V
    cu = math.hypot(u.x, u.y)
    cv = math.hypot(v.x, v.y)
    cosang = (u.x * v.x + u.y * v.y) / (cu * cv)
    cosang = max(-1.0, min(1.0, cosang))
    return math.degrees(math.acos(cosang))


def circle_circle_intersections(S1, r1, S2, r2):
    """Průsečíky dvou kružnic k(S1;r1), k(S2;r2). Vrací 0, 1 nebo 2 body."""
    d = dist(S1, S2)
    if d < TOL:
        return []  # soustředné -> žádný / nekonečně mnoho (zde bereme jako 0)
    if d > r1 + r2 + TOL or d < abs(r1 - r2) - TOL:
        return []
    d = min(d, r1 + r2)  # ošetření hraničního dotyku při zaokrouhlení
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h2 = r1 * r1 - a * a
    h = math.sqrt(max(0.0, h2))
    ux, uy = (S2.x - S1.x) / d, (S2.y - S1.y) / d
    Mx, My = S1.x + a * ux, S1.y + a * uy
    if h < TOL:
        return [Pt(Mx, My)]
    p1 = Pt(Mx - h * uy, My + h * ux)
    p2 = Pt(Mx + h * uy, My - h * ux)
    return [p1, p2]


def line_circle_intersections(P, direction, S, r):
    """Průsečíky přímky P + t*direction s kružnicí k(S;r)."""
    dx, dy = direction.x, direction.y
    L = math.hypot(dx, dy)
    dx, dy = dx / L, dy / L
    fx, fy = P.x - S.x, P.y - S.y
    a = dx * dx + dy * dy
    b = 2 * (fx * dx + fy * dy)
    c = fx * fx + fy * fy - r * r
    D = b * b - 4 * a * c
    if D < -TOL:
        return []
    D = max(D, 0)
    sq = math.sqrt(D)
    t1 = (-b - sq) / (2 * a)
    t2 = (-b + sq) / (2 * a)
    if abs(t1 - t2) < TOL:
        return [Pt(P.x + t1 * dx, P.y + t1 * dy)]
    return [Pt(P.x + t1 * dx, P.y + t1 * dy), Pt(P.x + t2 * dx, P.y + t2 * dy)]


def triangle_inequality_ok(a, b, c):
    return (a + b > c + TOL) and (b + c > a + TOL) and (a + c > b + TOL)


def law_of_cosines_side(a, b, gammadeg):
    """Strana c naproti úhlu gamma sevřenému stranami a, b."""
    g = math.radians(gammadeg)
    return math.sqrt(a * a + b * b - 2 * a * b * math.cos(g))


def law_of_sines_angle(a, alphadeg, b):
    """Úhel beta naproti straně b, když strana a je naproti alpha (věta sinová).
    Může vrátit 0, 1 nebo 2 řešení (jako seznam stupňů)."""
    a_ = math.radians(alphadeg)
    s = b * math.sin(a_) / a
    if s > 1 + TOL:
        return []
    s = min(1.0, s)
    b1 = math.degrees(math.asin(s))
    sols = [b1]
    b2 = 180 - b1
    if b2 != b1 and (b1 + alphadeg < 180 - TOL) and (b2 + alphadeg < 180 - TOL):
        sols.append(b2)
    elif b2 != b1 and (b2 + alphadeg < 180 - TOL):
        sols = [b2]
    return [s for s in sols if s + alphadeg < 180 - TOL and s > TOL]


def circumradius(a, b, c):
    s = (a + b + c) / 2
    area = math.sqrt(max(s * (s - a) * (s - b) * (s - c), 0))
    if area < TOL:
        return None
    return (a * b * c) / (4 * area)


def inradius(a, b, c):
    s = (a + b + c) / 2
    area = math.sqrt(max(s * (s - a) * (s - b) * (s - c), 0))
    return area / s


def area_heron(a, b, c):
    s = (a + b + c) / 2
    return math.sqrt(max(s * (s - a) * (s - b) * (s - c), 0))


def altitude_from_side(a, b, c, side="c"):
    """Výška na stranu 'side' (a,b,c jsou strany BC,CA,AB standardně)."""
    area = area_heron(a, b, c)
    L = {"a": a, "b": b, "c": c}[side]
    return 2 * area / L


def median_length(a, b, c, to="c"):
    """Délka těžnice na stranu 'to' (a,b,c standardní značení: a=BC,b=CA,c=AB)."""
    if to == "c":
        return 0.5 * math.sqrt(2 * a * a + 2 * b * b - c * c)
    if to == "a":
        return 0.5 * math.sqrt(2 * b * b + 2 * c * c - a * a)
    if to == "b":
        return 0.5 * math.sqrt(2 * a * a + 2 * c * c - b * b)
    raise ValueError(to)


def report(name, ok, detail=""):
    mark = "OK " if ok else "CHYBA"
    print("  [%s] %s%s" % (mark, name, ("  -- " + detail) if detail else ""))
    return ok
