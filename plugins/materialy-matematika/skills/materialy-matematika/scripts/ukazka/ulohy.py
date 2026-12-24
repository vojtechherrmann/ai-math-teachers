# -*- coding: utf-8 -*-
"""Ukázka: čísla do písemky na jednom místě. Zadání, řešení i kontrola berou stejná data."""
from fractions import Fraction as F

# a·x + b = c·x + d ;  |x − s| = r ;  zboží za cena Kč, sleva p %
VARIANTY = {
    "A": dict(a=5, b=-7, c=2, d=8, s=3, r=5, cena=640, p=15),
    "B": dict(a=7, b=-9, c=3, d=15, s=4, r=6, cena=720, p=25),
}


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
