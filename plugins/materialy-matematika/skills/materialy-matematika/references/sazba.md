# Sazba vzorců a stránek

## Vzorce

Piš LaTeX rovnou do zdroje: `\( … \)` v řádku, `\[ … \]` samostatně. `build.py` ho přeloží na MathML.
Vzorce nikdy neskládej ručně z HTML a CSS, rozpadají se podle písem v počítači.

- desetinná čárka `0{,}25`, dvojice v indexu `x_{1{,}2}`
- množiny `\{2\}`, slova `\text{ nebo }`, jednotky `100\;\text{m}^2`
- `<` a `>` piš jako `&lt;` a `&gt;`, zdroj je HTML
- modul začíná `HTML = page(…)` a texty s LaTeXem jsou v `r"…"`, jinak Python sežere zpětná lomítka
- chybný vzorec build shodí. Oprav ho, chybu neskrývej.

## Vypočtená čísla

F-string vypíše tečku (`5.27`) a build si toho nevšimne. Proto vždy `cz(x, d)` do textu a `czl(x, d)`
do LaTeXu. Před buildem: `grep -n ":\.[0-9]f" f*.py`, každý nález je podezřelý.

## Vzhled

- Základ dává `common.page(title, kicker, h1, sub, chips, body)`. Styl neměň, ať materiály tvoří řadu.
- Hotové třídy: `box key` / `warnb` / `trap` / `okb` / `tip`, `task` a `tno` pro úlohy, `steps` pro postup,
  `vysl` pro výsledek, `tw` kolem tabulky, `grid` a `card`, `pagebreak`, `noprint`.
- Jen světlý režim. Všechno je uvnitř souboru, žádné CDN.
- Graf s posuvníkem dej tam, kde pomůže (parametr), v čistém JavaScriptu. Vzor je `scripts/ukazka/f01_motivace.py`.
