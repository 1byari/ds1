# Datové struktury I · NTIN066

**[Otevřít skripta](https://1byari.github.io/ds1/)** · [12 vypracovaných zkouškových otázek](https://1byari.github.io/ds1/10-00.html)

Neoficiální studijní materiály pro zimní semestr 2026/27 na MFF UK. Devět kapitol sleduje pořadí přednášek L01–L09. Desátá kapitola obsahuje zadání a studijní odpovědi. Odpovědi nejsou oficiálním řešením zkoušky.

## Prameny a licence

- [Jiří Fink, Datové struktury I](https://ktiml.mff.cuni.cz/~fink/teaching/data_structures_I/2627zs/index.html) · přednášky, obrázky a zadání zkoušky. Přednášky a jejich úprava jsou dostupné pod [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Úprava zahrnuje členění, přepis, výřezy a doprovodné vysvětlení.
- [Martin Mareš, Lecture notes on data structures](https://mj.ucw.cz/vyuka/dsnotes/) · doplňující výklad a podklad k otázce 12.
- [BI-AG1](https://truepeak78.github.io/ag1/) · vzor uspořádání a vzhledu. Web byl vytvořen pomocí [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Lokální čtení a úpravy

Po stažení repozitáře otevřete `docs/index.html`. Pro čtení bez připojení ponechte složku `docs` pohromadě.

Zdrojové soubory jsou v `src`. Odpovědi upravujte v `src/odpovedi`. Pro sestavení s Pythonem 3.12 spusťte z kořene repozitáře

```sh
python3 -m pip install -r src/requirements.txt
python3 src/zkouska.py
python3 -m mkdocs build -f src/mkdocs.yml -d "$PWD/docs"
touch docs/.nojekyll
```

GitHub Pages publikuje složku `docs` z větve `main`.

## Ústní zkouška

[Přehled otázek](https://1byari.github.io/ds1/10-00.html) odkazuje na 123 doplňujících otázek k procvičení. Jsou sestavené podle uvedených podkladů. Nejde o oficiální seznam doplňujících dotazů vyučujícího.

Rozšíření jednotlivých odpovědí jsou v `src/odpovedi/doplnky`. Po výkladu následují řádky ve formátu `?přednáška:strana|otázka|odpověď`. Písmeno M označuje poznámky Martina Mareše. Po změně zdrojových textů spusťte výše uvedený postup sestavení.
