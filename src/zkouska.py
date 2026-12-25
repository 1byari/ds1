"""Sestavení zkouškových otázek přímo z kapitol 1–9."""
from dataclasses import dataclass
from html import escape
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"

# L.S = přednáška a stránka handoutu, :N = číslo bloku od 1.
# :0 vybírá obrázek před bloky, @jméno označuje část smíšeného snímku.
HASH = [
    ("Univerzální hešovací systém", "6.2 6.3:1 6.4"),
    ("k-nezávislý hešovací systém", "6.5:2,3"),
]
PLAN = {
    1: [
        ("Dynamické pole", "1.17:1"),
        ("BB[α]-strom", "1.22:1 1.23"),
        ("Amortizovaná složitost operací s polem", "1.17:2,3 1.18 1.19 1.20"),
        ("Výška BB[α]-stromu a operace BUILD", "1.22:2,3"),
        ("INSERT a DELETE v BB[α]-stromu", "1.24:1 1.25@obnova"),
        ("Amortizovaná složitost INSERT a DELETE", "1.24:2 1.26 1.27"),
    ],
    2: [
        ("Splay strom", "2.4@strom"),
        ("FIND a operace SPLAY", "2.12@find 2.3 2.5@rotace"),
        ("INSERT a DELETE", "2.13:1"),
        ("Potenciál a pomocné lemma", "2.6:3,1,2"),
        ("Změna potenciálu při rotacích", "2.8:1 2.9:1 2.10:1"),
        ("Složitost SPLAY a posloupnosti přístupů", "2.11 2.12@cas"),
        ("Složitost INSERT a DELETE", "2.13:2 2.14"),
    ],
    3: [
        ("Definice (a,b)-stromu", "3.3"),
        ("Definice červeno-černého stromu", "3.20 3.21"),
        ("Srovnání a ekvivalence s (2,4)-stromy", "3.22 3.23 3.24:1"),
        ("Vyhledávání a vkládání", "3.2@find 3.6 3.7"),
        ("Mazání", "3.9 3.10"),
        ("Výška a složitost FIND, INSERT a DELETE", "3.11:2,3,4 3.12"),
        ("Amortizovaný počet štěpení a slučování", "3.14 3.15 3.16 3.17"),
        ("Paralelní programování a balancování shora dolů", "3.18 3.19"),
    ],
    4: [
        ("Model paměti", "4.2 4.3"),
        ("Třídění pole sléváním", "4.10@trideni"),
        ("Triviální, bloková a rekurzivní transpozice", "4.14:2 4.17:1 4.19 4.20 4.21"),
        ("I/O složitost třídění", "4.10 4.11 4.12 4.13"),
        ("I/O složitost triviální transpozice", "4.14:1,3 4.15 4.16"),
        ("I/O složitost blokové transpozice", "4.17:2 4.18"),
        ("I/O složitost rekurzivní transpozice", "4.22 4.23"),
    ],
    5: [
        ("Strategie výměny stránek", "4.14@strategie"),
        ("Sleatorova–Tarjanova věta", "4.24:1"),
        ("Důkaz věty", "4.26"),
        ("Důsledek pro dvojnásobnou keš", "4.25@dusledek"),
    ],
    6: [
        ("Sufixové pole, rank a LCP pole", "5.7"),
        ("Konstrukce ze sufixového stromu", "5.9:0 5.13:1,2"),
        ("Konstrukce sufixového pole zdvojováním", "5.19:1 5.21"),
        ("Konstrukce LCP pole přímo a podle Kasaie", "5.14:1 5.15 5.16 5.17:2"),
        ("Složitost převodu a zdvojování", "5.13:4 5.19:2 5.20"),
        ("Složitost přímého a Kasaiova algoritmu", "5.14:2 5.17:3"),
        ("Použití při hledání podřetězce", "5.3:3 5.10@priklad"),
    ],
    7: [
        *HASH,
        ("Multiply-mod-prime", "6.9@linearni"),
        ("Konstrukce k-nezávislého systému Poly-mod-prime", "6.17@polynom 6.18@vypocet"),
        ("Univerzalita a nezávislost Multiply-mod-prime", "6.11 6.12 6.13 6.14@zaver 6.10"),
        ("Nezávislost a univerzalita Poly-mod-prime", "6.17:2 6.18@dukaz 6.15 6.17@zaver 6.6@vztah"),
    ],
    8: [
        *HASH,
        ("Tabulkové hešování", "7.2 7.3 7.4"),
        ("Nezávislost tabulkového hešování", "7.5:2 7.6 7.7:1"),
        ("Kukaččí hešování", "7.8:1,2 7.9 7.10 7.11:1"),
        ("Separované řetězce", "7.22:1 7.24:1,2,3"),
    ],
    9: [
        *HASH,
        ("Vlastnosti a souvislosti", "6.6 6.7 6.8"),
        ("Lineární přidávání", "7.12"),
        ("Očekávaný počet porovnání při INSERT", "7.13:1 7.14"),
        ("Složitost FIND, INSERT a DELETE pro úplně náhodný systém", "7.13:2 7.15 7.16"),
    ],
    10: [
        *HASH,
        ("Bloomův filtr a jeho operace", "8.12 8.13"),
        ("Pravděpodobnost chyby pro jednu funkci", "8.14 8.15"),
        ("Více tabulek", "8.16"),
        ("Více funkcí v jedné tabulce", "8.17 8.18 8.19"),
        ("Mazání v Counting Bloom filtru", "8.20"),
    ],
    11: [
        ("Vícerozměrný intervalový strom", "9.2:1 9.3 9.6 9.7 9.13 9.8 9.9"),
        ("Intervalové dotazy v jedné dimenzi", "9.4 9.5"),
        ("Intervalové dotazy ve dvou dimenzích", "9.11 9.12"),
        ("QUERY a COUNT v obecné dimenzi", "9.19 9.20 9.21 9.22 9.23"),
        ("Vkládání a mazání pomocí BB[α]-stromů", "9.24:1,2 9.25 9.26:1"),
        ("Amortizovaná složitost vkládání a mazání", "9.26:2"),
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


# Krátké výňatky a přepisy z uvedených stran. U smíšených snímků
# oddělujeme např. konstrukci od výsledku, který patří až za důkaz.
PARTS = {
    "1.25@obnova": ("alg", "Volba podstromu",
        "Na cestě od kořene k listu kontrolujeme, zda přidáním prvku neporušíme podmínku "
        "vyvážení. Při prvním porušení hledání ukončíme a přebudujeme celý tento podstrom "
        "včetně nového prvku."),
    "2.4@strom": ("def", "Splay strom zdola nahoru",
        "Splay strom je binární vyhledávací strom. Při přístupu nejprve najdeme vrchol x "
        "a pak jej rotacemi přesuneme do kořene. V jednotlivých krocích označuje x stále tentýž vrchol."),
    "2.12@find": ("alg", "Neúspěšné vyhledávání",
        "Jestliže se FIND zastaví na ukazateli NULL, zavoláme SPLAY na poslední navštívený vrchol."),
    "2.5@rotace": ("alg", "Pořadí dvojitých rotací",
        "Při zig-zag rotujeme dvakrát x s jeho aktuálním otcem. Při zig-zig nejprve "
        "rotujeme otce p s dědem g a teprve poté x s p."),
    "2.12@cas": ("proof", "Součet přes rotace",
        "Časy na nalezení prvku a jeho SPLAY jsou stejné, a proto počítáme jednoduché rotace. "
        "Zig použijeme nejvýše jednou, odtud člen +1. Rozdíly potenciálů vrcholu x se "
        "teleskopicky odečtou. Na počátku je potenciál nezáporný, na konci je x kořenem "
        "s potenciálem log₂ n."),
    "3.2@find": ("alg", "FIND",
        "Ve vnitřním vrcholu s k syny určíme podle k − 1 seřazených klíčů, "
        "do kterého podstromu pokračovat. Při uložení prvků jen v listech může být "
        "i-tý klíč roven největšímu klíči v i-tém podstromu. Hledání pokračuje až do listu."),
    "4.10@trideni": ("alg", "Mergesort a k-cestný mergesort",
        "V binární variantě rekurzivně setřídíme dvě části pole a slijeme je. "
        "V k-cestné variantě sléváme k setříděných polí. Pro každý vstup potřebujeme "
        "jeden blok a pro výstup další blok, proto volíme k + 1 ≤ P."),
    "4.14@strategie": ("def", "LRU a OPT",
        "LRU odstraní z keše stránku, která nebyla nejdéle použita. "
        "OPT je optimální off-line algoritmus, který předem zná všechny přístupy do paměti."),
    "4.25@dusledek": ("corollary", "Zdvojnásobení počtu bloků",
        "Jestliže P<sub>LRU</sub> = 2P<sub>OPT</sub>, pak "
        "F<sub>LRU</sub> ≤ 2F<sub>OPT</sub> + P<sub>OPT</sub>."),
    "5.10@priklad": ("example", "Hledání aroko ve slově barokoarokoko",
        "V tabulce mají prefix <b>aroko</b> dva sousední sufixy "
        "<b>aroko</b>arokoko a <b>aroko</b>ko. Z jejich řádků čteme "
        "X[1] = 1 a X[2] = 6. To jsou obě počáteční pozice hledaného slova při číslování od nuly."),
    "6.9@linearni": ("def", "Multiply-mod-prime",
        "Zvolíme prvočíslo p ≥ |U| a velikost tabulky m &lt; p. Pro všechny dvojice "
        "a, b ∈ [p] uvažujeme funkce h<sub>a,b</sub>(x) = ((ax + b) mod p) mod m."),
    "6.14@zaver": ("observation", "Výsledek pro Multiply-mod-prime",
        "Pro p ≥ |U| ≥ m použijeme lemma s r = p a c = 1. Systém je tedy "
        "2-univerzální a (2, 4)-nezávislý. Důkaz, že není 3-nezávislý, je v přednášce ponechán jako cvičení."),
    "6.17@polynom": ("def", "Poly-mod-prime",
        "Pro prvočíslo p, vektor a ∈ ℤ<sub>p</sub><sup>k</sup> a x ∈ ℤ<sub>p</sub> položíme "
        "h<sub>a</sub>(x) = (a₀ + a₁x + ⋯ + a<sub>k−1</sub>x<sup>k−1</sup>) mod p. "
        "Systém P<sub>k</sub> tvoří tyto funkce pro všechny vektory a."),
    "6.18@vypocet": ("alg", "Výpočet pro tabulku velikosti m",
        "Polynom vyhodnotíme Hornerovým schématem a průběžně počítáme modulo p, "
        "aby nedošlo k přetečení. Do tabulky použijeme h<sub>a</sub>(x) mod m."),
    "6.18@dukaz": ("proof", "Silná k-nezávislost před redukcí",
        "Pro k různých vstupů a předepsané hodnoty v ℤ<sub>p</sub> určuje věta o interpolaci "
        "právě jeden vektor koeficientů z p<sup>k</sup> možností. Pravděpodobnost je "
        "1/p<sup>k</sup>, takže P<sub>k</sub> je (k, 1)-nezávislý."),
    "6.17@zaver": ("observation", "Redukce Poly-mod-prime",
        "Pro p ≥ 2km dává lemma s r = p a c = 1 pro systém P<sub>k</sub> mod m "
        "(k, 2)-nezávislost."),
    "6.6@vztah": ("corollary", "Univerzalita pro k ≥ 2",
        "Z (k, c)-nezávislosti plyne postupným snížením k až na 2 také c-univerzalita. "
        "Před redukcí tedy máme 1-univerzalitu a po uvedené redukci 2-univerzalitu."),
}


# Stránky bez samostatného popisku a bloky s obecným názvem.
LABELS = {
    "1.17:2": ("analysis", "Cena realokace"),
    "3.11:3": ("analysis", "FIND"),
    "3.11:4": ("analysis", "INSERT a DELETE"),
    "3.24:1": ("corollary", "Vlastnosti červeno-černých stromů"),
    "4.2:2": ("def", "Cache-aware algoritmus"),
    "4.2:3": ("def", "Cache-oblivious algoritmus"),
    "4.10:1": ("analysis", "Mergesort"),
    "4.10:2": ("analysis", "k-cestný mergesort"),
    "4.15:2": ("analysis", "LRU a FIFO"),
    "4.15:3": ("analysis", "OPT"),
    "4.19:1": ("alg", "Rozdělení matice"),
    "5.3:3": ("observation", "Výskyt podřetězce"),
    "5.13:4": ("analysis", "Převod ze stromu"),
    "5.19:2": ("analysis", "Zdvojování"),
    "6.7": ("proof", "Zdůvodnění vlastností a protipříklady"),
    "6.8": ("proof", "Dolní mez velikosti systému"),
    "7.13:1": ("analysis", "Očekávaný počet porovnání při INSERT"),
    "9.4:1": ("alg", "Statická varianta"),
    "9.4:2": ("alg", "Dynamická varianta"),
    "1.17:1": ("def", "Dynamické pole a pravidla změny kapacity"),
    "1.22:1": ("def", "BB[α]-strom"),
    "2.3": ("alg", "Zig, zig-zig a zig-zag"),
    "2.8:1": ("analysis", "Zig"),
    "2.9:1": ("analysis", "Zig-zag"),
    "2.10:1": ("analysis", "Zig-zig"),
    "2.13:1": ("alg", "INSERT a DELETE"),
    "3.6:1": ("alg", "INSERT"),
    "3.9:1": ("alg", "DELETE"),
    "3.19": ("example", "Vložení shora dolů"),
    "3.22": ("example", "Černý vrchol a jeho červení synové"),
    "4.14:1": ("def", "Strategie nahrazování stránek"),
    "4.14:2": ("alg", "Triviální transpozice"),
    "4.17:1": ("alg", "Bloková transpozice"),
    "4.20": ("alg", "Rekurzivní transpozice"),
    "5.7": ("def", "Sufixové pole X, rank R a pole společných prefixů L"),
    "5.9:0": ("example", "Strom a pole pro banana$"),
    "5.14:1": ("alg", "Přímé porovnávání sufixů"),
    "5.17:2": ("alg", "Kasaiův algoritmus"),
    "5.19:1": ("alg", "Zdvojení délky z k na 2k"),
    "5.21": ("alg", "Výpočet X a R"),
    "6.2": ("def", "Hešovací systém, tabulka a kolize"),
    "6.6": ("claim", "Vlastnosti univerzality a nezávislosti"),
    "7.2:1": ("def", "Tabulkové hešování"),
    "7.4": ("example", "Rozdělení klíče na čtyři části"),
    "7.7:1": ("proof", "Protipříklad ke 4-nezávislosti"),
    "7.8:1": ("def", "Kukaččí hešování"),
    "7.9:2": ("alg", "Rehash"),
    "7.15:1": ("claim", "Očekávaná složitost operací"),
    "7.22:1": ("def", "Separované řetězce"),
    "8.12:3": ("alg", "Varianta s k tabulkami"),
    "8.17:1": ("observation", "Volba počtu funkcí"),
    "9.5": ("example", "Krajní body intervalu a společný předek"),
    "9.8": ("example", "Intervalový strom ve třech dimenzích"),
    "9.11:1": ("alg", "Vyhledávání ve dvou dimenzích"),
    "9.13:1": ("def", "Intervalový strom v d dimenzích"),
    "9.19": ("alg", "QUERY"),
    "9.20": ("alg", "QUERY LEFT"),
    "9.24:1": ("def", "BB[α]-strom"),
    "9.26:1": ("alg", "Přebudování přiřazených stromů"),
}
KINDS = {
    "def": "Definice", "alg": "Algoritmus", "analysis": "Analýza",
    "example": "Příklad", "claim": "Tvrzení", "observation": "Pozorování",
    "corollary": "Důsledek", "proof": "Důkaz", "lemma": "Lemma", "theorem": "Věta",
}


def box(kind, title, content):
    prefix = KINDS.get(kind)
    if prefix and not title.startswith(prefix):
        title = f"{prefix} · {title}"
    return f'<div class="box {kind}"><div class="label">{title}</div>{content}</div>'


def blocks(page, key, selection):
    if "@" in key:
        kind, label, text = PARTS[key]
        yield key, box(kind, label, f'<div class="copy"><p>{text}</p></div>')
        return
    parts = re.split(r'(?=<div class="box )', page.body)
    indices = ([int(i) for i in selection.split(",")] if selection
               else range(0 if parts[0] else 1, len(parts)))
    for i in indices:
        if not 0 <= i < len(parts) or not parts[i]:
            raise ValueError(f"Neplatný výběr {selection} na {page.pdf}")
        name = f"{key}:{i}" if len(parts) > 1 else key
        body = parts[i]
        if body.startswith("<details>") and name in LABELS:
            body = body.split("</summary>", 1)[1].removesuffix("</details>")
        if body.startswith("<details>"):
            yield name, body
            continue
        if i:
            kind, label, body = re.fullmatch(
                r'<div class="box (\w*)"><div class="label">(.*?)</div>(.*)</div>', body, re.S
            ).groups()
            for css, prefix in KINDS.items():
                if label.startswith(prefix):
                    kind = css
                    break
            if not kind and re.search(r"složitost|metoda|výška|čas", label, re.I):
                kind = "analysis"
            kind, label = LABELS.get(name, (kind or "note", label))
        else:
            kind, label = LABELS[name]
        yield name, box(kind, label, body)


def excerpt(pages, ref, seen):
    key, _, selection = ref.partition(":")
    page = pages[key.split("@")[0]]
    fragments = []
    for name, fragment in blocks(page, key, selection):
        if name in seen:
            raise ValueError(f"Opakovaný blok v odpovědi: {name}")
        seen.add(name)
        fragments.append(fragment)
    body = "".join(fragments)
    if not selection and "@" not in key:
        body += page.keywords
    chapter = ".".join(str(int(x)) for x in page.file.split("-"))
    target = page.file + ".html#" + page.anchor
    number = key.split("@")[0].split(".")[1]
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
             "Odpovědi 1–11 sledují pořadí zadání. Jednotlivé části obsahují výňatky a krátká zpracování z kapitol 1–9 s odkazy na oddíl skript a stránku přednášky. K otázce 12 je zatím dostupné jen zadání."]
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
        seen = set()
        for j, (heading, refs) in enumerate(plan, 1):
            answer.append(f"## {j}. {heading} {{#bod-{j}}}")
            answer.extend(excerpt(pages, ref, seen) for ref in refs.split())
        answer.append('<div class="ref">Jiří Fink · Datové struktury I · CC BY-NC-SA 4.0 · <a href="index.html#zdroje">Zdroje a licence</a></div>')
        output[filename] = answer
    if len(output) != len(PLAN):
        raise ValueError("Počet otázek neodpovídá osnově")
    output["10-00.md"] = index
    for name, blocks in output.items():
        (DOCS / name).write_text("\n\n".join(blocks) + "\n", encoding="utf-8")


if __name__ == "__main__":
    generate()
