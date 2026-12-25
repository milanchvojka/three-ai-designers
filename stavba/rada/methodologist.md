# Metodik Goal-Directed Design: srovnání A, B, C

## Verdikt
Vzal bych návrh A, protože jako jediný kreslí každý rám ve stavu, který mu přiděluje scénář (F9 jako úklid po roce, F12 jako začátek třídění Anniných plateb), každý krok má vstup, který v aplikaci opravdu vznikne (oblast a pro koho se nastaví při založení kategorie, štafeta má všechny tři stavy), a čísla včetně F14 jsou odvozená, ne vypůjčená. Z B přenést model hromadného přesunu podle podmínek nad všemi platbami s přepínačem „Přepsat i ručně zařazené“ a opravu v panelu přímo nad Přehledem, kde zůstane vidět změna všech dotčených čísel. Z C přenést pruh „kam šel celý příjem“ v F1 a F5, založení kategorie v řádku i s volbou Společné / Osobní a náhled hromadného přesunu rozložený po příjemcích.

## Skóre (1 = nefunguje, 5 = výborné)
| Kritérium | A | B | C |
|---|---|---|---|
| Scénář 6 (měsíc) | 5 | 5 | 4 |
| Scénář 2 (rok, kdo co nese) | 5 | 4 | 4 |
| Scénář 1 (úklid po roce) | 5 | 3 | 4 |
| Scénář 4 (Anna třídí svoje) | 4 | 3 | 4 |
| Díry z § 8 zavřené | 5 | 4 | 4 |
| Čísla sedí na § 11 | 5 | 4 | 4 |
| Čitelnost pro Annu bez výkladu | 4 | 4 | 4 |
| Mapa unese scénáře 3, 5 a Petrovy funkce | 5 | 4 | 5 |
| Jeden člověk (F14) | 5 | 3 | 3 |
| **Celkem za tvou roli** | **4,8** | **3,8** | **4,0** |

## Po scénářích

### Scénář 6 (jednou za měsíc)
- **A.** (1) Začátek na Měsíci, výchozí listopad, nahoře pruh „Od minula přibylo 6 plateb … Dotřídit 6 plateb“; zřejmé. (2) Asi 6 kroků: Měsíc → Dotřídit → zpět → rozbalit Auta → „Změnit kategorii“ u Alzy (přímo na F1, nebo na stránce Auta s grafem po měsících) → nesl ze svého je na téže stránce → „Zapsat hodnoty účtů“. (3) Díra 3 ano (rozklad 30 000 + 10 000 + 15 000 + 0 = 55 000 se součtem napsaným vedle), díra 1 ano (F2). (4) Nic neporušuje; srovnání s obvyklým je správně přiřazené životním nákladům, ne Odešlo. „Od minula“ má jasnou kotvu „od minulého dotřídění 3. 11.“. (5) Ano; věta se znaménky − a = se čte sama.
- **B.** (1) Přehled, stejné zjevné místo i s počtem „Anna 4, Ben 2“. (2) Asi 6 kroků; oprava Alzy v panelu nad Přehledem, takže je vidět změna Aut, společných, osobních a podílu najednou se štítky „dřív“. Nejkratší cesta k opravě na místě ze všech tří. (3) Díra 3 ano, díra 1 ano. (4) „↑ o 12 000 Kč víc než obvykle (+13 %)“ stojí pod Odešlo 116 000 Kč, ale obvyklé je jen pro životní náklady; 12 000 z neuvedeného obvyklého Odešlo by bylo 11,5 %, ne 13 %. Graf po měsících, který § 8 žádá zachovat, není nakreslen nikde. (5) Ano; karty s řádky Ben / Anna jsou čitelné.
- **C.** (1) Měsíc; nahoře „Od minula přibylo 6 plateb“ a vedle připomínka zápisu účtů mimo výpisy. (2) Asi 7 kroků: Auta je vlastní stránka s drobečkovou cestou a oprava v bočním panelu. (3) Díra 3 ano, ale legenda pruhu vynechává nevysvětlený zbytek (0 Kč), § 7 chce tři části vždy; díra 1 ano. (4) Graf po měsících chybí (§ 8). „Od minulé návštěvy“ je nejslabší kotva: když aplikaci otevře Anna sama, „od minula“ se Benovi vynuluje. (5) Ano; pruh „kam šel celý příjem“ je nejnázornější odpověď na „kolik přišlo, odešlo, zbylo“.

### Scénář 2 (rok, kdo co nese)
- **A.** (1) Rok v menu, zřejmé. (2) Rok → Kdo co nese → Převody → Oblasti a děti, 4 kroky, mapa je vede v pořadí. (3) Díra 2 ano (celý výpočet, mezistav 66 → 64 → 63 %), díra 3 ano, díra 4 ano (DPH „z toho“, příjmy bez DPH jako samostatná karta), díra 5 ano. (4) Nic; jako jediný ukazuje i vývoj v čase („Zbylo po měsících“ se zářím školného), byť jen pro Zbylo. Věta o pokladně (58 %) je fakt, ne hodnocení. (5) Ano.
- **B.** (1) Přehled s obdobím Rok 2025; stejná stránka jako měsíc, Anna se neučí nic nového. (2) 4 kroky. (3) Díry 2, 3, 4 ano; díra 5 z části: F8 stojí na oblasti a dítěti u kategorie, ale v návrhu není místo, kde se nastaví (F12 zakládá „Zdraví“ jen s druhem peněz, Nastavení › Kategorie nenakresleno, otázka 38). (4) Vývoj tří hlavních čísel v čase chybí. Daně po druzích a lidech v tabulce jsou nejlepší ze všech. (5) Ano; výpočet „zaplatil + poslal − dostal“ po řádcích se znaménky je nejsrozumitelnější.
- **C.** (1) Rok, zřejmé. (2) Rok → Kdo co nese → Převody → Oblasti a děti, 4 kroky. (3) Díry 2, 3, 4, 5 ano. (4) Vývoj v čase chybí (přiznáno, otázka 27). Tabulka „Po lidech“ odpovídá přesně otázce „kolik z každého připadá na koho“. (5) Ano.

### Scénář 1 (úklid po roce)
- **A.** (1) Výpisy; F9 je opravdu stav po roce: „34 z 35 souborů“, „412 plateb … 186 400 Kč“, „82 % peněz“, mřížka měsíců s chybným Fio za březen a Anniným listopadem. Zřejmé. (2) Výpisy → „Dotřídit od největších“ (20 příjemců pokrývá 71 %) → Hromadně přesunout → potvrzení s Vrátit; 4 kroky. (3) Díra 1 ano, díra 6 ano. (4) Hromadný přesun je jen v Dotřídit; druhý příklad scénáře („potraviny nad 500 Kč do nové kategorie Jídlo“) bere i zařazené platby a filtr „Bez kategorie“ ho naznačuje jen volbou v rozbalovacím seznamu. (5) Ano.
- **B.** (1) Výpisy, ale F9 je měsíční načtení dvou souborů se „2 platby · 840 Kč“. Otázka scénáře „kolik práce ho čeká po roce“ tu nemá obrazovku. (2) Do F11 přes Platby; 3 kroky. (3) Díra 1 ano; díra 6 ano a metodicky nejpřesněji: přesun žije v Platbách, protože kritéria scénáře sahají i na zařazené platby, a „Přepsat i ručně zařazené“ chrání cizí práci. (4) Nic. (5) Ano.
- **C.** (1) Výpisy, F9 je opět měsíční stav (2 nové výpisy, 60 plateb). Rozsah práce po roce je vidět až v F11 („Celá historie: 1 482 plateb bez kategorie, 96 300 Kč“). (2) 3 kroky ve třech číslovaných blocích. (3) Díra 1 ano, díra 6 ano; náhled po příjemcích je nejlepší kontrola „nesáhnout na víc, než chci“. (4) V F11 je „Od minula · 0“, což se po roce pauzy se scénářem nepotká. (5) Ano.

### Scénář 4 (Anna třídí svoje)
- **A.** (1) Dotřídit s volbou osoby Anna, zřejmé. (2) Filtr Anna → příjemce → založit kategorii s oblastí a „pro koho“ → „Založit a zařadit 3 platby“; předání ve 3 rámech (předat, u Anny jen čtení se zámky v celé aplikaci a v menu „Data jsou u Anny“, vrácení se souhrnem a kontrolou, že se nic nezměnilo). (3) Díra 7 ano, díra 5 ano. (4) Přepínač „Větší písmo pro dva“ je funkce bez výslovné opory ve scénáři (přiznáno). Oprava Rohlíku ukazuje změnu Benových plateb, jak scénář chce. (5) Ano.
- **B.** (1) Dotřídit s osobou Anna. (2) Kroky krátké, ale F12 kreslí měsíční stav se dvěma příjemci, ne začátek, kdy „je nezařazené skoro všechno“; hlavní případ scénáře tedy nakreslený není. (3) Díra 7 ano (3 rámy, pruh přes celé okno); díra 5 z části (nová kategorie bez oblasti a pro koho). (4) Oprava platby druhého (Rohlík) chybí. (5) Ano.
- **C.** (1) Roztřídit s osobou Anna, „rok 2025, na začátku 41 plateb bez kategorie, 20 000 Kč“, což je přesně Annin údaj z § 11. (2) Krátké; nová kategorie v řádku s oblastí, pro koho a Společné / Osobní. (3) Díra 5 ano; díra 7 z části: jen jeden rám, předání a vrácení jsou jen kroky v textu a stav „jen čtení“ je nakreslený jen na stránce Domácnost (přiznáno, otázka 26); v menu dál svítí „Roztřídit 6“ bez zámku. (4) Oprava platby druhého chybí. (5) Ano.

## Nálezy podle závažnosti

1. [B, F09-1-vypisy-po-nacteni.png; C, F09-1-po-nacteni-vypisu.png] „2 platby bez kategorie · 840 Kč“ / „Načteno dnes, 14. 12.: 2 nové výpisy“ → § 12 přiděluje F9 scénáři 1 (úklid po roce), oba ho nakreslili jako měsíční načtení ze scénáře 6. Rám, který měl ověřit, že úklid po pauze začne zprávou o rozsahu práce, tak nic neověřuje, a měřítko (b) „nejvýš 3 hodiny“ nemá v B obrazovku. → Překreslit F9 ve stavu po roce (víc souborů, chyba načtení, rozsah práce v penězích, mřížka měsíců), jako A.
2. [B, F12-1-anna-a-ben-spolu.png] „Anně zbývá 1 platba · 860 Kč“ → scénář 4 říká, že nejvíc práce je na začátku, kdy je nezařazené skoro všechno; rám ukazuje opačný konec. Hlavní způsob práce (dva lidé nad stovkami plateb) není ověřený. → Kreslit začátek (jako A „286 plateb“ nebo C „41 plateb, 20 000 Kč“).
3. [B, F08-1-oblasti-a-deti-rok-2025.png a F12-1] „Podle oblastí … Starší dcera 70 000“ vs. „Vytvořit kategorii „Zdraví“ · životní náklady“ → F8 předpokládá vstup (oblast a dítě u kategorie), který v návrhu nikde nevzniká; otázka 38 ho odkládá do nenakreslené stránky. To je přesně krok bez existujícího vstupu. → Nastavit oblast a pro koho při založení kategorie (A F12, C F12) a nakreslit, kde se mění u existující.
4. [C, F14-1-jeden-clovek.png] „Odešlo 69 500 Kč … poslal jiným lidem 20 000 Kč“ a „Nic nevyskočilo: žádná kategorie se neliší od obvyklého“ → první mění definici Výdajů z § 7 (životní + daně), což § 15 návrhu zakazuje; druhé tvrdí klid bez dat (otázka 21 přiznává, že obvyklé hodnoty pro Bena nejsou), což porušuje zásadu 6 „nejistota slovy“. → Převod jinému člověku ukázat zvlášť mimo Odešlo, a místo „nic nevyskočilo“ říct, že srovnání zatím není z čeho spočítat.
5. [B, F14-1-jen-ben.png] „Přišlo 171 000 Kč“ pro domácnost jen s Benem → čísla jsou domácnosti dvou lidí (přiznáno, otázka 37). Rám pak neověřuje, jestli model dává smysl jednomu člověku: nevyřeší, kam patří 20 000 Kč poslaných Anně ani jak vypadá jeho Zbylo. → Odvodit Benova čísla jako A (121 000 − 49 500 = 71 500, +31 500 na běžném účtu).
6. [B, F01-1-listopad-2026.png] „Odešlo 116 000 Kč ↑ o 12 000 Kč víc než obvykle (+13 %)“ → obvyklé je v § 11 jen pro životní náklady; přiřazené k Odešlo dává špatné procento a nepřiznané číslo. → Psát „životní náklady o 12 000 Kč víc (+13 %)“, jak to mají A a C.
7. [B, C, F4 a F5 všech jejich rámů] graf po měsících chybí → § 8 ho řadí mezi schopnosti, které se mají zachovat, a tabulka scénáře 2 chce „tři hlavní údaje a jejich vývoj v čase“. A má graf u Aut (s obvyklým, původní výškou a novou) a „Zbylo po měsících“. → Převzít A F4; v F5 doplnit vývoj všech tří čísel, ne jen Zbylo (to chybí i A).
8. [C, F13-1-predani-dat.png] „3. Vrátit … Aplikace řekne, co Anna změnila“ → vrácení a souhrn změn jsou slib v textu, ne obrazovka, a stav jen čtení je jen na Domácnosti. Pro díru 7 je to nejriskantnější místo (scénář: „nikdo nic nepřepsal omylem“). → Nakreslit vrácení se souhrnem a stav jen čtení v menu i na stránkách (A F13-1, F13-3; B F13-2, F13-3).
9. [C, F03-1-co-pribylo-a-dotridit.png] „Od minulé návštěvy přibylo 6 plateb“ → u dvou lidí s jedním počítačem a štafetou je „návštěva“ nejistá kotva; kdo otevře aplikaci jen na chvíli, posune ji druhému. → Kotvit na poslední dotřídění (A „Od minulého dotřídění 3. 11.“) nebo poslední načtení výpisů (B).
10. [A, F11-1-hromadny-presun.png] „Které platby: Bez kategorie“ → přesun žije jen v Dotřídit, kde je výchozí výběr nezařazených; druhý příklad scénáře 1 (zařazené potraviny nad 500 Kč do nové kategorie Jídlo) i založení cílové kategorie z přesunu nejsou ukázané. → Převzít B: přesun nad všemi platbami, vypnutý přepínač „Přepsat i ručně zařazené“, a v cíli „Založit kategorii“.
11. [A, F12-1-trideni-ve-dvou.png] „Větší písmo pro dva: zapnuto“ → nový ovládací prvek bez opory ve scénáři (přiznáno); B a C splní „čitelné pro dva“ samotným rozvržením řádků. → Zvětšit písmo rozvržením Dotřídit, přepínač vypustit.
12. [C, F02-1-mesic-kteremu-chybi-vypisy.png] „Čísla za domácnost by bez Anny byla poloviční“ → nepravda (Anna má 50 000 ze 171 000 příjmů); věta, která má budit důvěru, podrývá zásadu „každé číslo má původ“. → „by vypadala menší, než jsou“ (B).
13. [Všechny, F9 a F2] díra 1 má druhou polovinu „účet, ke kterému nejsou výpisy vůbec, se nehlásí“ → žádný návrh neukazuje účet, který aplikace zná (třeba z převodů), ale nemá k němu žádný výpis. → Doplnit řádek v mřížce pokrytí „bez výpisů“ s radou, kde je stáhnout.

## Co přenést
- **B, F04-1-auta-a-oprava-alzy.png:** oprava v panelu nad Přehledem se štítky „dřív“ u každého čísla, které se pohnulo (Auta, společné, osobní, podíl), a věta „Alza zůstává mezi výdaji, jen se přesunula“. Do A jako náhrada samostatné stránky Auta, graf po měsících z A ponechat v panelu.
- **B, F11-1-nahled-dopadu.png:** výběr skupiny podmínkami nad všemi platbami (štítky „Bez kategorie“, „Částka do 200 Kč“, „+ Další podmínka“), náhled s obdobím „leden 2025 až listopad 2026“ a vypnutý přepínač „Přepsat i ručně zařazené“.
- **B, F06-1-rok-2025.png:** výpočet po řádcích se znaménky +, −, = ve stejné tabulce i pro příjmy bez DPH („příjmy včetně DPH − odvedené DPH = příjmy bez DPH“).
- **B, F05-1-rok-2025.png:** tabulka daní po druzích a po lidech (připraví i rozpad daní pro scénář 3).
- **B, F13-2-data-jsou-u-anny.png:** pruh „Data jsou u Anny … Načíst vrácená data“ přes celé okno, viditelný na každé stránce.
- **C, F01-1 a F05-1:** pruh „kam šel celý příjem“ (životní náklady, daně, uloženo, na běžných účtech, nevysvětleno), který ukazuje Přišlo = Odešlo + Zbylo jedním obrazem; nevysvětlený zbytek ponechat v legendě i při 0 Kč.
- **C, F12-1-trideni-ve-dvou.png:** založení kategorie v řádku s oblastí, pro koho a Společné / Osobní, a úvodní řádek „na začátku 41 plateb bez kategorie, 20 000 Kč“, který navazuje na § 11.
- **C, F11-1-hromadny-presun.png:** náhled dopadu rozložený po příjemcích s počty a částkami, které se sčítají do celku.
- **C, F00-1-mapa-aplikace.png:** otázka každé stránky jako věta („Platíme zhruba půl na půl?“) a Kategorie a Pravidla jako vlastní položky menu, protože scénář 1 s nimi pracuje průběžně.
- **C, F14-1-jeden-clovek.png:** Domácnost zůstává v patičce i jednomu člověku jako cesta k přidání druhého.
