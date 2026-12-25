# Datové struktury I · NTIN066

**[Otevřít skripta](https://1byari.github.io/ds1/)** · [12 zkouškových otázek](https://1byari.github.io/ds1/10-00.html)

Neoficiální studijní materiály pro zimní semestr 2026/27 na MFF UK. Devět kapitol sleduje pořadí přednášek L01–L09. Desátá kapitola obsahuje zadání a výběr z kapitol 1–9. U otázky 12 je zatím jen zadání. Odpovědi nejsou oficiálním řešením zkoušky.

## Prameny a licence

- [Jiří Fink, Datové struktury I](https://ktiml.mff.cuni.cz/~fink/teaching/data_structures_I/2627zs/index.html) · přednášky, obrázky a zadání zkoušky. Přednášky a jejich úprava jsou dostupné pod [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Úprava zahrnuje členění, přepis, výřezy a doprovodné vysvětlení.
- [Martin Mareš, Lecture notes on data structures](https://mj.ucw.cz/vyuka/dsnotes/) · doplňující četba v kapitolách 1–9. Do odpovědí se nepřebírá.
- [BI-AG1](https://truepeak78.github.io/ag1/) · vzor uspořádání a vzhledu. Web byl vytvořen pomocí [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Lokální čtení a úpravy

Po stažení repozitáře otevřete `docs/index.html`. Pro čtení bez připojení ponechte složku `docs` pohromadě.

Zdrojové soubory jsou v `src`. Pro sestavení s Pythonem 3.12 spusťte z kořene repozitáře

```sh
python3 -m pip install -r src/requirements.txt
python3 src/zkouska.py
python3 -m mkdocs build -f src/mkdocs.yml -d "$PWD/docs"
touch docs/.nojekyll
```

GitHub Pages publikuje složku `docs` z větve `main`.

## Jak se skládá kapitola 10

Zadání jsou v `src/odpovedi/otazky.txt`. Osnova `PLAN` v `src/zkouska.py` určuje pořadí témat ze zadání. Každé téma spojuje popis struktury nebo algoritmu s příslušnými tvrzeními, důkazy a rozborem složitosti. Společné pojmy uvádíme jednou před prvním použitím. Zápis `4.24:1` vybírá první blok ze strany 24 čtvrté přednášky, `4.26` celou stranu a `5.9:0` obrázek před prvním blokem. Výběr `6.17@polynom` odkazuje na krátké zpracování konkrétní části snímku v `PARTS`. Tyto texty, včetně příkladu z tabulky 5.10, je při změně zdroje nutné ověřit ručně. Generátor odmítne opakované zařazení stejného bloku do jedné odpovědi. Číslování stran odpovídá souborům handout. Ostatní text, vzorce, algoritmy a obrázky se načítají z oddílů `src/docs/01-*.md` až `09-*.md` bez doplňující četby. Po změně zdrojů spusťte sestavení výše.

Starší samostatné odpovědi a doplňující otázky ve složce `src/odpovedi` jsou archivní. Do kapitoly 10 se nezahrnují.
