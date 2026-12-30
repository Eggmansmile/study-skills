#!/usr/bin/env python3
"""Schrapt volledige zinnen uit een .typ/.tex/.md volgens een schraplijst.

Gebruik: schrap.py <bestand> <schraplijst> [--schrijf]
Zonder --schrijf toont het enkel wat er zou gebeuren.

Schraplijst, per stuk:
<<<
letterlijke tekst uit het bestand
>>> reden

Een stuk wordt geweigerd als het geen volledige zin is, niet exact een keer voorkomt,
een label, kop, formuleblok, code of kader bevat, of als de volgende zin erop steunt.
"""
import re
import sys

LEUNT = re.compile(
    r"(daardoor|daarom|daarmee|daarbij|daarna|daar|hierdoor|dus|die|dat|dit|deze|ze|hij|zo|"
    r"ook|maar|toch|therefore|this|that|these|those|it|they|so|but|hence|thus)\b", re.I)


def weiger(tekst, stuk):
    n = tekst.count(stuk)
    if n != 1:
        return f"komt {n} keer voor", 0
    i = tekst.index(stuk)
    j = i + len(stuk)
    voor, na = tekst[:i], tekst[j:]
    regel = voor.rsplit("\n", 1)[-1]
    if regel.strip() and not re.fullmatch(r"\s*(?:[-+*]|\d+\.|\\item)\s+", regel) \
            and not re.search(r"[.?!][*_)\]]*\s+$", regel):
        return "begint midden in een zin", i
    if not re.search(r"[.?!][*_)\]]*$", stuk) or (na and not na[0].isspace()):
        return "eindigt niet op een zinseinde", i
    if re.search(r"^\s*(?:=|#|//|\\(?:part|chapter|(?:sub)*section|(?:sub)?paragraph|input|include|begin|end|frm|label|caption|includegraphics)\b)", stuk, re.M) \
            or re.search(r"#\w+[\[(]|<[\w:.-]+>|\\label|\\begin|\$\$", stuk):
        return "bevat kop, label, kader of code", i
    if re.search(r"(^|\n)\s*\$ |\$\s*(\n|$)", stuk):
        return "bevat een vrijstaande formule", i
    if stuk.count("$") % 2 or any(stuk.count(a) != stuk.count(b) for a, b in ("()", "[]", "{}")):
        return "haakjes of $ niet in balans", i
    volgt = re.match(r"[ \t]*\n?[ \t]*([^\n]*)", na).group(1)
    if LEUNT.match(volgt.lstrip("*_")):
        return f"volgende zin steunt erop: {volgt[:50]!r}", i
    if re.match(r"\s*\n?\s*\$ ", na):
        return "leidt een formule in", i
    return None, i


def main():
    args = [a for a in sys.argv[1:] if a != "--schrijf"]
    if len(args) != 2:
        sys.exit(__doc__)
    try:
        tekst = open(args[0], encoding="utf-8").read()
        lijst = open(args[1], encoding="utf-8").read()
    except OSError as e:
        sys.exit(f"kan bestand niet lezen: {e.filename} ({e.strerror or e})")
    stukken = re.findall(r"^<<<\n(.*?)\n>>>[ \t]*([^\n]*)", lijst, re.S | re.M)
    if not stukken:
        sys.exit("geen stukken gevonden in de schraplijst")
    woorden = goed = 0
    for stuk, reden in stukken:
        stuk = stuk.strip()
        fout, i = weiger(tekst, stuk)
        print(f"{'GEWEIGERD (' + fout + ')' if fout else 'GESCHRAPT'}: {stuk[:90]!r} | {reden}")
        if fout:
            continue
        j = i + len(stuk)
        begin = tekst.rfind("\n", 0, i) + 1
        eind = tekst.find("\n", j)
        eind = len(tekst) if eind < 0 else eind
        if re.fullmatch(r"\s*(?:[-+*]|\d+\.|\\item)?\s*", tekst[begin:i]) and not tekst[j:eind].strip():
            tekst = tekst[:begin] + tekst[eind + 1:]  # hele regel of bullet weg
        else:
            tekst = tekst[:i] + tekst[j:].lstrip(" ")
        tekst = re.sub(r"\n{3,}", "\n\n", tekst)
        woorden += len(stuk.split())
        goed += 1
    print(f"{goed} van {len(stukken)} stukken, ongeveer {woorden} woorden")
    if "--schrijf" in sys.argv:
        open(args[0], "w", encoding="utf-8").write(tekst)


if __name__ == "__main__":
    main()
