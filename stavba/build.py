import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import json
import jazyky
from common import *

HERE = os.path.dirname(os.path.abspath(__file__))
from frames import FRAMES

IMG_W, IMG_H = 1280, 800
TIMES = [("A", 3 * 60 + 18, 14 * 60 + 4), ("B", 7 * 60 + 45, 15 * 60 + 35), ("C", 6 * 60 + 5, 13 * 60 + 44)]


def shot(letter, fname, caption, alt, eager=False, depth=0):
    """Obrazovka v okně s lištou jako na webu Backfill; písmeno návrhu je v liště."""
    src = f"{koren(depth)}img/{'en/' if en() else ''}{letter}/{fname}"
    return (f'<a class="okno" href="{src}" data-lb data-caption="{esc(caption)}">'
            f'<span class="okno-lista" aria-hidden="true"><i></i><i></i><i></i><span class="L L-{letter}">{letter}</span></span>'
            f'<img src="{src}" alt="{esc(alt)}" width="{IMG_W}" height="{IMG_H}" loading="{"eager" if eager else "lazy"}" decoding="async"></a>')


# =====================================================================
# index.html
# =====================================================================

def build_index():
    avg = AVG_TOTAL
    trip = []
    for L, f in [("A", "F01-1-mesic-jak-na-tom-jsme.png"), ("B", "F01-1-listopad-2026.png"), ("C", "F01-1-mesic-jak-na-tom-jsme.png")]:
        trip.append(f"""<figure>
{shot(L, f, T(f"Návrh {L}, F1: měsíc listopad 2026", f"Design {L}, F1: the month of November 2026"),
      T(f"Návrh {L}: obrazovka Měsíc za listopad 2026, přišlo, odešlo a zbylo", f"Design {L}: the Month screen for November 2026 with money in, money out and what was left"), eager=True)}
<figcaption>{T(f"Návrh {L}, obrazovka F1: měsíc listopad", f"Design {L}, screen F1: the month of November")}</figcaption>
</figure>""")
    snimky = f"""
<a class="btn btn-pink" href="navrhy.html">Projít návrhy</a>
<div class="triptych">
{''.join(trip)}
</div>
<div class="triptych-popis">
<h2>Tatáž obrazovka třikrát</h2>
<p>Na všech třech je listopad jedné vymyšlené domácnosti: kolik přišlo, kolik odešlo, kolik zbylo a kam se to uložilo. Stejná čísla, stejné komponenty, jiná struktura. Kliknutím obrázek zvětšíte.</p>
{T("", '<p class="small" style="grid-column:2;margin:0">The designers drew in Czech and the panel judged the Czech originals. For this version only the words on the screens were translated; numbers and layout stayed the same. CZK means Czech crowns.</p>')}
</div>"""
    body = hero(["Tři AI designéři,", "jedno zadání"], "Tři AI designéři dostali totéž zadání, stejná data a stejnou sadu komponent. Každý nakreslil obrazovky verze 1 desktopové aplikace Finance Inspector. Sedm AI rolí je pak srovnalo naslepo, bez znalosti, kdo co nakreslil.", snimky) + f"""
<section class="band" aria-labelledby="h-otazka">
<div class="wrap">
<div class="prose">
<h2 id="h-otazka">Proč tahle studie vznikla</h2>
<p>Finance Inspector je aplikace pro macOS a Windows, která čte výpisy stažené z bank a ukazuje domácnosti, kolik peněz má, kam jdou a kdo co platí. Běží jen na počítači a nic neposílá na internet. Původní základ aplikace napsal Petr. Milan, designér a autor této studie, ji rozšiřuje o nové funkce. Při tom rozšiřování připravil tuhle studii, protože ho zajímaly dvě věci:</p>
</div>
<ul class="umi-row">
<li><strong>Který způsob návrhu dopadne nejlépe a proč</strong> Tři nástroje dostaly totéž zadání, stejná data a stejnou výchozí sadu komponent: Design OS, pen.dev ve vlastní aplikaci a pen.dev řízený z Claude Code. Liší se výsledek? A pokud ano, v čem: ve vzhledu, v rychlosti, nebo v tom, jak věrně designér přečte zadání?</li>
<li><strong>Jestli záleží na tom, odkud se pen.dev ovládá</strong> Hypotéza: pen.dev použitý přímo ve své aplikaci a pen.dev řízený z Claude Code přes MCP dají jiný výsledek, protože každý z nich jinak používá pomocné nástroje a instrukce, které pen.dev nabízí.</li>
</ul>
<div class="prose">
<p>Který nástroj je za kterým písmenem, prozradí až stránka <a href="vysledek.html">Výsledek</a>.</p>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-kriteria">
<div class="wrap">
<div class="prose">
<h2 id="h-kriteria">Podle čeho jsme hodnotili</h2>
<p class="lead">Rychlost byla jen jedno z kritérií. Hlavní váhu měla kvalita návrhu, kterou posoudila rada naslepo.</p>
</div>
<ul class="umi-row kriteria">
<li><strong>Kvalita podle rady</strong> Rada AI rolí s různými úhly pohledu (uživatelský výzkum, metodika návrhu, partnerka, produkt, technika, rodinné finance, vizuální design) dala každému návrhu skóre 1 až 5. Hodnotila, jestli návrh unese čtyři hlavní scénáře krok po kroku, jestli zavřel díry dnešní aplikace, jestli čísla sedí na ukázková data, jestli obrazovky přečte člověk bez výkladu, jestli mapa aplikace unese funkce, které přijdou později, a jestli aplikace dává smysl i domácnosti s jedním člověkem. Vizuální designér hodnotil hierarchii, typografii, mezery, barvu, grafy, konzistenci a držení výchozí sady.</li>
<li><strong>Rychlost</strong> Čas obou kroků kreslení a počet kol, tedy kolikrát musel člověk do práce vstoupit.</li>
<li><strong>Spolehlivost</strong> Jestli designér pravdivě hlásil, co udělal: jestli si nevymýšlel čísla, která zadání nedalo, a jestli jeho vlastní kontrola našla chyby, které v návrhu byly.</li>
</ul>
<div>
</div>
</div>
</section>

<section class="band dark" aria-labelledby="h-vysledek">
{POLE_PAS}
<div class="wrap">
<h2 id="h-vysledek" class="prose">Výsledek na první pohled</h2>
<p class="verdict-line">Vyhrál návrh <span class="L L-A">A</span>. Vybralo ho všech sedm rolí, každá sama za sebe.</p>
<div class="glance">
<figure class="chart">
<h3>Celkové skóre, stupnice 1 až 5</h3>
{dotplot_totals("tot")}
<figcaption>Písmeno je průměr sedmi rolí, malé tečky jsou celkové skóre jednotlivých rolí. Osa začíná na 3, protože žádná role nedala méně.</figcaption>
</figure>
<figure class="chart">
<h3>Jak dlouho kreslili</h3>
{time_bars("time", TIMES)}
<figcaption>Plná část je první krok (mapa aplikace a první obrazovka), světlá druhý krok (dalších třináct framů). Každý návrh měl dvě kola, tedy dvě zprávy od člověka.</figcaption>
</figure>
</div>
<div class="prose">
<h3>Proč vyhrál A</h3>
<p>A jako jediný nakreslil každou obrazovku přesně v situaci, kterou zadání popsalo. B a C si některé situace zjednodušily. Nejvíc je to vidět na úklidu po roce (obrazovka F9): po roce bez třídění se načte rok výpisů a stovky plateb čekají na kategorii. B a C místo toho nakreslily běžné měsíční načtení s několika platbami, takže nejtěžší chvíle aplikace zůstala nenavržená.</p>
</div>
</div>
</section>

<section class="band" aria-labelledby="h-toc">
<div class="wrap">
<h2 id="h-toc" class="prose">Jak studii číst</h2>
<ol class="toc">
<li><a href="proces.html"><span class="t">Postup</span><span class="d">Odkud zadání přišlo, stejná výchozí sada, pravidla férovosti a sedm rolí rady.</span></a></li>
<li><a href="navrhy.html"><span class="t">Návrhy</span><span class="d">Všech patnáct framů F0 až F14 ve třech sloupcích A, B a C, s popisem každé obrazovky.</span></a></li>
<li><a href="hodnoceni.html"><span class="t">Hodnocení</span><span class="d">Skóre po rolích a kritériích, verdikty, shody napříč rolemi a co přenést do vítěze.</span></a></li>
<li><a href="vysledek.html"><span class="t">Výsledek</span><span class="d">Který návrh je který nástroj, časy, výhrady k platnosti a poučení pro práci s AI designéry.</span></a></li>
<li><a href="prilohy/index.html"><span class="t">Přílohy</span><span class="d">Plné zprávy sedmi rolí a úkol, který rada dostala.</span></a></li>
</ol>
</div>
</section>
"""
    write("index.html", page("index.html", TITLE, body, scripts=["lightbox.js"]))


# =====================================================================
# proces.html
# =====================================================================

def build_proces():
    roles = "".join(f'<div><h3>{ROLE_NAME[r]}</h3><p>{ROLE_LENS[r]}</p></div>' for r in ALL_ROLES)
    frames_rows = "".join(
        f'<tr><th scope="row" class="code">{f["id"]}</th><td>{esc(f["name"])}</td></tr>' for f in FRAMES)
    body = hero(["Postup"], "Srovnání mělo smysl, jen když všichni tři designéři začínali ze stejného místa a hodnotilo se stejně. Tahle stránka popisuje, jak vzniklo zadání, co designéři dostali a jaká pravidla platila.") + f"""

<section class="band" aria-labelledby="h-gdd">
<div class="wrap">
<div class="prose">
<h2 id="h-gdd">Od scénářů ke srovnání</h2>
<p>Projekt jde podle metody Goal-Directed Design (Kim Goodwinová, <i>Designing for the Digital Age</i>). Obrazovky v ní nejsou začátek, ale až pátý krok. Před nimi stojí lidé, jejich cíle a situace.</p>
</div>
<ol class="ikroky">
<li><strong>Scénáře</strong>Příběhy o tom, kdo aplikaci používá, v jaké situaci a co chce. Bez obrazovek. Pod každým tabulka: věta ze scénáře, co je potřeba vědět, co je potřeba umět, jaká platí omezení.</li>
<li><strong>Informační model</strong>Věci, se kterými lidé v aplikaci pracují (člověk, účet, výpis, platba, převod, kategorie, období…), a co s nimi dělají.</li>
<li><strong>Průchod</strong>Dnešní aplikace prošla scénáři krok po kroku. Vyšlo z toho, co funguje a má zůstat, a sedm děr, které musí nový návrh zavřít.</li>
<li><strong>Zadání</strong>Jeden dokument pro všechny tři designéry: cíle, scénáře, pravidla čísel, ukázková data a seznam framů.</li>
<li><strong>Design</strong>Tři návrhy souběžně a nezávisle.</li>
<li><strong>Srovnání</strong>Sedm rolí naslepo, každá sama za sebe. Rozhoduje designér.</li>
</ol>
</div>
</section>

<section class="band paper" aria-labelledby="h-proc">
<div class="wrap">
<div class="prose">
<h2 id="h-proc">Proč nové zadání</h2>
<p>Předchozí zadání z poloviny prosince dopadlo špatně: postavená aplikace se od prototypu lišila skoro na každé obrazovce a zůstala těžko čitelná. Nové zadání odstraňuje pět příčin.</p>
<ol class="ikroky">
<li><strong>Seznam oprav místo cílů</strong> Kreslilo se podle dnešního menu, takže struktura zůstala a zlepšovaly se detaily. Teď zadání začíná cíli a scénáři a menu je na návrhu.</li>
<li><strong>Chyběli lidé a důvod</strong> Žádné persony ani scénáře, jen stovky pravidel s kódy. Teď má každý požadavek příběh.</li>
<li><strong>Chybělo měřítko hotového návrhu</strong> Teď se každý návrh prochází scénáři stejnou kontrolou.</li>
<li><strong>Všechno najednou</strong> Každý stav světle i tmavě ve dvou velikostech, kolo oprav trvalo 20 až 36 minut a na strukturu nezbyla pozornost. Teď se kreslí jen hlavní stav ve světlém vzhledu.</li>
<li><strong>Prototyp, zadání a kód se rozešly</strong> Teď zadání říká, co je pevné a co je na návrhu, a ukázková data jsou pro všechny stejná.</li>
</ol>
</div>
</div>
</section>

<section class="band" aria-labelledby="h-app">
<div class="wrap">
<div class="prose">
<h2 id="h-app">Co aplikace je</h2>
<p>Finance Inspector čte výpisy z bank (Česká spořitelna, Fio, Air Bank, Moneta, KB, mBank), pozná převody mezi vlastními účty, zařadí platby do kategorií pravidly a učením podle příjemce a ukazuje, kolik peněz domácnost má, kam jdou a kdo co platí. Pravda jsou výpisy, lidé nad nimi jen rozhodují. Platby nikdo nepíše ručně.</p>
<p>Podle čeho se pozná, že aplikace pomohla:</p>
<ol type="a">
<li>domácnost má dohodu o tom, kdo co platí, nebo vědomé rozhodnutí žádnou nemít;</li>
<li>úklid po delší pauze zabere nejvýš tři hodiny;</li>
<li>partnerka, která finance dnes neřeší, přečte hlavní čísla bez výkladu.</li>
</ol>
<p>Třetí měřítko je pro návrh nejdůležitější. Rozhoduje o něm každá obrazovka.</p>
</div>
</div>
</section>

<section class="band dark" aria-labelledby="h-lide">
{POLE_PAS}
<div class="wrap">
<div class="prose">
<h2 id="h-lide">Lidé a čtyři scénáře</h2>
<p>Scénáře popisují skutečnou domácnost. Na obrazovkách vystupuje vymyšlená domácnost Ben a Anna se dvěma dcerami a s vymyšlenými čísly. Ben stahuje výpisy, uklízí kategorie a rozhoduje, je plátce DPH a spoří, pracuje na Macu. Anna pracuje na Windows, výpisy stáhne, když ji Ben požádá, finance dnes neřeší a trochu se bojí, co uvidí. Je první testerka: když něčemu nerozumí bez výkladu, návrh selhal. Aplikace musí dávat smysl i člověku, který ji používá sám.</p>
</div>
<div class="umi-row dva">
<div><h3>Scénář 6: jednou za měsíc</h3><p>Ben a Anna stáhnou výpisy a dotřídí, co přibylo. Pak se podívají, kolik přišlo, odešlo a zbylo proti obvyklému měsíci. Když je něco jinak, rozloží rozdíl až na platby a špatně zařazenou platbu opraví na místě. Nejčastější použití.</p></div>
<div><h3>Scénář 2: jak to doopravdy je</h3><p>Poprvé spolu nad celým rokem: kolik přijali, utratili a kolik zbylo a kam se to uložilo. Kdo co nesl ze svého, i s penězi, které si posílají. Převod, který nebyl na domácnost, třeba dárek, jednou označí. Na konci chtějí vědět: platíme zhruba půl na půl?</p></div>
<div><h3>Scénář 1: úklid po roce</h3><p>Ben se k penězům vrací po roce. Chce hned vědět, jestli se všechno načetlo a kolik práce ho čeká. Nechce chodit platbu po platbě, takže přesouvá celé skupiny najednou, a předtím chce vidět, kolik plateb to zasáhne.</p></div>
<div><h3>Scénář 4: Anna třídí svoje</h3><p>Anna a Ben spolu u jednoho počítače dotřiďují Anniny platby. Když spolu netřídí, Anna si data vezme k sobě na Windows, třeba přes flashku, bez internetu. Dokud jsou u ní, Ben jen čte.</p></div>
</div>
<p class="prose">Scénáře 3 (investice) a 5 (předplatná) přijdou později. Nekreslily se, ale mapa aplikace jim musí nechat místo. Stejně tak třem funkcím, které si do aplikace přidal její autor Petr a které scénáře nepokrývají: seznamy plateb k proplacení, sada kategorií George a souhrn pro partnera. Zadání jim říká „Petrovy funkce“.</p>
</div>
</section>

<section class="band" aria-labelledby="h-cisla">
<div class="wrap">
<div class="cols">
<div>
<h2 id="h-cisla">Pravidla čísel</h2>
<p>Návrh rozhoduje, jak čísla ukázat, ne jak se počítají. Zbylo je vždy příjem minus výdaje, rozložené na uloženo, změnu na běžných účtech a nevysvětlený zbytek. „Nesl ze svého“ je zaplatil + poslal druhému − dostal od druhého.</p>
<ul>
<li>Každé číslo jde rozložit až na platby a části se sečtou do celku.</li>
<li>Když chybí výpisy, číslo se neukáže jako číslo. Řekne se slovy, co chybí a jak to napravit. Podíl lidí se neukazuje vůbec.</li>
<li>Záporný podíl nebo podíl nad 100 % nikdy jako číslo, vždy slovy.</li>
<li>Fakta bez hodnocení: „Ben nese 63 % a má 67 % příjmů“, nikdy „Anna platí méně“.</li>
<li>Převody mezi lidmi nejsou útrata ani příjem.</li>
<li>Roční platba stojí v měsíci, kdy odešla. Nerozpočítává se.</li>
</ul>
</div>
<div>
<h2 id="h-diry">Sedm děr</h2>
<p>Průchod dnešní aplikace scénáři našel sedm míst, kde scénář zastaví. Návrh je musel zavřít.</p>
<ol>
<li>Měsíc bez výpisů jednoho člověka vypadá jako úplný.</li>
<li>„Kdo co nesl ze svého“ neexistuje a nejde označit převod, který nebyl na domácnost.</li>
<li>Zbylo se nerozkládá a platby do investic stojí mezi výdaji.</li>
<li>Chybí DPH v příjmu, srovnání lidí bez DPH a daně podle příjemce.</li>
<li>Kategorie nemají oblast (bydlení, děti…) ani pro koho.</li>
<li>Neexistuje hromadný přesun skupiny plateb.</li>
<li>Neexistuje předání dat druhému člověku.</li>
</ol>
</div>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-sada">
<div class="wrap">
<div class="prose">
<h2 id="h-sada">Stejná výchozí sada pro všechny</h2>
<p>Kdyby každý designér začínal z jiných barev a komponent, rada by srovnávala vkus. Proto se před kreslením postavila ve všech nástrojích táž výchozí sada a vzhled se zamkl: návrh mění strukturu a obsah, ne značku.</p>
<p><strong>Zdrojem pravdy byl kód aplikace</strong>, ne žádný z nástrojů, protože podle něj se pak staví. Sada obsahovala:</p>
<ul>
<li>barvy a další tokeny pro světlý i tmavý vzhled, barvy osob a grafů, písmo Figtree, zaoblení a mezery;</li>
<li>základní komponenty shadcn ve stejném presetu jako aplikace (tlačítka, pole, tabulky, menu, dialogy, boční panel…) a odznak z knihovny ReUI;</li>
<li>složené prvky aplikace: kostru okna s menu, hlavičku stránky s volbou osoby a období, velké číslo se srovnáním s obvyklým, řádek s pruhem, pruh pokrytí výpisy, řádek platby, upozornění, potvrzení s Vrátit.</li>
</ul>
<p><strong>Kontrola shody:</strong> sady všech nástrojů se vykreslily na jeden list, každý prvek světle i tmavě, vedle snímků skutečné aplikace. Rozdíly se opravily podle kódu a kreslit se začalo až po schválení. Čas na stavbu sady se do srovnání rychlosti nepočítal.</p>
<p>Nové prvky, které scénáře potřebují (třeba rozklad „nesl ze svého“ nebo stav „data jsou u Anny“), skládal každý návrh ze sady. Nové základní komponenty nevymýšlel.</p>
</div>
</div>
</section>

<section class="band" aria-labelledby="h-ramy">
<div class="wrap">
<div class="cols">
<div class="prose">
<h2 id="h-ramy">Co se kreslilo</h2>
<p>Patnáct framů, F0 až F14. Každý má v zadání otázku scénáře, kterou zodpoví, a díru, kterou zavře. Jen hlavní stav, světlý vzhled, okno 1280 × 800. U každého framu krátký popis a na konci seznam otázek a rozhodnutí návrhu.</p>
<p>Kde zadání něco neříkalo, měl designér rozhodnout rozumně a zapsat to do otázek, ne vymýšlet pravidlo potichu. Čísla jen z ukázkových dat. Když chybělo, měl ho odvodit a přiznat.</p>
<p>Co přesně který frame musí ukázat, je na stránce <a href="navrhy.html">Návrhy</a> u každé obrazovky.</p>
</div>
<div class="table-wrap">
<table>
<caption>Framy F0 až F14</caption>
<thead><tr><th scope="col">Frame</th><th scope="col">Název</th></tr></thead>
<tbody>{frames_rows}</tbody>
</table>
</div>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-postup">
<div class="wrap">
<div class="prose">
<h2 id="h-postup">Dva kroky a pravidla férovosti</h2>
<p>Tři designéři pracovali souběžně a nezávisle, každý do vlastní kopie sady. Jeden kreslil v systému prototypů v kódu, dva v nástroji Pen. Který je který, rada nevěděla.</p>
<ol>
<li><strong>Krok 1: F0 a F1.</strong> Mapa aplikace a měsíc. Struktura napřed.</li>
<li><strong>Krok 2: F2 až F14</strong> v hlavním stavu.</li>
</ol>
<p>Pak přijde jedno kolo oprav a až u vítěze tmavý vzhled, malé okno a další stavy.</p>
<h3>Pravidla</h3>
<ul>
<li><strong>Stejné vstupy.</strong> Totéž zadání, stejná ukázková data, stejná sada a stejný počet kol. Žádný návrh nedostal během kroku jinou zprávu než tu, kterou krok začal.</li>
<li><strong>Stejné měření času.</strong> Začátek kroku je první zpráva nebo první volání nástroje, konec je oznámení „hotovo“. Vlastní kontrola před ním se počítá, uložení a commit ne. Kolo je každá zpráva člověka.</li>
<li><strong>Stejná vlastní kontrola před „hotovo“.</strong> Nic není oříznuté ani se nepřekrývá; čísla se sčítají a sedí na ukázková data; každý frame odpovídá na svou otázku.</li>
<li><strong>Nejmenovat nástroj.</strong> V popisech a otázkách žádné jméno nástroje ani způsob práce, aby se dalo hodnotit naslepo.</li>
<li><strong>Nedívat se jinam.</strong> Zadání bylo úplné. Designéři neotevírali kód ani dnešní aplikaci a neviděli práci ostatních.</li>
</ul>
</div>
</div>
</section>

<section class="band dark" aria-labelledby="h-rada">
{POLE_PAS}
<div class="wrap">
<div class="prose">
<h2 id="h-rada">Slepé srovnání a sedm rolí</h2>
<p>Písmena A, B a C přidělil náhodně Claude a přiřazení k nástrojům rada neviděla, dokud nevydala verdikt. Všechny návrhy se předaly stejnou formou: obrázky obrazovek a popisy s otázkami jako text.</p>
<p>Rada je sedm AI rolí s vyhraněným úhlem pohledu. Každá běžela jako samostatný agent, bez znalosti ostatních (úkol je v <a href="prilohy/ukol-rady.html">přílohách</a>).</p>
<p>Šest obsahových rolí dostalo stejný úkol. Prošly scénáře 6, 2, 1 a 4 krok po kroku a u každého návrhu odpověděly na pět otázek: kde člověk začne, kolik kroků do cíle, jestli je díra zavřená, jestli něco porušuje pravidla a jestli to Anna přečte bez výkladu. Pak daly skóre 1 až 5 v devíti kritériích.</p>
<p>Sedmá role, vizuální designér, přibyla až po verdiktu šesti obsahových rolí, protože vzhled nikdo z nich soustavně nehodnotil. Dostala stejné obrázky, stejné zadání a stejnou slepotu (kopii složek A, B a C bez souboru s přiřazením). Scénáře neprocházela; hodnotila formu v osmi vlastních kritériích: hierarchii, typografii, mezery, barvu, grafy, konzistenci, držení výchozí sady a hustotu.</p>
</div>
<div class="umi-row">{roles}</div>
</div>
</section>
"""
    write("proces.html", page("proces.html", "Postup", body))


# =====================================================================
# navrhy.html
# =====================================================================

def build_navrhy():
    nav = "".join(f'<li><a href="#{f["id"].lower()}">{f["id"]}</a></li>' for f in FRAMES)
    secs = []
    for f in FRAMES:
        notes = f.get("notes", {})
        cols = []
        for L in LET:
            states = []
            for fname, sname, desc in f[L]:
                nazev, stav, popis = slovo(f["name"]), slovo(sname), slovo(desc)
                cap = T(f"Návrh {L}, {f['id']} ", f"Design {L}, {f['id']} ") + nazev + ": " + stav
                alt = T(f"Návrh {L}, frame {f['id']} ", f"Design {L}, frame {f['id']} ") + nazev + ", " + T("stav ", "state: ") + stav + ". " + popis
                states.append(f"""<figure class="state">
{shot(L, fname, cap, alt)}
<figcaption><span class="sname">{esc(sname)}</span>{esc(desc)}</figcaption>
</figure>""")
            note = f'<p class="note"><strong>Pozor:</strong> {esc(notes[L])}</p>' if L in notes else ""
            cols.append(f"""<div class="col">
<h3 class="col-head"><span class="visually-hidden">Návrh</span> <span class="L L-{L}">{L}</span></h3>
{''.join(states)}{note}
</div>""")
        common = f'<p class="aside">{esc(notes["all"])}</p>' if "all" in notes else ""
        secs.append(f"""<section class="frame" id="{f['id'].lower()}" aria-labelledby="h-{f['id'].lower()}">
<div class="wrap wide">
<div class="frame-head">
<h2 id="h-{f['id'].lower()}"><span class="fno">Frame {f['id']}</span>{esc(f['name'])}</h2>
<p class="ask"><b>Co frame musí ukázat</b>{esc(f['ask'])}</p>
</div>
<div class="abc">
{''.join(cols)}
</div>
{common}
</div>
</section>""")
    counts = {L: sum(len(f[L]) for f in FRAMES) for L in LET}
    body = hero(["Návrhy vedle sebe"], "Patnáct framů, tři sloupce. U každého framu je nahoře, co měl podle zadání ukázat, pod tím obrazovky návrhů A, B a C a jejich popis zkrácený z textů designérů.", f'\n<p class="small">A a B nakreslily po {counts["A"]} obrazovkách, C {counts["C"]}: některé stavy dal na jednu obrazovku, jiné jen popsal. Žluté poznámky ukazují, kde frame neodpovídá stavu ze zadání nebo kde rada našla zásadní problém. Obrázek zvětšíte kliknutím, šipkami listujete, Esc zavře.</p>') + f"""
<nav class="frame-nav" aria-label="{T("Framy", "Frames")}">
<ol>{nav}</ol>
</nav>
{''.join(secs)}
"""
    write("navrhy.html", page("navrhy.html", "Návrhy", body, scripts=["lightbox.js"]))


# =====================================================================
# hodnoceni.html
# =====================================================================

AGREEMENTS = [
 ("S1", "F9 v B a C není úklid po roce, ale měsíční načtení. Nejrizikovější předpoklad aplikace, že úklid po pauze nebolí, tak v B a C zůstal neověřený.", "všech 6"),
 ("S2", "F14 v B počítá s čísly domácnosti dvou lidí (přišlo 171 000 Kč), takže neověří, jestli stránka dává smysl jednomu člověku.", "všech 6"),
 ("S3", "Pruh „Data jsou u Anny… Tady se jen čte“ přes celé okno (B, F13) drží štafetu lépe než stav v menu (A) nebo jen na jedné stránce (C).", "všech 6"),
 ("S4", "Založení kategorie přímo v řádku, rovnou s oblastí, pro koho a volbou Společné nebo Osobní (C, F12). V B nová kategorie oblast nedostane, takže F8 stojí na nenakreslené obrazovce.", "všech 6"),
 ("S5", "Náhled hromadného přesunu rozpadlý po příjemcích (C, F11): je vidět, na co se sahá.", "6"),
 ("S6", "Hromadný přesun jen nad nezařazenými (A, C) neumí druhý příklad scénáře 1, „potraviny nad 500 Kč do nové kategorie Jídlo“. B to umí: podmínky nad všemi platbami a vypnutý přepínač „Přepsat i ručně zařazené“. Založit kategorii v cíli přesunu neumí nikdo.", "5"),
 ("S7", "Štítky „dřív“ u čísel, která se po opravě pohnula (B, F4 a F7), a oprava v panelu nad Přehledem.", "5"),
 ("S8", "Pruh „kam šel celý příjem“ (C, F1 a F5) ukáže přišlo = odešlo + zbylo jedním obrazem.", "4"),
 ("S9", "Řádky DPH ve výpočtu Kdo co nese (B, F6): příjmy včetně DPH − odvedené DPH = příjmy bez DPH. I druhý podíl tak má původ.", "5"),
 ("S10", "Učení podle příjemce při opravě si mezi návrhy odporuje: A u Alzy potichu neučí, B učí a nabídne „Jen tahle platba“, C opraví jen tu jednu platbu. Jde o jádro aplikace.", "4"),
 ("S11", "C v F14 mění definici Odešlo (přidává „poslal jiným lidem 20 000 Kč“), což zadání nedovoluje. Poradce to naopak považuje za poctivější než A, který převod vynechá.", "4 + 1 proti"),
 ("S12", "Jméno místo stavu dat: B v F2 píše „chybí Anna“ třikrát velkým písmem a působí to jako výčitka. C v F2 tvrdí, že čísla „by bez Anny byla poloviční“, což není pravda (Anna má 29 % příjmů).", "4"),
 ("S13", "Rok bez vývoje v čase (B, C v F5), přestože ho scénář 2 chce. A má graf „Zbylo po měsících“ se zářím.", "3"),
 ("S14", "„Od minulé návštěvy“ v C se počítá od otevření aplikace jedním člověkem. Lepší je od posledního dotřídění (A) nebo načtení výpisů (B).", "2"),
 ("S15", "„Uložit souhrn“ v hlavičce všech přehledů (C) zabírá místo, kde Anna hledá hlavní ovládání. Patří jen na Kdo co nese.", "2"),
]


def build_hodnoceni():
    # tabulka rolí
    role_rows = []
    short_verdict = {
        "ux-researcher": "A jediný prošel všechny čtyři scénáře v situaci, kterou popisují.",
        "methodologist": "A má u každého kroku vstup, který v aplikaci opravdu vznikne.",
        "partner": "A ukazuje, co oprava změnila; z C převzít, co se týká jí.",
        "product-manager": "A jediný ověřil scénář 1 v reálném měřítku, tam se rozhoduje o používání.",
        "tech-lead": "A jde postavit nad dnešním modelem, čísla bez rozporu, štafeta celá.",
        "household-finance-advisor": "A ukazuje vývoj v čase i se školným a úklid v jeho skutečném rozsahu.",
        "visual-designer": "A má nejjasnější hierarchii, jeden jazyk na všech obrazovkách a grafy, které odpoví na otázku; B je nejklidnější.",
    }
    for r in ALL_ROLES:
        v = SCORES["roles"][r][TOTAL_KEY]
        best = max(v)
        cells = "".join(f'<td class="num{" best" if x == best else ""}">{cz(x)}</td>' for x in v)
        role_rows.append(f'<tr><th scope="row">{ROLE_NAME[r]}</th>{cells}<td>{short_verdict[r]}</td></tr>')
    a = AVG_TOTAL
    role_rows.append(f'<tr class="total"><th scope="row">Průměr</th>' + "".join(f'<td class="num">{cz(x, 2)}</td>' for x in a) + "<td></td></tr>")

    # průměr po kritériích
    crit_rows = []
    for k in CRITERIA:
        v = SCORES["avg"][k]
        best = max(v)
        crit_rows.append(f'<tr><th scope="row">{esc(CRIT_LABEL[k])}</th>' + "".join(
            f'<td class="num{" best" if x == best else ""}">{cz(x)}</td>' for x in v) + "</tr>")

    # matice všech skóre
    head1 = "".join(f'<th scope="colgroup" colspan="3" class="grp">{ROLE_SHORT[r]}</th>' for r in ROLE_ORDER)
    head2 = "".join("".join(f'<th scope="col" class="num{" grp" if j == 0 else ""}">{L}</th>' for j, L in enumerate(LET)) for _ in ROLE_ORDER)
    mrows = []
    for k in CRITERIA + [TOTAL_KEY]:
        cells = []
        for r in ROLE_ORDER:
            for j, x in enumerate(SCORES["roles"][r][k]):
                cls = "num" + (" grp" if j == 0 else "")
                cells.append(f'<td class="{cls}">{cz(x) if k == TOTAL_KEY else int(x)}</td>')
        label = "Celkem za roli" if k == TOTAL_KEY else CRIT_LABEL[k]
        tr = ' class="total"' if k == TOTAL_KEY else ""
        mrows.append(f'<tr{tr}><th scope="row">{esc(label)}</th>{"".join(cells)}</tr>')

    # vizuální designér
    vis_rows = []
    for k in VIS_CRITERIA + [TOTAL_KEY]:
        v = SCORES["roles"][VISUAL][k]
        best = max(v)
        tr = ' class="total"' if k == TOTAL_KEY else ""
        label = "Celkem (průměr kritérií)" if k == TOTAL_KEY else k
        vis_rows.append(f'<tr{tr}><th scope="row">{esc(label)}</th>' + "".join(
            f'<td class="num{" best" if x == best else ""}">{cz(x, 2) if k == TOTAL_KEY else int(x)}</td>' for x in v) + "</tr>")
    vis_rows = "".join(vis_rows)

    # verdikty rolí z jejich zpráv
    verdicts = []
    for r in ALL_ROLES:
        m = re.search(r"## (?:Verdikt|Verdict)\n(.+?)\n\n", zprava(r), re.S)
        verdicts.append(f"""<blockquote>
<p>{hotove(md_inline(m.group(1).strip()))}</p>
<footer><b>{ROLE_NAME[r]}</b> <a href="prilohy/{r}.html">Celá zpráva</a></footer>
</blockquote>""")

    agr = "".join(f'<tr><th scope="row" class="code">{c}</th><td>{esc(t)}</td><td class="num">{esc(n)}</td></tr>' for c, t, n in AGREEMENTS)

    body = hero(["Hodnocení"], "Sedm rolí hodnotilo každá sama za sebe a naslepo. Všechny daly na první místo A. B a C vyšly v průměru skoro stejně.") + f"""

<section class="band" aria-labelledby="h-role">
<div class="wrap">
<div class="prose">
<h2 id="h-role">Skóre po rolích</h2>
<p>Šest obsahových rolí dalo skóre 1 až 5 v devíti kritériích a na konci jedno celkové za svou roli. Celkové skóre není průměr kritérií, je to úsudek role. Proto má třeba produktový manažer celá čísla. Vizuální designér sečetl osm svých kritérií (A 34, B 30, C 28 ze 40); v tabulce je to převedené na stupnici 1 až 5 jako průměr.</p>
<p>Obsahové role daly A asi o bod víc než ostatním. U vizuálního designéra je náskok A menší, půl bodu před B. Rozdíl mezi B a C (0,01) je v šumu.</p>
</div>
<div class="table-wrap">
<table class="role-tab">
<caption>Celkové skóre podle rolí</caption>
<thead><tr><th scope="col">Role</th><th scope="col" class="num">A</th><th scope="col" class="num">B</th><th scope="col" class="num">C</th><th scope="col">Verdikt ve zkratce</th></tr></thead>
<tbody>{''.join(role_rows)}</tbody>
</table>
</div>
</div>
</section>

<section class="band dark" aria-labelledby="h-krit">
{POLE_PAS}
<div class="wrap">
<h2 id="h-krit" class="prose">Skóre po kritériích</h2>
<p class="prose">Průměr šesti obsahových rolí v každém kritériu. B vede v čitelnosti pro Annu, C v mapě aplikace. Největší rozdíly jsou ve scénáři 1 (úklid po roce) a u jednoho člověka, tedy tam, kde B a C nekreslily stav ze zadání.</p>
<div class="cols siroky-graf">
<figure class="chart jen-siroka">
{criteria_plot("crit")}
<figcaption>Osa začíná na 2, nejnižší skóre jednotlivé role. Písmena se stejnou nebo blízkou hodnotou jsou posunutá nad sebe.</figcaption>
</figure>
<div class="table-wrap">
<table>
<caption>Průměr po kritériích</caption>
<thead><tr><th scope="col">Kritérium</th><th scope="col" class="num">A</th><th scope="col" class="num">B</th><th scope="col" class="num">C</th></tr></thead>
<tbody>{''.join(crit_rows)}</tbody>
</table>
</div>
</div>
<details>
<summary>Všechna skóre, role po rolích</summary>
<div class="table-wrap">
<table class="matrix">
<caption>Skóre každé role v každém kritériu (UX výzkumník, metodik, partnerka, produktový manažer, tech lead, poradce)</caption>
<thead><tr><td></td>{head1}</tr><tr><th scope="col">Kritérium</th>{head2}</tr></thead>
<tbody>{''.join(mrows)}</tbody>
</table>
</div>
</details>
</div>
</section>

<section class="band" aria-labelledby="h-vizual">
<div class="wrap">
<div class="cols">
<div class="prose">
<h2 id="h-vizual">Vizuální design</h2>
<p>Vizuální designér hodnotil formu, ne scénáře. I tady vede A: má nejjasnější hierarchii (tři velká čísla „přišlo − odešlo = zbylo“ a pod nimi rozklad), drží jeden vzhled na všech obrazovkách a jako jediný kreslí grafy, které na otázku obrazovky odpoví.</p>
<p>B je nejklidnější a nejřidší: vede v hustotě a v typografii je stejně dobrý jako A. C má dobré nápady v grafech (popisky přímo v pruzích), ale nejslabší hierarchii a konzistenci. Výchozí sadu drželi všichni tři stejně dobře.</p>
</div>
<div class="table-wrap">
<table>
<caption>Vizuální designér, skóre po kritériích</caption>
<thead><tr><th scope="col">Kritérium</th><th scope="col" class="num">A</th><th scope="col" class="num">B</th><th scope="col" class="num">C</th></tr></thead>
<tbody>{vis_rows}</tbody>
</table>
</div>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-verdikty">
<div class="wrap">
<div class="prose">
<h2 id="h-verdikty">Verdikty rolí</h2>
<p>Každá z sedmi rolí napsala verdikt ve třech větách: který návrh by vzala, proč a co přenést z ostatních. Tady jsou celé.</p>
</div>
<div class="citaty">
{''.join(verdicts)}
</div>
</div>
</section>

<section class="band" aria-labelledby="h-shody">
<div class="wrap">
<div class="prose">
<h2 id="h-shody">Shody napříč rolemi</h2>
<p>Zprávy rolí se pak srovnaly mezi sebou. Shoda je nález, na kterém se nezávisle sešlo víc rolí. Je silnější než jednotlivé skóre, protože ji neovlivní, jak přísně která role známkuje. Shody jsou očíslované S1 až S15, od nejširší. Vznikly ze zpráv šesti obsahových rolí; co přidal vizuální designér, je výš v oddílu Vizuální design a níž v tom, co přenést.</p>
</div>
<div class="table-wrap">
<table>
<caption>Patnáct shod</caption>
<thead><tr><th scope="col">Shoda</th><th scope="col">Co role shodně viděly</th><th scope="col" class="num">Kolik rolí</th></tr></thead>
<tbody>{agr}</tbody>
</table>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-nikde">
<div class="wrap">
<div class="prose">
<h2 id="h-nikde">Co v žádném návrhu není</h2>
<ul>
<li><strong>Účet, ke kterému nejsou žádné výpisy.</strong> Druhou půlku první díry nenakreslil nikdo.</li>
<li><strong>Annina obrazovka na Windows, když data dostane:</strong> heslo, „data jsou teď u vás“, vrácení.</li>
<li><strong>Z čeho se skládá předávací soubor a co heslo zamyká.</strong> Zámek „jen čtení“ musí platit ve vrstvě, která zapisuje data, ne jen v zašedlých tlačítkách.</li>
<li><strong>Jak se pozná převod na účet mimo výpisy</strong> (investice, penzijní spoření). Bez čísla protiúčtu nebo pravidla padne rozklad Zbylo.</li>
<li><strong>Míra úspor číslem</strong>, třeba „uloženo 23 % příjmu“.</li>
<li><strong>Uzávěr měsíčního rituálu:</strong> podle čeho Ben s Annou poznají, že je měsíc v pořádku.</li>
</ul>
</div>
</div>
</section>

<section class="band" aria-labelledby="h-prenest">
<div class="wrap">
<div class="prose">
<h2 id="h-prenest">Co přenést do vítěze</h2>
<p>Tyhle věci se do návrhu A převezmou bez dalšího rozhodování.</p>
</div>
<div class="cols">
<div>
<h3>Z <span class="L L-B">B</span></h3>
<ul>
<li>pruh „Data jsou u Anny“ přes celé okno;</li>
<li>štítky „dřív“ a oprava v panelu nad Přehledem;</li>
<li>řádky DPH ve výpočtu Kdo co nese;</li>
<li>tabulka daní po druzích a po lidech;</li>
<li>karta „Co počká na Annin výpis“ s „Ukázat jen Bena“;</li>
<li>tabulka výpočtu se sloupcem operátorů (+, −, =) a čarou nad součtem (vizuální designér);</li>
<li>řádky seznamu oddělené čarou místo karet v kartách (vizuální designér).</li>
</ul>
</div>
<div>
<h3>Z <span class="L L-C">C</span></h3>
<ul>
<li>založení kategorie v řádku s oblastí, pro koho a Společné nebo Osobní;</li>
<li>náhled přesunu po příjemcích ve třech krocích;</li>
<li>„Jak stáhnout výpis z Air Bank“;</li>
<li>výsledek načtení u každého souboru;</li>
<li>nouzové „vzít data zpět bez souboru“;</li>
<li>otázka u každé stránky v mapě;</li>
<li>popisky přímo v podílových pruzích, bez legendy (vizuální designér);</li>
<li>ve stavu „chybí výpisy“ pruh pokrytí po měsících místo tabulky plné slov (vizuální designér).</li>
</ul>
</div>
<div>
<h3>Opravy v <span class="L L-A">A</span></h3>
<ul>
<li>„zatím nelze sečíst“ místo jména člověka;</li>
<li>větu o převodech v F6 a F8 psát jako fakt z výpočtu, ne jako domněnku;</li>
<li>mezistav v F7 počítat podle aktuálního stavu;</li>
<li>odznak Dotřídit v F2 sjednotit s textem;</li>
<li>oranžovou nechat jen pro XTB, vybočení v grafech ukazovat tónem barvy dat (vizuální designér);</li>
<li>F1 zřídit: platby Aut nechat sbalené na jeden řádek (vizuální designér).</li>
</ul>
</div>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-ceka">
<div class="wrap">
<div class="prose">
<h2 id="h-ceka">Rozhodnutí, která čekají</h2>
<p>Osm otázek, u kterých rada nedává jednoznačnou odpověď nebo jde o produktové rozhodnutí. Rozhoduje designér. U každé je doporučení rady.</p>
<ol class="ikroky">
<li><strong>Učí se aplikace z opravy kategorie?</strong> Doporučení: jako B, učit vždy, ohlásit to a nabídnout „Jen tahle platba“. Jedno chování všude, viditelné, s cestou zpět. Proti: u obchodů se vším, jako je Alza, se bude „Jen tahle platba“ mačkat často. UX výzkumník navrhuje ověřit to pozorováním.</li>
<li><strong>Převod jinému člověku u domácnosti jednoho</strong> Doporučení: držet definici výdajů a převod ukázat mimo Odešlo jako odchozí peníze na neznámý účet. Proti: poradce říká, že ho vynechat (A) je nepoctivé a že ho C ukazuje lépe.</li>
<li><strong>Hromadný přesun i nad zařazenými platbami?</strong> Doporučení: ano, jako B, s vypnutým „Přepsat i ručně zařazené“ a s „Založit kategorii…“ v cíli. Proti: je to nejrizikovější hromadná změna a vrácení musí být spolehlivé.</li>
<li><strong>Rok jako samostatná stránka (A, C), nebo jeden Přehled s obdobím (B)?</strong> Doporučení: nechat Rok samostatně a ověřit s partnerkou, jestli rok najde bez nápovědy.</li>
<li><strong>Odešlo po lidech na měsíční stránce (A, F1)?</strong> Doporučení: vynechat a měsíc rozložit podle druhů peněz. Partnerka i poradce to čtou jako soud: „Anna utratila víc, než vydělala.“</li>
<li><strong>Kategorie a Pravidla v menu (C), nebo v Nastavení (A)?</strong> Doporučení: v menu, ve skupině úklidu, protože scénář 1 s nimi pracuje průběžně.</li>
<li><strong>Co A přidal nad rámec scénářů:</strong> přepínač „Větší písmo pro dva“ a návrh podle podobných plateb („Parkoviště jste dřív dávali do Aut“). Doporučení: obojí ve verzi 1 vypustit.</li>
<li><strong>Slova za rok:</strong> „Přijali, Utratili“ (A, C), nebo „Přišlo, Odešlo, Zbylo“ i za rok (B)? Doporučení: všude Přišlo, Odešlo, Zbylo.</li>
</ol>
<h3>Co patří jinam</h3>
<p>Část nálezů se netýká obrazovek. Do zadání a informačního modelu patří účet bez výpisů, protiúčet u účtů mimo výpisy a nezařazené peníze v podílu Kdo co nese. Do technické specifikace formát a šifrování předávacího souboru, zámek „jen čtení“ ve vrstvě zápisu a Annina strana na Windows. A před stavbou rozhovor s partnerkou: ukázat jí A F1, A F6 a F2 ze všech tří návrhů a nechat ji nahlas říct, co z nich čte.</p>
</div>
</div>
</section>
"""
    write("hodnoceni.html", page("hodnoceni.html", "Hodnocení", body))


# =====================================================================
# vysledek.html
# =====================================================================

def build_vysledek():
    avg = AVG_TOTAL
    body = hero(["Výsledek"], "Až po verdiktu se odkrylo, který návrh nakreslil který nástroj. Vyhrál agent, který kreslil přímo v aplikaci Pen. Byl i nejrychlejší.") + f"""

<section class="band" aria-labelledby="h-odkryti">
<div class="wrap">
<h2 id="h-odkryti" class="prose">Odkrytí</h2>
<div class="table-wrap">
<table>
<thead><tr><th scope="col">Návrh</th><th scope="col">Nástroj</th><th scope="col" class="num">Skóre</th><th scope="col" class="num">F0 a F1</th><th scope="col" class="num">F2 až F14</th><th scope="col" class="num">Celkem</th><th scope="col" class="num">Kola</th><th scope="col" class="num">Obrazovek</th></tr></thead>
<tbody>
<tr><th scope="row"><span class="L L-A">A</span></th><td><strong>Pen, agent přímo v aplikaci Pen</strong></td><td class="num best">{cz(avg[0], 2)}</td><td class="num">3 min 18 s</td><td class="num">14 min 4 s</td><td class="num best">17 min 22 s</td><td class="num">2</td><td class="num">20</td></tr>
<tr><th scope="row"><span class="L L-B">B</span></th><td><strong>Design OS</strong>, systém prototypů v kódu (React a shadcn), který si Milan postavil</td><td class="num">{cz(avg[1], 2)}</td><td class="num">7 min 45 s</td><td class="num">15 min 35 s</td><td class="num">23 min 20 s</td><td class="num">2</td><td class="num">20</td></tr>
<tr><th scope="row"><span class="L L-C">C</span></th><td><strong>Pen řízený z Claude Code přes MCP</strong> (agent v terminálu ovládá Pen zvenku)</td><td class="num">{cz(avg[2], 2)}</td><td class="num">6 min 5 s</td><td class="num">13 min 44 s</td><td class="num">19 min 49 s</td><td class="num">2</td><td class="num">16</td></tr>
</tbody>
</table>
</div>
<div class="cols">
<figure class="chart">
{time_bars("time2", TIMES)}
<figcaption>Čas po krocích. Plná část je mapa a první obrazovka, světlá dalších třináct framů. Časy zapisovali agenti sami podle systémových hodin.</figcaption>
</figure>
<div class="prose">
<p>Nejvíc se nástroje lišily v prvním kroku: Pen v aplikaci nakreslil mapu a měsíc za 3 min 18 s, Design OS za 7 min 45 s. Ve druhém kroku byly všechny tři do dvou minut od sebe.</p>
<p>Kola se počítala jednotně: každá zpráva člověka je kolo, i ta, kterou krok začal. Oba Peny psaly 0 kol, protože úvodní zprávu braly jako zadání; v tabulce jsou přepočítané. Žádný návrh nedostal během kroku jinou zprávu.</p>
</div>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-nastroje">
<div class="wrap">
<div class="prose">
<h2 id="h-nastroje">Co srovnání říká o nástrojích</h2>
<ul>
<li><strong>Pen s agentem přímo v aplikaci vyhrál a byl i nejrychlejší.</strong> Celkem 17 min 22 s.</li>
<li><strong>Pen řízený z Claude Code a Design OS vyšly v kvalitě skoro stejně</strong> (3,77 a 3,76). Pen z Claude Code byl o tři a půl minuty rychlejší, ve vizuálním posudku ale vyšel nejhůř (28 ze 40 proti 30 u Design OS a 34 u Penu v aplikaci).</li>
<li><strong>Potvrdilo se, co Milan pozoroval v jiném projektu:</strong> Pen řízený z Claude Code kreslí hůř než Pen v aplikaci, i když zadání, sada, data i počet kol byly stejné.</li>
<li><strong>Hlavní rozdíl nebyl ve vzhledu.</strong> Všechny tři vyšly ze stejné sady a vizuální designér ji u všech hodnotil stejně. Ve formě vede A, ale jen o půl bodu před B. Velký rozdíl byl v tom, jak věrně designér četl zadání: jestli nakreslí situaci přesně podle scénáře, nebo si ji zjednoduší na snazší.</li>
</ul>
</div>
</div>
</section>

<section class="band" aria-labelledby="h-vyhrady">
<div class="wrap">
<div class="prose">
<h2 id="h-vyhrady">Výhrady k platnosti</h2>
<p>Výsledek je jasný, ale stojí na malém vzorku. Tohle je potřeba vědět, než z něj člověk vyvodí obecné závěry.</p>
<ul>
<li><strong>Jeden běh, jedno zadání.</strong> Rozdíl mezi B a C (0,01) je v šumu. Náskok A se drží u všech sedmi rolí, u šesti obsahových je to asi jeden bod.</li>
<li><strong>Rada jsou AI role, ne lidé.</strong> Partnerka, pro kterou je aplikace psaná, návrhy zatím neviděla.</li>
<li><strong>Slepota nebyla dokonalá.</strong> Tech lead na začátku vypsal obsah pracovní složky a viděl názvy podsložek a souboru s přiřazením. Přiřazení neotevřel. Napovídat mohl i počet obrazovek (C jich má 16). Všech sedm rolí ale dalo na první místo A, takže jedna role výsledek nemění.</li>
<li><strong>Vizuální designér hodnotil až dodatečně.</strong> Přibyl po verdiktu šesti obsahových rolí, ale naslepo, se stejnými obrázky a bez znalosti jejich závěrů.</li>
<li><strong>A si vymyslel víc čísel</strong>, která zadání nedává (412 plateb, 148 v přesunu, 286 Anniných plateb), a všechna přiznal v otázkách. Rada vymyšlená čísla nebrala za chybu, pokud byla přiznaná a neodporovala ukázkovým datům. Bohatší data ale mohla A pomoct nakreslit věrnější stav.</li>
<li><strong>Vlastní kontrola agentů nebyla spolehlivá.</strong> A tvrdil, že nic není oříznuté, ale po uložení se našel jeden oříznutý prvek. C měl dva. Na hodnocení to vliv nemělo.</li>
<li><strong>Časy zapisovali agenti sami</strong> podle systémových hodin. Kola jsou přepočítaná jednotně.</li>
</ul>
</div>
</div>
</section>

<section class="band paper" aria-labelledby="h-pouceni">
<div class="wrap">
<div class="prose">
<h2 id="h-pouceni">Poučení pro práci s AI designéry</h2>
<p>Co si z experimentu beru pro další projekty. Nejsou to pravidla, jen zkušenost z jednoho dobře připraveného běhu.</p>
<ol class="ikroky">
<li><strong>Hlídejte stav, ne obrazovku</strong> Všichni tři nakreslili frame „Po načtení výpisů“. Jen jeden ho nakreslil v situaci, o kterou šlo: po roce, se stovkami plateb a chybným souborem. Ostatní zvolili lehčí případ, který vypadá hotově a nic neověří. Při kontrole se ptejte, jestli obrazovka ukazuje situaci ze scénáře.</li>
<li><strong>Zadání ze scénářů dává měřítko</strong> Protože každý frame měl v zadání otázku a scénář, šlo odchylku najít a pojmenovat. Se seznamem obrazovek by B a C prošly.</li>
<li><strong>Zamknutý vzhled vypne vkus jako proměnnou</strong> Stejná sada z kódu aplikace přesunula srovnání ze vzhledu na strukturu a čtení zadání. Výchozí sadu drželi všichni tři stejně dobře; rozdíly ve formě zůstaly v hierarchii, grafech a hustotě.</li>
<li><strong>Nechte designéra přiznat, co si vymyslel</strong> Seznam otázek a rozhodnutí na konci návrhu ukázal, kde AI doplnila čísla nebo funkce bez opory. Díky němu šlo poznat přidané věci, jako přepínač „Větší písmo pro dva“, a rozhodnout o nich.</li>
<li><strong>Nevěřte vlastní kontrole agenta</strong> „Nic není oříznuté“ neplatilo ani u vítěze. Kontrolu po uložení dělejte sami.</li>
<li><strong>Víc rolí naslepo, ale čtěte shody</strong> Jednotlivá skóre kolísají podle přísnosti role. Nález, na kterém se nezávisle sešlo víc rolí, je silný signál. Udržet slepotu je těžší, než se zdá: stačí název složky.</li>
<li><strong>Rychlost tu nebyla výměnou za kvalitu</strong> Nejrychlejší návrh byl i nejlepší. Rozdíly v řádu minut jsou u patnácti obrazovek méně důležité než to, jestli designér nakreslil to, co měl.</li>
<li><strong>AI rada nenahradí člověka, pro kterého se navrhuje</strong> Role odhadovaly, jestli Anna přečte čísla bez výkladu. Odpověď dá až rozhovor s ní.</li>
</ol>
</div>
</div>
</section>

<section class="band" aria-labelledby="h-dal">
<div class="wrap">
<div class="prose">
<h2 id="h-dal">Další kroky</h2>
<ol>
<li>Vzít návrh A jako základ.</li>
<li>Rozhodnout osm otevřených otázek ze stránky <a href="hodnoceni.html#h-ceka">Hodnocení</a>.</li>
<li>Jedno kolo oprav: A dostane věci převzaté z B a C a tato rozhodnutí.</li>
<li>Ukázat vybrané obrazovky partnerce a nechat ji nahlas říct, co z nich čte.</li>
<li>Pak technická specifikace a stavba.</li>
</ol>
</div>
</div>
</section>
"""
    write("vysledek.html", page("vysledek.html", "Výsledek", body))


# =====================================================================
# přílohy
# =====================================================================

def zprava(role):
    """Zpráva role v aktuálním jazyce. České zprávy jsou uložené už s upravenými jmény, angličtina je jejich překlad."""
    return open(f"{HERE}/{'rada-en' if en() else 'rada'}/{role}.md", encoding="utf-8").read()


def ukol_text():
    return zprava("ukol-rady")


def build_prilohy():
    items = []
    for r in ALL_ROLES:
        txt = zprava(r)
        nadpis, txt = re.match(r"# (.+?)\n+(.*)", txt, re.S).groups()
        body = hero([hotove(md_inline(nadpis))], ROLE_LENS[r], drobek='<a href="index.html">Přílohy</a> / zpráva role') + f"""
<div class="band"><div class="wrap report">
{hotove(md_to_html(txt))}
<p class="aside">Plný výstup role, jak ho napsala. Upravené je jen jméno skutečné partnerky (nahrazené slovem „partnerka“) a na několika místech skutečné jméno v roli Bena. Odkazy na obrázky v hranatých závorkách, například [A, F09-1], míří na obrazovky na stránce <a href="../navrhy.html">Návrhy</a>.</p>
</div></div>
"""
        write(f"prilohy/{r}.html", page(f"prilohy/{r}.html", T(f"Zpráva: {ROLE_NAME[r]}", "Report: " + jazyky._slovnik.get(ROLE_NAME[r], "")), body, depth=1))
        items.append(f'<li><a href="{r}.html"><span class="t">{ROLE_NAME[r]}</span><span class="d">{ROLE_LENS[r]}</span></a></li>')

    ukol = ukol_text()
    assert "/Users/" not in ukol and "/tmp/" not in ukol
    ukol = re.sub(r"^# .+?\n+", "", ukol)
    body = hero(["Jak zněl úkol rady"], "Co role četly, jak hodnotily a v jakém tvaru psaly výstup.", drobek='<a href="index.html">Přílohy</a> / jak zněl úkol rady') + f"""
<div class="band"><div class="wrap report">
{hotove(md_to_html(ukol))}
<p class="aside">Úkol, který dostala každá ze šesti obsahových rolí, jen bez cest k souborům na disku. Každá role k němu dostala ještě popis svého úhlu pohledu.</p>
<h2>Úkol vizuálního designéra</h2>
<p>Sedmá role dostala stejné podmínky: naslepo, stejné obrázky, texty a zadání, navíc tokeny výchozí sady. Neprocházela ale scénáře krok po kroku. Hodnotila formu v osmi kritériích (vizuální hierarchie, typografie a čísla, mezery a mřížka, barva s významem a kontrast, grafy a vizualizace dat, konzistence napříč obrazovkami, držení výchozí sady, hustota a klid obrazovky) a obsah řešila jen tam, kde forma pomáhá nebo škodí pochopení. Výstup měla ve stejném tvaru: verdikt, skóre, krátce po obrazovkách, nálezy podle závažnosti a co přenést.</p>
</div></div>
"""
    write("prilohy/ukol-rady.html", page("prilohy/ukol-rady.html", "Jak zněl úkol rady", body, depth=1))
    items.append('<li><a href="ukol-rady.html"><span class="t">Jak zněl úkol rady</span><span class="d">Co role četly, jak hodnotily a v jakém tvaru psaly výstup.</span></a></li>')

    body = hero(["Přílohy"], "Plné zprávy sedmi rolí rady a úkol, který dostaly. Zprávy jsou pracovní texty: odkazují na paragrafy zadání (§) a na obrazovky v hranatých závorkách.") + f"""
<section class="band">
<div class="wrap">
<p class="aside" style="margin:0 0 48px">Paragrafy, na které zprávy odkazují: § 4 scénáře, § 7 pravidla čísel, § 8 díry, § 9 zásady návrhu, § 10 pevná omezení, § 11 ukázková data, § 12 framy F0 až F14, § 14 jak se srovnává, § 15 co je na návrhu.</p>
<ol class="toc">
{''.join(items)}
</ol>
</div>
</section>
"""
    write("prilohy/index.html", page("prilohy/index.html", "Přílohy", body, depth=1))


def build():
    build_index()
    build_proces()
    build_navrhy()
    build_hodnoceni()
    build_vysledek()
    build_prilohy()


if __name__ == "__main__":
    jazyky.nastav("cs")
    build()
    jazyky.nastav("en")
    build()
    if jazyky.chybi:
        with open(os.path.join(HERE, "chybi-preklad.json"), "w", encoding="utf-8") as f:
            json.dump(jazyky.chybi, f, ensure_ascii=False, indent=1)
        sys.exit(f"Chybí překlad {len(jazyky.chybi)} úseků, jsou v chybi-preklad.json. První: {jazyky.chybi[0][:120]}")
    zbytek = set(jazyky._slovnik) - jazyky.pouzite
    if zbytek:
        sys.exit(f"Slovník má {len(zbytek)} nepoužitých překladů. První: {sorted(zbytek)[0][:120]}")
    print("ok")
