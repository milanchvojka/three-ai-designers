# Tech lead: srovnání A, B, C

## Verdikt
Vzal bych A: jako jediný prošel všechny čtyři scénáře rámy, které se dají postavit nad dnešním modelem (výpisy jako pravda, rozhodnutí v malých JSON souborech). Čísla má proti § 11 bez rozporu a předání dat kreslí celé, i s kontrolou „u mě se mezitím nic nezměnilo“. Z B bych přenesl ohlášené učení s volbou „Jen tahle platba“ (místo výjimky pro Alzu, kterou si A vymýšlí), řádky „dřív“ u změněných čísel a pruh „jen čtení“ přes celé okno. Z C bych vzal náhled hromadného přesunu po příjemcích, založení kategorie v řádku rovnou s oblastí a pro koho, výsledek načtení po souborech a nouzové „vzít data zpět bez souboru“.

## Skóre (1 = nefunguje, 5 = výborné)
| Kritérium | A | B | C |
|---|---|---|---|
| Scénář 6 (měsíc) | 5 | 4 | 4 |
| Scénář 2 (rok, kdo co nese) | 5 | 4 | 4 |
| Scénář 1 (úklid po roce) | 5 | 3 | 4 |
| Scénář 4 (Anna třídí svoje) | 4 | 4 | 3 |
| Díry z § 8 zavřené | 5 | 4 | 4 |
| Čísla sedí na § 11 | 5 | 3 | 4 |
| Čitelnost pro Annu bez výkladu | 4 | 4 | 4 |
| Mapa unese scénáře 3, 5 a Petrovy funkce | 5 | 4 | 4 |
| Jeden člověk (F14) | 5 | 2 | 3 |
| **Celkem za tvou roli** | **4,8** | **3,6** | **3,8** |

## Po scénářích

### Scénář 6 (jednou za měsíc)
- **A.** (1) Začíná na Měsíci, výchozí stránce, a hned nahoře je pruh „Od minula přibylo 6 plateb … Dotřídit 6 plateb“. Je to zřejmé. (2) Dotřídit 1, oprava Alzy 2 (rozbalit Auta, Změnit kategorii), zapsat hodnoty 1. Celkem kolem pěti kliknutí. (3) Díra 3: ano, Zbylo je rozložené 30 000 + 10 000 + 15 000 + 0, XTB je mezi uloženým. Díra 1: ano (F2: „zatím nelze sečíst“, mřížka výpisů, tři kroky nápravy). (4) Nic neporušuje; „Co oprava změnila“ (F4) ukazuje, že životní náklady zůstaly 102 000. (5) Ano, rovnice „přišlo − odešlo = zbylo“ se čte sama.
- **B.** (1) Přehled, pruh „Od minula přibylo 6 plateb … Anna 4, Ben 2“. Zřejmé. (2) Stejně krátké; oprava Alzy probíhá v panelu vedle Přehledu (F4), takže je vidět přepočet obou čísel naráz. (3) Díra 3: ano. Díra 1: ano, a navíc „Ukázat jen Bena“. (4) Odešlo v F1 není rozdělené po lidech, jen po druzích; pro měsíc to stačí. (5) Ano, karty jsou nejčistší ze tří.
- **C.** (1) Měsíc, pruh nahoře s Dotřídit i „Zapsat k 30. 11.“ vedle sebe. Zřejmé. (2) Oprava vede přes stránku Auta s panelem (F4), o krok víc než B. (3) Díra 3: ano; jeden pruh „kam šel celý příjem“ (102 + 14 + 40 + 15 = 171). Díra 1: ano. (4) Nic. (5) Ano.

### Scénář 2 (rok, kdo co nese)
- **A.** (1) Rok v menu (F5), pak Kdo co nese (F6). (2) Rok → Kdo co nese → Převody → označit dárek → zpět: 4 až 5 kroků. (3) Díra 2: ano (celý výpočet, převody s volbou „Nebyl na domácnost“, tři stavy výpočtu v F7). Díra 4: ano (DPH v příjmu, příjmy bez DPH, daně po druzích). Díra 5: ano (F8, každé dítě, zářijový sloupec školného). (4) Popisek „Nevysvětleno: výběry hotovosti“ tvrdí příčinu, kterou § 11 nedává (A to přiznává v otázce 17). Jen A má vývoj v čase („Zbylo po měsících“), který tabulka scénáře žádá. (5) Ano.
- **B.** (1) Přehled přepnutý na rok 2025, pak Kdo co nese. (2) Podobně. (3) Díra 2: ano; tabulka v F6 má i řádky „příjmy včetně DPH − odvedené DPH = příjmy bez DPH“, nejprůhlednější výpočet ze tří. Díra 4: ano. Díra 5: z části, protože nastavení oblasti a pro koho u kategorie nikde není (otázka 38) a nová kategorie v F12 dostane jen druh. (4) Vývoj tří čísel v čase chybí. (5) Ano.
- **C.** (1) Rok (F5), Kdo co nese (F6). (2) Podobně. (3) Díra 2: ano. Díra 4: ano (tabulka po lidech v F5). Díra 5: ano (F12 zakládá kategorii s oblastí a pro koho). (4) Vývoj v čase chybí (otázka 27). (5) Ano.

### Scénář 1 (úklid po roce)
- **A.** (1) Výpisy (F9): „34 z 35 souborů“, „412 plateb“, „82 % peněz“, chybný `fio-2026-03.pdf` s konkrétní nápravou, mřížka měsíců po účtech. Přesně to, co scénář žádá. (2) Výpisy → Dotřídit od největších → Hromadně přesunout (panel s kritérii a náhledem) → Přesunout → Vrátit přesun. (3) Díra 1: ano. Díra 6: ano. (4) Nic. Náhled „ručně zařazených 0“ ochranu ve skutečnosti nevyzkouší, protože výběr bere jen nezařazené. (5) Ano.
- **B.** (1) F9 je měsíční donačtení dvou souborů, ne úklid po roce: chybí stav „něco se nenačetlo“ i velký rozsah práce. (2) Hromadný přesun žije v Platbách a skupina se vybírá podmínkami jako čipy; to jako jediné jasně unese i druhý příklad scénáře (zařazené potraviny nad 500 Kč). (3) Díra 1: ano. Díra 6: ano. (4) Čísla F11 jsou v rozporu s § 11 (viz nálezy). (5) Ano.
- **C.** (1) F9 je také měsíční donačtení, ale ukazuje výsledek u každého souboru včetně „už načtený dřív, přeskočen; nic se nezdvojilo“. (2) Roztřídit → záložka Hromadný přesun → tři očíslované kroky → potvrzení s Vrátit. (3) Díra 1: ano. Díra 6: ano; náhled po příjemcích je nejlepší ze tří. (4) Nic. (5) Ano.

### Scénář 4 (Anna třídí svoje)
- **A.** (1) Dotřídit s přepínačem Anna (F12), nebo Předat data v patičce. (2) Předání: Uložit data pro Annu → u Anny → Načíst data od Anny → Načíst a pokračovat. Kreslí všechny tři stavy. (3) Díra 7: ano; zamčená tlačítka se zámkem, položka menu „Data jsou u Anny“ a shrnutí změn před načtením. (4) „Větší písmo pro dva“ je nový přepínač bez opory ve scénáři. Slib „ukázala by obě verze vedle sebe, platbu po platbě“ je drahý a při štafetě zbytečný. (5) Ano.
- **B.** (1) Dotřídit s osobou Anna, nebo Předat data. (2) Tři stavy předání nakreslené; pruh přes celé okno je nejsilnější signál „jen čtení“. (3) Díra 7: ano. (4) Nic. (5) Ano.
- **C.** (1) Roztřídit s osobou Anna, nebo Domácnost. (2) Nakreslený je jen stav „u Anny“ na Benově počítači; předání ani vrácení se shrnutím změn nakreslené nejsou, pouze popsané ve třech kartách. (3) Díra 7: z části. (4) Stav „jen čtení“ je podle otázky 26 jen na Domácnosti. (5) Ano.

## Nálezy podle závažnosti

1. [A, B, C, F13] „jeden soubor zamčený heslem“ → Předání je nejdražší a nejrizikovější kus verze 1 a žádný návrh neříká, z čeho se balík skládá a co zamyká. Na flashce budou všechny surové výpisy domácnosti. „Bez hesla ho nikdo neotevře“ je slib bezpečnosti, který stojí na skutečném šifrování (odvození klíče z hesla a autentizované šifrování), a zapomenuté heslo pak nejde obnovit. Zámek „jen čtení“ musí platit ve vrstvě, která zapisuje stavové soubory, ne jen v zašedlých tlačítkách. Anna jede na Windows, kde aplikace ještě neběžela. → Návrh: balík = stavové soubory + výpisy, které druhý nemá. Zamyká se jen zápis stavu, přidávat výpisy jde dál (výpisy jsou pravda a nekonfliktují). Při předání se uloží otisk stavu a při vrácení se kontroluje, že se u předávajícího nic nezměnilo (A to v F13-3 ukazuje). Musí existovat nouzové „vzít zpět bez souboru“ s varováním, jak má C. Porovnání „platbu po platbě“ z A vyřadit.

2. [C, F14] „Poslal jiným lidem 20 000 Kč“ stojí v Odešlo → U jednoho člověka C potichu mění definici Výdajů z § 7 (životní náklady + daně) a převod na druhého člověka započítává jako útratu. To je přesně druh změny, který posune, co se počítá jako výdaj, a návrh nemá (§ 15). → U jednoho člověka buď převod jinému člověku zařadit kategorií jako kteroukoli platbu, nebo ho ukázat ve Zbylo jako nevysvětlený zbytek, ale nedefinovat Odešlo znovu.

3. [B, F11-1 a F11-2] „84 plateb · 7 950 Kč … leden 2025 až listopad 2026“, „zbývá 46 plateb nad 200 Kč, celkem 21 300 Kč“ → Nezařazených je tedy celkem 29 250 Kč za období, které podle § 11 obsahuje jen za rok 2025 30 000 Kč bez kategorie, plus 2 840 Kč za listopad 2026. Vymyšlené číslo, které odporuje dodaným datům. → Odvodit z § 11 (alespoň 32 840 Kč) nebo zvolit období mimo rok 2025.

4. [B, F14-1] „Výpisy všech účtů za celý listopad … Přišlo 171 000 Kč“ → Jednočlenná domácnost ukazuje čísla obou lidí (otázka 37 to přiznává). Rám tak nedokazuje, že výpočty bez druhého člověka fungují: co se stane s převodem 20 000 Kč Anně, s Anninými příjmy, s „Nevysvětleno“. → Přepočítat na Benovy účty jako A (121 000 − 49 500 = 71 500).

5. [A, F04-1; B, F04-1; C, F04-1] „Další platby od Alzy se tím nezařadí, Alza prodává různé věci“ / „Další platby z Alzy půjdou taky do Dárků“ / „Platí jen pro tuto platbu“ → Tři různá pravidla učení. A potichu vynechá jeden obchod, což je skryté pravidlo, které nikdo neuvidí ani nepřepne. C učí jen na stránce Roztřídit, ne v panelu, takže tentýž výběr kategorie se chová na dvou místech různě. B učí vždy a ohlásí to s volbou „Jen tahle platba“. → Vzít B: jedno chování všude, ohlášené, s jednou cestou zpět. Seznam „obchodů se vším“ nezavádět.

6. [A, B, C, F1, F5, F10] „XTB (mimo výpisy) 10 000 Kč“ mezi uloženým → Aby se platba z Fio na XTB počítala jako uložení, a ne jako výdaj, musí účet mimo výpisy nést číslo protiúčtu (nebo pravidlo), podle kterého se převod pozná. To je nový údaj v modelu, který žádný návrh nekreslí. Bez něj padne rozklad Zbylo. → Ve F10 doplnit k účtu mimo výpisy „platby na tento účet“ (číslo účtu nebo příjemce) a v F1 jednou větou říct, podle čeho se převod poznal.

7. [A, F05-1] „Nevysvětleno: výběry hotovosti 8 000 Kč“ → Nevysvětlený zbytek je dopočet (zbylo − uloženo − změna na běžných účtech), ne zjištěná příčina. Pohltí i účet, u kterého zůstatek neznáme. → Psát „nevysvětleno“ s nápovědou, co v tom může být, jako B („výběry hotovosti a podobně“). Pokud chybí zůstatek některého běžného účtu, změnu na běžných účtech nedopočítávat a říct to slovy (§ 7).

8. [B, F11-1] „Přepsat i ručně zařazené“ (přepínač) → Hromadné přepsání ručních oprav je nejrizikovější hromadná změna. Výchozí vypnutí a Vrátit jsou správně. Vrátit ale musí být obráceným krokem nad nejnovějším souborem, ne snímkem, a odmítnout se, když se mezitím některá z oprav změnila. A a C tuto ochranu nekreslí vůbec, protože vybírají jen nezařazené. → Ponechat přepínač vypnutý. V náhledu ukazovat počet ručně zařazených zvlášť, i když je nenulový.

9. [A, C, F11] výběr jen „Bez kategorie“ → Druhý příklad scénáře 1 („potraviny nad 500 Kč do nové kategorie Jídlo“) potřebuje vybírat i zařazené platby a založit cíl za pochodu. Ani jeden rám to neukazuje. C to otázkou 24 přímo vylučuje. → Kritérium kategorie musí brát libovolnou kategorii a pole „Přesunout do“ musí umět „Založit kategorii…“.

10. [C, F13-1] „Stav ‚jen čtení‘ … nakreslený je jen na Domácnosti“ → U štafety je to nejdůležitější ochrana proti tichému přepsání. Na pracovních stránkách (Roztřídit, panel platby) v C chybí. → Převzít pruh přes celé okno z B nebo zámky u ovládacích prvků z A.

11. [A, F03-1] „Parkoviště jste dřív dávali do Aut. Dát do Aut“ → Návrh podle podobných plateb je nová heuristika nad rámec učení podle příjemce (A se ptá v otázce 12). → Ve verzi 1 nedělat; stačí učení podle stejného příjemce.

12. [C, F09-1] „už načtený dřív, přeskočen; nic se nezdvojilo“ → Aplikace soubory „nepřeskakuje“: při každém skenování čte všechny a překryvy sjednotí podle id platby. Text slibuje model, který neexistuje, a u výpisu se stejným jménem a jiným obsahem by lhal. → „Překrývá se s dřívějšími výpisy; nic se nezdvojilo.“

13. [C, F00-1] „K proplacení … zobrazí se, jen když ho domácnost zapne“ → Nový přepínač v Nastavení, který zadání nechce; Petrovy funkce se mají jen umístit. → Nechat položku viditelnou jako dnes.

14. [A, F07-1] „Na domácnost se počítá 240 000 − 20 000 dárky = 220 000 Kč“ ve stavu „teď (1 dárek)“ → Věta popisuje konečný stav, ne ten aktuální (230 000). Drobnost, ale v rámu, který má výpočet vysvětlovat. → Psát podle aktuálního stavu, jako B.

## Co přenést
- **B, F04-1 a F03-1:** ohlášené učení příjemce „Další platby z Alzy půjdou taky do Dárků“ s tlačítkem „Jen tahle platba“, stejně v Dotřídit i v panelu. Nahradí výjimku pro Alzu z A.
- **B, F04-1 a F07-1:** štítky „dřív 87 160 Kč“ přímo u čísel, která se pohnula, a čára u změněných řádků výpočtu.
- **B, F13-2:** pruh „Data jsou u Anny … Tady se jen čte“ přes celé okno s „Načíst vrácená data“; doplní zámky z A.
- **B, F06-1:** řádky „příjmy včetně DPH − odvedené DPH = příjmy bez DPH“ ve stejné tabulce jako výpočet nesl ze svého.
- **B, F02-1:** tlačítko „Ukázat jen Bena“ v neúplném měsíci.
- **C, F11-1:** náhled hromadného přesunu rozpadlý po příjemcích (Kavárna Místo 38 plateb…), aby bylo vidět, co přesně se přesune.
- **C, F12-1:** založení kategorie v řádku rovnou s Oblastí, Pro koho a Společné | Osobní, aby se nová kategorie hned správně počítala v F8.
- **C, F09-1:** seznam souborů s výsledkem a obdobím u každého (s opraveným textem o překryvu, nález 12).
- **C, F13-1:** varování „Kdyby Ben vzal data zpět bez Annina souboru…“ jako nouzová cesta při ztracené flashce.
- **C, F04-1:** věta o původu „předtím Auta (podle kategorie banky)“ v panelu platby.
