"""Dvě jazykové verze z jednoho zdroje.

Zdrojem je čeština v build.py, frames.py a common.py. Anglická verze vznikne z hotového českého HTML: každý úsek textu
(nadpis, odstavec, položka, buňka) se vyhledá v preklad-en.json, kde je klíčem český text i se značkami uvnitř věty.
Když překlad chybí, stavba skončí chybou a vypíše, co přeložit, takže se jazyky nemůžou potichu rozejít.

  slovo(cs)  text z dat (frames, role), který se skládá do delšího textu nebo atributu
  T(cs, en)  krátký text se zapsaným překladem, hlavně tam, kde se skládá z proměnných
  hotove(h)  HTML, které už je v cílovém jazyce (zprávy rady)
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SLOVNIK = os.path.join(HERE, "preklad-en.json")
LANG = "cs"
_slovnik = json.load(open(SLOVNIK, encoding="utf-8")) if os.path.exists(SLOVNIK) else {}
chybi = []       # české úseky bez překladu, v pořadí výskytu
pouzite = set()


def nastav(lang):
    global LANG
    LANG = lang


def en():
    return LANG == "en"


def _najdi(cs):
    if cs in _slovnik:
        pouzite.add(cs)
        return _slovnik[cs]
    if cs not in chybi:
        chybi.append(cs)
    return cs


def hotove(s):
    return f"\x01{s}\x02" if en() else s


def slovo(cs):
    return hotove(_najdi(cs)) if en() else cs


def T(cs, english):
    return hotove(english) if en() else cs


# Značky, které patří dovnitř věty; všechno ostatní úseky odděluje.
_VETA = re.compile(r"</?(?:a|strong|em|i|code)\b[^>]*>")
_ZNACKA = re.compile(r'(<span class="L L-[ABC]"[^>]*>[ABC]</span>|<[^>]+>)')
_PISMENO = re.compile(r"[^\W\d_]")
_BEZ_PREKLADU = re.compile(r"(?:\d+ min(?: \d+ s)?|[ABC](?:: [\d.]+)?|[FS]\d+)$")


def _usek(parts):
    s = "".join(parts)
    text = re.sub(r"<[^>]+>|\x03\d+\x03|&[a-z]+;", "", s).strip()
    if not _PISMENO.search(text) or _BEZ_PREKLADU.match(text):
        return re.sub(r"(\d),(\d)", r"\1.\2", s) if "<" not in s else s
    # Když značka obaluje celý úsek (odkaz v menu, tučná buňka), překládá se jen její vnitřek.
    m = re.match(r"(\s*<(a|strong|em|i)\b[^>]*>)((?:(?!</?\2\b).)*)(</\2>\s*)$", s, re.S)
    if m:
        return m.group(1) + _usek([m.group(3)]) + m.group(4)
    m = re.match(r"(\s*)(.*?)(\s*)$", s, re.S)
    return m.group(1) + _najdi(re.sub(r"\s+", " ", m.group(2))) + m.group(3)


def preloz(doc):
    """Přeloží český HTML dokument do angličtiny (v češtině ho vrátí beze změny)."""
    if not en():
        return doc
    sklad = []

    def schovej(m):
        sklad.append(m.group(1))
        return f"\x03{len(sklad) - 1}\x03"

    doc = re.sub(r"\x01(.*?)\x02", schovej, doc, flags=re.S)
    out, run, skip = [], [], False
    for part in _ZNACKA.split(doc):
        if part.startswith("<") and not part.startswith('<span class="L ') and not _VETA.match(part):
            out.append(_usek(run))
            run = []
            out.append(part)
            if re.match(r"<(script|style)\b", part):
                skip = True
            elif re.match(r"</(script|style)>", part):
                skip = False
        elif skip:
            out.append(part)
        else:
            run.append(part)
    out.append(_usek(run))
    return re.sub(r"\x03(\d+)\x03", lambda m: sklad[int(m.group(1))], "".join(out))
