#!/usr/bin/env python3
"""Controleert na een herwerking of enkel gewijzigd is wat de triage in PLAN.md toestaat. Wijzigt niets.

Gebruik: triagecheck.py <PLAN.md> <oud> <nieuw>    (twee bestanden of twee mappen; exitcode 1 bij een fout)
         triagecheck.py --self-test

KEEP, of een sectie zonder rij: kop en inhoud identiek (witruimte telt niet). TRIM: geen nieuwe zinnen.
PATCH en REWRITE: niet gecontroleerd. Een subsectie zonder eigen rij volgt die van haar bovenliggende kop.
In de kolom Sectie staat de kop letterlijk, "Bovenkop > Kop" als een titel twee keer voorkomt, of het <label>.
"""
import os
import re
import sys

sys.dont_write_bytecode = True
from stijlcheck import ABBREV

ACTIES = ("KEEP", "TRIM", "PATCH", "REWRITE")
KOP = {"typ": r"(=+)\s+(.*)", "md": r"(#{1,6})\s+(.*)",
       "tex": r"\\(chapter|section|subsection|subsubsection)\*?(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}"}
TEXNIVEAU = {"chapter": 1, "section": 2, "subsection": 3, "subsubsection": 4}


def norm(titel):
    """Kop of celtekst zonder opmaak en nummering."""
    t = re.sub(r"<[\w:.-]+>|\\label\{[^}]*\}|\\[A-Za-z]+|[*_`#={}$\"]", " ", titel)
    t = re.sub(r"^\s*(?:H(?:oofdstuk)?\s*)?\d+(?:\.\d+)*\.?\s+", "", t, flags=re.I)
    return " ".join(t.split()).lower().strip(" .:")


def secties(tekst, ext):
    """Lijst van [pad van koppen, labels, inhoud]. Het stuk voor de eerste kop heeft een leeg pad."""
    uit, stapel, code = [[(), set(), []]], [], False
    for regel in tekst.split("\n"):
        code ^= regel.lstrip().startswith("```")
        m = None if code else re.match(KOP[ext], regel.strip())
        if not m:
            los = re.match(r"\s*\\label\{([^}]*)\}", regel) if ext == "tex" else None
            if los and not any(r.strip() for r in uit[-1][2][1:]):  # \label vlak onder de kop
                uit[-1][1].add(los[1])
            uit[-1][2].append(regel)
            continue
        niveau = TEXNIVEAU[m[1]] if ext == "tex" else len(m[1])
        stapel = [s for s in stapel if s[0] < niveau] + [(niveau, norm(m[2]))]
        labels = set(re.findall(r"<([\w:.-]+)>|\\label\{([^}]*)\}", regel))
        uit.append([tuple(t for _, t in stapel), {a or b for a, b in labels}, [regel.strip()]])
    return uit


def lees(pad):
    """Alle secties van een bestand, of van alle tekstbestanden in een map."""
    paden = [pad] if os.path.isfile(pad) else sorted(os.path.join(pad, n) for n in os.listdir(pad))
    uit = []
    for p in paden:
        ext = p.rsplit(".", 1)[-1].lower()
        if ext in KOP and os.path.basename(p) not in ("PLAN.md", "OUTLINE.md") and os.path.isfile(p):
            with open(p, encoding="utf-8", errors="replace") as h:
                uit += secties(h.read(), ext)
    return uit


def plan(tekst):
    """[(cel, actie)] uit elke tabelrij waarvan de tweede kolom een actie is."""
    rijen = []
    for regel in tekst.split("\n"):
        cellen = [c.strip() for c in regel.strip().strip("|").split("|")]
        if regel.lstrip().startswith("|") and len(cellen) > 1:
            woord = re.match(r"\W*([A-Za-z]+)", cellen[1])
            if woord and woord[1].upper() in ACTIES:
                rijen.append((cellen[0], woord[1].upper()))
    return rijen


def past(cel, pad, labels):
    label = re.search(r"<([\w:.-]+)>", cel)
    if label:
        return label[1] in labels
    delen = tuple(norm(d) for d in cel.split(">"))
    return pad[-len(delen):] == delen


def plat(regels):
    return " ".join("\n".join(regels).split())


def zinnen(regels):
    """Zinnen per alinea of lijstitem, zodat anders afbreken van regels geen verschil geeft."""
    blokken = [""]
    for regel in regels:
        s = " ".join(regel.split())
        item = re.match(r"(?:[-+*•]|\d+\.|\\item)\s+", s)
        if not s or item or re.match(KOP["tex"], s) or s.startswith(("=", "#", "|", "\\begin", "\\end")):
            blokken.append("")
        blokken[-1] = f"{blokken[-1]} {s[item.end():] if item else s}".strip()
        if s.startswith(("=", "#", "|", "\\begin", "\\end")) or re.match(KOP["tex"], s):
            blokken.append("")
    return [z for b in blokken for z in re.split(rf"{ABBREV}(?<=[.!?])\s+(?=[A-ZÀ-Ý*_$\\#])", b) if z]


def controleer(plantekst, oud, nieuw):
    """Geeft (fouten, opmerkingen)."""
    rijen, fouten, opm = plan(plantekst), [], []
    if not rijen:
        return ["geen triagerijen in het plan gevonden"], []
    for cel, actie in rijen:
        if not any(past(cel, p, l) for p, l, _ in oud):
            (fouten if actie == "KEEP" else opm).append(f"rij '{cel}' ({actie}) past op geen enkele oude kop")

    def actie_van(pad, labels):
        for n in range(len(pad), 0, -1):
            gevonden = [a for c, a in rijen if past(c, pad[:n], labels if n == len(pad) else set())]
            if gevonden:
                return min(gevonden, key=ACTIES.index)  # bij twee rijen wint de strengste
        return "KEEP"

    # "Wijzigen mag" geldt voor elke oude sectie; wat overblijft moet in de nieuwe tekst terug te vinden zijn.
    vrij = {}
    for pad, _, regels in nieuw:
        vrij.setdefault(pad, []).append(regels)
    for pad, labels, regels in oud:
        actie, naam = actie_van(pad, labels), " > ".join(pad) or "(voor de eerste kop)"
        kandidaten = vrij.get(pad, [])
        if actie == "KEEP":
            zelfde = next((i for i, r in enumerate(kandidaten) if plat(r) == plat(regels)), None)
            if zelfde is not None:
                kandidaten.pop(zelfde)
            elif not kandidaten:
                fouten.append(f"KEEP verdwenen of hernoemd: {naam}")
            else:
                r = kandidaten.pop(0)
                a, b = zinnen(regels), zinnen(r)
                eerste = next((z for z in b if z not in a), None) or "weg: " + next((z for z in a if z not in b), "volgorde")
                fouten.append(f"KEEP gewijzigd: {naam} | {eerste[:100]}")
        elif actie == "TRIM":
            if not kandidaten:
                fouten.append(f"TRIM-kop verdwenen of hernoemd: {naam}")
                continue
            eigen = {z for p, _, r in oud if p == pad for z in zinnen(r)}
            nieuw_zin = [z for z in zinnen(kandidaten.pop(0)) if z not in eigen]
            if nieuw_zin:
                fouten.append(f"TRIM voegt {len(nieuw_zin)} zin(nen) toe: {naam} | {nieuw_zin[0][:100]}")
        elif kandidaten:
            kandidaten.pop(0)
    oude_paden = {p for p, _, _ in oud}
    for pad, labels, _ in nieuw:
        if pad not in oude_paden and actie_van(pad, labels) not in ("PATCH", "REWRITE"):
            opm.append(f"nieuwe kop zonder PATCH of REWRITE erboven: {' > '.join(pad)}")
    return fouten, opm


def self_test():
    oud = "= A\n== Rem\nTekst een. Tekst twee.\n== Motor <mot>\nDe motor draait. Hij is snel.\n== Gen\nOud.\n"
    p = "| Sectie | Actie | Reden |\n|---|---|---|\n| 1.1 Rem | KEEP | - |\n| <mot> | **TRIM** | herhaling |\n| Gen | REWRITE | fout |\n"
    gevallen = [
        ("alles gelijk", p, oud, 0),
        ("witruimte telt niet", p, oud.replace("Tekst een. ", "Tekst een.\n"), 0),
        ("KEEP gewijzigd", p, oud.replace("Tekst twee", "Tekst drie"), 1),
        ("KEEP verdwenen", p, oud.replace("== Rem\nTekst een. Tekst twee.\n", ""), 1),
        ("TRIM schrapt", p, oud.replace(" Hij is snel.", ""), 0),
        ("TRIM voegt toe", p, oud.replace("Hij is snel.", "Hij is erg snel."), 1),
        ("REWRITE vrij", p, oud.replace("Oud.", "Helemaal nieuw."), 0),
        ("zonder rij is KEEP", "| Gen | REWRITE | x |\n", oud.replace("Tekst twee", "Tekst drie"), 1),
        ("subsectie erft", "| A | REWRITE | x |\n", oud.replace("Tekst twee", "Tekst drie"), 0),
        ("TRIM met andere regelafbreking", p, oud.replace("De motor draait. Hij is snel.", "De motor\ndraait."), 0),
        ("TRIM kopieert uit andere sectie", p, oud.replace("Hij is snel.", "Tekst een."), 1),
        ("onbekende KEEP-rij", p + "| Bestaat niet | KEEP | - |\n", oud, 1),
        ("plan zonder rijen", "geen tabel", oud, 1),
        ("Bovenkop > Kop", "| A > Gen | PATCH | x |\n", oud.replace("Oud.", "Nieuw."), 0),
    ]
    fout = 0
    for naam, plantekst, nieuw, moet in gevallen:
        uit = controleer(plantekst, secties(oud, "typ"), secties(nieuw, "typ"))[0]
        ok = bool(uit) == bool(moet)
        fout += not ok
        print(("ok   " if ok else "FOUT ") + naam + ("" if ok else f" {uit}"))
    for ext, tekst in (("tex", "\\section{Rem}\\label{s:rem}\nA."), ("md", "## Rem\n```\n# geen kop\n```")):
        s = secties(tekst, ext)
        ok = [x[0] for x in s] == [(), ("rem",)]
        fout += not ok
        print(("ok   " if ok else "FOUT ") + f"koppen in {ext}")
    ok = "s:rem" in secties("\\section{Rem}\n\\label{s:rem}\nA.", "tex")[1][1] and len(zinnen(["Zie bv. Fig. A voor de", "rem."])) == 1
    fout += not ok
    print(("ok   " if ok else "FOUT ") + "label op volgende regel en afkortingen")
    print(f"{fout} fout" if fout else "alles in orde")
    return fout


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        sys.exit(bool(self_test()))
    if len(args) != 3 or os.path.isdir(args[1]) != os.path.isdir(args[2]):
        sys.exit("gebruik: triagecheck.py <PLAN.md> <oud> <nieuw>  (twee bestanden of twee mappen)")
    with open(args[0], encoding="utf-8") as h:
        fouten, opm = controleer(h.read(), lees(args[1]), lees(args[2]))
    for x in opm:
        print("let op: " + x)
    for x in fouten:
        print("FOUT: " + x)
    print(f"{len(fouten)} fout(en)" if fouten else "triage gevolgd")
    sys.exit(bool(fouten))
