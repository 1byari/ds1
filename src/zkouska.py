"""Sestavení zkouškových otázek přímo z kapitol 1–9."""
from dataclasses import dataclass
from html import escape
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"

# Každá položka je nadpis a výběr v pořadí zadání.
# L.S = přednáška a fyzická stránka handoutu, :N = číslo bloku od 1.
# +XX-YY = úvodní odstavec oddílu. Výklad se zapisuje jen v kapitolách 1–9.
HASH = [
    ("Univerzální hešovací systém", "6.2 6.3 6.4"),
    ("k-nezávislý hešovací systém", "6.5"),
]
PLAN = {
    1: [
        ("Dynamické pole", "1.17:1"),
        ("BB[α]-strom", "1.22:1 1.23"),
        ("Operace s dynamickým polem a jejich složitost", "1.17:2,3 1.18 1.19 1.20"),
        ("Výška a operace BUILD", "1.22:2,3"),
        ("INSERT a DELETE v BB[α]-stromu", "+01-06 1.24:1"),
        ("Amortizovaná složitost operací INSERT a DELETE", "1.24:2 1.25 1.26 1.27"),
    ],
    2: [
        ("Splay strom", "+02-01 2.4"),
        ("Operace SPLAY", "2.3 2.5"),
        ("Operace INSERT a DELETE", "2.13:1"),
        ("Amortizovaná analýza a značení", "+02-02 2.6 2.7"),
        ("Zig, zig-zag a zig-zig", "2.8 2.9 2.10"),
        ("Složitost operace SPLAY a posloupnosti přístupů", "+02-03 2.11 2.12 2.15 2.16"),
        ("Složitost operací INSERT a DELETE", "2.13:2 2.14"),
    ],
    3: [
        ("Definice (a,b)-stromu", "3.3 3.4"),
        ("Definice červeno-černého stromu", "3.20 3.21"),
        ("Srovnání a ekvivalence s (2,4)-stromy", "+03-05 3.22 3.23 3.24"),
        ("Operace INSERT a DELETE", "+03-02 3.5 3.6 3.7 3.8 3.9 3.10"),
        ("Výška a složitost operací FIND, INSERT a DELETE", "3.11 3.12"),
        ("Počet štěpení a slučování", "3.14 3.15 3.16 3.17"),
        ("Paralelní programování a balancování shora dolů", "3.18 3.19"),
    ],
    4: [
        ("Model paměti", "4.2 4.3"),
        ("Třídění pole a přenosy při slévání", "4.10 4.11"),
        ("Transpozice matice", "4.14 4.17:1 4.19 4.20 4.21"),
        ("I/O složitost třídění", "4.12 4.13"),
        ("I/O složitost triviální a blokové transpozice", "4.15 4.16 4.17:2 4.18"),
        ("I/O složitost rekurzivní transpozice", "4.22 4.23"),
    ],
    5: [
        ("Sleatorova–Tarjanova věta", "4.24:1 4.25"),
        ("Důkaz věty", "4.26"),
        ("Důsledek pro velikost keše", "4.24:2,3"),
    ],
    6: [
        ("Sufixové pole, rank a LCP pole", "5.7 5.8 5.10"),
        ("Konstrukce ze sufixového stromu", "5.9 5.13:1,2"),
        ("Konstrukce sufixového pole zdvojováním", "+05-05 5.18 5.19:1 5.21"),
        ("Konstrukce LCP pole", "5.14:1 5.15 5.16 5.17:1,2"),
        ("Složitost převodu, zdvojování a konstrukce LCP", "5.13:4 5.19:2 5.20 5.14:2 5.17:3"),
        ("Použití sufixového pole", "5.3:3 5.22"),
    ],
    7: [
        *HASH,
        ("Multiply-mod-prime", "6.9:1 6.10"),
        ("Konstrukce k-nezávislého systému", "6.17:2,3"),
        ("Univerzalita a nezávislost systému Multiply-mod-prime", "6.9:2 6.11 6.12 6.13 6.14"),
        ("Nezávislost systému Poly-mod-prime a redukce modulo m", "6.15 6.16 6.17:1 6.18"),
    ],
    8: [
        *HASH,
        ("Tabulkové hešování", "7.2 7.3 7.4"),
        ("Nezávislost tabulkového hešování", "7.5:2 7.6 7.7"),
        ("Kukačkové hešování", "7.8 7.9 7.10 7.11"),
        ("Separované řetězce", "7.22 7.23 7.24 7.25"),
    ],
    9: [
        *HASH,
        ("Vlastnosti a souvislosti", "6.6 6.7 6.8"),
        ("Lineární přidávání", "7.12"),
        ("Složitost operací FIND, INSERT a DELETE", "7.13 7.14 7.15 7.16"),
    ],
    10: [
        *HASH,
        ("Bloomovy filtry", "+08-03 8.12 8.13"),
        ("Analýza pro jednu hešovací funkci", "8.14 8.15"),
        ("Analýza pro více tabulek", "8.16"),
        ("Více hešovacích funkcí a jedna tabulka", "8.17 8.18 8.19"),
        ("Counting Bloom filtry", "8.20"),
    ],
    11: [
        ("Vícerozměrné intervalové stromy", "9.13 9.6 9.7 9.8 9.9"),
        ("Paměťová složitost a konstrukce", "9.10 9.14 9.15 9.16 9.17 9.18"),
        ("Intervalové dotazy v jedné a dvou dimenzích", "9.2:1 9.4 9.5 9.11 9.12"),
        ("QUERY a COUNT v obecné dimenzi", "9.19 9.20 9.21 9.22 9.23"),
        ("Vkládání a mazání", "9.24 9.25 9.26:1"),
        ("Složitost vkládání a mazání", "9.26:2"),
    ],
    12: [],
}


@dataclass(frozen=True)
class Page:
    file: str
    anchor: str
    title: str
    pdf: str
    body: str
    keywords: str


def sources():
    pages = {}
    for path in sorted(DOCS.glob("0[1-9]-[0-9][0-9].md")):
        content = path.read_text(encoding="utf-8").split("## Doplňující četba")[0]
        intro = re.search(r"^<p>.*?</p>", content, re.M)
        if intro:
            pages["+" + path.stem] = Page(path.stem, "", "", "", intro[0], "")
        # Každé <section> obsahuje jednu fyzickou stranu, někdy více bloků.
        for match in re.finditer(r"<section>(.*?)</section>", content, re.S):
            heading, anchor = re.findall(r"^## (.+?) \{#(s\d+)\}", content[:match.start()], re.M)[-1]
            section = match[1]
            link = re.search(r'<a class="src" href="(pdf/L(\d+)-[^"]+#page=(\d+))">.*?</a>', section)
            pdf, lecture, number = link.groups()
            key = f"{int(lecture)}.{number}"
            if key in pages or int(path.stem[:2]) != int(lecture):
                raise ValueError(f"Nejednoznačný zdroj {key} v {path}")
            body, _, keywords = section.replace(link[0], "").partition('<span hidden class="rejstrik">')
            pages[key] = Page(path.stem, anchor, heading, pdf, body,
                              '<span hidden class="rejstrik">' + keywords if keywords else "")
    return pages


def select(page, selection):
    if not selection:
        return page.body + page.keywords
    parts = re.split(r'(?=<div class="box )', page.body)
    indices = [int(i) for i in selection.split(",")]
    if parts[0] or not all(0 < i < len(parts) for i in indices):
        raise ValueError(f"Neplatný výběr {selection} na {page.pdf}")
    return "".join(parts[i] for i in indices)


def style(match):
    css, label = match.groups()
    for prefix, kind in (("Lemma", "lemma"), ("Pozorování", "observation"),
                         ("Důsledek", "corollary"), ("Tvrzení", "claim"),
                         ("Příklad", "example"), ("Postup důkazu", "outline")):
        if label.startswith(prefix):
            css = kind
            break
    return f'<div class="box {css}"><div class="label">{label}</div>'


def excerpt(pages, ref):
    key, _, selection = ref.partition(":")
    page = pages[key]
    body = select(page, selection)
    body = re.sub(r'<div class="box (\w*)"><div class="label">(.*?)</div>', style, body)
    chapter = ".".join(str(int(x)) for x in page.file.split("-"))
    target = page.file + ".html" + ("#" + page.anchor if page.anchor else "")
    if not page.pdf:
        return f'<div class="uvod">{body}<a href="{target}">Oddíl {chapter} ↗</a></div>'
    number = key.split(".")[1]
    title = escape(page.title)
    source = (f'<div class="odkaz"><a href="{target}">{chapter} · {title}</a>'
              f'<a href="{page.pdf}">PDF · s. {number} ↗</a></div>')
    if body.startswith("<details>"):
        return body.replace("</details>", source + "</details>")
    return f'<section class="vyber">{source}{body}</section>'


def generate():
    pages = sources()
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    menu = config["nav"][-1]["10 Zkouškové otázky"][1:]
    questions = (ROOT / "odpovedi/otazky.txt").read_text(encoding="utf-8").splitlines()
    index = ["# 10 Zkouškové otázky",
             '<span class="meta">NTIN066 · Zimní semestr 2026/27 · <a href="pdf/exam.pdf">Zadání všech 12 otázek (PDF) ↗</a></span>',
             "Otázky 1–11 obsahují výběr z kapitol 1–9 v pořadí zadání. U každé ukázky najdete odkaz na oddíl skript a stránku přednášky. K otázce 12 je zatím dostupné jen zadání."]
    output = {}
    for i, (entry, question) in enumerate(zip(menu, questions, strict=True), 1):
        (title, filename), = entry.items()
        if filename != f"10-{i:02}.md" or not title.startswith(f"10.{i} "):
            raise ValueError(title)
        plan = PLAN[i]
        status = '' if plan else '<span class="stav">Pouze zadání</span>'
        index.append(f'<div class="chap examrow"><b>{i:02}</b><div><a href="10-{i:02}.html">'
                     f'{escape(title.split(" ", 1)[1])}</a>{status}<small>{escape(question)}</small></div></div>')
        answer = [f"# {title}",
                  f'<span class="meta"><a href="10-00.html">← Všechny otázky</a> · <a href="pdf/exam.pdf#page={i}">Zkušební list {i} z 12 ↗</a></span>',
                  f'<div class="box zadani"><div class="label">Zadání</div><div class="copy"><p>{escape(question)}</p></div></div>']
        if not plan:
            answer.append('<div class="mezera"><strong>Pouze zadání</strong><p>Kapitoly 1–9 neobsahují výklad paralelního zásobníku bez zámků. V <a href="09-06.html#s32">plánu přednášek</a> je téma paralelního programování bez zámků pouze ohlášeno.</p></div>')
        else:
            links = "".join(f'<li><a href="#bod-{j}">{escape(h)}</a></li>'
                            for j, (h, _) in enumerate(plan, 1))
            answer.append(f'<nav class="osnova" aria-label="Osnova odpovědi"><ol>{links}</ol></nav>')
        for j, (heading, refs) in enumerate(plan, 1):
            answer.append(f"## {j}. {heading} {{#bod-{j}}}")
            answer.extend(excerpt(pages, ref) for ref in refs.split())
        answer.append('<div class="ref">Jiří Fink · Datové struktury I · CC BY-NC-SA 4.0 · <a href="index.html#zdroje">Zdroje a licence</a></div>')
        output[filename] = answer
    if len(output) != len(PLAN):
        raise ValueError("Počet otázek neodpovídá osnově")
    output["10-00.md"] = index
    for name, blocks in output.items():
        (DOCS / name).write_text("\n\n".join(blocks) + "\n", encoding="utf-8")


if __name__ == "__main__":
    generate()
