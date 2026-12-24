# -*- coding: utf-8 -*-
"""Ukázka: čísla do písemky na jednom místě. Zadání, řešení i kontrola berou stejná data."""
from fractions import Fraction as F

# a·x + b = c·x + d ;  |x − s| = r ;  zboží za cena Kč, sleva p %
VARIANTY = {
    "A": dict(a=5, b=-7, c=2, d=8, s=3, r=5, cena=640, p=15),
    "B": dict(a=7, b=-9, c=3, d=15, s=4, r=6, cena=720, p=25),
}

# hodina o absolutní hodnotě: |x − s| = d, vždy (s, d)
HODINA = (3, 5)
LIST = [(2, 4), (-1, 3), (5, 0), (0, -2)]
TEPLOTA = (4, 7)
OBRACENE = (4, 3)


def abs_rovnice(s, d):
    """Kořeny rovnice |x − s| = d, vzestupně a bez opakování."""
    return sorted({s - d, s + d}) if d >= 0 else []


def reseni(v):
    x = F(v["d"] - v["b"], v["a"] - v["c"])
    return dict(x=x, koreny=(v["s"] - v["r"], v["s"] + v["r"]),
                sleva=F(v["cena"] * v["p"], 100), po=F(v["cena"] * (100 - v["p"]), 100))


if __name__ == "__main__":
    for k, v in VARIANTY.items():
        r = reseni(v)
        assert v["a"] * r["x"] + v["b"] == v["c"] * r["x"] + v["d"]
        assert all(abs(x - v["s"]) == v["r"] for x in r["koreny"])
        assert r["sleva"] + r["po"] == v["cena"]
        assert all(q.denominator == 1 for q in (r["x"], r["sleva"], r["po"]))
        print("%s: x = %s ; K = %s ; sleva %s Kč, po slevě %s Kč  OK" % (k, r["x"], set(r["koreny"]), r["sleva"], r["po"]))
    for s, d in [HODINA, TEPLOTA, OBRACENE] + LIST:
        k = abs_rovnice(s, d)
        assert k == [x for x in range(-50, 51) if abs(x - s) == d]
        print("|x − (%d)| = %d: K = %s  OK" % (s, d, k))
