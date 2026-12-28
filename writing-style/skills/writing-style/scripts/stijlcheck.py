#!/usr/bin/env python3
"""Meldt stijlproblemen in studietekst (.md, .typ, .tex, .txt) en telt de prozawoorden. Wijzigt niets, exit altijd 0.

Gebruik: stijlcheck.py <bestand> [...]   ('-' = stdin)
Een melding is een hint, geen fout: de regels en hun bewijs staan in SKILL.md en references/onderzoek.md.
"""
import re
import sys

BANNED = r"indien|alvorens|derhalve|teneinde|tevens|men kan stellen|met betrekking tot|door middel van|waarbij|kanttekening|fungeert als|beschikt over|utilize|in order to|leverage|furthermore|serves as|stands as"
TICS = r"cruciaal|cruciale|essenti(?:eel|ële)|robuuste?|naadloos|naadloze|baanbrekende?|een breed scala|kortom|al met al|enerzijds|anderzijds|niet alleen\b[^.]{0,80}\bmaar ook|het is belangrijk om|in dit (?:deel|hoofdstuk) bekijken we|zou mogelijk kunnen|niet om te zeggen dat|delve|intricate|pivotal|showcas\w+|underscor(?:es|ing)\b|testament to|tapestry|experts say|studies show|onderzoek toont aan|goede vraag|hopelijk helpt|great question|i hope this helps|here's the thing|let's dive|could potentially|might arguably"
ADDITIVE = r"^(?:Daarnaast|Bovendien|Verder|Tevens|Additionally|Moreover|Furthermore)\b"
ANNOUNCE = (r"\b(?:dit|het volgende|elk) (?:hoofdstuk|deel|onderdeel) (?:toont|beantwoordt|bespreekt|behandelt|legt|gaat over|beschrijft)|\bdeze samenvatting (?:volgt|toont|bespreekt|behandelt)"
            r"|\bje weet nu\b|\bnu je\b[^.]{0,40}\b(?:kent|weet)\b|\bop het einde zie je\b|\bkom(?:t|en)\b[^.]{0,20}\b(?:later|overal|volgende)\b[^.]{0,30}\bterug\b|\b(?:hieronder|hierna) (?:bekijken|bespreken|zien) we"
            r"|\bthis (?:chapter|section) (?:shows|discusses|covers|describes)|\bin this (?:chapter|section),? we\b")
MAX_WORDS = 28       # richtwaarde, geen bewezen grens
MAX_PARA_WORDS = 80  # richtwaarde voor scanbare alinea's
MAX_PROSE_RUN = 200  # proza zonder formule, figuur of lijst
BULLET_SHARE = 0.6
ABBREV = r"(?<!\bbv)(?<!\bo\.a)(?<!\bfig)(?<!\bd\.w\.z)(?<!\be\.d)(?<!\bzgn)(?<!\bca)(?<!\bnr)(?<!\bdr)(?<!\bprof)"
TRIVIAL_SYMS = r"[tRVIFmvTPA]"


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
    if ext == "md":
        t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    if ext == "tex":
        t = re.sub(r"(?<!\\)%.*", "", t)
        t = re.sub(r"(?<!\\)\\\[[\s\S]*?\\\]", blank, t)
        t = re.sub(r"\\begin\{(equation|align|alignat|gather|multline|tikzpicture|tabularx?|circuitikz|lstlisting)(\*?)\}[\s\S]*?\\end\{\1\2\}", blank, t)
        t = re.sub(r"\\(?:textbf|textit|emph|text|texttt|underline)\{([^{}]*)\}", r"\1", t)
        t = re.sub(r"\\(?:auto|c|eq)?ref\{[^{}]*\}", "figuur x", t)
        t = re.sub(r"\\SI\{([^{}]*)\}\{[^{}]*\}", r"\1", t)
    if ext == "typ":
        t = drop_calls(re.sub(r"(?m)(?<!:)//.*$", "", t))
        # per paar $: met witruimte binnen beide is het een vrijstaande formule
        t = re.sub(r"\$([^$]*)\$", lambda m: blank(m) if re.fullmatch(r"\s[\s\S]*\s", m[1]) else "x", t)
    t = re.sub(r"\$[^$\n]*\$", "x", t)
    return re.sub(r"`[^`\n]*`", "x", t)


def check(name, raw):
    ext = name.rsplit(".", 1)[-1].lower()
    out, bullets, prose, words, prose_run, para = [], 0, 0, 0, 0, []
    add = lambda n, soort, s: out.append((n, soort, s.strip()[:90]))

    def flush():
        nonlocal words, prose_run
        if not para:
            return
        starts, offset = [], 0
        for ln, s in para:
            starts.append((offset, ln))
            offset += len(s) + 1
        text = " ".join(s for _, s in para)
        line_of = lambda pos: max((off, ln) for off, ln in starts if off <= pos)[1]
        near = lambda m: text[max(0, m.start() - 20):m.end() + 40]
        for m in re.finditer(rf"(?i)\b(?:{BANNED})\b", text):
            add(line_of(m.start()), f"woord '{m.group().lower()}'", near(m))
        for m in re.finditer(rf"(?i)\b(?:{TICS})", text):
            add(line_of(m.start()), f"AI-tic '{m.group().lower()[:30]}'", near(m))
        for m in re.finditer(rf"(?i){ANNOUNCE}", text):
            add(line_of(m.start()), f"aankondiging '{m.group().lower()[:30]}': schrap of geef het feit", near(m))
        pos, para_words = 0, 0
        for s in re.split(rf"{ABBREV}(?<=[.!?])\s+(?=[A-ZÀ-Ý0-9*_x])", text):
            pos = text.index(s, pos)
            n = len(re.findall(r"\w[\w'’-]*", s))
            words += n
            para_words += n
            if n > MAX_WORDS:
                add(line_of(pos), f"lange zin ({n} woorden, hint)", s)
            if re.search(ADDITIVE, s):
                add(line_of(pos), "additief bindwoord: kan een echt verband?", s)
            pos += len(s)
        if para_words > MAX_PARA_WORDS:
            add(para[0][0], f"lange alinea ({para_words} woorden > {MAX_PARA_WORDS}, splitsen?)", text)
        prose_run += para_words
        para.clear()

    # ruwe checks op boilerplate en Typst-figuren (vóór $...$ en #table vervangen worden)
    in_met = False
    prev_was_fig = False
    raw_lines = raw.split("\n")
    fig_depth = 0
    for i, rline in enumerate(raw_lines, 1):
        rs = rline.strip()
        if re.match(r"^met\s*:\s*$", rs, re.I):
            in_met = True
            continue
        if in_met:
            if re.match(rf"^[-+*]\s+\$\s*{TRIVIAL_SYMS}\s*\$(?:\s*(?:---|–|-|:)|\s+|$)", rs):
                add(i, "triviale met:-definitie: evident symbool weglaten", rs)
            elif rs and not re.match(r"^[-+*]\s+", rs):
                in_met = False
        if re.search(r"table\.header\b", rs, re.I) and re.search(r"voordel", rs, re.I) and re.search(r"nadel", rs, re.I):
            if len(re.findall(r"\[[^\]]*\]", rs)) == 2:
                add(i, "voordelen/nadelen-tabel voor één item? gebruik bullets", rs)
        elif rs.startswith("|") and rs.endswith("|") and re.search(r"voordel", rs, re.I) and re.search(r"nadel", rs, re.I):
            if len([c for c in rs.strip("|").split("|") if c.strip()]) == 2:
                add(i, "voordelen/nadelen-tabel voor één item? gebruik bullets", rs)
        if ext == "typ":
            if fig_depth > 0:
                if re.search(r"\bplacement\s*:\s*(?!none\b)", rs):
                    add(i, "zwevende figuur (placement): zet inline bij de tekst", rs)
                fig_depth += rs.count("(") - rs.count(")")
                if fig_depth <= 0:
                    fig_depth = 0
                    prev_was_fig = True
            elif rs.startswith("#figure("):
                if prev_was_fig:
                    add(i, "gestapelde figuren zonder tekst ertussen", rs)
                if re.search(r"\bplacement\s*:\s*(?!none\b)", rs):
                    add(i, "zwevende figuur (placement): zet inline bij de tekst", rs)
                fig_depth = rs.count("(") - rs.count(")")
                if fig_depth <= 0:
                    fig_depth = 0
                    prev_was_fig = True
            elif rs and not rs.startswith("//"):
                prev_was_fig = False

    # in Markdown openen (, [ en { gewoon een zin, in .typ en .tex meestal code
    skip = r"[#|]" if ext in ("md", "txt") else r"[#\\|&(){}\[\]]"
    for i, line in enumerate(clean(raw, ext).split("\n"), 1):
        s = line.strip()
        code = (not s or bool(re.match(skip, s)) or (ext == "typ" and bool(re.match(r"=+\s", s)))
                or (ext == "typ" and bool(re.match(r"[\w-]+\s*[:(]", s)) and s.endswith((",", "(", ")"))))
        item = re.match(r"(?:[-+*•]|\d+\.|\\item)\s+", s)
        if "—" in s:
            add(i, "em-dash", s)
        if len(re.findall(r"→|\\rightarrow|->|⇒", s)) >= 2 and not s.startswith("|"):
            add(i, "pijlenketen", s)
        if item or code:
            flush()
            if item or (code and re.match(r"^#(?:figure|frm|table)\b|^=+\s", raw_lines[i - 1].strip())):
                if prose_run > MAX_PROSE_RUN:
                    add(i - 1, f"lang prozablok ({prose_run} woorden zonder formule/figuur/lijst)", s)
                prose_run = 0
            if item:
                bullets += 1
                item_text = s[item.end():]
                if len(item_text.split()) <= 16 and re.search(r"(?i)\b(?:omdat|waardoor|dus)\b", item_text):
                    add(i, "oorzaak in korte bullet: hoort in proza erboven?", item_text)
                para.append((i, item_text))
                flush()
        else:
            prose += 1
            para.append((i, s))
    flush()
    if prose_run > MAX_PROSE_RUN:
        add(len(raw_lines), f"lang prozablok ({prose_run} woorden zonder formule/figuur/lijst)", "")
    print(f"== {name}: {words} woorden, {len(out)} meldingen")
    for n, soort, s in sorted(out):
        print(f"  {n}: {soort} | {s}")
    if bullets >= 8 and bullets / (bullets + prose) > BULLET_SHARE:
        print(f"  !: {bullets} lijstitems tegenover {prose} regels proza. Verklaart een item een ander, maak er dan proza van.")

for f in sys.argv[1:] or ["-"]:
    check("stdin.md" if f == "-" else f, sys.stdin.read() if f == "-" else open(f, encoding="utf-8", errors="replace").read())
