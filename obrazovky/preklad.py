"""Ze slovniku slovnik.json a vypsaných textů (texty-A/C.json, /tmp/claude-501/anglicky/B/texty) udělá preklad-A/B/C.json.
Vypíše, co ve slovníku chybí. Částky, jména a kódy projdou beze změny; data typu „12. 11.“ se převedou sama.
Použití: python3 preklad.py [jen obrazovky, např. F1]"""
import glob, json, os, re, sys
ZDE = os.path.dirname(os.path.abspath(__file__))
B_TEXTY = "/tmp/claude-501/anglicky/B/texty"
jen = sys.argv[1] if len(sys.argv) > 1 else None
slovnik = json.load(open(os.path.join(ZDE, "slovnik.json"), encoding="utf-8"))
MES = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
BEZE_ZMENY = set("""Kč Ben Anna Fio KB mBank Moneta Air Bank XTB Alza Bena FINANCE INSPECTOR Finance Inspector Nov Dec Jan Feb Mar Apr May Jun Jul Aug Sep Oct
Autoservis Novák""".split())

def cisty(s): return re.sub(r"\s+", " ", s.replace("\u00a0", " ").replace("\u202f", " ")).strip()
def data(s):
    s = re.sub(r"\b(\d{1,2})\.–(\d{1,2}\. ?\d{1,2}\.)", r"\1–\2", s)
    s = re.sub(r"\b(\d{1,2})\. ?(\d{1,2})\. ?(\d{4})\b", lambda m: f"{m[1]} {MES[int(m[2])-1]} {m[3]}", s)
    return re.sub(r"\b(\d{1,2})\. ?(\d{1,2})\.(?!\d)", lambda m: f"{m[1]} {MES[int(m[2])-1]}", s)
def pevne(s):
    s = re.sub(r"(?<=\d) (?=\d{3}\b)", "\u00a0", s)
    return s.replace(" Kč", "\u00a0CZK").replace("Kč", "CZK")  # v anglické verzi se měna píše CZK
def preloz(L, t):
    k = cisty(t)
    if k in slovnik.get(L, {}): return slovnik[L][k]
    if k in slovnik["spolecne"]: return slovnik["spolecne"][k]
    d = re.sub(r"(\d) %", r"\1%", data(k))
    if set(re.findall(r"[^\W\d_]+", d)) <= BEZE_ZMENY: return d
    if re.fullmatch(r"F\d+", d): return d
    return None

pouzite = set()
for L in "ABC":
    if L == "B":
        obr = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(B_TEXTY + "/*.json"))]
    else:
        obr = list(json.load(open(os.path.join(ZDE, f"texty-{L}.json"), encoding="utf-8")).values())
    mapa, chybi = {}, {}
    for o in obr:
        cislo = "F" + str(int(re.match(r"F(\d+)", o["name"])[1]))
        for t in o["texts"]:
            k = cisty(t); v = preloz(L, t); pouzite.add(k)
            if v is None:
                if jen in (None, cislo): chybi.setdefault(k, cislo)
            else: mapa[k] = pevne(v)
            if f"{cislo}|{k}" in slovnik[L]: mapa[f"{cislo}|{k}"] = slovnik[L][f"{cislo}|{k}"]
    json.dump(mapa, open(os.path.join(ZDE, f"preklad-{L}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"== {L}: přeloženo {len(mapa)}, chybí {len(chybi)}")
    for k, f in chybi.items(): print(f"{f}\t{k}")
