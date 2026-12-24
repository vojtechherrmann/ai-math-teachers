# -*- coding: utf-8 -*-
"""Kvantily presne nad zlomky (Fraction) - konvence pouzite v materialech.
median(), kvartily mediánem polovin (u lichého n se medián do polovin NEzahrnuje),
p-kvantil podle pořadí z = n*p (celé -> průměr z-té a (z+1)-té, jinak nahoru),
Excel PERCENTIL.INC / QUARTIL.INC (pořadí (n-1)p+1, lineární interpolace)."""
from fractions import Fraction as F
import math

def srt(xs): return sorted(F(x) for x in xs)

def median(xs):
    s = srt(xs); n = len(s)
    return s[n//2] if n % 2 else (s[n//2-1] + s[n//2]) / 2

def halves(xs):
    s = srt(xs); n = len(s); h = n // 2
    return s[:h], s[n-h:]

def quartiles_halves(xs):
    lo, hi = halves(xs)
    return median(lo), median(xs), median(hi)

def quantile_rank(xs, p):
    s = srt(xs); n = len(s); z = F(n) * F(p)
    if z.denominator == 1:
        z = int(z); return (s[z-1] + s[z]) / 2 if z < n else s[-1]
    return s[math.ceil(z) - 1]

def excel_inc(xs, p):
    s = srt(xs); n = len(s); h = (n - 1) * F(p) + 1
    k = math.floor(h); fr = h - k
    if k >= n: return s[-1]
    return s[k-1] + fr * (s[k] - s[k-1])

def percent_below(xs, v):
    """kolik % hodnot je ostře menší než v"""
    s = srt(xs); return F(sum(1 for x in s if x < v) * 100, len(s))

if __name__ == "__main__":
    for n in range(4, 22):
        d = list(range(1, n+1))
        q1, m, q3 = quartiles_halves(d)
        r1, r3 = quantile_rank(d, F(1,4)), quantile_rank(d, F(3,4))
        print(n, n % 4, q1, r1, q3, r3, "OK" if (q1, q3) == (r1, r3) else "LISI SE")
