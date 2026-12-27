#!/usr/bin/env python3
"""Meldt stijlproblemen in studietekst (.md, .typ, .tex, .txt). Wijzigt niets, exit altijd 0.

Gebruik: stijlcheck.py <bestand> [...]   ('-' = stdin)
Een melding is een hint, geen fout: de regels en hun bewijs staan in SKILL.md en references/onderzoek.md.
"""
import re
import sys

BANNED = r"indien|alvorens|derhalve|teneinde|tevens|men kan stellen|met betrekking tot|door middel van|waarbij|kanttekening|utilize|in order to|furthermore"
TICS = r"cruciaal|cruciale|robuuste?|naadloos|naadloze|baanbrekende?|een breed scala|kortom|al met al|enerzijds|anderzijds|niet alleen\b[^.]{0,80}\bmaar ook|het is belangrijk om|in dit (?:deel|hoofdstuk) bekijken we"
ADDITIVE = r"^(?:Daarnaast|Bovendien|Verder|Tevens|Additionally|Moreover|Furthermore)\b"
ANNOUNCE = (r"\b(?:dit|het volgende|elk) (?:hoofdstuk|deel|onderdeel) (?:toont|beantwoordt|bespreekt|behandelt|legt|gaat over|beschrijft)|\bdeze samenvatting (?:volgt|toont|bespreekt|behandelt)"
            r"|\bje weet nu\b|\bnu je\b[^.]{0,40}\b(?:kent|weet)\b|\bop het einde zie je\b|\bkom(?:t|en)\b[^.]{0,20}\b(?:later|overal|volgende)\b[^.]{0,30}\bterug\b|\b(?:hieronder|hierna) (?:bekijken|bespreken|zien) we"
            r"|\bthis (?:chapter|section) (?:shows|discusses|covers|describes)|\bin this (?:chapter|section),? we\b")
MAX_WORDS = 28       # richtwaarde, geen bewezen grens
BULLET_SHARE = 0.6


def drop_calls(t):
    """Typst-code weg: #let en tekenfuncties, met gebalanceerde haakjes en behoud van regelnummers."""
    out, pos = [], 0
    for m in re.finditer(r"#let\b[^\n({\[]*|(?:#?(?:fig-canvas|fig-diagram|cetz\.canvas|canvas|lq\.diagram))(?=\()", t):
        if m.start() < pos:
            continue
        i, depth = m.end(), 0
        while i < len(t):
            c = t[i]
            if c in "({[":
                depth += 1
            elif c in ")}]":
                depth -= 1
            if (depth <= 0 and c in ")}]" and not re.match(r"\s*(?:=|\{|\[)", t[i + 1:i + 6])) or (depth == 0 and c == "\n"):
                break
            i += 1
        out += [t[pos:m.start()], "\n" * t.count("\n", m.start(), i)]
        pos = i + (i < len(t) and t[i] != "\n")
    return "".join(out) + t[pos:]


def clean(t, ext):
    blank = lambda m: "\n" * m.group().count("\n")
    if ext == "md":
        t = re.sub(r"\A---\n[\s\S]*?\n---\n", blank, t)
    t = re.sub(r"(?m)^\s*```[\s\S]*?^\s*```", blank, t)
    t = re.sub(r"<!--[\s\S]*?-->|/\*[\s\S]*?\*/", blank, t)
    t = re.sub(r"\$\$[\s\S]*?\$\$", blank, t)
    if ext == "tex":
        t = re.sub(r"(?<!\\)%.*", "", t)
        t = re.sub(r"\\begin\{(equation|align|tikzpicture|tabular|circuitikz|lstlisting)[\s\S]*?\\end\{\1\*?\}\*?", blank, t)
    if ext == "typ":
        t = drop_calls(re.sub(r"(?m)(?<!:)//.*$", "", t))
        t = re.sub(r"\$\s[^$]*\s\$", lambda m: "\n\n" + "\n" * max(0, m.group().count("\n") - 2), t)
    t = re.sub(r"\$[^$\n]*\$", "X", t)
    return re.sub(r"`[^`\n]*`", "X", t)


def check(name, raw):
    ext = name.rsplit(".", 1)[-1].lower()
    out, bullets, prose, para = [], 0, 0, []
    add = lambda n, soort, s: out.append((n, soort, s.strip()[:90]))

    def flush():
        if not para:
            return
        text = " ".join(s for _, s in para)
        for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý*_])", text):
            n = len(re.findall(r"\w[\w'’-]*", s))
            if n > MAX_WORDS:
                add(para[0][0], f"lange zin ({n} woorden, hint)", s)
            if re.search(ADDITIVE, s):
                add(para[0][0], "additief bindwoord: kan een echt verband?", s)
        para.clear()

    for i, line in enumerate(clean(raw, ext).split("\n"), 1):
        s = line.strip()
        code = not s or re.match(r"[#\\|&(){}\[\]]", s) or (ext == "typ" and re.match(r"[\w-]+\s*[:(]", s) and s.endswith((",", "(", ")")))
        item = re.match(r"(?:[-+*•]|\d+\.|\\item)\s+", s)
        if "—" in s:
            add(i, "em-dash", s)
        if len(re.findall(r"→|\\rightarrow|->|⇒", s)) >= 2 and not s.startswith("|"):
            add(i, "pijlenketen", s)
        if not (code and not item):
            for m in re.finditer(rf"(?i)\b(?:{BANNED})\b", s):
                add(i, f"woord '{m.group().lower()}'", s)
            for m in re.finditer(rf"(?i)\b(?:{TICS})", s):
                add(i, f"AI-tic '{m.group().lower()[:30]}'", s)
        if not (code and not item):
            for m in re.finditer(rf"(?i){ANNOUNCE}", s):
                add(i, f"aankondiging '{m.group().lower()[:30]}': schrap of geef het feit", s)
        if item or code:
            flush()
            if item:
                bullets += 1
                para.append((i, s[item.end():]))
                flush()
        else:
            prose += 1
            para.append((i, s))
    flush()
    print(f"== {name}: {len(out)} meldingen")
    for n, soort, s in sorted(out):
        print(f"  {n}: {soort} | {s}")
    if bullets >= 8 and bullets / (bullets + prose) > BULLET_SHARE:
        print(f"  !: {bullets} lijstitems tegenover {prose} regels proza. Verklaart een item een ander, maak er dan proza van.")


for f in sys.argv[1:] or ["-"]:
    check("stdin.md" if f == "-" else f, sys.stdin.read() if f == "-" else open(f, encoding="utf-8", errors="replace").read())
