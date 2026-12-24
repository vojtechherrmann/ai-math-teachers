# -*- coding: utf-8 -*-
"""Ceske desetinne cislo v textu i v LaTeXu (misto tecky se pouziva carka;
v LaTeXu musi byt carka v {,} , jinak KaTeX za ni prida mezeru)."""


def cz(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def czl(x, d=2):
    return f"{x:.{d}f}".replace(".", "{,}")
