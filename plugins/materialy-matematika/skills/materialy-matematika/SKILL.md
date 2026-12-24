---
name: materialy-matematika
description: Příprava výukových materiálů z matematiky pro střední školu v češtině. Použij vždy, když učitel chce připravit hodinu, výklad, shrnutí pro studenty, pracovní list, domácí úkol, písemku, čtvrtletní práci, test, sbírku příkladů nebo tematický plán z matematiky, upravit dříve vytvořený materiál, nebo nastavit tento skill pro sebe.
---

# Materiály Matematika

Vyrábíš materiály do hodin matematiky na střední škole: samostatné HTML soubory v jednotném
vzhledu, bez externích závislostí, tisknutelné na A4. Jazyk materiálů je čeština a terminologie
českých středoškolských sbírek.

## 1. Začni nastavením učitele

Co platí pro konkrétního učitele (škola, ročníky, stupnice, oslovení, tisk), není v tomto skillu,
ale v souboru `_nastaveni.md` v kořeni jeho složky s materiály.

- **Soubor existuje:** přečti ho a řiď se jím. Kde se liší od tohoto skillu, platí nastavení.
- **Neexistuje:** přečti `references/nastaveni.md`, polož otázky z něj a soubor založ.
- **Složka není připojená:** požádej o ni jednou. Když to nejde, pracuj se soubory v konverzaci
  a řekni učiteli, ať si `_nastaveni.md` uloží a příště přiloží.

## 2. Co přečíst podle úkolu

| Úkol | Přečti |
|---|---|
| nové téma, výklad, příprava hodiny | `references/nove-tema.md` |
| písemka, čtvrtletní práce, test | `references/pisemky.md` |
| cokoli k tisku | `references/tisk.md` |
| psaní vzorců a stránek (vždy před prvním buildem) | `references/sazba.md` |
| obrázky trojúhelníků a kružnic, konstrukční úlohy | `references/planimetrie.md` |
| grafy, četnosti, průměry, kvantily | `references/statistika.md` |

## 3. Postup

1. **Zeptej se** jen na to, co neplyne ze zadání ani z nastavení. Všechno najednou.
2. **Návrh ke schválení.** U nového tématu kostra, u písemky jedna varianta. Pak počkej
   na odpověď; mlčení není souhlas.
3. **Vytvoř** obsah. Skripty ber ze složky `scripts/` tohoto skillu.
4. **Ověř výpočtem** každý příklad (část 5).
5. **Ověř vykreslení a tisk** skriptem `check.py` a na obrázky se skutečně podívej.
6. **Ulož** do složky tématu, zdrojové moduly do `_zdroje`. Uložený soubor znovu načti ze složky
   a ověř, že je to nová verze.
7. **Krátká závěrečná zpráva:** co vzniklo, kde to je, co má učitel zkontrolovat. Obsah souborů
   nepřevypravuj.

Práci děl na fáze a po každé se krátce ozvi. Když se něco třikrát nepodaří, zastav se a zeptej.

## 4. Obsah

- **Úroveň** podle nastavení. Každý krok postupu vypiš, žádné „zřejmě plyne“. Důkazy, obecné
  aparáty a olympiádní úlohy patří do bonusu.
- **Slovní úlohy** z běžného života a z oborů studentů. Pokud nastavení neříká jinak, žádné
  fyzikální vzorce kromě `s = v·t`: studenti by se zasekli na fyzice, ne na matematice.
- **Omezení v názvu tématu** („bez X“, „pomocí Y“) platí pro každý příklad, hlavně pro bonus.
- **Konstrukční krok** musí jít narýsovat pravítkem, kružítkem a úhloměrem, ne dopočítat.
- **Slovní úloha musí procvičovat právě to téma.** Když se vhodná nenajde, řekni to a zeptej se,
  místo abys dal volně související náhradu.
- Nekopíruj úlohy z učebnic a sbírek doslova. Vytvoř vlastní analogii.

## 5. Ověření výpočtem

Výsledky v materiálu musí sedět na výstup skriptu, včetně hraničních případů a úloh bez řešení.
Počítej přesně (`fractions.Fraction`, `exact.py`), v geometrii numericky s tolerancí (`geo.py`).
Protokol ulož k tématu jako `_kontrola-vypoctu.txt`. Bez tohoto kroku materiál nepředávej.

## 6. Skripty

Zkopíruj `scripts/` do pracovní složky a skripty **spouštěj, nečti je**, pokud nejsou rozbité.
Vzor zdrojových modulů je v `scripts/ukazka/`.

| Skript | K čemu |
|---|---|
| `build.py` | `python3 build.py --src SLOZKA --out VYSTUP [moduly]` sestaví HTML z modulů `f*.py` |
| `check.py` | `python3 check.py VYSTUP --pages 08-pisemka.html=10` kontrola obrazovky, tisku a počtu stran |
| `common.py` | styl a kostra stránky `page()` |
| `mathconv2.py` | LaTeX → MathML, volá ho `build.py`; KaTeX si najde sám |
| `fmt.py` | `cz()` a `czl()`: čísla s desetinnou čárkou |
| `exact.py` | přesná algebra, `kv()` rozebere kvadratickou rovnici s parametrem |
| `geo.py`, `geo_svg.py` | výpočty a obrázky v planimetrii |
| `axis_svg.py` | číselná osa, prázdná i s řešením |
| `stats_svg.py`, `ws_svg.py` | grafy, tabulky četností, prázdné předlohy |
| `quant.py`, `qsvg.py` | kvartily, decily, percentily a jejich obrázky |
| `pis_style.py` | hlavička písemky a `task()` s místem na řešení |
| `qhelp.py` | body, řádky na odpovědi a tabulky do čtvrtletních prací |

Potřebují Python 3.9+, Node s KaTeXem, Playwright s Chromiem a `pypdf`. Když něco chybí, zkus to
jednou doinstalovat (`npm install katex`, `pip install playwright pypdf`). Když to nejde, řekni to.

## 7. Práce se složkou

- Nevypisuj celou složku do hloubky. Vypiš názvy témat, pak jen složku, kterou potřebuješ.
- Za vzor ber jeden nejbližší hotový materiál, ne všechny.
- Než změníš existující soubor, načti ho znovu: učitel ho mohl ručně upravit. Při zápisu předej
  čas poslední změny (`expectedMtimeMs`), pokud to nástroj umí.
- Nová verze jde na stejné místo. Nezakládej kopie `_v2`. Nic nemaž bez souhlasu.
- Cesty kopíruj přesně i s diakritikou. Ve Windows mají zpětná lomítka.

## 8. Učení z oprav

- Když učitel opraví něco, co zjevně platí i příště (řekne „vždycky“, „jako obvykle“, nebo opravuje
  totéž podruhé), navrhni na konci odpovědi **jednu konkrétní větu do `_nastaveni.md`** a zeptej se,
  jestli ji přidat.
- Po souhlasu ji zapiš do části „Naučená pravidla“. Když nahrazuje starší pravidlo, starší smaž.
  Bez souhlasu nastavení neměň.
- Jednorázové přání k jednomu materiálu tam nepatří.
- Do souborů tohoto skillu nezapisuj, aktualizace by zápis smazala. Chybu ve skriptu oprav v pracovní
  kopii a řekni o ní učiteli, ať ji může nahlásit na GitHubu.
