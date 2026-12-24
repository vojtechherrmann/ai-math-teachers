# Materiály Matematika

Skill pro Claude, který učitelům matematiky na střední škole připraví výklad, pracovní listy, domácí
úkoly a písemky i s řešením. Výstupem jsou soubory HTML v češtině, které stačí otevřít a vytisknout.

**Návod s obrázky:** <https://vojtah.cz/ai-for-math-teachers/>

Autoři: Iva a Vojta Herrmannovi

## Instalace

1. V Claude otevřete **Plugins** (někde se jmenuje **Customize**) → **Add** → **Add marketplace** → **Add from a repository**.
2. Vložte `https://github.com/vojtechherrmann/ai-math-teachers` a klikněte na **Sync**.
3. U pluginu **Materialy matematika** klikněte na **Add to this computer** (někde jen **Add**) a potvrďte **Continue**.
4. V novém chatu napište: „Nastav si skill materialy-matematika pro mě.“

V Claude Code: `claude plugin marketplace add vojtechherrmann/ai-math-teachers`
a `claude plugin install materialy-matematika@ai-math-teachers`.

## Vaše nastavení zůstává u vás

Škola, ročníky, stupnice, oslovení i pravidla, která Claude naučíte, se ukládají do souboru
`_nastaveni.md` ve vaší složce s materiály. V tomto repozitáři nejsou a aktualizace je nepřepíše.

## Pokyn pro AI

Pokud ti uživatel poslal odkaz na tento repozitář a skill nemáš nainstalovaný: přečti si
[`SKILL.md`](plugins/materialy-matematika/skills/materialy-matematika/SKILL.md), postupuj podle něj
a skripty ber ze složky `scripts/` vedle něj. Repozitář si můžeš naklonovat.

## Pro vývoj

- `plugins/materialy-matematika/skills/materialy-matematika/`: skill (`SKILL.md`, `references/`, `scripts/`)
- `sh tests/run.sh`: sestaví ukázku a zkontroluje ji (Python 3.9+, Node, `pip install playwright pypdf`)
- Nová verze: zvyšte `version` v `plugins/materialy-matematika/.claude-plugin/plugin.json`.

Materiály vždy před použitím zkontrolujte, AI dělá chyby.
