#!/usr/bin/env python3
"""Meldt stijlproblemen in studietekst (.md, .typ, .tex, .txt) en telt de prozawoorden. Wijzigt niets, exit altijd 0 (behalve --self-test en --budget).

Gebruik: stijlcheck.py <bestand> [...]            ('-' = stdin; meerdere bestanden: ook herhaling ertussen)
         stijlcheck.py --compare [--budget] [--sectie] <oud> <nieuw>
             woorden oud en nieuw, verloren of nieuwe getallen, twijfelwoorden, voorwaarden, termen en samengeperste zinnen.
             Twee mappen mag ook (zelfde bestandsnamen). Met --budget is de exitcode 1 als het totaal steeg,
             --sectie meldt elke sectie die groeide (één sectie per bestand).
         stijlcheck.py --self-test
         stijlcheck.py --quiet <bestand>...   (meldingen gegroepeerd per soort)
Een melding is een hint, geen fout: de regels en hun bewijs staan in SKILL.md en references/onderzoek.md.
"""
import contextlib
import io
import os
import re
import sys

BANNED = r"indien|alvorens|derhalve|teneinde|tevens|men kan stellen|met betrekking tot|door middel van|waarbij|kanttekening|fungeert als|beschikt over|utilize|in order to|leverage|furthermore|serves as|stands as"
TICS = r"cruciaal|cruciale|essenti(?:eel|ële)|robuuste?|naadloos|naadloze|baanbrekende?|een breed scala|kortom|al met al|enerzijds|anderzijds|niet alleen\b[^.]{0,80}\bmaar ook|het is belangrijk om|in dit (?:deel|hoofdstuk) bekijken we|zou mogelijk kunnen|niet om te zeggen dat|delve|intricate|pivotal|showcas\w+|underscor(?:es|ing)\b|testament to|tapestry|experts say|studies show|onderzoek toont aan|goede vraag|hopelijk helpt|great question|i hope this helps|here's the thing|let's dive|could potentially|might arguably|simpelweg|uiteraard|vanzelfsprekend|zoals je ziet|simply(?! supported)|it's easy"
ADDITIVE = r"^(?:Daarnaast|Bovendien|Verder|Tevens|Additionally|Moreover|Furthermore)\b"
ANNOUNCE = (r"\b(?:dit|het volgende|elk) (?:hoofdstuk|deel|onderdeel) (?:toont|beantwoordt|bespreekt|behandelt|legt|gaat over|beschrijft)|\bdeze samenvatting (?:volgt|toont|bespreekt|behandelt)"
            r"|\bje weet nu\b|\bnu je\b[^.]{0,40}\b(?:kent|weet)\b|\bop het einde zie je\b|\bkom(?:t|en)\b[^.]{0,20}\b(?:later|overal|volgende)\b[^.]{0,30}\bterug\b|\b(?:hieronder|hierna) (?:bekijken|bespreken|zien) we"
            r"|\bthis (?:chapter|section) (?:shows|discusses|covers|describes)|\bin this (?:chapter|section),? we\b")
MAX_WORDS = 28       # richtwaarde, geen bewezen grens
MAX_PARA_WORDS = 80  # richtwaarde voor scanbare alinea's
MAX_VN_BULLET = 15  # woorden per bullet onder Voordelen/Nadelen
MAX_PROSE_RUN = 200  # proza zonder formule, figuur of lijst
BULLET_SHARE = 0.6
ABBREV = r"(?i:(?<!\bbv\.)(?<!\bo\.a\.)(?<!\bfig\.)(?<!\bd\.w\.z\.)(?<!\be\.d\.)(?<!\bzgn\.)(?<!\bca\.)(?<!\bnr\.)(?<!\bdr\.)(?<!\bprof\.)(?<!\bresp\.)(?<!\bmax\.)(?<!\bmin\.)(?<!\bvgl\.))"
TRIVIAL_SYMS = r"[tRVIFmvTPA]"
MAX_BOLD = 3         # vetgedrukte stukken per alinea
FIG_DISTANCE = 150   # woorden tekst tussen een figuur en haar dichtste verwijzing
MAX_SYMBOLS = 4      # verschillende formules of vette termen in één zin
MAX_REGELS = 8       # regelnummers per soort bij --quiet
OVERLAP = 0.6        # deel van de woordgroepen dat twee zinnen uit andere secties delen
MATH_ENV = r"equation|align|alignat|gather|multline"


def einde(t, i):
    """Positie net na het haakje dat t[i] sluit, of None. Telt enkel hetzelfde soort haakje, zodat [0, 1[ in een formule niet stoort."""
    op, dicht, depth = t[i], {"(": ")", "{": "}", "[": "]"}[t[i]], 0
    for k in range(i, len(t)):
        depth += (t[k] == op) - (t[k] == dicht)
        if not depth:
            return k + 1
    return None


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
        t = re.sub(r"(?<!\\)\$((?:\\\$|[^$])*?)(?<!\\)\$", lambda m: blank(m) if re.fullmatch(r"\s[\s\S]*\s", m[1]) else "x" + blank(m), t)
    t = re.sub(r"(?<!\\)\$(?:\\\$|[^$\n])*?(?<!\\)\$", "x", t)
    return re.sub(r"`[^`\n]*`", "x", t)


def check(name, raw, kort=False):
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
        if re.match(r"^(?:met|where|waarin)\s*:?\s*$", rs, re.I) and re.match(r"\s*(?:[-+*]\s|\\begin\{itemize)", next((x for x in raw_lines[i:] if x.strip()), "")):
            in_met = True
            add(i, "symbolen in bullets: maak er één zin van (met $B$ het magnetisch veld [T], ...)", rs)
            continue
        if in_met:
            if re.match(rf"^(?:[-+*]|\\item)\s+\$\s*{TRIVIAL_SYMS}\s*\$(?:\s*(?:---|–|-|:)|\s+|$)", rs):
                add(i, "triviale met:-definitie: evident symbool weglaten", rs)
            elif rs and not re.match(r"^(?:[-+*]|\\item)\s|\\begin\{itemize", rs):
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
            elif rs.startswith(("#figure(", "#wrap-figure(")):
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

    figuren(raw, ext, add)
    vet(raw, ext, add)
    dichtheid(raw, ext, add)

    # in Markdown openen (, [ en { gewoon een zin, in .typ en .tex meestal code
    skip = r"[#|]" if ext in ("md", "txt") else r"[#\\|&(){}\[\]]"
    formule = formuleregels(raw, ext)
    in_vn = False
    for i, line in enumerate(clean(raw, ext).split("\n"), 1):
        s = line.strip()
        if i in formule:
            flush()
            if prose_run > MAX_PROSE_RUN:
                add(i, f"lang prozablok ({prose_run} woorden zonder formule/figuur/lijst)", "")
            prose_run = 0
        code = (not s or bool(re.match(skip, s)) or (ext == "typ" and bool(re.match(r"=+\s", s)))
                or (ext == "typ" and bool(re.match(r"[\w-]+\s*[:(]", s)) and s.endswith((",", "(", ")"))))
        item = re.match(r"(?:[-+*•]|\d+\.|\\item)\s+", s)
        kaal = re.sub(r"\\textbf\{|[*_{}#=]", "", s[item.end():] if item else s).strip()
        vn = re.match(r"(?i)(?:voordeel|voordelen|nadeel|nadelen|advantages?|disadvantages?)\s*(?::|$)", kaal)
        if item and vn and kaal[vn.end():].strip():
            add(i, "voor-/nadelen als lopende tekst: eigen regel, dan één eigenschap per bullet", s)
        elif item and in_vn and len(kaal.split()) > MAX_VN_BULLET:
            add(i, f"lange bullet bij voor-/nadelen (> {MAX_VN_BULLET} woorden): enkel de eigenschap", s)
        elif s and not item and not s.startswith("\\begin{itemize"):
            in_vn = bool(vn)
        if "—" in s:
            add(i, "em-dash", s)
        # niet: interval [a ; b], een regel die op ; eindigt (opsomming of programmacode), een LaTeX-tabelrij
        if not code and ";" in re.sub(r"\[[^\[\]]*;[^\[\]]*\]|;\s*(?://.*)?$", "", s) and not (ext == "tex" and "&" in s):
            add(i, "puntkomma", s)
        if len(re.findall(r"→|\\rightarrow|->|⇒", s)) >= 2 and not s.startswith("|"):
            add(i, "pijlenketen", s)
        if item or code:
            flush()
            if item or (code and re.match(r"^#(?:(?:wrap-)?figure|frm|table)\b|^=+\s|^\\(?:frm|begin\{(?:figure|wrapfigure|table)|(?:sub)*section|chapter)\b", raw_lines[i - 1].strip())):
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
    if kort:
        groepen = {}
        for n, soort, s in sorted(out):
            groepen.setdefault(re.sub(r"^\d+ | \(.*| \d+ woorden.*", "", soort), []).append((n, s))
        for soort, g in groepen.items():
            regels = ", ".join(str(n) for n, _ in g[:MAX_REGELS]) + (", …" if len(g) > MAX_REGELS else "")
            print(f"  {soort} ({len(g)}): regels {regels} | {g[0][1][:60]}")
    else:
        for n, soort, s in sorted(out):
            print(f"  {n}: {soort} | {s}")
    if bullets >= 8 and bullets / (bullets + prose) > BULLET_SHARE:
        print(f"  !: {bullets} lijstitems tegenover {prose} regels proza. Verklaart een item een ander, maak er dan proza van.")
    return words


def formuleregels(raw, ext):
    """Regelnummers waarop een vrijstaande formule begint."""
    pat = r"\$\$[\s\S]*?\$\$"
    if ext == "typ":
        pat = r"(?m)^\s*\$\s[^$]*\s\$"
    elif ext == "tex":
        pat = rf"(?<!\\)\\\[[\s\S]*?\\\]|\\begin\{{(?:{MATH_ENV})\*?\}}"
    return {raw.count("\n", 0, m.end() if ext == "typ" else m.start()) + 1 for m in re.finditer(pat, raw)}


def figuren(raw, ext, add):
    """Figuur met label: wordt ernaar verwezen, en staat de eerste verwijzing dichtbij?"""
    lab, ref = {"typ": (r"<(fig:[\w:.-]+)>", r"@(fig:[\w:.-]*\w)"),
                "tex": (r"\\label\{(fig:[^}]+)\}", r"\\(?:auto|c|C)?ref\{(fig:[^}]+)\}")}.get(ext, (None, None))
    if not lab:
        return
    labels = [(m.start(), m[1]) for m in re.finditer(lab, raw) if "#" not in m[1]]
    aanroepen = []
    if ext == "tex":  # eigen figuurmacro's (\imfig): een argument van de aanroep is het label
        for d in re.finditer(r"\\(?:re)?newcommand\*?\{?\\(\w+)\}?\[(\d)\](?=\{)", raw):
            body = raw[d.end():einde(raw, d.end()) or d.end()]
            if not (in_body := re.search(r"\\label\{([\w:.-]*)#(\d)\}", body)):
                continue
            for m in re.finditer(rf"\\{d[1]}(?![A-Za-z])(?=\s*\{{)", raw):
                args, i = [], m.end()
                while len(args) < int(d[2]) and (a := re.compile(r"\s*(?=\{)").match(raw, i)) and (e := einde(raw, a.end())):
                    args.append(raw[a.end() + 1:e - 1])
                    i = e
                if len(args) == int(d[2]) and (naam := in_body[1] + args[int(in_body[2]) - 1]).startswith("fig:"):
                    labels.append((m.start(), naam))
                    aanroepen.append((m.start(), i))
    # tel enkel woorden buiten figuurcode, want een CeTZ- of TikZ-figuur telt veel bronregels
    if ext == "typ":
        zones = [(m.start(), einde(raw, m.end()) or m.end()) for m in re.finditer(r"#(?:wrap-)?figure(?=\()", raw)]
    else:
        zones = [m.span() for m in re.finditer(r"(?s)\\begin\{(figure|wrapfigure)\*?\}.*?\\end\{\1\*?\}", raw)]
        zones = sorted(zones + aanroepen)

    def afstand(a, b):
        a, b = sorted((a, b))
        for x, y in reversed(zones):
            if x < b and y > a:
                b2 = max(x, a)
                stuk.append(raw[min(y, b):b])
                b = b2
        stuk.append(raw[a:b])
        n = len(re.findall(r"\w+", " ".join(stuk)))
        stuk.clear()
        return n

    stuk = []
    refs = {}
    for m in re.finditer(ref, raw):
        refs.setdefault(m[1], []).append(m.start())
    for pos, naam in labels:
        if naam not in refs:
            add(raw.count("\n", 0, pos) + 1, "figuur zonder verwijzing in dit bestand: legt de tekst ze uit?", naam)
        elif (n := min(afstand(pos, k) for k in refs[naam])) > FIG_DISTANCE:
            add(raw.count("\n", 0, pos) + 1, f"figuur {n} woorden van haar dichtste verwijzing", naam)


def zonder_code(raw, ext):
    """Typst zonder commentaar en #let- of tekencode: daar is * een maalteken."""
    return drop_calls(re.sub(r"(?m)(?<!:)//.*$", "", raw)) if ext == "typ" else raw


def vet(raw, ext, add):
    raw = zonder_code(raw, ext)
    pat = {"typ": r"(?<![\w*\\])\*[^*\n]+\*(?![\w*])", "tex": r"\\textbf\{"}.get(ext, r"\*\*[^*\n]+\*\*")
    raw = re.sub(r"(?m)^\s*```[\s\S]*?^\s*```", lambda m: "\n" * m.group().count("\n"), raw)
    alinea = []
    for i, line in enumerate(raw.split("\n") + [""], 1):
        if line.strip() and not re.match(r"\s*(?:[-+|#%/\[]|table\.|\d+\.|\\item|\*\*?(?:Voor|Na)delen)", line):
            alinea.append((i, line))
            continue
        tekst = re.sub(r"\$[^$]*\$", "", "\n".join(x for _, x in alinea))
        n = len(re.findall(pat, tekst))
        if n > MAX_BOLD:
            add(alinea[0][0], f"{n} keer vet in één alinea (richtwaarde {MAX_BOLD})", alinea[0][1])
        alinea = []


def zonder_kader(raw):
    """Formulekaders (frm) leeg, met behoud van regelnummers: daar hoort elk symbool wél in de legende."""
    out, pos = [], 0
    for m in re.finditer(r"#frm(?=\()|\\frm(?=\s*\{)", raw):
        if m.start() < pos:
            continue
        typst, i = raw[m.start()] == "#", m.end()
        for k in range(9 if typst else 3):
            j = i if typst else i + len(re.match(r"\s*", raw[i:])[0])
            if j >= len(raw) or raw[j] not in ("{" if not typst else "(" if not k else "[") or not (e := einde(raw, j)):
                break
            i = e
        out += [raw[pos:m.start()], "\n" * raw.count("\n", m.start(), i)]
        pos = i
    return "".join(out) + raw[pos:]


def dichtheid(raw, ext, add):
    """Te veel verschillende symbolen en vette termen in één zin (een legende telt niet)."""
    vetpat = {"typ": r"(?<![\w*\\])\*([^*\n]+)\*(?![\w*])", "tex": r"\\textbf\{([^{}]*)\}"}.get(ext, r"\*\*([^*\n]+)\*\*")
    for i, line in enumerate(zonder_kader(zonder_code(raw, ext)).split("\n"), 1):
        s = line.strip()
        if not s or re.match(r"(?i)[-+*|#%\[(&=]\s|[#|%&\[(]|//|\\(?!textbf|emph)|(?:met|where|waarin)\b|table\.", s) or (ext == "tex" and re.search(r"(?<!\\)&", s)):
            continue
        for zin in re.split(rf"{ABBREV}(?<=[.!?])\s+(?=[A-ZÀ-Ý*])", s):
            if re.search(r"(?i)(?:^|[,:]\s*)\*?(?:met|where|gegeven)\b:?\s*\*?\s*\$", zin):
                continue
            stukken = {re.sub(r"\s", "", x) for x in re.findall(r"(?<![\\$])\$([^$\n]+)\$(?!\$)", zin) if re.search(r"[A-Za-z]", x)}
            stukken |= {x.lower() for x in re.findall(vetpat, re.sub(r"\$[^$]*\$", "", zin))}
            if len(stukken) > MAX_SYMBOLS:
                add(i, f"{len(stukken)} symbolen en termen in één zin (richtwaarde {MAX_SYMBOLS})", zin)


def dubbel_symbool(teksten):
    """Symbool dat buiten een formulekader twee betekenissen krijgt (over alle bestanden) of twee keer dezelfde (binnen één bestand)."""
    gezien, uit = {}, []
    for name, raw in teksten:
        in_met = False
        regels = zonder_kader(raw).split("\n")
        for i, line in enumerate(regels, 1):
            s = line.strip()
            zin = re.match(r"(?i)(?:met|where|waarin)\s+\$", s)
            if re.fullmatch(r"(?i)(?:met|where|waarin)\s*:?", s):
                in_met = True
                continue
            item = re.match(r"(?:[-+*]|\\item)\s+\$", s)
            if s and not item and not s.startswith("\\begin{itemize"):
                in_met = False
            if not zin and not (in_met and item):
                continue
            if zin:  # een zin mag over meerdere bronregels lopen
                for verder in regels[i:]:
                    if not verder.strip() or s.endswith("."):
                        break
                    s += " " + verder.strip()
            for m in re.finditer(r"\$([^$]+)\$\s*(?:---|–|-|:|,)?\s*(?:(?:het|de|een|the|a|an)\s+)?([^$\[,.(;]+)", s):
                sym, uitleg = re.sub(r"\s", "", m[1]), " ".join(m[2].lower().split()).removesuffix(" en").removesuffix(" and")
                if len(sym) > 25 or not re.search(r"[A-Za-z]", sym) or not re.match(r"[a-zà-ÿ]{3}", uitleg):
                    continue
                if sym not in gezien:
                    gezien[sym] = (name, i, uitleg)
                    continue
                f, n, eerder = gezien[sym]
                plek = f"regel {n}" if f == name else f"{f}:{n}"
                if not (eerder.startswith(uitleg) or uitleg.startswith(eerder)):
                    uit.append(f"{name}:{i}: symbool {sym} '{uitleg[:30]}' heet op {plek} '{eerder[:30]}'")
                elif f == name:
                    uit.append(f"{name}:{i}: symbool {sym} al verklaard op {plek}")
    if uit:
        print(f"== symbolen: {len(uit)} meldingen")
        for x in uit:
            print("  " + x)


def herhaling(teksten):
    """Zinnen die in een andere sectie (of een ander bestand) bijna gelijk terugkomen."""
    index, zinnen, uit = {}, [], []
    for name, raw in teksten:
        ext = name.rsplit(".", 1)[-1].lower()
        kop = {"typ": r"=+\s", "tex": r"\\(?:chapter|(?:sub)*section)\b"}.get(ext, r"#{1,6}\s")
        sectie = 0
        koppen = {i for i, x in enumerate(raw.split("\n"), 1) if re.match(kop, x.strip())}
        for i, line in enumerate(clean(raw, ext).split("\n"), 1):
            sectie += i in koppen
            s = re.sub(r"^(?:[-+*•]|\d+\.|\\item)\s+", "", line.strip())
            if i in koppen or re.match(r"[#|\\&%]", s):
                continue
            for zin in re.split(rf"{ABBREV}(?<=[.!?])\s+", s):
                w = [x for x in re.findall(r"\w+", zin.lower()) if x != "x"]
                if len(w) < 9:
                    continue
                gram = {tuple(w[k:k + 3]) for k in range(len(w) - 2)}
                tel = {}
                for g in gram:
                    for k in index.get(g, ()):
                        tel[k] = tel.get(k, 0) + 1
                hier = (name, sectie)
                best = max(((n / min(len(gram), len(zinnen[k][2])), k) for k, n in tel.items() if zinnen[k][0] != hier), default=(0, 0))
                if best[0] >= OVERLAP:
                    uit.append((name, i, zinnen[best[1]], zin))
                for g in gram:
                    index.setdefault(g, []).append(len(zinnen))
                zinnen.append((hier, i, gram))
    if uit:
        print(f"== herhaling tussen secties: {len(uit)} zinnen (hint: leg het één keer uit en verwijs)")
        for name, i, (hier, j, _), zin in uit:
            print(f"  {name}:{i}: lijkt op {hier[0] + ':' if hier[0] != name else 'regel '}{j} | {zin.strip()[:90]}")


UNIT = r"(?:%|N[ ·]?m|°C|°|(?:[kMGmµunp]?(?:V|A|W|Hz|N|Pa|F|H|T|Wb|S|J|bar|s|m|g|Ω|ohm|rad|VA)|dB|bits?|tpm|rpm|mm|cm|km|kg|min|h|K)(?:[/·](?:s|m|mm|cm|min|V|A|K|°C|kg)[²³2]?|[²³])?)(?![A-Za-z])"
TWIJFEL = r"meestal|vaak|soms|kan|kunnen|ongeveer|typisch|waarschijnlijk|mogelijk|benaderend|usually|often|sometimes|may|might|can|approximately|typically|likely"
GRENS = r"minstens|hoogstens|minimaal|maximaal|enkel|alleen|tenzij|behalve|zolang|nooit|altijd|groter dan|kleiner dan|at least|at most|only|unless|except|never|always"


def feiten(name, raw):
    """Getallen met eenheid, vaste termen en tellingen van twijfel- en grenswoorden, zonder opmaakcode."""
    ext = name.rsplit(".", 1)[-1].lower()
    t = raw
    if ext == "typ":
        t = re.sub(r"(?m)(?<!:)//.*$|^#(?:import|include|set|show).*$", "", t)
        t = drop_calls(t)
    if ext == "tex":
        t = re.sub(r"(?<!\\)%.*", "", t)
        t = re.sub(r"\\begin\{(?:tikzpicture|circuitikz)\}[\s\S]*?\\end\{(?:tikzpicture|circuitikz)\}", "", t)
        t = re.sub(r"\\(?:label|ref|autoref|cref|eqref|input|include|vspace|hspace|includegraphics)\*?(?:\[[^\]]*\])?\{[^}]*\}", "", t)
        si = {"volt": "V", "ampere": "A", "watt": "W", "hertz": "Hz", "newton": "N", "meter": "m", "metre": "m", "second": "s", "ohm": "Ω",
              "tesla": "T", "weber": "Wb", "percent": "%", "kilo": "k", "milli": "m", "micro": "µ", "mega": "M", "per": "/", "kilogram": "kg", "radian": "rad", "centi": "c", "nano": "n", "giga": "G", "gram": "g", "siemens": "S", "farad": "F",
              "henry": "H", "joule": "J", "pascal": "Pa", "decibel": "dB", "celsius": "°C", "degreeCelsius": "°C", "kelvin": "K", "degree": "°", "squared": "²", "cubed": "³", "minute": "min"}
        t = re.sub(r"\\(?:SI|qty)\{([^{}]*)\}\{([^{}]*)\}", lambda m: m[1] + " " + re.sub(r"\\([A-Za-z]+)", lambda u: si.get(u[1], u[1]), m[2]) + " ", t)
        t = t.replace("\\%", "%")
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)|!\[\[[^\]]*\]\]", "", t)
    t = re.sub(r"<[a-z]+:[^>\s]+>|@[a-z]+:[\w:.-]+", "", t)
    t = re.sub(r"\"[^\"\n]*\.(?:png|jpe?g|svg|gif|pdf|typ)\"", "", t)
    t = re.sub(r"\b(?:width|height|inset|gutter|columns|size|spacing|dx|dy|pad)\s*:\s*[\d.]+(?:%|pt|cm|mm|em|fr)?|\b[\d.]+(?:pt|em|fr)\b", "", t)
    vast = {"typ": r"(?<![\w*\\])\*([^*\n]+)\*|(?<!\w)_([^_\n$]+)_(?!\w)", "tex": r"\\(?:textbf|textit|emph)\{([^{}]*)\}"}.get(ext, r"\*\*([^*\n]+)\*\*|(?<![\w*])[*_]([^*_\n]+)[*_](?!\w)")
    # term en tekst op dezelfde manier schoonmaken, anders lijkt een term met een formule erin verdwenen
    schoon = lambda x: " ".join(re.sub(r"[*_$\\{}\":.,]|---", " ", x).lower().split())
    kaal = schoon(t)
    termen = {schoon(next(g for g in m.groups() if g is not None)) for m in re.finditer(vast, t)}
    t = re.sub(r"(?<=\d)\{,\}(?=\d)", ",", t)
    t = re.sub(r"(?<=\d)\s*\^\s*[({]?\s*([-−]?\d+)\s*[)}]?", r"^\1", t)
    t = re.sub(r"[\"$~\\{}]|(?<=\\)(?:text|mathrm|si|unit)\b", " ", t).replace("−", "-")
    # "3,5 V" en "3.5 V" zijn hetzelfde getal
    getallen = {}
    for m in re.finditer(rf"(?<![\w.,^])((?:(?<![^\s=(\[])-)?\d+(?:[.,]\d+)?(?:\^-?\d+)?)(?:\s*({UNIT}))?", t):
        getallen.setdefault(m[1].replace(",", "."), set()).add(re.sub(r"[ ·]", "", m[2] or ""))
    tel = lambda pat: {w: n for w in pat.split("|") if (n := len(re.findall(rf"\b{w}\b", kaal)))}
    return getallen, {x for x in termen if 2 < len(x) < 40}, tel(TWIJFEL), tel(GRENS), kaal


def compare(oud, nieuw):
    (g1, t1, tw1, gr1, _), (g2, _, tw2, gr2, k2) = (feiten(f, lees(f)) for f in (oud, nieuw))
    toon = lambda g, k: " / ".join(sorted(f"{k} {u}".strip() for u in g[k]))
    rijen = [("getal verdwenen", [toon(g1, k) for k in g1 if k not in g2]),
             ("getal nieuw (bron?)", [toon(g2, k) for k in g2 if k not in g1]),
             ("eenheid gewijzigd", [f"{toon(g1, k)} werd {toon(g2, k)}" for k in g1 if k in g2 and g1[k] - {""} - g2[k]]),
             ("term verdwenen", sorted(x for x in t1 if x not in k2))]
    for naam, a, b in (("twijfelwoord", tw1, tw2), ("voorwaardewoord", gr1, gr2)):
        rijen.append((f"minder {naam}en", [f"{w} ({n} werd {b.get(w, 0)})" for w, n in a.items() if b.get(w, 0) < n]))
    w1, w2 = tel_woorden(oud), tel_woorden(nieuw)
    print(f"== {oud} vergeleken met {nieuw}")
    print(f"  woorden: {verschil(w1, w2)}")
    if oud.rsplit(".", 1)[-1].lower() != nieuw.rsplit(".", 1)[-1].lower():
        print("  LET OP: andere extensie, dus de opmaakcode wordt maar aan één kant opgeruimd. Geef beide dezelfde extensie.")
    for soort, items in rijen:
        if items:
            print(f"  {soort} ({len(items)}): " + "; ".join(items))
    if not any(i for _, i in rijen):
        print("  geen verschil in getallen, eenheden, termen of voorwaarden")
    if pers := samengeperst(oud, nieuw):
        print(f"  samengeperst? ({len(pers)}, hint: staan bindwoord, werkwoord en naam bij het symbool er nog?)")
        for x, y in pers:
            print(f"    was: {x[:150]}\n    nu:  {y[:150]}")
    print("  Hint: verklaar elk punt of zet het terug. Het script ziet geen omgekeerde betekenis of verloren redenering.")
    return w1, w2


def tel_woorden(f):
    with contextlib.redirect_stdout(io.StringIO()):
        return check(f, lees(f))


def verschil(a, b):
    return f"{a} werd {b}" + (f" ({100 * (b - a) / a:+.1f} %)" if a else "")


def zinnen_van(f):
    uit = []
    for line in clean(lees(f), f.rsplit(".", 1)[-1].lower()).split("\n"):
        s = re.sub(r"^(?:[-+*•]|\d+\.|\\item)\s+", "", line.strip())
        if s and not re.match(r"[#|\\&%=]", s):
            uit += re.split(rf"{ABBREV}(?<=[.!?])\s+", s)
    return uit


def samengeperst(oud, nieuw):
    """Nieuwe zinnen die bijna enkel woorden uit één oude, duidelijk langere zin bevatten."""
    woorden = lambda z: [w for w in re.findall(r"\w+", z.lower()) if w != "x"]  # x = formule
    a, b = zinnen_van(oud), zinnen_van(nieuw)
    vast_oud, vast_nieuw = set(a), set(b)
    weg = [(z, woorden(z)) for z in a if z not in vast_nieuw]
    uit = []
    for z in b:
        w = woorden(z)
        if z in vast_oud or len(w) < 4 or re.match(r"(?i)(?:met|where)\b", z) and " x " in z:
            continue
        best = max(((len(set(w) & set(v)) / len(set(w)), y) for y, v in weg if len(w) <= 0.75 * len(v)), default=(0, ""))
        if best[0] >= 0.75:
            uit.append((best[1], z))
    return uit


def groei(paren):
    """Meldt per sectie of ze langer werd. Een hint: groei mag, met een reden."""
    langer = [(n, a, b) for n, a, b in paren if b > a]
    for n, a, b in langer:
        print(f"SECTIE GROEIDE: {n} {verschil(a, b)}. Noem wat er slecht uitgelegd was, of schrap {b - a} woorden")
    if len(paren) > 2 and len(langer) > len(paren) / 2:
        print(f"MEESTE SECTIES GROEIDEN: {len(langer)} van {len(paren)}. Schrap opnieuw of kies ook te lange secties")


def compare_alles(oud, nieuw, budget=False, sectie=False):
    """Twee bestanden of twee mappen. Geeft de exitcode."""
    if os.path.isdir(oud) != os.path.isdir(nieuw):
        sys.exit("geef twee bestanden of twee mappen")
    if not os.path.isdir(oud):
        a, b = compare(oud, nieuw)
        paren = [(os.path.basename(nieuw), a, b)]
    else:
        lijst = lambda d: {x for x in os.listdir(d) if x.endswith((".typ", ".tex", ".md")) and x not in ("PLAN.md", "OUTLINE.md")}
        namen, tellen = sorted(lijst(oud) | lijst(nieuw)), []
        for n in namen:
            p, q = os.path.join(oud, n), os.path.join(nieuw, n)
            if os.path.exists(p) and os.path.exists(q):
                tellen.append(compare(p, q))
            else:
                tellen.append((tel_woorden(p) if os.path.exists(p) else 0, tel_woorden(q) if os.path.exists(q) else 0))
        print("== woorden per bestand")
        for n, (x, y) in zip(namen, tellen):
            print(f"  {n}: {verschil(x, y)}")
        a, b = (sum(x[k] for x in tellen) for k in (0, 1))
        print(f"  TOTAAL: {verschil(a, b)}")
        paren = [(n, *t) for n, t in zip(namen, tellen)]
    if sectie:
        groei(paren)
    if budget and b > a:
        print(f"BUDGET OVERSCHREDEN: {b - a} woorden meer dan de oude tekst")
        return 1
    return 0


def lees(f):
    if f == "-":
        return sys.stdin.read()
    try:
        return open(f, encoding="utf-8", errors="replace").read()
    except OSError as e:
        sys.exit(f"kan bestand niet lezen: {f} ({e.strerror or e})")


def self_test():
    import tempfile

    def loop(fn, *a):
        b = io.StringIO()
        with contextlib.redirect_stdout(b):
            fn(*a)
        return b.getvalue()

    lang = "Dit is een gewone zin over de sensor. " * 9
    gevallen = [
        ("bullets onder met", "a.typ", "$ F = B l I $\n\nmet:\n- $B$ --- veld [T]\n", "symbolen in bullets", True),
        ("lopende met-zin", "a.typ", "$ F = B l I $\n\nmet $B$ het magnetisch veld [T] en $l$ de lengte [m].\n", "symbolen in bullets", False),
        ("Fig. splitst niet", "a.md", "Zie Fig. 3 voor de brug.\n", "lange zin", False),
        ("formule breekt prozablok", "a.typ", (lang + "\n\n$ a = b $\n\n") * 4, "lang prozablok", False),
        ("prozablok zonder formule", "a.typ", (lang + "\n\n") * 4, "lang prozablok", True),
        ("LaTeX-formule breekt prozablok", "a.tex", (lang + "\n\\[ a = b \\]\n") * 4, "lang prozablok", False),
        ("figuur ver weg", "a.typ", "Zie @fig:x.\n" + lang * 3 + "\n#figure(rect())<fig:x>\n", "dichtste verwijzing", True),
        ("figuur dichtbij", "a.typ", "Zie @fig:x.\n#figure(rect(" + lang * 3 + "))<fig:x>\n", "dichtste verwijzing", False),
        ("te veel vet", "a.typ", "De *a* en *b* en *c* en *d* zijn vet.\n", "keer vet", True),
        ("twijfelwoord is geen fout", "a.md", "De spanning kan meestal dalen.\n", "meldingen\n  ", False),
        ("te veel symbolen", "a.md", "Hier hangen $a$, $b$, $c$, $d$ en $e$ samen.\n", "symbolen en termen", True),
        ("legende telt niet als dichte zin", "a.md", "met $a$ de x, $b$ de y, $c$ de z, $d$ de v en $e$ de w.\n", "symbolen en termen", False),
        ("prozablok vóór een formule", "a.typ", (lang + "\n\n") * 4 + "$ a = b $\n", "lang prozablok", True),
        ("vet telt over bronregels", "a.typ", "De *a* en *b*\nen *c* en *d* zijn vet.\n", "keer vet", True),
        ("figuur zonder verwijzing", "a.typ", "Tekst.\n#figure(rect())<fig:x>\n", "zonder verwijzing", True),
        ("ongelabelde figuur slikt geen tekst", "a.typ", "Zie @fig:x.\n#figure(rect())\n" + lang * 3 + "\n#figure(rect())<fig:x>\n", "dichtste verwijzing", True),
        ("figuurmacro zonder verwijzing", "a.tex", "\\newcommand{\\imfig}[2]{\\begin{figure}\\includegraphics{#1}\\label{fig:#2}\\end{figure}}\n\\imfig{a.png}{x}\n", "zonder verwijzing", True),
        ("figuurmacro met verwijzing", "a.tex", "\\newcommand{\\imfig}[2]{\\begin{figure}\\includegraphics{#1}\\label{fig:#2}\\end{figure}}\nZie \\autoref{fig:x}.\n\\imfig{a.png}{x}\n", "zonder verwijzing", False),
        ("trivial symbool in itemize", "a.tex", "met:\n\\begin{itemize}\n\\item $t$ : de tijd\n\\end{itemize}\n", "triviale met", True),
        ("regelnummer na meerregelige formule", "a.typ", "Zie $a +\nb$ hier.\n\nDe motor — stopt.\n", "  4: em-dash", True),
        ("gewone zin met met", "a.md", "Bereken met $B$, $l$, $I$, $r$ en $N$ het koppel.\n", "symbolen en termen", True),
        ("voordelen als lopende tekst", "a.typ", "- *Voordelen:* een groter bereik en makkelijk te testen.\n", "voor-/nadelen als", True),
        ("korte voordelen", "a.typ", "*Voordelen:*\n- *Groot bereik:* 155 dB\n\n*Nadelen:*\n- *Prijs:* 1500 euro\n", "voor-/nadelen", False),
        ("lange bullet bij nadelen", "a.tex", "\\textbf{Nadelen:}\n\\begin{itemize}\n\\item " + "woord " * 20 + "\n\\end{itemize}\n", "lange bullet bij voor-", True),
        ("lange bullet elders", "a.md", "Voordelen:\n- *Klein:* 2 mm\n\nDe stappen:\n- " + "woord " * 20 + "\n", "lange bullet bij voor-", False),
        ("em-dash", "a.md", "De motor — die draait — stopt.\n", "em-dash", True),
        ("puntkomma in proza", "a.md", "De stroom stijgt; de weerstand blijft gelijk.\n", "puntkomma", True),
        ("puntkomma in interval mag", "a.md", "Het bereik is [0 ; 5] V.\n", "puntkomma", False),
        ("puntkomma op het einde van een bullet mag", "a.md", "- kantoorapparatuur;\n", "puntkomma", False),
        ("programmacode mag", "a.tex", "import java.util.*; // alle klassen\n", "puntkomma", False),
        ("wrap-figure telt niet als proza", "a.typ", "Zie @fig:w.\n#wrap-figure(rect(" + lang * 3 + "), label: <fig:w>)[Kort.]\n", "dichtste verwijzing", False),
        ("maalteken in #let is geen vet", "a.typ", "#let f(a) = {\n  let b = 2*a*3 + 4*a*5 + 6*a*7 + 8*a*9\n  b\n}\nTekst.\n", "keer vet", False),
    ]
    fout = 0
    for naam, f, tekst, zoek, moet in gevallen:
        ok = (zoek in loop(check, f, tekst)) == moet
        fout += not ok
        print(("ok   " if ok else "FOUT ") + naam)
    z = "De wervelstromen in het metaal onttrekken energie aan de kring zodat de amplitude daalt."
    for naam, tekst, moet in (("herhaling tussen secties", f"# A\n{z}\n# B\n{z}\n", True), ("zelfde sectie is geen herhaling", f"# A\n{z}\n{z}\n", False)):
        ok = ("lijkt op" in loop(herhaling, [("a.md", tekst)])) == moet
        fout += not ok
        print(("ok   " if ok else "FOUT ") + naam)
    b1, b2, b3 = "met $B$ het magnetisch veld [T].\n", "met $S$ het oppervlak [m].\n", "met $S$ het schijnbaar vermogen [VA].\n"
    for naam, teksten, zoek, moet in (
        ("symbool twee keer verklaard", [("a.typ", b1 + "\nTekst.\n\n" + b1)], "al verklaard op regel 1", True),
        ("symbool met twee betekenissen", [("a.typ", b2 + "\n" + b3)], "heet op regel 1", True),
        ("twee betekenissen over bestanden", [("a.typ", b2), ("b.typ", b3)], "heet op a.typ:1", True),
        ("zelfde uitleg in ander hoofdstuk mag", [("a.typ", b1), ("b.typ", b1)], "al verklaard", False),
        ("formulekader mag herhalen", [("a.typ", b1 + "\n#frm([x], $ [0, 1[ $)[" + b1 + "]\n")], "al verklaard", False),
        ("LaTeX-kader met witregels", [("a.tex", b1 + "\n\\frm{x}\n{a}\n{" + b1 + "}\n")], "al verklaard", False),
    ):
        ok = (zoek in loop(dubbel_symbool, teksten)) == moet
        fout += not ok
        print(("ok   " if ok else "FOUT ") + naam)
    paren = [
        ("weggelaten eenheid", "typ", "Meet 5 mV.", "Meet 5.", "eenheid gewijzigd (1)", True),
        ("één van twee eenheden fout", "typ", "Van 5 V en 5 mV.", "Van 5 V en 5 V.", "eenheid gewijzigd (1)", True),
        ("text-eenheid", "md", "Meet $5\\ \\text{mV}$.", "Meet 5 mV.", "geen verschil", True),
        ("samengestelde SI-eenheid", "tex", "\\SI{10}{\\newton\\meter}", "10 N·m", "geen verschil", True),
        ("macht telt mee", "typ", "Factor $10^5$.", "Factor $10^3$.", "getal verdwenen (1): 10^5", True),
        ("minteken telt mee", "typ", "Bij -40 °C.", "Bij 40 °C.", "getal verdwenen (1): -40", True),
        ("verloren getal", "typ", "Meet 5 mV bij 10 V.", "Meet bij 10 V.", "getal verdwenen (1): 5 mV", True),
        ("gewijzigde eenheid", "typ", "Meet 5 mV.", "Meet 5 V.", "eenheid gewijzigd (1)", True),
        ("komma is punt", "tex", "Meet 2,5 V.", "Meet \\SI{2.5}{\\volt}.", "geen verschil", True),
        ("verloren twijfel", "md", "Dit is meestal zo.", "Dit is zo.", "meestal (1 werd 0)", True),
        ("verloren voorwaarde", "md", "Enkel bij kleine rek.", "Bij kleine rek.", "enkel (1 werd 0)", True),
        ("vette term met formule", "typ", '*$R_"gc"$ in een brugarm:* goed.', '*$R_"gc"$ in een brugarm:* goed.', "geen verschil", True),
        ("woordentelling", "md", "Een twee drie vier.", "Een twee.", "woorden: 4 werd 2 (-50.0 %)", True),
        ("samengeperste zin", "md", "Door het kleine oppervlak is de lekstroom laag en de elektrische isolatie hoog.", "De lekstroom laag en isolatie hoog.", "samengeperst?", True),
        ("geschrapte zin is niet samengeperst", "md", "De motor draait snel door het veld. De lekstroom is hier laag.", "De lekstroom is hier laag.", "samengeperst?", False),
        ("figuurbreedte telt niet", "typ", '#image("a1.png", width: 75%)', '#image("a2.png", width: 60%)', "geen verschil", True),
    ]
    with tempfile.TemporaryDirectory() as d:
        for naam, ext, a, b, zoek, moet in paren:
            pa, pb = os.path.join(d, "a." + ext), os.path.join(d, "b." + ext)
            for pad, inhoud in ((pa, a), (pb, b)):
                with open(pad, "w", encoding="utf-8") as h:
                    h.write(inhoud)
            uit = loop(compare, pa, pb)
            ok = (zoek in uit) == moet
            fout += not ok
            print(("ok   " if ok else "FOUT ") + naam + ("" if ok else "\n" + uit))
    with tempfile.TemporaryDirectory() as d:
        for m, inhoud in (("oud", "Een twee drie."), ("nieuw", "Een twee drie vier.")):
            os.mkdir(os.path.join(d, m))
            with open(os.path.join(d, m, "a.md"), "w", encoding="utf-8") as h:
                h.write(inhoud)
        o, n = os.path.join(d, "oud"), os.path.join(d, "nieuw")
        with open(os.path.join(n, "PLAN.md"), "w", encoding="utf-8") as h:
            h.write("plan " * 20)
        ok = "PLAN.md" not in loop(compare_alles, o, n)
        fout += not ok
        print(("ok   " if ok else "FOUT ") + "PLAN.md telt niet mee")
        ok = "SECTIE GROEIDE: a.md" in loop(compare_alles, o, n, False, True) and "GROEIDE" not in loop(compare_alles, n, o, False, True)
        fout += not ok
        print(("ok   " if ok else "FOUT ") + "--sectie meldt enkel groei")
        for naam, a, b, moet in (("budget faalt bij groei", o, n, 1), ("budget slaagt bij krimp", n, o, 0)):
            with contextlib.redirect_stdout(io.StringIO()):
                ok = compare_alles(a, b, budget=True) == moet
            fout += not ok
            print(("ok   " if ok else "FOUT ") + naam)
    uit = loop(check, "a.md", "Dit is cruciaal.\n\nDat is cruciaal.", True)
    ok = "cruciaal' (2): regels 1, 3" in uit
    fout += not ok
    print(("ok   " if ok else "FOUT ") + "--quiet groepeert per soort" + ("" if ok else "\n" + uit))
    print(f"{fout} fout" if fout else "alles in orde")
    return fout


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--self-test"]:
        sys.exit(bool(self_test()))
    elif args[:1] == ["--compare"]:
        paden = [x for x in args[1:] if x not in ("--budget", "--sectie")]
        if len(paden) != 2:
            sys.exit("gebruik: stijlcheck.py --compare [--budget] [--sectie] <oud> <nieuw>")
        sys.exit(compare_alles(*paden, budget="--budget" in args, sectie="--sectie" in args))
    else:
        kort = "--quiet" in args
        args = [a for a in args if a != "--quiet"]
        teksten = [("stdin.md" if f == "-" else f, lees(f)) for f in args or ["-"]]
        for naam, tekst in teksten:
            check(naam, tekst, kort)
        dubbel_symbool(teksten)
        herhaling(teksten)
