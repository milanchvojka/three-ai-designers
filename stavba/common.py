import html, json, re, os
import jazyky
from jazyky import T, slovo, hotove, en, preloz

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SRC, "..", "docs")  # odtud web zveřejňuje GitHub Pages

NAV = [
    ("index.html", "Úvod"),
    ("proces.html", "Postup"),
    ("navrhy.html", "Návrhy"),
    ("hodnoceni.html", "Hodnocení"),
    ("vysledek.html", "Výsledek"),
]
TITLE = "Tři AI designéři, jedno zadání"

ROLE_ORDER = ["ux-researcher", "methodologist", "partner", "product-manager", "tech-lead", "household-finance-advisor"]
ROLE_NAME = {
    "ux-researcher": "UX výzkumník",
    "methodologist": "Metodik Goal-Directed Design",
    "partner": "Partnerka",
    "product-manager": "Produktový manažer",
    "tech-lead": "Tech lead",
    "household-finance-advisor": "Rodinný finanční poradce",
    "visual-designer": "Vizuální designér",
}
ROLE_SHORT = {
    "ux-researcher": "UX",
    "methodologist": "Metodik",
    "partner": "Partnerka",
    "product-manager": "PM",
    "tech-lead": "Tech",
    "household-finance-advisor": "Poradce",
    "visual-designer": "Vizuál",
}
ROLE_LENS = {
    "ux-researcher": "Co o domácnosti doopravdy víme a co je zatím domněnka.",
    "methodologist": "Stačí návrh na scénáře a na informační model a sedí pořadí kroků.",
    "partner": "Co by musela udělat ona a co od toho chce ona sama. Hodnotí hlavně, jestli Anna přečte čísla bez výkladu.",
    "product-manager": "Co je jádro a co až později, kde si návrh odporuje, jak velká je první verze.",
    "tech-lead": "Kde se přání střetává s tím, jak aplikace funguje, a kde to praskne.",
    "household-finance-advisor": "Jaké otázky o penězích domácnosti v návrhu chybí.",
    "visual-designer": "Hierarchie, typografie, mezery, barva a grafy; drží návrh jeden jazyk a danou sadu. Nehodnotí scénáře, ale formu.",
}

CRIT_LABEL = {
    "Scénář 6 (měsíc)": "Scénář 6: jednou za měsíc",
    "Scénář 2 (rok, kdo co nese)": "Scénář 2: rok, kdo co nese",
    "Scénář 1 (úklid po roce)": "Scénář 1: úklid po roce",
    "Scénář 4 (Anna třídí svoje)": "Scénář 4: Anna třídí svoje",
    "Díry z § 8 zavřené": "Díry ze zadání zavřené",
    "Čísla sedí na § 11": "Čísla sedí na ukázková data",
    "Čitelnost pro Annu bez výkladu": "Anna to přečte bez výkladu",
    "Mapa unese scénáře 3, 5 a Petrovy funkce": "Mapa unese pozdější scénáře",
    "Jeden člověk (F14)": "Jeden člověk (F14)",
}

SCORES = json.load(open(SRC + "/skore.json"))
TOTAL_KEY = "Celkem za tvou roli"
CRITERIA = [k for k in SCORES["avg"] if k != TOTAL_KEY]
# Sedmá role (vizuální designér) hodnotila formu ve vlastních osmi kritériích.
VISUAL = "visual-designer"
ALL_ROLES = ROLE_ORDER + [VISUAL]
VIS_CRITERIA = [k for k in SCORES["roles"][VISUAL] if k != TOTAL_KEY and not k.startswith("_")]
AVG_TOTAL = SCORES["avg_all"][TOTAL_KEY]


def esc(s):
    return html.escape(s, quote=True)


def cz(x, dec=1):
    """Číslo s desetinnou čárkou, v angličtině s tečkou."""
    s = f"{x:.{dec}f}"
    return s if en() else s.replace(".", ",")


# ---------- typografie v textových uzlech ----------

NBSP = "\u00a0"
_PREP = re.compile(r"(^|[\s(„])([vkszaiouVKSZAIOU]) ")


def _typo_text(t):
    if en():
        t = re.sub(r"\b(CZK|§|F|\d+) (?=\d)", lambda m: m.group(1) + NBSP, t)
        return re.sub(r"(\d) (?=(min|s|h|payments?|files|screens)\b)", lambda m: m.group(1) + NBSP, t)
    t = re.sub(r"(\d) (?=\d{3}\b)", lambda m: m.group(1) + NBSP, t)
    t = re.sub(r"(\d) (?=(Kč|%|min|s\b|plateb|platby|platba|souborů|obrazovek|kol))", lambda m: m.group(1) + NBSP, t)
    t = re.sub(r"(§|F) (?=\d)", lambda m: m.group(1) + NBSP, t)
    t = re.sub(r"\bmin (?=\d)", "min" + NBSP, t)
    t = _PREP.sub(lambda m: m.group(1) + m.group(2) + NBSP, t)
    t = _PREP.sub(lambda m: m.group(1) + m.group(2) + NBSP, t)
    return t


def typo(doc):
    """Nezlomitelné mezery jen v textu mezi značkami, ne v atributech ani v SVG a skriptech."""
    out = []
    skip = 0
    for part in re.split(r"(<[^>]+>)", doc):
        if part.startswith("<"):
            low = part.lower()
            if re.match(r"<(svg|script|style|pre)\b", low):
                skip += 1
            elif re.match(r"</(svg|script|style|pre)>", low):
                skip = max(0, skip - 1)
            out.append(part)
        else:
            out.append(part if skip else _typo_text(part))
    return "".join(out)


# ---------- rám stránky ----------

def pole(barvy="#17191e #40132b #ff77aa", sila=".8"):
    """Vrstevnice, které se zvolna přelévají; kreslí je head.js. barvy: podklad, záře, čára; sila: jak je čára výrazná."""
    return f'<canvas class="pole" data-pole="{barvy}" data-sila="{sila}" aria-hidden="true"></canvas>'


POLE_PAS = pole("#17191e #2e1022 #ff77aa", ".3")


LINKEDIN = "https://www.linkedin.com/in/milan-chvojka-382a9b18/"


WEB = "https://milanchvojka.github.io/three-ai-designers/"  # náhled odkazu potřebuje celé adresy


def autor():
    return f'<a href="{LINKEDIN}" target="_blank" rel="noopener">Milan Chvojka</a>'


def petr(jmeno):
    return f'<a href="https://www.linkedin.com/in/stedry/" target="_blank" rel="noopener">{jmeno}</a>'


def koren(depth):
    """Cesta ke sdíleným souborům (styl, skripty, písma, obrázky); angličtina je o složku níž."""
    return "../" * (depth + (1 if en() else 0))


# Růžový závěr: otázka, na kterou odpovídá další stránka.
DALSI = {
    "index.html": ("Jak srovnání proběhlo?", "proces.html", "Postup"),
    "proces.html": ("Jak to nakreslili?", "navrhy.html", "Návrhy"),
    "navrhy.html": ("Co na to rada?", "hodnoceni.html", "Hodnocení"),
    "hodnoceni.html": ("Který nástroj je který?", "vysledek.html", "Výsledek"),
    "vysledek.html": ("Co přesně rada napsala?", "prilohy/index.html", "Přílohy"),
}


def page(slug, title, body, depth=0, scripts=(), description=""):
    up = "../" * depth
    root = koren(depth)
    items = []
    for href, label in NAV + [("prilohy/index.html", "Přílohy")]:
        here = href == slug or (href.startswith("prilohy/") and slug.startswith("prilohy/"))
        cur = ' aria-current="page"' if here else ""
        items.append(f'<li><a href="{up}{href}"{cur}>{label}</a></li>')
    nav = "\n".join(items)

    otazka, cil, stranka = DALSI.get(slug, ("Zpátky na začátek?", "index.html", "Úvod"))
    order = [h for h, _ in NAV]
    zpet = ""
    if slug in order and order.index(slug) > 0:
        h, label = NAV[order.index(slug) - 1]
        zpet = f'\n<p class="zpet"><a href="{up}{h}">{T("Zpět: " + label, "Back: " + str(jazyky._slovnik.get(label, label)))}</a></p>'

    # Táž stránka v druhém jazyce
    if en():
        jiny, jiny_lang, jiny_text = "../" * (depth + 1) + slug, "cs", hotove("Česky")
    else:
        jiny, jiny_lang, jiny_text = up + "en/" + slug, "en", "English"
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{h}">' for l, h in ((LANG_KOD(), slug.split("/")[-1]), (jiny_lang, jiny)))

    js = "".join(f'\n<script src="{root}{x}" defer></script>' for x in ("head.js",) + tuple(scripts))
    nazev = slovo(TITLE)
    titul = title if title.startswith("\x01") else slovo(title)
    full_title = f"{titul} | {nazev}" if title != TITLE else nazev
    desc = esc(description or T("Případová studie: tři AI designéři dostali totéž zadání a sedmičlenná rada AI rolí je naslepo srovnala.",
                                "Case study: three AI designers got the same brief and a panel of seven AI roles compared them blind."))
    adresa = WEB + ("en/" if en() else "") + re.sub(r"index\.html$", "", slug)
    alt_obr = esc(T("Tři AI designéři, jedno zadání: tatáž obrazovka aplikace ve třech návrzích A, B a C",
                    "Three AI designers, one brief: the same app screen in three designs, A, B and C"))
    doc = f"""<!doctype html>
<html lang="{LANG_KOD()}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
<title>{esc(full_title)}</title>
<meta name="author" content="Milan Chvojka">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(nazev)}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{adresa}">
<meta property="og:locale" content="{T("cs_CZ", "en_US")}">
<meta property="og:image" content="{WEB}img/nahled-{LANG_KOD()}.jpg">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta property="og:image:alt" content="{alt_obr}">
<meta name="twitter:card" content="summary_large_image">
{alt}
<link rel="preload" href="{root}fonts/ibm-plex-sans-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css">{js}
</head>
<body>
<a class="skip" href="#obsah">Přeskočit na obsah</a>
<nav class="nav" aria-label="{T("Stránky studie", "Pages of the study")}">
<div class="wrap">
<a class="brand" href="{up}index.html"><span class="znak" aria-hidden="true"><i></i><i></i><i></i></span><span>{TITLE}</span></a>
<button type="button" class="menu-tlacitko" aria-expanded="false" aria-controls="menu"><span class="sr">{T("Menu", "Menu")}</span><span class="cary" aria-hidden="true"><i></i><i></i></span></button>
<div class="nav-links" id="menu">
<ol>
{nav}
</ol>
<a class="pill" data-jazyk href="{jiny}" lang="{jiny_lang}" hreflang="{jiny_lang}">{jiny_text}</a>
</div>
</div>
</nav>
<main id="obsah">
{body}
</main>
<footer class="zaver">
{pole("#ff77aa #f05a95 #ffd3e4", ".75")}
<div class="wrap">
<h2>{otazka}</h2>
<a class="btn btn-dark" href="{up}{cil}">{stranka}</a>{zpet}
<div class="paticka"><p class="mono">{T("Případová studie · prosinec 2026", "Case study · December 2026")}<span class="tecka"> · </span>{hotove(autor())}</p>
<p class="kredit">{hotove("I work on Finance Inspector with " + petr("Petr Štědrý") + ".") if en() else "Na aplikaci Finance Inspector spolupracuju s " + petr("Petrem Štědrým") + "."}</p></div>
</div>
</footer>
</body>
</html>
"""
    return typo(preloz(doc))


def LANG_KOD():
    return jazyky.LANG


def hero(nadpis, perex, dalsi="", drobek=""):
    """Tmavý úvod stránky. nadpis: řádky; druhý je růžový."""
    radky = "".join(f'<span class="r"><span>{r}</span></span>' for r in nadpis)
    drobek = f'<p class="drobek mono">{drobek}</p>\n' if drobek else ""
    perex = f'\n<p class="perex">{perex}</p>' if perex else ""
    return f"""<header class="hero">
{pole()}
<div class="wrap">
{drobek}<h1>{radky}</h1>{perex}{dalsi}
</div>
</header>
"""


# Milanova terminologie (24. 12.): "frame" místo "rám", "designér" místo "návrhář",
# i v převzatých textech rady a zadání.
_TERMS = [(r"\bRám\b", "Frame"), (r"\brám\b", "frame"), (r"\brámy\b", "framy"),
          (r"\brámů\b", "framů"), (r"\brámu\b", "framu"), (r"\brámech\b", "framech"),
          (r"\bnávrháře\b", "designéra"), (r"\bnávrhář\b", "designér"),
          (r"umělou inteligencí", "AI")]


def terms(s):
    for a, b in _TERMS:
        s = re.sub(a, b, s)
    return s


def write(rel, content):
    if not en():
        content = terms(content)
    path = os.path.join(OUT, "en" if en() else "", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


# ---------- markdown → HTML (jen to, co zprávy rady používají) ----------

def md_inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def md_to_html(text):
    lines = text.split("\n")
    out = []
    i = 0
    first_h1 = True
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre>" + esc("\n".join(buf)) + "</pre>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            lvl = len(m.group(1))
            if lvl == 1 and not first_h1:
                lvl = 2
            if lvl == 1:
                first_h1 = False
            out.append(f"<h{lvl}>{md_inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if ln.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            head = cells[0]
            body = [r for r in cells[1:] if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
            t = ['<div class="table-wrap"><table><thead><tr>']
            for j, c in enumerate(head):
                cls = ' class="num"' if j > 0 and len(head) > 2 else ""
                t.append(f"<th scope=\"col\"{cls}>{md_inline(c)}</th>")
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>")
                for j, c in enumerate(r):
                    if j == 0:
                        t.append(f'<th scope="row">{md_inline(c)}</th>')
                    else:
                        cls = ' class="num"' if re.fullmatch(r"[\d,.\s*]+", c) else ""
                        t.append(f"<td{cls}>{md_inline(c)}</td>")
                t.append("</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                i += 1
            out.append("<ul>" + "".join(f"<li>{md_inline(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            items = []
            start = int(re.match(r"^\s*(\d+)\.", ln).group(1))
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]))
                i += 1
            st = f' start="{start}"' if start != 1 else ""
            out.append(f"<ol{st}>" + "".join(f"<li>{md_inline(x)}</li>" for x in items) + "</ol>")
            continue
        out.append(f"<p>{md_inline(ln)}</p>")
        i += 1
    return "\n".join(out)


# ---------- SVG grafy ----------

LET = ["A", "B", "C"]
CLS = {"A": "a", "B": "b", "C": "c"}


def _spread(vals, scale, r):
    """Svislé posuny, aby se značky se stejnou nebo blízkou hodnotou nepřekrývaly."""
    order = sorted(range(len(vals)), key=lambda k: vals[k])
    offs = [0.0] * len(vals)
    groups = []
    for k in order:
        if groups and (vals[k] - vals[groups[-1][-1]]) * scale < 2 * r + 2:
            groups[-1].append(k)
        else:
            groups.append([k])
    for g in groups:
        n = len(g)
        for j, k in enumerate(g):
            offs[k] = (j - (n - 1) / 2) * (2 * r + 1)
    return offs


def dotplot_totals(svg_id):
    """Úvod: celkové skóre každé role (tečky) a průměr (písmeno) pro A, B, C na ose 3 až 5."""
    W, H = 640, 250
    x0, x1 = 70, 600
    lo, hi = 3.0, 5.0
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    rows = {"A": 55, "B": 125, "C": 195}
    parts = [f'<svg class="viz" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{svg_id}-t {svg_id}-d">',
             f'<title id="{svg_id}-t">{T("Celkové skóre návrhů A, B a C", "Overall scores of designs A, B and C")}</title>']
    desc = []
    for L in LET:
        idx = LET.index(L)
        vals = [SCORES["roles"][r][TOTAL_KEY][idx] for r in ALL_ROLES]
        avg = AVG_TOTAL[idx]
        hodnoty = ", ".join(cz(v) for v in vals)
        desc.append(f"{L}: " + ("mean" if en() else "průměr") + f" {cz(avg, 2)}, " + ("roles" if en() else "role") + f" {hodnoty}")
    parts.append(f'<desc id="{svg_id}-d">' + T("Stupnice 1 až 5, zobrazený výsek 3 až 5. " + "; ".join(desc) + ".", "Scale 1 to 5, shown from 3 to 5. " + "; ".join(desc) + ".") + "</desc>")
    for t in [3.0, 3.5, 4.0, 4.5, 5.0]:
        x = sx(t)
        parts.append(f'<line class="grid" x1="{x:.1f}" y1="22" x2="{x:.1f}" y2="{H-28}"/>')
        parts.append(f'<text class="muted" x="{x:.1f}" y="{H-8}" font-size="13" text-anchor="middle">{cz(t)}</text>')
    for L in LET:
        idx = LET.index(L)
        y = rows[L]
        c = CLS[L]
        vals = [SCORES["roles"][r][TOTAL_KEY][idx] for r in ALL_ROLES]
        avg = AVG_TOTAL[idx]
        parts.append(f'<line class="axis" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}"/>')
        offs = _spread(vals, (x1 - x0) / (hi - lo), 5)
        for r, v, o in zip(ALL_ROLES, vals, offs):
            parts.append(f'<circle class="f{c} dot" cx="{sx(v):.1f}" cy="{y + o - 0:.1f}" r="5"><title>{slovo(ROLE_NAME[r])}{hotove(": " + cz(v))}</title></circle>')
        ax = sx(avg)
        parts.append(f'<circle class="f{c}" cx="{ax:.1f}" cy="{y - 32}" r="15"/>')
        parts.append(f'<text class="on-mark" x="{ax:.1f}" y="{y - 26.5}" font-size="17" text-anchor="middle">{L}</text>')
        parts.append(f'<line class="s{c}" x1="{ax:.1f}" y1="{y - 17}" x2="{ax:.1f}" y2="{y + 10}" stroke-width="2"/>')
        parts.append(f'<text x="{x0 - 14}" y="{y + 5}" font-size="15" text-anchor="end" font-weight="600">{L}</text>')
        anchor = "end" if ax > x1 - 40 else "start"
        tx = ax - 22 if anchor == "end" else ax + 22
        parts.append(f'<text x="{tx:.1f}" y="{y - 27}" font-size="15" font-weight="700" text-anchor="{anchor}">{cz(avg, 2)}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def time_bars(svg_id, data):
    """data: list of (L, s1, s2) v sekundách."""
    W, H = 500, 200
    x0, x1 = 34, 400
    mx = 25 * 60
    sx = lambda s: (s / mx) * (x1 - x0)
    parts = [f'<svg class="viz" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{svg_id}-t {svg_id}-d">',
             f'<title id="{svg_id}-t">{T("Čas návrhu po krocích", "Drawing time by step")}</title>']
    def mmss(s):
        return f"{s // 60} min {s % 60} s"
    parts.append(f'<desc id="{svg_id}-d">' + T("; ".join(f"{L}: F0 a F1 {mmss(a)}, F2 až F14 {mmss(b)}, celkem {mmss(a+b)}" for L, a, b in data) + ".",
                                               "; ".join(f"{L}: F0 and F1 {mmss(a)}, F2 to F14 {mmss(b)}, total {mmss(a+b)}" for L, a, b in data) + ".") + "</desc>")
    for m in range(0, 26, 5):
        x = x0 + sx(m * 60)
        parts.append(f'<line class="grid" x1="{x:.1f}" y1="8" x2="{x:.1f}" y2="{H-26}"/>')
        parts.append(f'<text class="muted" x="{x:.1f}" y="{H-8}" font-size="13" text-anchor="middle">{m} min</text>')
    y = 20
    for L, a, b in data:
        c = CLS[L]
        w1, w2 = sx(a), sx(b)
        parts.append(f'<text x="{x0-12}" y="{y+22}" font-size="15" font-weight="600" text-anchor="end">{L}</text>')
        parts.append(f'<rect class="f{c}" x="{x0}" y="{y}" width="{w1:.1f}" height="32"><title>{T("F0 a F1", "F0 and F1")}{hotove(": " + mmss(a))}</title></rect>')
        parts.append(f'<rect class="f{c}-soft" x="{x0 + w1:.1f}" y="{y}" width="{w2:.1f}" height="32"><title>{T("F2 až F14", "F2 to F14")}{hotove(": " + mmss(b))}</title></rect>')
        parts.append(f'<rect class="s{c}" fill="none" x="{x0 + w1:.1f}" y="{y+.5}" width="{w2:.1f}" height="31" stroke-width="1"/>')
        parts.append(f'<text x="{x0 + w1 + w2 + 10:.1f}" y="{y+21}" font-size="14" font-weight="700">{mmss(a+b)}</text>')
        y += 52
    parts.append("</svg>")
    return "\n".join(parts)


def criteria_plot(svg_id):
    """Hodnocení: průměr po kritériích, písmena A, B, C na ose 2 až 5, slabě tečky jednotlivých rolí."""
    W = 760
    lab_w = 250
    x0, x1 = lab_w + 20, W - 30
    lo, hi = 2.0, 5.0
    row_h = 54
    top = 18
    H = top + row_h * len(CRITERIA) + 36
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    parts = [f'<svg class="viz" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{svg_id}-t {svg_id}-d">',
             f'<title id="{svg_id}-t">{T("Průměrné skóre po kritériích", "Average scores by criterion")}</title>']
    d = []
    for k in CRITERIA:
        a = SCORES["avg"][k]
        d.append(f"{jazyky._slovnik.get(CRIT_LABEL[k], CRIT_LABEL[k]) if en() else CRIT_LABEL[k]}: A {cz(a[0])}, B {cz(a[1])}, C {cz(a[2])}")
    parts.append(f'<desc id="{svg_id}-d">' + T("Stupnice 1 až 5, zobrazený výsek 2 až 5. " + "; ".join(d) + ".", "Scale 1 to 5, shown from 2 to 5. " + "; ".join(d) + ".") + "</desc>")
    for t in [2, 3, 4, 5]:
        x = sx(t)
        parts.append(f'<line class="grid" x1="{x:.1f}" y1="{top-6}" x2="{x:.1f}" y2="{H-30}"/>')
        parts.append(f'<text class="muted" x="{x:.1f}" y="{H-10}" font-size="13" text-anchor="middle">{t}</text>')
    r = 11
    scale = (x1 - x0) / (hi - lo)
    for n, k in enumerate(CRITERIA):
        y = top + n * row_h + row_h / 2
        parts.append(f'<text x="0" y="{y+5:.1f}" font-size="14.5">{esc(CRIT_LABEL[k])}</text>')
        parts.append(f'<line class="axis" x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}"/>')
        avg = SCORES["avg"][k]
        offs = _spread(avg, scale, r)
        for j, L in enumerate(LET):
            c = CLS[L]
            x = sx(avg[j])
            yy = y + offs[j]
            parts.append(f'<g><title>{L}: {cz(avg[j], 2)}</title><circle class="f{c}" cx="{x:.1f}" cy="{yy:.1f}" r="{r}"/>'
                         f'<text class="on-mark" x="{x:.1f}" y="{yy+4.5:.1f}" font-size="13" text-anchor="middle">{L}</text></g>')
    parts.append("</svg>")
    return "\n".join(parts)
