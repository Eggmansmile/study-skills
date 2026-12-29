"""Noemt de pagina's van de nieuwe PDF die er anders uitzien dan elke pagina van de oude. Vraagt pdftoppm.

Gebruik: paginadiff.py <oud.pdf> <nieuw.pdf>
         paginadiff.py --self-test   (vraagt ook typst)

Kop- en voettekst (boven en onder 7 %) tellen niet, zodat een verschoven paginanummer geen verschil is.
"""
import glob
import hashlib
import os
import re
import subprocess
import sys
import tempfile

RAND = 0.07


def paginas(pdf, d, naam):
    """Een hash per pagina, van het beeld zonder kop- en voettekst."""
    subprocess.run(["pdftoppm", "-r", "40", "-gray", pdf, os.path.join(d, naam)], check=True)
    uit = []
    for f in sorted(glob.glob(os.path.join(d, naam + "-*.pgm")), key=lambda x: int(re.search(r"-(\d+)\.pgm$", x)[1])):
        with open(f, "rb") as h:
            data = h.read()
        kop = re.match(rb"P5\s+(\d+)\s+(\d+)\s+\d+\s", data)
        breed, hoog = int(kop[1]), int(kop[2])
        rand = int(hoog * RAND) * breed
        uit.append(hashlib.sha1(data[kop.end() + rand:len(data) - rand]).hexdigest())
    return uit


def gewijzigd(oud, nieuw):
    with tempfile.TemporaryDirectory() as d:
        a, b = paginas(oud, d, "a"), paginas(nieuw, d, "b")
    return [i for i, h in enumerate(b, 1) if h not in set(a)], len(b)


def reeksen(n):
    """[1, 2, 3, 7] wordt '1-3, 7'."""
    uit = []
    for i in n:
        if uit and i == uit[-1][1] + 1:
            uit[-1][1] = i
        else:
            uit.append([i, i])
    return ", ".join(f"{a}-{b}" if a != b else str(a) for a, b in uit)


def self_test():
    with tempfile.TemporaryDirectory() as d:
        def pdf(naam, *blz):
            bron = os.path.join(d, naam + ".typ")
            with open(bron, "w") as h:
                h.write('#set page(numbering: "1")\n' + "\n#pagebreak()\n".join(blz))
            subprocess.run(["typst", "compile", bron], check=True)
            return bron[:-3] + "pdf"

        oud = pdf("oud", "Een", "Twee", "Drie")
        gevallen = [("gelijk", oud, []), ("een pagina anders", pdf("b", "Een", "Anders", "Drie"), [2]),
                    ("ingevoegde pagina verschuift niets", pdf("c", "Een", "Nieuw", "Twee", "Drie"), [2])]
        fout = 0
        for naam, nieuw, moet in gevallen:
            uit = gewijzigd(oud, nieuw)[0]
            fout += uit != moet
            print(("ok   " if uit == moet else "FOUT ") + naam + ("" if uit == moet else f" {uit}"))
    ok = reeksen([1, 2, 3, 7]) == "1-3, 7"
    fout += not ok
    print(("ok   " if ok else "FOUT ") + "reeksen")
    print(f"{fout} fout" if fout else "alles in orde")
    return fout


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        sys.exit(bool(self_test()))
    if len(args) != 2:
        sys.exit("gebruik: paginadiff.py <oud.pdf> <nieuw.pdf>")
    n, totaal = gewijzigd(*args)
    print(f"gewijzigde pagina's ({len(n)} van {totaal}): {reeksen(n)}" if n else f"geen gewijzigde pagina's ({totaal})")
