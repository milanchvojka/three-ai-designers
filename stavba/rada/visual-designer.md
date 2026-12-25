# Vizuální designér: srovnání A, B, C

## Verdikt
Vzal bych A: má nejjasnější hierarchii (tři velká čísla s „−“ a „=“, pod nimi rozklad), drží jeden rám a jeden jazyk karet na všech dvaceti obrazovkách a jako jediný kreslí grafy, které otázku opravdu zodpoví (Auta po měsících s ryskou obvyklého a přerušovaným „před opravou“, školné jako jeden vyčnívající sloupec, pokrytí výpisy po měsících). Z B bych přenesl klid a řídkost (méně textu v kartách, větší řádky při třídění ve dvou), tabulku výpočtu se sloupcem operátorů a štítky „dřív …“ u čísel, která se právě změnila. Z C přímé popisky uvnitř podílových pruhů místo legendy, pruh pokrytí po měsících ve stavu „chybí výpisy“ a krokovník štafety u předání dat.

## Skóre (1 = nefunguje, 5 = výborné)
| Kritérium | A | B | C |
|---|---|---|---|
| Vizuální hierarchie (co je hlavní) | 5 | 4 | 3 |
| Typografie a čísla | 4 | 4 | 3 |
| Mezery, mřížka, seskupení | 4 | 4 | 4 |
| Barva s významem, kontrast | 4 | 3 | 3 |
| Grafy a vizualizace dat | 5 | 3 | 4 |
| Konzistence napříč obrazovkami | 5 | 3 | 3 |
| Držení výchozí sady (tokeny, komponenty) | 4 | 4 | 4 |
| Hustota a klid obrazovky | 3 | 5 | 4 |
| **Celkem za tvou roli** | **34 / 40** | **30 / 40** | **28 / 40** |

## Po obrazovkách

**F0 Mapa.** A: tři sloupce karet, barevné odznaky scénářů a cesty jako řady čipů se šipkami; přehledné, jen barvy scénářů (oranžová, růžová) se míjejí s barvami osob a dat jinde v aplikaci. B: nejčitelnější cesty (každý scénář svou kartou s číslem v kroužku), legenda tvarů nahoře. C: čtyři sloupce plus cesty dole, karta nese i otázku stránky; nejhustší, cesty v jednom řádku se tlačí k okraji.

**F1 Měsíc.** A: nejsilnější hierarchie: „171 000 Kč − 116 000 Kč = 55 000 Kč“ ve velkém, pod tím pruh „Kam se zbylých 55 000 Kč podělo“ se součtem vpravo, pod ním dvě karty. Obrazovka je ale plná až k okraji (rozbalená Auta s platbami a tabulka o pěti sloupcích), na první pohled tři otázky, ne jedna. B: tři stejně velké karty s kroužky „−“ a „=“, rozklad jako zarovnané řádky uvnitř karty; nejklidnější a čísla se čtou nejlépe, „Co je jinak“ je ale jen jeden řádek s pruhem a zbytek je text. C: jedna karta se třemi čísly a jedním pruhem přes celou šířku (odešlo + zbylo = přišlo); nápad dobrý, ale pruh má čtyři barvy a potřebuje legendu, tučné podnadpisy („jako obvykle“, „40 000 Kč z toho uloženo“) soupeří s velkým číslem a v kartě Kdo nesl se zlomilo číslo „20 / 000“ na dva řádky.

**F2 Chybí výpisy.** A: teplé upozornění (`warning`) se třemi očíslovanými kroky, čísla nahrazená šedým „zatím nelze sečíst“, pokrytí září až listopad se šrafou; jasné a nestraší. B: upozornění v neutrální šedé, ne v barvě varování, takže nekřičí, ale ani se neodliší od řádku „Od minula přibyly“ hned pod ním; „chybí Anna“ místo čísla je dobré. C: upozornění žluté, pod ním pokrytí a čárkovaný prázdný pruh místo čísel; prázdný čárkovaný obdélník vypadá jako nedokreslené místo, ne jako sdělení.

**F3 Dotřídit.** A: seznam vlevo, detail platby v panelu vpravo, ukazatel postupu nahoře; hustší, každý řádek je karta v ploše. B: jeden seznam s maximální šířkou, štítek „bez jména příjemce“ v řádku, vysvětlení přímo pod řádkem; nejčistší. C: záložky s počty a postup vpravo nahoře, řádek s osobou a účtem ve stejném sloupci; dobře zarovnané.

**F4 Oprava na místě.** A: sloupcový graf Auta po měsících s přerušovanou ryskou obvyklého a přerušovaným obrysem „před opravou“, vedle tabulka „Co oprava změnila“ (staré šedé → nové tučné); nejlepší obrazovka celé sady. B: panel přes Přehled, změněná čísla nesou štítky „dřív 87 160 Kč“; účinné, ale hlavička stránky se při otevřeném panelu zmenší (menší nadpis, posunuté ovládání), takže rám se mění. C: velké „10 810 Kč“ a vedle šedé „14 300 Kč“, pruh s ryskou, potvrzení s „87 160 → 83 670 Kč“; jasné, ale bez kontextu měsíců.

**F5 Rok.** A: stejná šablona jako F1 (opakovatelnost je silná), pod ní tři karty: rozpis výdajů, příjmy bez DPH, Zbylo po měsících se zářím zvýrazněným oranžově. Oranžová ale na téže obrazovce znamená i XTB v pruhu nahoře. B: tři karty jako F1, rozpis po lidech v kartách, tabulka daní podle druhu; přehledné, bez grafu v čase. C: tři čísla, pruh, tabulka Po lidech bez „Kč“ (na F1 s „Kč“), tedy dvě konvence zápisu částek.

**F6 Kdo co nese.** A: odpověď větou ve velkém, dva podílové pruhy vedle sebe, tabulka výpočtu „zaplatil + poslal − dostal = nesl“, dole převody a spoření; jasné, ale tři úrovně karet pod sebou jsou dlouhé. B: stejná věta, pruhy bez karty, tabulka výpočtu se sloupcem operátorů a se dvěma bloky (nesl ze svého, příjmy bez DPH) a šedým sloupcem Celkem; nejlépe čitelný výpočet. C: věta, pruhy s popisky přímo uvnitř (nejméně legendy), tabulka s „+ 220 000“; čisté. Bílý text na `person-1` (purpurová) je na hraně kontrastu 4,5 : 1.
Stav „chybí výpisy“: A opakuje „čeká na výpis Anny“ a „chybí listopad“ kurzívou osmkrát, tabulka se mění v šum. B dává u Bena místo čísel vodorovnou čárku, což se čte jako nula nebo „nic“ (zásada 6). C nahrazuje tabulku pokrytím po měsících se šrafou u Anny a odkazem „Kdo co nese za leden až říjen“; vizuálně nejlepší řešení stavu.

**F7, F8.** A F7: seznam převodů vlevo, „Jak se změní“ se třemi sloupci (bez označení, teď, oba dárky) vpravo; dobře, jen čísla a procenta ve dvou řádcích na buňku jsou drobná. B F7: radio v panelu, tabulka se štítky „dřív“; C F7 přepínač Na domácnost | Nebyl v panelu a řádek „590 000 · 66 % → 570 000 · 63 %“. A F8: tabulka oblastí s dvoubarevnými pruhy a vedle karta dětí s minigrafem roku, kde září vyčnívá; školné vidět okem. B F8 a C F8: děti rozbalené v řádku tabulky; C přidává šedé minipruhy pro každé dítě, B kartu „Školné starší dcery 36 000 Kč“ vedle.

**F9 Výpisy.** A: tři dlaždice (Načteno, Čeká, Zařazeno), červený řádek chyby souboru, mřížka pokrytí 13 měsíců × 3 účty se šrafou a slovy vpravo; nejlepší pokrytí. B: pruh pokrytí jako souvislá čára s legendou o třech stavech („výpisy končí“ světle modře) a šrafou hnědočernou místo žluté jako jinde; legenda navíc. C: seznam souborů se stavem, dvě karty, pokrytí za tři měsíce stejné jako na F2; konzistentní s F2.

**F10, F11.** A F10: tabulka s poli zarovnanými vpravo, štítky „zadáno ručně“ a „ze souboru“, historie zápisů; čisté. B F10: totéž, štítek „ze souboru“ ve fialovém (`info`), „ručně“ obrysově. C F10: čísla v polích zarovnaná doleva, v ostatních sloupcích vpravo; ve sloupci částek to rozbíjí osu. F11: A panel s filtry a souhrnem „Zasáhne 148 plateb za 14 860 Kč“ v šedém bloku; B panel s tabulkou dopadu a přepínačem „Přepsat i ručně zařazené“; C tři očíslované kroky na stránce (vyberte, co to zasáhne, přesunout do), nejsrozumitelnější postup.

**F12 Třídění ve dvou.** A: větší písmo v řádcích, panel nové kategorie vpravo; čitelné i z dálky. B: velmi řídké, dva řádky a rozbalený výběr s „Vytvořit kategorii“; pro dva nejčitelnější. C: rozbalený řádek s formulářem nové kategorie uvnitř seznamu; hustší, ale vše na místě.

**F13 Předání.** A: stav „Data jsou u Anny“ jako modrofialový pruh v obsahu stránky, zamčené ovládání (šedé, se zámkem), v menu „Data jsou u Anny“ se zámkem; nejpromyšlenější zobrazení jen-ke-čtení. B: žlutý pruh přes celé okno nad hlavičkou, nový prvek mimo sadu, ale nepřehlédnutelný. C: stránka Domácnost s pruhem a krokovníkem Předat → U Anny → Vrátit; srozumitelný stav, ale jen na jedné stránce.

**F14 Jeden člověk.** A: totéž co F1 bez volby osoby, místo Kdo nesl karta Účty mimo výpisy; nic prázdného. B: totéž co F1, karta Přišlo má po odebrání osob prázdnou spodní polovinu. C: totéž, pruh má pět segmentů a číslo „+11 / 500“ je zlomené na dva řádky.

## Nálezy podle závažnosti

1. [C, F01-1, F14-1] „zaplatila 54 000 − dostala od Bena 20 / 000“, „na běžném účtu +11 / 500“ → částka zlomená přes řádek, číslo se nedá přečíst jako celek. → Nezlomitelná mezera mezi řády (U+00A0 nebo U+202F) ve všech částkách, sloupec s částkou bez zalamování.
2. [A, F05-1] oranžová pro „XTB Bena (mimo výpisy)“ v pruhu a oranžová pro září v grafu „Zbylo po měsících“ na téže obrazovce; [A, F08-1] oranžová znovu pro září → jedna barva, dva významy. → Zvýraznění vybočení řešit tónem téže barvy dat (`data` proti `data-soft`) nebo popiskem; oranžovou (`chart-2`) nechat jen pro XTB.
3. [B, F04-1, F07-1, F11-1] nadpis „Přehled“, „Kdo co nese“, „Platby“ se při otevřeném panelu zmenší a ovládání se posune doleva → stejná stránka má dva rámy, oko ztratí orientaci. → Hlavička stránky stejná s panelem i bez něj; panel jen zúží obsah.
4. [A, F06-2] „čeká na výpis Anny“ a „chybí listopad“ osmkrát kurzívou v tabulce → šum, který přehluší hlavní sdělení upozornění. → Tabulku ve stavu „chybí“ nahradit jedním řádkem slovy a pruhem pokrytí po měsících (jako C F06-2), nebo jedno sdělení přes celou šířku řádku.
5. [B, F06-2] vodorovná čárka ve sloupci Ben místo čísel → čárka v číselném sloupci se čte jako nula nebo „nic“, porušuje zásadu nejistoty slovy. → Napsat slovy („neukazuje se, dokud chybí Anna“) přes celý řádek.
6. [C, F05-1, F06-1, F08-1 proti F01-1] „1 452 000“, „380 000“ bez „Kč“ v tabulkách, s „Kč“ ve velkých číslech a kartách → dvě konvence zápisu částek. → Buď vždy „Kč“, nebo „Kč“ jen v hlavičce sloupce, a to stejně na všech obrazovkách.
7. [A, F01-1] rozbalená Auta s platbami, pruh rozdělení a tabulka o pěti sloupcích na jedné obrazovce → hlavní stránka měsíce je plná až k okraji, chybí jí řídkost, kterou zadání chce. → Platby Aut nechat sbalené (jeden řádek s pruhem a rozdílem jako B), tabulku Kdo nesl zjednodušit na dva řádky s pruhem jako B F01-1.
8. [C, F01-1] pruh „Životní náklady · Daně · Uloženo · Na běžných účtech“ ve dvou modrých a dvou zelených, popisky „odešlo 116 000 Kč“ a „zbylo 55 000 Kč“ pod osou → graf potřebuje legendu i výklad, kam patří čtyři segmenty. → Pruh jen pro rozklad Zbylo (jako A) nebo maximálně dvě barvy s popisem přímo v segmentu.
9. [B, F02-1] „Listopad zatím není celý …“ v šedém poli, hned pod ním šedé pole „Od minula přibyly 2 platby“ → upozornění a informační řádek vypadají stejně, varování se ztratí. Na F13-2 přitom B žlutý pruh používá. → Upozornění na chybějící data vždy tokenem `warning` (jako A F02-1, C F02-1).
10. [C, F10-1] „410 000 Kč“ v poli zarovnané doleva, „398 000“ vlevo od něj zarovnané vpravo → sloupec částek nemá jednu osu. → Pole s částkou zarovnat vpravo, s tabulkovými číslicemi.
11. [B, F09-1] legenda „pokryto výpisy · výpisy končí · mezera“ a šrafa hnědočerná → tři stavy tam, kde stačí dva, a šrafa jinak než na F02-1 (pruh) a v sadě. → Dva stavy (máme, chybí), šrafa tokenem `warning`, slova u řádku.
12. [A, F03-1, F07-1, F11-1] každý řádek seznamu je karta s okrajem uvnitř plochy, zvýrazněný řádek je karta se šedým pozadím a další kartou uvnitř („I podobné …“) → karty v kartách, víc rámečků než obsahu. → Řádky oddělit čarou jako tabulku (B F03-1), zvýraznění jen pozadím.
13. [C, F06-1] „Ben 63 % · 570 000 Kč“ bílým písmem v purpurovém `person-1` → kontrast kolem hranice 4,5 : 1 drobným písmem. → Ověřit; při nesplnění popisek nad nebo pod pruh, nebo tučnější a větší.
14. [C, všechny] štítek rámu „F1“ až „F14“ v pravém horním rohu na hraně okna, rám okna s tenkým okrajem → působí ořezaně. Kosmetické, nemění funkci.
15. [B, F14-1] karta „Přišlo“ bez rozpisu po lidech má prázdnou spodní polovinu, karty vedle plné → nevyvážená trojice. → Výšku karet řídit obsahem, nebo do Přišlo dát srovnání s obvyklým jako řádek.

## Co přenést

- **B, F06-1:** tabulka výpočtu se sloupcem operátorů (+, −, =), čarou nad součtem a šedým sloupcem Celkem; do stejné tabulky i odvození příjmu bez DPH. Do A F06-1 místo současné tabulky.
- **B, F04-1 a F07-1:** malé štítky „dřív 87 160 Kč“ pod číslem, které se právě změnilo; do A F04-1 a F07-1 jako doplněk tabulky „Co oprava změnila“ přímo u dotčených čísel na stránce.
- **B, F01-1:** kroužky „−“ a „=“ mezi kartami a rozklad jako zarovnané řádky label / částka; „Co je jinak“ sbalené na jeden řádek s pruhem a ryskou. Do A F01-1 pro řídkost.
- **B, F12-1:** větší řádky a jen dva sloupce informace při třídění ve dvou.
- **B, F03-1:** seznam jako řádky oddělené čarou v jedné kartě místo karet v kartě.
- **C, F06-1:** popisky „Ben 63 % · 570 000 Kč“ přímo v segmentu podílového pruhu (s ověřeným kontrastem), legenda odpadne.
- **C, F06-2:** ve stavu „chybí výpisy“ místo tabulky slov pruh pokrytí po měsících roku se šrafou a odkaz „Kdo co nese za leden až říjen 2026“.
- **C, F11-1:** hromadný přesun ve třech očíslovaných krocích (Vyberte platby, Co to zasáhne, Přesunout do) s velkým „214 plateb · 18 460 Kč“.
- **C, F13-1:** krokovník štafety Předat → U Anny (teď) → Vrátit; do A F13-2 místo seznamu čtyř kroků.
- **C, F08-1:** šedé minipruhy pro každé dítě v rozbaleném řádku Děti; v A F08-1 by sjednotily tabulku a kartu dětí.
- **A zachovat:** šablonu F1 = F5 = F14 (tři velká čísla, pruh „Kam se zbylých … podělo“ se součtem vpravo), graf Auta po měsících s ryskou obvyklého a obrysem „před opravou“ (F04-1), mřížku pokrytí po měsících (F09-1), zamčené ovládání se zámkem a stav v menu u „Data jsou u Anny“ (F13-1).
