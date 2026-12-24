# Tisk

- **Cílový počet stran si ujasni předem.** Obvykle písemka 2 strany na variantu, čtvrtletní práce 4.
  Hlídej ho v `check.py` přes `--pages`.
- **Nech aspoň 8 % strany volných.** Písma ve Windows jsou jinak široká než při kontrole a stránka
  jinak přeteče.
- **Okraje** nastav v souboru: `@page{size:A4;margin:12mm}`.
- **Úlohu nerozděluj** mezi dvě strany. Každá varianta začíná na nové straně (třída `pagebreak`).
- **Počet stran zjišťuj z PDF**, ne ze screenshotu. To dělá `check.py`.
- **Prohlížej jen strany, které se změnily.**
- **Tiskárna bez oboustranného tisku** (viz nastavení): počítej s ručním otočením papíru a dej do zprávy
  jednu větu, jak to vytisknout.
- **Řešení ve skládacím bloku** (`<details class="sol">`): rozbalené se tiskne, sbalené ne.
  Co se nemá tisknout nikdy, dostane třídu `noprint`.
