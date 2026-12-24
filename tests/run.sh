#!/bin/sh
# Sestaví ukázku v dočasné složce a zkontroluje ji. Python lze zvolit přes PYTHON=...
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
skill="$root/plugins/materialy-matematika/skills/materialy-matematika"
py=${PYTHON:-python3}
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
"$py" - "$skill" <<'PY'
import pathlib, re, sys
skill = pathlib.Path(sys.argv[1])
text = (skill / "SKILL.md").read_text(encoding="utf-8")
front = re.match(r"---\n(.*?)\n---\n", text, re.S)[1]
name = re.search(r"^name: (.+)$", front, re.M)[1]
desc = re.search(r"^description: (.+)$", front, re.M)[1]
assert name == skill.name and len(desc) <= 1024 and len(text.splitlines()) < 500
for p in list((skill / "references").glob("*.md")) + list((skill / "scripts").glob("*.py")):
    assert p.name in text, "v SKILL.md chybí " + p.name
for p in skill.parents[3].rglob("*"):
    if p.is_file() and ".git" not in p.parts and p.suffix in (".md", ".py", ".json"):
        assert not re.search(r"[A-Z]:\\Users|/home/claude/out|OneDrive\\", p.read_text(encoding="utf-8")), p
print("struktura OK")
PY
cp -R "$skill/scripts" "$tmp/scripts"; cd "$tmp/scripts"
[ -n "${KATEX_JS:-}" ] || npm install --silent --no-save --no-package-lock katex
"$py" ukazka/ulohy.py
"$py" build.py --src ukazka --out ../out
"$py" check.py ../out --shots ../shots --pages 02-vyklad.html=2 --pages 08-pisemka.html=2 --pages 10-pracovni-list.html=1
