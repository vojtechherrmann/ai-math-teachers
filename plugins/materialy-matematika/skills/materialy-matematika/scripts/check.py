# -*- coding: utf-8 -*-
"""Kontrola hotových HTML v Chromiu: obrazovka i tisk.

    python3 check.py VYSTUP [soubor.html ...] [--shots SLOZKA] [--pages 06-pisemka.html=10]

Obrazovka: chyby v konzoli, vodorovné přetečení, zbytky LaTeXu, screenshot celé stránky.
Tisk: přetečení tabulek a rámečků na šířku A4, počet stran PDF.
--pages hlídá cílový počet stran (jde zadat víckrát).
Potřebuje: playwright s Chromiem a pypdf.
"""
import argparse
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

LEFTOVERS = ["@@MJX", "\\(", "\\[", "KATEXERROR"]
OVERFLOW = """() => [...document.querySelectorAll('.tw, .task, .box, table')]
  .filter(e => e.offsetParent && e.scrollWidth > e.clientWidth + 2).length"""


def main():
    ap = argparse.ArgumentParser(description="Kontrola vykreslení a tisku.")
    ap.add_argument("out")
    ap.add_argument("files", nargs="*")
    ap.add_argument("--shots", default="shots", help="kam uložit screenshoty a PDF")
    ap.add_argument("--pages", action="append", default=[], metavar="SOUBOR=POCET")
    a = ap.parse_args()
    want = {k: int(v) for k, v in (p.rsplit("=", 1) for p in a.pages)}
    files = a.files or sorted(f for f in os.listdir(a.out) if f.endswith(".html"))
    missing = [f for f in list(files) + list(want) if not os.path.isfile(os.path.join(a.out, f))]
    if missing or not files:
        sys.exit("Chybí soubory: %s" % (", ".join(missing) or "ve složce není žádné HTML"))
    os.makedirs(a.shots, exist_ok=True)
    errors = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for fn in files:
            page = browser.new_page(viewport={"width": 1100, "height": 900})
            msgs = []
            page.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: msgs.append(str(e)))
            page.goto(pathlib.Path(a.out, fn).resolve().as_uri())
            page.wait_for_timeout(400)
            errors += [(fn, "konzole: " + m) for m in msgs]
            if page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 2"):
                errors.append((fn, "stránka se posouvá vodorovně"))
            text = page.evaluate("document.body.innerText")
            errors += [(fn, "nezpracovaný LaTeX: " + p) for p in LEFTOVERS if p in text]
            base = os.path.join(a.shots, fn[:-5])
            page.screenshot(path=base + ".png", full_page=True)

            page.set_viewport_size({"width": 794, "height": 1123})
            page.emulate_media(media="print")
            over = page.evaluate(OVERFLOW)
            if over:
                errors.append((fn, "při tisku přetéká %d prvků" % over))
            page.pdf(path=base + ".pdf", format="A4", print_background=True, prefer_css_page_size=True)
            n = len(PdfReader(base + ".pdf").pages)
            if fn in want and n != want[fn]:
                errors.append((fn, "stran A4: %d, má být %d" % (n, want[fn])))
            print("%-34s stran A4: %d" % (fn, n))
            page.close()
        browser.close()
    for fn, e in errors:
        print("CHYBA %s: %s" % (fn, e))
    if errors:
        sys.exit(1)
    print("OK. Teď se na screenshoty a PDF v %s skutečně podívej." % a.shots)


if __name__ == "__main__":
    main()
