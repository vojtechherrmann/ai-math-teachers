# -*- coding: utf-8 -*-
"""Sestaví HTML soubory tématu ze zdrojových modulů.

    python3 build.py --src PRACOVNI_SLOZKA --out VYSTUP [modul ...]

Modul je soubor fNN_nazev.py s proměnnou HTML (celá stránka, typicky z common.page()).
Bez výčtu modulů se vezmou všechny f*.py ve --src. Výsledek se jmenuje podle tabulky
NAMES, podle proměnné FILE v modulu, jinak f08_pisemka.py -> 08-pisemka.html.
LaTeX ze všech stránek se přeloží jedním voláním node; při chybě build spadne.
"""
import argparse
import glob
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {
    "f00_prehled": "00-prehled.html", "f01_motivace": "01-motivace.html",
    "f02_vyklad": "02-vyklad.html", "f03_npager": "03-npager.html",
    "f04_resene": "04-resene-priklady.html", "f05_du": "05-domaci-ukol.html",
    "f06_reseni": "06-reseni-du.html", "f07_bonus": "07-bonus.html",
}


def out_name(mod, module):
    name = getattr(module, "FILE", None) or NAMES.get(mod)
    return name or mod.lstrip("f").replace("_", "-") + ".html"


def main():
    ap = argparse.ArgumentParser(description="Sestaví HTML soubory tématu.")
    ap.add_argument("modules", nargs="*", help="např. f03_npager f08_pisemka; výchozí: všechny f*.py")
    ap.add_argument("--src", default=".", help="složka se zdrojovými moduly")
    ap.add_argument("--out", required=True, help="kam uložit hotové HTML")
    a = ap.parse_args()
    sys.path[:0] = [os.path.abspath(a.src), HERE]
    from mathconv2 import Renderer

    mods = [os.path.splitext(os.path.basename(m))[0] for m in a.modules] or sorted(
        os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(a.src, "f[0-9]*.py")))
    if not mods:
        sys.exit("Ve složce %s není žádný modul f*.py" % a.src)
    r = Renderer()
    pages = []
    for mod in mods:
        m = importlib.import_module(mod)
        pages.append((out_name(mod, m), r.collect(m.HTML)))
    print("vzorců k sazbě: %d" % len(r.items))
    r.render()
    os.makedirs(a.out, exist_ok=True)
    for fn, html in pages:
        html = r.apply(html)
        with open(os.path.join(a.out, fn), "w", encoding="utf-8") as f:
            f.write(html)
        print("  %-34s %7.1f kB" % (fn, len(html.encode("utf-8")) / 1024))
    print("OK -> %s" % a.out)


if __name__ == "__main__":
    main()
