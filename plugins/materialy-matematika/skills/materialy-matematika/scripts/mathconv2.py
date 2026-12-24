# -*- coding: utf-8 -*-
"""Sazba matematiky pro projekt Materiály Matematika.

Zdroj se píše rovnou v LaTeXu:  \\( … \\)  v řádku,  \\[ … \\]  samostatná rovnice.
Překlad zajišťuje KaTeX (lokální instalace) do MathML: malé soubory a vzorce, které
jdou označit a zkopírovat. Kde KaTeX leží, si modul najde sám (viz _find_katex).
Sazbu obstará prohlížeč (Windows: Cambria Math).
"""
import glob, html as _html, json, os, re, shutil, subprocess, tempfile


def _find_katex():
    """Cesta ke katex.js. Pořadí: proměnná KATEX_JS, node_modules v pracovní složce
    a vedle skriptů, globální balíčky npm (i KaTeX zabalený v jiném balíčku)."""
    here = os.path.dirname(os.path.abspath(__file__))
    tail = os.path.join("node_modules", "katex", "dist", "katex.js")
    paths = [os.environ.get("KATEX_JS", ""), os.path.join(os.getcwd(), tail), os.path.join(here, tail)]
    roots = ["/opt/npm-tools/node_modules", "/home/claude/.npm-global/lib/node_modules"]
    npm = shutil.which("npm")
    if npm:
        root = subprocess.run([npm, "root", "-g"], capture_output=True, text=True).stdout.strip()
        if root:
            roots.append(root)
    for root in roots:
        paths.append(os.path.join(root, "katex", "dist", "katex.js"))
        paths += sorted(glob.glob(os.path.join(root, "*", tail)))
    for p in paths:
        if p and os.path.isfile(p):
            return os.path.abspath(p)
    raise RuntimeError("KaTeX nenalezen. V pracovní složce spusť: npm install katex "
                       "(nebo nastav KATEX_JS na cestu ke katex.js).")


_RUNNER = """
const katex = require(__KATEX__);
let raw = '';
process.stdin.on('data', d => raw += d);
process.stdin.on('end', () => {
  const items = JSON.parse(raw);
  const out = items.map(o => {
    try {
      return katex.renderToString(o.tex, {
        output: 'mathml', displayMode: !!o.display,
        throwOnError: true, strict: 'ignore'
      });
    } catch (e) { return 'KATEXERROR: ' + e.message; }
  });
  process.stdout.write(JSON.stringify(out));
});
"""

MARK = re.compile(r'@@MJX(\d+)@@')

# --- úprava MathML: mezerování, které KaTeX nechává „operátorové" ------------
_TIGHT = ' lspace="0em" rspace="0em"'


def _fix(m):
    # zahoď obal <span class="katex"> … </span>
    m = re.sub(r'^<span class="katex">|</span>$', '', m)
    # unární mínus (po =, (, [, na začátku výrazu/skupiny, po šipkách) bez levé mezery
    m = re.sub(r'(<math[^>]*>|<mrow>|<mo>=</mo>|<mo stretchy="false">\(</mo>'
               r'|<mo stretchy="false">\[</mo>|<mo stretchy="false">\{</mo>|<mo>⟹</mo>|<mo>⟺</mo>|<mo>;</mo>)'
               r'<mo>−</mo>',
               lambda x: x.group(1) + '<mo' + _TIGHT + '>−</mo>', m)
    # svislé čáry absolutní hodnoty bez mezer (i varianta z \left| … \right|)
    m = re.sub(r'<mo stretchy="false">∣</mo>',
               '<mo stretchy="false"' + _TIGHT + '>∣</mo>', m)
    m = re.sub(r'<mo fence="true">∣</mo>',
               '<mo fence="true"' + _TIGHT + '>∣</mo>', m)
    m = re.sub(r'<mo>\|</mo>', '<mo' + _TIGHT + '>|</mo>', m)
    # množinové závorky bez operátorových mezer
    for br in ('{', '}'):
        m = m.replace('<mo stretchy="false">%s</mo>' % br,
                      '<mo stretchy="false"%s>%s</mo>' % (_TIGHT, br))
    # čárka v dolním indexu (x_{1,2}) bez mezery za ní
    m = re.sub(r'<mo separator="true">,</mo>', '<mo separator="true"' + _TIGHT + '>,</mo>', m)
    # ℝ, ℕ, ℤ jako znak — double-struck varianta chybí v části fontů
    for lat, ch in (('R', 'ℝ'), ('N', 'ℕ'), ('Z', 'ℤ'), ('C', 'ℂ')):
        m = m.replace('<mi mathvariant="double-struck">%s</mi>' % lat,
                      '<mi mathvariant="normal">%s</mi>' % ch)
    # POZOR: žádný úklid typu >\s+< — sežral by mezery uvnitř <mtext> (\; , \, ,
    # \text{ m}), které nesou skutečné mezerování vzorce.
    return m.strip()


class Renderer:
    """Posbírá LaTeX ze všech stránek, přeloží jedním voláním node, dosadí zpět."""

    def __init__(self):
        self.items = []
        self.out = []

    def collect(self, page_html):
        """Nahradí \\[ … \\] a \\( … \\) značkami; vrátí upravené HTML."""
        # Zdroj je HTML, takže se v něm píše &lt; &gt; &amp; — KaTeX entity nezná
        # a rozbil by se na nich. Před sazbou je proto vrátíme na znaky.
        def tex_of(mo):
            return _html.unescape(mo.group(1).strip())

        def disp(mo):
            self.items.append({'tex': tex_of(mo), 'display': True})
            return '<div class="eq">@@MJX%d@@</div>' % (len(self.items) - 1)

        def inl(mo):
            self.items.append({'tex': tex_of(mo), 'display': False})
            return '<span class="mm">@@MJX%d@@</span>' % (len(self.items) - 1)

        page_html = re.sub(r'\\\[(.+?)\\\]', disp, page_html, flags=re.S)
        page_html = re.sub(r'\\\((.+?)\\\)', inl, page_html, flags=re.S)
        return page_html

    def render(self):
        if not self.items:
            return
        code = _RUNNER.replace('__KATEX__', json.dumps(_find_katex()))
        with tempfile.TemporaryDirectory() as tmp:
            runner = os.path.join(tmp, 'katexrun.js')
            with open(runner, 'w', encoding='utf-8') as f:
                f.write(code)
            p = subprocess.run(['node', runner], input=json.dumps(self.items),
                               capture_output=True, text=True, encoding='utf-8')
        if p.returncode != 0:
            raise RuntimeError(p.stderr[:3000])
        raw = json.loads(p.stdout)
        bad = [(i, self.items[i]['tex'], s) for i, s in enumerate(raw)
               if s.startswith('KATEXERROR') or '<merror' in s]
        if bad:
            for i, t, s in bad[:30]:
                print('  CHYBA LaTeX [%d]: %s\n     %s' % (i, t, s[:200]))
            raise RuntimeError('%d výrazů se nepřeložilo' % len(bad))
        self.out = [_fix(s) for s in raw]

    def apply(self, page_html):
        return MARK.sub(lambda m: self.out[int(m.group(1))], page_html)
