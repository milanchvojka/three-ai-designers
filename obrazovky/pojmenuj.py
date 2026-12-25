import json,re,glob,os,shutil
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",""); Z=R
vse=[]
for L in "ABC":
    cil=f"/tmp/claude-501/anglicky/hotovo/{L}"; os.makedirs(cil,exist_ok=True)
    src=sorted(os.path.basename(f) for f in glob.glob(Z+f"docs/img/{L}/*.png"))
    if L=="B":
        for f in src: shutil.copy(f"/tmp/claude-501/anglicky/B/en/{f}",f"{cil}/{f}")
    else:
        n={}
        for i,o in json.load(open(Z+f"obrazovky/texty-{L}.json",encoding="utf-8")).items():
            c="%02d"%int(re.match(r"F(\d+)",o["name"])[1]); n.setdefault(c,[]).append(i)
        # F13 v návrhu A: pořadí originálů je u Anny, předat, zpět, stejné jako v souboru
        for f in src:
            c,p=re.match(r"F(\d+)-(\d+)",f).groups(); shutil.copy(f"/tmp/claude-501/anglicky/{L}/{n[c][int(p)-1]}.png",f"{cil}/{f}")
        assert sum(map(len,n.values()))==len(src)
    for f in src:
        a=Image.open(f"{cil}/{f}"); b=Image.open(Z+f"docs/img/{L}/{f}")
        if a.size!=b.size: print("velikost",L,f,a.size,b.size)
        vse.append((L,f))
os.makedirs("/tmp/claude-501/listy",exist_ok=True)
for L in "ABC":
    fs=[f for l,f in vse if l==L]
    for i in range(0,len(fs),4):
        s=Image.new("RGB",(1930,1215),"#888")
        for j,f in enumerate(fs[i:i+4]): s.paste(Image.open(f"/tmp/claude-501/anglicky/hotovo/{L}/{f}").convert("RGB").resize((960,600),Image.LANCZOS),((j%2)*970,(j//2)*612))
        s.save(f"/tmp/claude-501/listy/{L}{i//4}.png")
print(len(vse))
