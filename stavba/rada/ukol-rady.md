# Úkol pro člena rady: srovnání tří návrhů naslepo

Jsi člen rady, která srovnává tři návrhy obrazovek aplikace Finance Inspector (verze 1, peníze domácnosti). Návrhy jsou označené **A**, **B** a **C**. Nevíš, kdo je nakreslil ani čím, a nemáš to zjišťovat.

## Co čteš (a nic jiného)

1. Svou roli: soubor s popisem role uvedený v tvém zadání.
2. Zadání návrhu (česká část). Klíčové jsou § 4 (scénáře a tabulky kroků), § 7 (čísla), § 8 (díry 1 až 7), § 9 (zásady), § 10 (omezení), § 11 (ukázková data), § 12 (rámy F0 až F14 a otázka každého) a § 14 (jak srovnáváme).
3. Návrhy: složky A, B a C. V každé složce jsou obrázky obrazovek (PNG 1280 × 800) a `texty.md` s popisy a otázkami návrháře. Prohlédni si **každý obrázek** (nástroj Read umí PNG zobrazit), ne jen texty.

**Nečti nic jiného:** žádné zdrojové soubory návrhů, nic mimo složky návrhů, žádnou historii verzí, nic z repozitářů nástrojů ani z předávek, žádné snímky dnešní aplikace, žádné scénáře. Kdyby ses někde dozvěděl, čím který návrh vznikl, srovnání by ztratilo smysl.

## Jak hodnotíš

Díváš se očima své role. Nezdržuj se drobnostmi (pixel, odstín), hledej, co má na člověka a na rozhodnutí největší dopad. Počet nálezů je na tobě. Když u návrhu něco chybí nebo je ořezané, řekni to, ale neber to za hlavní věc, pokud to nemění, jestli obrazovka funguje.

Projdi scénáře v pořadí **6, 2, 1, 4** krok po kroku (tabulky v § 4) a u každého návrhu odpověz:
1. Kde člověk začne a je to zřejmé?
2. Kolik kroků do cíle?
3. Je díra z § 8 zavřená? ano / z části / ne
4. Porušuje něco § 7, § 9 nebo § 10?
5. Přečte to Anna bez výkladu?

Pak celkem za návrh:
- unese mapa (F0) scénáře 3 a 5 a Petrovy funkce bez předělávky?
- dává smysl jednomu člověku (F14)?
- sčítají se čísla a sedí na § 11? (přepočítej aspoň hlavní čísla F1, F5, F6)
- kolik otázek návrh nechal otevřených a jak rozumně rozhodl ostatní? Vymyšlená čísla, která zadání nedává, nejsou chyba, pokud jsou přiznaná; nepřiznaná nebo v rozporu s § 11 ano.

## Výstup

Zapiš celý výstup do souboru se jménem své role v tomto tvaru, česky, bez dlouhých pomlček, bez meta-komentářů:

```
# <Role>: srovnání A, B, C

## Verdikt
Tři věty: který návrh bys vzal, proč, a co z ostatních přenést.

## Skóre (1 = nefunguje, 5 = výborné)
| Kritérium | A | B | C |
|---|---|---|---|
| Scénář 6 (měsíc) | | | |
| Scénář 2 (rok, kdo co nese) | | | |
| Scénář 1 (úklid po roce) | | | |
| Scénář 4 (Anna třídí svoje) | | | |
| Díry z § 8 zavřené | | | |
| Čísla sedí na § 11 | | | |
| Čitelnost pro Annu bez výkladu | | | |
| Mapa unese scénáře 3, 5 a Petrovy funkce | | | |
| Jeden člověk (F14) | | | |
| **Celkem za tvou roli** | | | |

## Po scénářích
Krátce, scénář po scénáři, odpovědi na otázky 1 až 5 pro A, B, C.

## Nálezy podle závažnosti
Číslované, nejzávažnější první. Každý: [návrh, soubor obrázku] „citace z obrazovky nebo textu“ → problém → návrh.

## Co přenést
Konkrétní řešení z návrhů, která by měl vítěz převzít (návrh, soubor, co přesně).
```

Do odpovědi (mimo soubor) napiš jen verdikt a řádek „Celkem za tvou roli“.
