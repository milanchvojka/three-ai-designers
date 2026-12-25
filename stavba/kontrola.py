"""Kontrola hotového webu: párování značek, odkazy a kotvy, stejné stránky v obou jazycích, zbytky češtiny v angličtině,
skutečná jména a cesty z disku. Spouští se po build.py."""
import os, re, sys
from html.parser import HTMLParser

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
VOID = {"meta", "link", "img", "br", "hr", "input"}
chyby = []
# Slova, která na web nesmí (skutečná jména): po jednom na řádek v souboru, který není v gitu.
SOUKROME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "soukroma-slova.txt")
slova = [re.escape(x.strip()) for x in open(SOUKROME, encoding="utf-8") if x.strip()] if os.path.exists(SOUKROME) else []
ZAKAZANE = re.compile("|".join(slova + ["/Users/", "/tmp/", "[\x01-\x03]"]))
if not slova:
    print("pozor: chybí stavba/soukroma-slova.txt, skutečná jména se nekontrolují")


class P(HTMLParser):
    def __init__(self, rel):
        super().__init__()
        self.rel, self.stack, self.ids, self.refs, self.text = rel, [], set(), [], []
        self.og = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID:
            self.stack.append(tag)
        if a.get("property", "").startswith("og:"):
            self.og[a["property"]] = a.get("content", "")
        if "id" in a:
            if a["id"] in self.ids:
                chyby.append(f"{self.rel}: dvakrát id {a['id']}")
            self.ids.add(a["id"])
        self.refs += [a[k] for k in ("href", "src") if k in a]
        self.text += [a[k] for k in ("alt", "aria-label", "data-caption", "content") if a.get(k)]

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            chyby.append(f"{self.rel}:{self.getpos()[0]}: nepárová značka </{tag}>")

    def handle_data(self, d):
        self.text.append(d)


pages = {}
for d, _, files in os.walk(OUT):
    for f in files:
        if f.endswith(".html"):
            rel = os.path.relpath(os.path.join(d, f), OUT)
            p = P(rel)
            src = open(os.path.join(d, f), encoding="utf-8").read()
            p.feed(src)
            if p.stack:
                chyby.append(f"{rel}: neuzavřeno {p.stack}")
            if ZAKAZANE.search(src):
                chyby.append(f"{rel}: skutečné jméno, cesta z disku nebo zbytek po stavbě")
            pages[rel] = p

for rel, p in pages.items():
    for ref in p.refs:
        if ref in ("https://www.linkedin.com/in/milan-chvojka-382a9b18/", "https://www.linkedin.com/in/stedry/"):
            continue  # Milan a Petr v patičce, jediné povolené odkazy ven
        if re.match(r"[a-z]+:", ref):
            chyby.append(f"{rel}: odkaz ven {ref}")
            continue
        path, _, anchor = ref.partition("#")
        cil = os.path.normpath(os.path.join(os.path.dirname(rel), path)) if path else rel
        if not os.path.exists(os.path.join(OUT, cil)):
            chyby.append(f"{rel}: chybí {ref}")
        elif anchor and anchor not in pages[cil].ids:
            chyby.append(f"{rel}: chybí kotva {ref}")

# Náhled odkazu na sítích: adresa stránky a obrázek v jejím jazyce, který v docs/ opravdu je.
WEB = "https://milanchvojka.github.io/three-ai-designers/"
for rel, p in pages.items():
    obrazek = f"img/nahled-{'en' if rel.startswith('en' + os.sep) else 'cs'}.jpg"
    if p.og.get("og:url") != WEB + re.sub(r"index\.html$", "", rel):
        chyby.append(f"{rel}: náhled odkazu vede na {p.og.get('og:url')}")
    if p.og.get("og:image") != WEB + obrazek or not os.path.exists(os.path.join(OUT, obrazek)):
        chyby.append(f"{rel}: náhled odkazu nemá obrázek {obrazek}")
    if not p.og.get("og:title") or not p.og.get("og:description"):
        chyby.append(f"{rel}: náhled odkazu nemá titulek nebo popis")

cs = {r for r in pages if not r.startswith("en" + os.sep)}
en = {os.path.relpath(r, "en") for r in pages if r.startswith("en" + os.sep)}
chyby += [f"jen v jednom jazyce: {r}" for r in cs ^ en]
for r in cs & en:
    if pages[r].ids != pages[os.path.join("en", r)].ids:
        chyby.append(f"{r}: jazyky mají jiné kotvy")

# Česká písmena v angličtině smějí být jen ve vlastních jménech a v přepínači jazyka.
JMENA = re.compile(r"Česky|Kč|Hopsárium|Kavárna Místo|Česká spořitelna|Rohlík|ZUŠ|Novák|Petr Štědrý")
for r in en:
    for s in pages[os.path.join("en", r)].text:
        if re.search(r"[ěščřžýáíéůúťďňĚŠČŘŽÝÁÍÉŮÚ]", JMENA.sub("", s)):
            chyby.append(f"en/{r}: čeština: {s.strip()[:110]}")

print("\n".join(chyby[:60]) or f"v pořádku: {len(cs)} + {len(en)} stránek")
sys.exit(1 if chyby else 0)
