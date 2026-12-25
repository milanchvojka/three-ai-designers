# Three AI designers, one brief

A bilingual case study by [Milan Chvojka](https://www.linkedin.com/in/milan-chvojka-382a9b18/). Three AI design tools got the same brief, the same data and the same component set, and a panel of AI roles compared the results blind.

**Read it:** https://milanchvojka.github.io/three-ai-designers/ (Czech) · https://milanchvojka.github.io/three-ai-designers/en/ (English)

The screens show Finance Inspector, a desktop app started by Petr, who still contributes to it. All data on the screens is made up.

## Jak je repo uspořádané

- `docs/` hotový web, odtud ho zveřejňuje GitHub Pages. HTML se generuje, `style.css`, `head.js` a `lightbox.js` se píší ručně.
- `stavba/` generátor stránek, překlady, zprávy rady, kontrola a testy
- `obrazovky/` zdroje anglických obrazovek
- `pozadi/` vyzkoušené vzory pozadí, vedle sebe jsou v `pozadi-varianty.pen`

## Úprava webu

```
cd stavba && python3 build.py && python3 kontrola.py
```

Stavba skončí chybou, když některé větě chybí anglický překlad. Skutečná jména, která se na web nesmí dostat, patří do `stavba/soukroma-slova.txt` (jedno na řádek, soubor není v gitu).

Obrázky, které sítě ukážou u sdíleného odkazu (`docs/img/nahled-cs.jpg` a `nahled-en.jpg`), se fotí z `stavba/nahled.html` příkazem `./scripts/snimky.sh`.

Testy: jednou `bun install`, pak z kořene repa `./scripts/run-e2e.sh`. Snímky stránek se uloží do `snimky/`.
