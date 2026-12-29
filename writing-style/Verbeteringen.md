---
handwriting-page-id: 29c2ac36-4347-4fcd-9163-d9667f0e26bc
---
feedback van data acq fixes comments

**Bijna al je opmerkingen zijn volledig terecht**, met één grote nuance: je moet **niet van nul herbeginnen voor de inhoud**, wel voor de **vorm en informatiedichtheid**. (Let op: de `![[...png]]`-screenshots uit je Markdown-bestand zitten niet bij de bijlagen, dus ik beoordeel je punten op basis van je tekst en de pdf's.)

### Vergelijking met de andere samenvattingen

**Waar jouw samenvatting duidelijk wint (behouden):**

- **Inhoudelijke juistheid en volledigheid:** 3 van de 4 andere samenvattingen zijn onvolledig (ze stoppen bij druk of temperatuur). De andere bevatten bovendien duidelijke fouten, zoals "Revolver" i.p.v. Resolver, het Doppler-effect bij transit-time ultrasone debietmeters, de volle-brugformule gebruiken voor 1 actief element en fout uitgelegde meerkeuzevragen.
    
- **Examenfocus:** Jouw `EXAMENTIP`-kaders en het 5-stappenplan voor de load-cell-vraag zijn veruit het sterkst.
    

**Waar de andere samenvattingen beter scoren (meenemen):**

- **Omvang en scanbaarheid:** _Vierkante Passer_ dekt de volledige leerstof (t.e.m. MQTT) in ~65 pagina's, terwijl jouw theorie ~145 pagina's telt. Jouw tekst leest als een mini-handboek in volzinnen; de anderen gebruiken kortere bullets en zetten figuren direct naast of onder de uitleg.
    
- **Top-down structuur:** Bij bv. temperatuursensoren zetten de anderen het grote overzicht _vooraan_ het hoofdstuk, zodat je eerst het kader ziet; bij jou staat die vergelijkingstabel pas helemaal op het einde (p. 117).
    

### Check van jouw lijst met fixes

- **"Goed in een vacuüm, zwak op documentniveau":** Spot-on. Dat is een typisch LLM-probleem: elke alinea is lokaal mooi uitgewerkt, maar alles krijgt hetzelfde visuele gewicht. Daardoor verdrinken kernmechanismen in proza en herhaalde `met:`-lijstjes onder elke formule.
    
- **Afhaken vanaf debiet- en temperatuursensoren:** Zeer terecht. Vanaf H15 wordt het tekst- en formulezwaar met weinig visuele ankerpunten. Top-down openen met een overzichtstabel + kortere blokken per sensor lost dit direct op.
    
- **Potentiometer-oefening (foutenvoortplanting) weg/inkorten:** Terecht — die uitgebreide PLC-oefening (p. 29–30) staat in geen enkele andere samenvatting.
    
- **Voor- en nadelen als bullets i.p.v. tabellen:** Terecht. Smalle 2-kolomstabellen voor één sensor breken woorden lelijk af en vreten ruimte; gebruik korte `+`/`−`-bullets en bewaar tabellen enkel om **3+ sensoren te vergelijken**.
    
- **Figuren direct bij hun tekst + zelf annoteren:** Terecht. Zwevende figuren breken je begrip; annotaties rechtstreeks op de figuur ($B_x$/$B_y$, blinde zone, $\omega$/$n$) vervangen halve alinea's tekst.
    
- **Inhoudelijke verscherpingen (inductie, $\Delta x/\Delta t$ bij Hall, incrementele encoder):** Allemaal terecht. Je nieuwe 3-bullets voor _self-induction_ zijn veel helderder dan het huidige proza, en H10.1 (nu ~2 pagina's) kan makkelijk naar een halve pagina zonder verlies van examenstof.
    

### 3 regels voor je `writing-style` / samenvatting-repo

1. **Top-down per hoofdstuk:** Start elk hoofdstuk met één compact overzicht (tabel of beslisboom) vóór je de sensoren apart bespreekt.
    
2. **Pijlketens i.p.v. opstelproza:** Beschrijf werkingsprincipes altijd als keten (`ingang → fysisch effect → elektrisch signaal → uitlezing`) en beperk alinea's tot max. 2–3 regels.
    
3. **Schrap vaste boilerplate:** Geen `met:`-lijst onder formules voor evidente symbolen ($t$, $R$, $V$), en geen tabellen voor voor- en nadelen van één enkele sensor.
    

Wil je dat we deze principes eerst omzetten naar concrete herschrijfregels voor je `writing-style` skill, of meteen één zwak stuk (bv. Debiet of Inductie) als sjabloon herwerken?

De basis van je skill is inhoudelijk sterk en streng onderbouwd, maar na 36 micro-patches begint `SKILL.md` zijn eigen regels tegen te werken. Dit zijn de belangrijkste verbeterpunten.

SKILL.md+ 1

### 1. `SKILL.md` is zelf te groot geworden

In `onderzoek.md` haal je SkillsBench aan als bewijs dat compacte skills met hoogstens 3 modules veel beter scoren dan uitputtende bundels, maar `SKILL.md` zit intussen vol uitzonderingen en taakspecifieke recepten. Omdat alles in één blok zit, verwatert de aandacht van het model voor je kernregels.

SKILL.md+ 1

Splits `SKILL.md` op in een korte kern en laad de rest enkel wanneer nodig:

- **Kern (`SKILL.md`, max. ~50 regels):** alleen je bronnenregel, proza/lijst-keuze, zinsregels, formules/figuren en korte controle.
    
- **`references/condense.md`:** verplaats heel sectie 7 (woorddoelen, 70%-regel, twee passes, feiten in twee richtingen) hierheen.
    
    SKILL.md
    
- **`references/full-summary.md`:** verplaats `OUTLINE.md`, de verse-lezer-audit en de document-checks hierheen, zodat die niet meeladen bij een korte Obsidian-note.
    
    SKILL.md
    

### 2. Tegenstrijdigheden en blinde vlekken in `SKILL.md`

- **Proza tegenover 10-seconden scantest:** sectie 2 duwt sterk naar lopende tekst, terwijl sectie 9.4 eist dat je zonder elk woord te lezen meteen werking, formule en keuzevoorwaarde vindt. Voeg een concrete grens toe tegen tekstblokken (bv. splits een alinea boven ~80 woorden of breek lange secties visueel op) en leg vast hoe een herhalend sensor- of typeblok eruitziet.
    
    SKILL.md
    
- **Versnipperde regels voor voorbeelden:** de voorwaarden voor voorbeelden en toevoegingen staan nu op drie plekken (sectie 3.3, 3.5 en 7) met subtiel andere uitzonderingen. Breng die samen op één plek.
    
    SKILL.md
    
- **Lengtebudget zonder anker:** sectie 3.0 vraagt om een lengtebudget in `OUTLINE.md`, maar zegt niet hoe het model dat berekent. Zonder anker (bv. max. 60 tot 100 woorden per inhoudelijke slide, of een streefaantal pagina's voor het hele vak) kiest een LLM een te ruim budget.
    
    SKILL.md
    
- **Figuren te vaag geregeld:** "Tekst, formule en figuur staan bij elkaar" voorkomt niet dat figuren onderaan een sectie belanden of getoond worden zonder uitleg van hun werking. Zet expliciet: elke figuur staat direct bij de bijhorende alinea of bullet, en een figuur zonder uitleg van de werking mag er niet in.
    
    Fixes voor samenvatting.md+ 1
    
- **Eenzijdige prikkel bij de verse lezer:** sectie 9.1 straft de tekst enkel als er een feit _ontbreekt_ om een examenvraag te beantwoorden. Dat duwt het model richting langere, defensieve tekst. Laat de verse lezer ook verplicht minstens één overbodige zin of herhaling per sectie aanwijzen.
    
    SKILL.md
    
- **Te zware eindchecklist:** sectie 9 combineert vijf zware controles (examenvragen, verse lezer, schraptest, tussenstaptest, vier documentchecks, pairwise vergelijking en script), waardoor een model in de praktijk stappen gaat overslaan. Maak het onderscheid tussen een snelle check (korte tekst) en de volledige audit (heel hoofdstuk).
    
    SKILL.md
    
- **Kleine drift:** sectie 9.5 zegt nog dat `stijlcheck.py` alleen vaste woorden herkent, terwijl het script nu ook `met:`-lijsten en voor- en nadelentabellen meldt.
    
    SKILL.md+ 1
    

### 3. Bugs en gemiste checks in `stijlcheck.py`

Het script checkt nu vooral losse woorden en zinnen, en mist precies de documentproblemen die je bij DAQ zag:

- **Zinssplitsing breekt fout af:** de regex splitst verkeerd na afkortingen zoals `bv.`, `o.a.` of `Fig.` gevolgd door een hoofdletter of `*`, en mist zinnen die met een getal of inline wiskunde beginnen.
    
- **`met:`-check te smal:** de regex vangt enkel exact `$t$`, `$R$`, `$V$`, `$I$` en mist Typst-spaties zoals `$ t $` en andere evidente grootheden (`$F$`, `$m$`, `$v$`, `$T$`, `$P$`, `$A$`).
    
- **Geen check op alinea- en sectielengte:** voeg een melding toe voor alinea's boven ~80 woorden en voor lange prozastukken (> 200 woorden) zonder formule, figuur of lijst.
    
- **Geen figuurcheck voor Typst:** vlag `#figure(` met zwevende `placement` of meerdere `#figure(`-blokken direct achter elkaar zonder tekst ertussen (het stapelen onderaan een sectie).
    
- **Oorzaak in bullets:** sectie 2 verbiedt _omdat/waardoor/dus_ in korte eigenschappen-bullets, maar het script controleert dat nog niet (enkel een ruwe `BULLET_SHARE > 0.6`).
    
    SKILL.md+ 1
    


Your `writing-style` v0.7.1 is unusually disciplined and already better engineered than 99% of prompt skills—especially the modular split and evidence log. **The problem is that you have optimized a local maximum.** Roughly 70% of your rules and linter target _sentence-level polish_ (banned words, em-dashes, word counts, AI-tics), which your own `onderzoek.md` flags as preference (`P`) with no proven learning gain—and your own blind test (0.6.0 vs. 0.5.3) was basically a coin flip (5–6 out of 9–10).

SKILL.md+ 4

Meanwhile, the things that actually made you stall today (eddy-current damping, membrane radial vs. tangential stress, zoning out after Ch. 15 of DAQ) were never caused by an em-dash. They were **mental-model, visual-integration, and exam-discrimination failures**.

## 1. What Is Actually Missing (4 Moonshot Leaps)

### A. Pedagogical Architecture Over Prose Polish

Right now the skill optimizes _readable sentences_, not _sticking concepts_:

- **Contrastive framing ("Don't confuse X with Y"):** Your `onderzoek.md` cites Alfieri et al. (2013, d=0.50d=0.50) on comparing cases, yet `SKILL.md` has no rule forcing explicit contrast blocks. Engineering exams overwhelmingly test confusable pairs (piezo-electric vs. piezo-resistive, Hall vs. VR, Kelvin 4-wire vs. pulsed current). Make a short _Onderscheid / Valkuil_ contrast mandatory whenever a chapter introduces ≥2 mechanisms that share surface features.
    
    SKILL.md+ 1
    
- **Intuition-before-formalism:** Section 3 says "name the concept and its parts, then behavior and why," which still produces textbook prose. For counter-intuitive physical mechanisms, require a **1-sentence physical intuition/mental model** (like the damped swing for an LC proximity sensor, or the clamped lid bending for a membrane) _before_ the equation.
    
    SKILL.md
    
- **Exam-weighted budgeting (not slide-weighted):** `full-summary.md` anchors length to _60–100 words per slide_. That guarantees bloat whenever a professor spends 8 slides on a low-yield worked example (like the potentiometer error-propagation exercise) and under-explains a 1-slide exam favorite. Anchor `OUTLINE.md` budgets to **past exam weight + conceptual difficulty**, not slide count.
    
    full-summary.md
    

### B. Port `uni-exercises`'s Visual Pipeline Into `writing-style`

`uni-exercises` is already years ahead of `writing-style` visually: it enforces **"image first, then text,"** uses `slidefig` + `slideannot` with numbered callouts (①, ②, ③), and forces the prose to point to the callouts rather than narrating the image. `writing-style` buries figures in a 4-line bullet in Section 5.

SKILL (1).md+ 1

- **Upgrade:** Make `slidefig` / `slideannot` (or CeTZ/Typst annotated diagrams) a first-class stage of `writing-style`.
    
- **Visual-PDF Critic Gate:** Text linters cannot see page breaks, cramped tables, or unreadable crops. Add a mandatory post-compile step for full summaries: render `.typ` → PNG pages and run a vision-model pass checking only **4 layout invariants** (text+figure in same viewport, no wall-of-text pages, legible annotations, no awkward table splits).
    

### C. Replace Half the Rules With 3 Golden Exemplars

`onderzoek.md` cites Anthropic's finding that **examples steer style far better than rules**, yet `SKILL.md` only contains two tiny sentence-level examples.

SKILL.md+ 1

- **Upgrade:** Add a `references/exemplars.md` with **3 full, real, approved gold-standard blocks** (1 physical mechanism + annotated figure, 1 multi-sensor comparison/contrast block, 1 Typst worked example) and 1 annotated "bad AI draft → fixed draft" diff. LLMs imitate concrete structure 10× more faithfully than they follow 40 abstract negative constraints.
    

### D. Upgrade `stijlcheck.py` From Word Police to Cognitive-Load Linter

`stijlcheck.py` catches surface tics well, but misses macro-failures. Four high-leverage deterministic metrics to add:

stijlcheck.py

- **Cross-section redundancy score:** Flag n-gram / sentence-embedding overlap across sections (directly targets the LongEval "section islands" problem).
    
    onderzoek.md
    
- **Concept density per sentence:** Count inline math symbols + capitalized/bolded technical terms per sentence (directly operationalizes Kleijn's content-words-per-clause predictor).
    
    onderzoek.md
    
- **Reference-to-figure distance:** Measure line distance between `@fig-...` and `#figure(...)` so figures never drift away from their explanation.
    
- **Glossary drift check:** Flag any symbol defined twice in `met:` blocks across the same file.
    

## 2. Why Your Current Evaluation Can't Prove the Skill Helps

Two subtle traps in your current audit setup:

1. **Preference ≠ Learning:** Blindly picking which paragraph "reads better" doesn't measure comprehension—Guo et al. (2025) showed LLM text gets equal preference ratings while producing _worse_ human comprehension.
    
    onderzoek.md
    
2. **Your "Fresh Reader" Audit Cheats With Pretraining:** Asking a frontier LLM to answer DAQ exam questions from your summary doesn't test whether a _student_ can learn from it—the model already knows how an LVDT works and can easily find a plausible quote to cite even if a causal link is missing.
    
    full-summary.md
    

## 3. How to Actually Prove the Skill Works (3-Tier Eval Framework)

### Tier 1: Fast Automated Regression Suite (`~/.claude/eval/`, run on every version bump)

Build a fixed **12-task benchmark** from real KU Leuven inputs (messy notes, dense slides, condense task, full chapter, lab report, philosophy argument) and run **No-Skill Baseline vs. Current Skill vs. Candidate Skill** on:

- **Factual fidelity (2-way):** Precision (0 hallucinated claims not in source) and Recall (% of ground-truth exam facts preserved).
    
- **Weak-Model Closed-Book Exam Test (fixes the pretraining cheat):** Instead of a frontier model, feed the generated text + **novel/perturbed exam questions** (e.g., flipped signs, swapped parameters, or anonymized system names like "Sensor X" / "Circuit Y") to a _weak_ model (e.g., Flash-Lite / Haiku) instructed to answer _strictly_ from the text. Weak models break immediately when a causal bridge or decision condition is implicit.
    
- **Cross-Family Decomposed Pairwise Judge:** Have a _different_ model family (to eliminate self-preference bias) judge swapped A/B pairs on **5 binary checks** (causal completeness, contrast clarity, 10s scanability, zero bloat, word-budget compliance) instead of an overall score.
    
    onderzoek.md
    

### Tier 2: Your Own Blinded Crossover Study (N = 1, High-Validity Proof)

On your next 2–4 unfamiliar chapters (before you study them):

1. Randomly assign half the subtopics to **Pipeline A (with `writing-style`)** and half to **Pipeline B (minimal baseline prompt: same sources, same Typst template, blinded)**.
    
2. Track **4 objective metrics** while studying:
    
    - **First-pass reading time** (minutes per subtopic).
        
    - **Confusion interrupts** (how many times you have to pause and ask an AI to explain something—your strongest real-time failure signal).
        
    - **48–72h delayed closed-book exam score** on past exam questions (tests actual retention and transfer, not fluency).
        
    - **10-second lookup speed** (open-book time to locate a condition/formula).
        

If `writing-style` cuts confusion interrupts and raises 72-hour closed-book scores at equal or lower reading time, you have real proof. If it doesn't, you know which rule isn't pulling its weight.

### Tier 3: Classmate A/B Micro-Test (Low Effort, Real Human Data)

Since your summaries are already shared on GitHub for KU Leuven students, you have free test subjects. Give 6–10 classmates two versions of _one_ notoriously tricky chapter (e.g., DAQ Flow/Temp sensors or Signal Conditioning: old summary vs. moonshot version), followed by a 10-question past-exam quiz + time taken. Even N=8N=8 on real exam items beats 100 LLM-judge runs.

Data-acquisitie_Samenvatting.pdf

Which piece do you want to build first: the **Tier 1 eval harness** (so every future edit to `writing-style` is actually measured), or the **Golden Exemplars + visual/contrastive upgrade** to `SKILL.md`?
### 4. Klein detail in `onderzoek.md`

Onder "Tekst van LLM's" staan Clark, Martin & Mahowald (2026) en Cekini e.a. (2026, arXiv 2610.23715) elk twee keer kort na elkaar met bijna dezelfde inhoud. Die dubbele rijen kun je samenvoegen.

onderzoek.md

Wil je dat ik eerst een opgeschoonde, opgesplitste versie van `SKILL.md` uitwerk, of eerst de extra checks en bugfixes in `stijlcheck.py` schrijf?

### Overzicht: wat je nog níét hebt overgenomen per repo

|**Repo**|**Primaire bron / oorsprong**|**Nieuw idee dat je nog mist**|
|---|---|---|
|**`Dodaios/ste80-humanizer`**|Karpathy's "80% ASD-STE100"-post + Wikipedia _Signs of AI writing_|Deterministische `--compare ORIG REWRITE` en `--check-additions` in het lintscript om verloren/gewijzigde getallen, eenheden (`50 ms` → `50 s`) en kwalificaties (`up to 60%` → `60%`) automatisch te vangen; `--max-findings N` voor geleidelijke opschoning van oude samenvattingen.|
|**`AminBlg/SimpleEnglish`**|Officiële **ASD-STE100 Issue 9** (jan. 2025)|`check_numbers.py` in CI (herberekent eval-cijfers uit ruwe runs) + `--self-test` unit-tests op de linter zelf; vergelijking met pre-ChatGPT menselijke voorbeelden (vóór 30 nov. 2022); bij `ultra` repareert de verse agent **enkel** de zinnen die hij niet kon volgen; optionele `PostToolUse`-hook die automatisch lintt bij elke `Write`/`Edit`.|
|**`docwriter-org/plain-writing-skill`**|Full Stack Data Lab & WInE Lab (CMU)|Evals strikt scheiden van de geïnstalleerde skill via `.gitattributes`; zusterrepo **`docwriter-org/mine-writing-rules`** (stijlregels gemined en ontdubbeld uit **63 stijlgidsen**) en **`docwriter-org/style`** (leert automatisch jouw stijl uit eigen voorbeelden).|
|**`danyuchn/asd-ste100-skill`** _(en verwante STE-skills)_|ASD-STE100 (luchtvaartonderhoud)|Expliciete linter-les: vlag **nooit** automatisch onzekerheidswoorden (_kan/mogelijk_), omdat een script een feitelijke nuance niet van beleefde opvulling kan onderscheiden en een model anders foute harde claims maakt.|
|**`blader/humanizer`**|Wikipedia _Signs of AI writing_|**Writing sample** meegeven (2–3 alinea's van je eigen stijl als vast anker) + expliciete **"leave it alone"-regel** als een alinea al goed werkt, om nodeloos herschrijven te stoppen.|
|**`bevibing/tutor-skills`**|Eigen Obsidian-workflow|Vaste vraagmix bij oefenbestanden ($\ge 60\%$ recall, $\ge 20\%$ toepassing, $\ge 2$ analysevragen), apart **Exam Traps**-overzicht gelinkt aan conceptnotes, en **error notes** per concept zodat herhaalsessies een fout begrip in een _nieuwe context_ hervragen.|
|**`SenmuuuuW/universal-diagnostic-tutor-skill`**|Eigen diagnostisch leskader|Vaste **failure taxonomy** voor feedback op slechte uitleg (_te snel, antwoord te vroeg, geen diagnose, figuur helpt niet_), een expliciet _multimodal material contract_, en één kopieerbare **Learning State Card** (`Already understood / Still weak / Next best step`) voor continuïteit zonder verborgen geheugen.|

### De 4 bronnen en ideeën met de hoogste winst voor jou

1. **Voeg `--compare` en `--self-test` toe aan `stijlcheck.py` (uit `Dodaios` & `AminBlg`):** In `condense.md` vraag je het model om feiten en getallen in twee richtingen te checken, maar een Python-diff op getallen, eenheden, symbolen en kwalificaties doet dat 100 % deterministisch en zonder eigen bias. Met `--self-test` breek je bovendien je eigen regexen niet meer bij updates.
    
2. **Gebruik Karpathy's escalatieladder als brug tussen tekst en visueel:** Zijn oorspronkelijke STE80-post stopt niet bij tekst, maar schaalt bewust op: _korte heldere tekst (80% STE) → diagrammen → interactieve HTML-widgets → korte animaties/video's_. Voor taaie ingenieursconcepten zoals het membraan of wervelstromen is een extra alinea tekst vaak de verkeerde trede van die ladder.
    
3. **Repareer chirurgisch na een verse-lezer-audit (uit `AminBlg` `ultra`):** Laat de agent na de verse-lezer-test **enkel de falende zinnen** herschrijven in plaats van de hele sectie opnieuw te genereren — anders introduceer je bij het oplossen van één gat nieuwe fouten elders.
    
4. **Raadpleeg `docwriter-org/mine-writing-rules` en houd evals buiten je skill-installatie:** Die 63 ontdubbelde stijlgidsen zijn de beste gratis bron om te zien welke structuurregels universeel terugkomen, en `.gitattributes` houdt je skill zelf licht voor SkillsBench terwijl je evals en ruwe testruns netjes in dezelfde repo wone

ben je ook kritisch geweest dat je niet gewoon alles overneemt om het over te nemen

Eerlijk: **nee, niet streng genoeg.** Ik heb in mijn vorige antwoord vooral gezocht naar wat je _nog niet_ had, terwijl we net daarvoor vaststelden dat je skill al over-geoptimaliseerd is op losse stijlregels en elk extra idee context kost.

Als je die lijst streng langs je eigen lat legt (compacte skill, bewezen leerwinst boven voorkeur, en nuttig voor statische Typst-samenvattingen), blijft er veel minder over:

**Wat ik te makkelijk aanraadde — gewoon negeren:**

- **`docwriter-org/mine-writing-rules` (63 stijlgidsen):** zuivere valkuil. Stijlgidsen zijn grotendeels Engelse conventies zonder begripsbewijs; hier nog regels uit gaan delven maakt je skill precies weer dikker op het verkeerde niveau.
    
- **Karpathy's escalatieladder (widgets/animaties):** relevant voor interactieve uitleg in chat, maar nutteloos voor een statische PDF-samenvatting in Typst.
    
- **`PostToolUse`-hook bij elke edit:** botst rechtstreeks met je eigen twee-passenregel (eerst volledig uitleggen, daarna pas inkorten) en kost enkel ruis en tokens tijdens het schrijven.
    
- **Vraagmixen, error-notes, Learning State Cards (`bevibing` / `SenmuuuuW`):** pure bureaucratie voor jouw workflow — je geeft zelf al direct en kort aan waar je vastzit, en examenvragen wil je enkel op vraag.
    
- **Pre-ChatGPT voorbeelden & eigen _writing sample_ (`AminBlg` / `blader`):** pre-2022 handboeken zijn zelden didactisch sterk, en bij een examensamenvatting wil je heldere structuur, geen literaire "eigen stem".
    

**Wat de kritische test wél overleeft (hoge winst, nul skill-bloat):**

- **`--compare` en `--self-test` in `stijlcheck.py`:** zit volledig in Python (0 extra prompt-tokens) en vangt keiharde fouten bij inkorten (verloren getallen, eenheden of grenswaarden zoals `50 ms` → `50 s`).
    
- **Chirurgisch herstellen na de verse-lezer-audit:** één bijzin in `full-summary.md` zodat het model enkel de falende zinnen fixt in plaats van een hele sectie te hergenereren en nieuwe fouten in te voeren.
    
- **Evals scheiden met `.gitattributes`:** houdt je geïnstalleerde skill licht terwijl je testruns in dezelfde repo blijven.
    
- **De anti-regel uit `danyuchn`:** _niet_ automatisch twijfelwoorden (_kan, meestal_) vlaggen in je linter, anders dwing je het model om genuanceerde feiten foutief hard te maken.
    

De rest uit die repos klinkt slim op GitHub, maar lost geen enkel probleem op dat je vandaag effectief bij Data-acquisitie had.

mmhh oke maar widgets en of animaties kan die kunnen met een link in github repo staat is mogelijk voor echt bewegende dingen te zien en AI kan die al maken

  

daarbij het is niet alleen voor typst maak algemeen ook tutoring en soms een focus om kleine widgets en of korte gifs te maken kan waardevol zijn

Daar heb je gelijk in, mijn afwijzing was te kort door de bocht. Een klikbare link via GitHub Pages houdt een Typst-PDF gewoon printbaar en rustig, en bij tutoring werkt een kleine simulatie vaak veel sneller dan een extra alinea tekst.

De sleutel om het scherp te houden is een **strikte trigger**, zodat een AI geen overbodige widgets begint te bouwen:

- **Wanneer wel:** alleen bij **dynamische of ruimtelijke mechanismen** waar het schuiven van één parameter meteen het verband toont, zoals faseomkering bij een LVDT, aliasing bij sampling, een draaiveld, Corioliskracht of membraandoorbuiging. Nooit voor statische feiten of pure algebra.
    
- **Waar het hoort in je skills:** niet in de kern van `writing-style`, maar in `figures-and-plots` als uitbreiding op je bestaande regel voor beweging of velden in `uni-exercises`. Als de cursus geen bruikbare gif of animatie heeft (of je blijft vastzitten), laat je een los 1-bestand HTML/SVG-widget of korte GIF maken en lokaal openen. In je eigen onderzoekslog staat daar trouwens al een klein positief effect voor genoteerd (Berney & Bétrancourt, 2016: g=0,226g=0,226).
    
    SKILL (1).md+ 1
    
- **Hoe in je KU Leuven-repo:** zet losse `.html`-widgets in één map (bv. `widgets/`) via GitHub Pages en plaats enkel een korte link in het bijschrift van de statische figuur in Typst (`Interactieve simulatie`).

## 1. Inhoudelijke bruggen in plaats van losse eilandjes

In Elektrische Machines bouwt elk hoofdstuk rechtstreeks voort op het vorige door expliciet te benoemen wat gelijk blijft en wat er verandert. In hoofdstuk 3 schakel je van DC naar AC met: _"Bij een DC-machine staat het magnetisch veld van de stator stil en schakelt een mechanische commutator de rotorstroom om. In een driefasige AC-machine valt die commutator weg."_. In hoofdstuk 4 staat: _"De driefasige stator en haar draaiveld blijven hetzelfde als in hoofdstuk 3. Enkel de rotor verschilt per type."_. En hoofdstuk 5 opent met exact dezelfde haak: zelfde stator met draaiveld, andere rotor.

Daardoor hoef je brein geen zes aparte machines uit het hoofd te leren, maar één boom met aftakkingen. Op een mondeling examen — waar 50% van de punten zit op het verklaren en combineren van werking en constructie — geeft dat je meteen een kapstok om hardop te vertellen. In Data-acquisitie spring je van sensor naar sensor zonder zulke contrastbruggen, waardoor elk nieuw onderwerp (vooral vanaf debiet en temperatuur) weer als losse leerstof voelt.

## 2. Eerst het fysieke probleem, dan pas de oplossing of formule

Elektrische Machines motiveert bijna elke constructiekeuze of vergelijking vanuit het probleem dat anders fout loopt:

- **Commutator:** zonder omschakeling keert het koppel na een halve omwenteling van zin om, dus heb je een mechanische gelijkrichter nodig.
    
- **Gelamelleerde kern:** een wisselend veld wekt wervelstromen op in massief ijzer, dus stapel je dunne lamellen om het stroomoppervlak te verkleinen.
    
- **Rotorweerstand $R_2/s$:** een eigen sectietitel vraagt letterlijk _"Waarom staat er $R_2/s$ i.p.v. $R_2$?"_ en lost eerst het frequentieprobleem ($f_r = s \cdot f_s$) op voor de algebra komt.
    
- **Universeelmotor:** opent rechtstreeks met de vraag waarom een seriemotor wél op AC blijft draaien terwijl een shuntmotor enkel trilt.
    

In Data-acquisitie duiken formules en schakelingen veel vaker op _voordat_ je het probleem voelt (zoals de PTAT-junctiesensor of `GAIN` en CMRR in hoofdstuk 17). Zodra je het probleem niet eerst ziet, moet je de formule memoriseren in plaats van ze af te leiden.

## 3. Sterkere mentale ankers, minder staccato-onderbrekingen

Drie vormkeuzes houden de _flow_ in Elektrische Machines hoog:

- **Concrete mentale modellen en animaties:** het trein- en fietsvoorbeeld vóór het algemene werkingspunt, de kompasnaald voor $T = k B_s \times B_R$, de drie waarnemersperspectieven (_stator_, _synchronous_ en _rotor view_ bij 1500 vs. 1480 tr/min) en directe GIF-links bij bewegende velden maken de fysica direct voorstelbaar.
    
- **Oefeningen ingebed bij de theorie:** de kenplaatoefening staat midden in hoofdstuk 5, en elke reeks uitgewerkte oefeningen staat op het einde van het eigen hoofdstuk met een kort _Kerninzicht_. In Data-acquisitie zitten bijna alle examenvragen pas helemaal achteraan in hoofdstuk 23, losgeknipt van de uitleg.
    
- **Rustiger visueel ritme:** in Elektrische Machines staan symboolverklaringen onder een formule compact in één zin (`met T het koppel [N·m], ...`), waardoor je oog door de redenering blijft glijden. In Data-acquisitie kapt elke formulekader + meerregelige `met:`-bulletlijst + `CONCEPT`-kader + `EXAMENTIP`-kader het verhaal om de tien regels af.
    

## 4. Wat dit blootlegt over je `writing-style` skill

Het opvallendste is dat je huidige `writing-style` skill en `stijlcheck.py` **precies een paar van de sterkste stukken uit Elektrische Machines zouden afstraffen**.

In sectie 1.2 van Elektrische Machines staat: _"Nu je weet hoe een motor mechanisch samenwerkt met zijn belasting, kijken we naar de opbouw binnenin de machine."_. De regex in `stijlcheck.py` (`\bnu je\b...\bweet\b`) zou die zin als verboden aankondiging vlaggen, en de 80-woordengrens zou volledige causale alinea's zoals _Open veld circuit_ (2.4.1) of _Werkingsprincipe_ (5.2) in stukken hakken.

Daar zit de echte onderscheidende regel die nog mist:

- **Lege aankondigingen schrappen** (_"In dit hoofdstuk bespreken we X, Y en Z"_) — die dragen nul informatie.
    
- **Inhoudelijke contrastbruggen wél toelaten** (_"Zelfde stator met draaiveld als bij synchroon, maar nu een kortgesloten rotor"_) — die verbinden het mentale model over secties heen en voorkomen het gevoel van losse alinea's in een vacuüm.
    
- **Aanpassen aan het vaktype:** bij een mondeling systeemvak (4–5 kernmachines die op elkaar voortbouwen) wint een vloeiende _probleem → constructie → mechanisme_-keten. Bij een breed meerkeuzevak als Data-acquisitie (25+ sensoren met giscorrectie) heb je naast dat verhalende mechanisme ook een top-down vergelijkingskader nodig om ze uit elkaar te houden.

ben je geen fan van de met regel, ik vind meestal dat het zeker onbekende formulesverduidelijkt maar het neemt wel veel plaat is dus idk?
ik ben wél fan van onbekende symbolen direct bij de formule verklaren — alleen niet als een **verticale bulletlijst van zeven regels** onder elke vergelijking.

Je screenshot laat allebei de kanten tegelijk zien:

- **Waar het echt helpt:** bij $S$ (oppervlakte, niet schijnbaar vermogen) en vooral $\theta$ (hoek met de _normaal_, niet met het spoelvlak zelf) is een korte verklaring vlak bij de formule goud waard. Dat voorkomt _split attention_: je hoeft niet terug te bladeren om de definitie op te zoeken.
    
- **Waar het te veel plaats vreet:** de lijst neemt zeven regels in beslag voor één korte formule, terwijl bekende of net gedefinieerde symbolen zoals $I$ en $B$ gewoon herhaald worden. Zulke overbodige herhaling zorgt voor visuele ruis (_redundancy effect_) en hakt het verhaal in stukjes.
    

Je past de betere oplossing eigenlijk zelf al toe in de formulekaders van Elektrische Machines: **één compacte `met`-zin** (eventueel iets kleiner of lichtgrijs) direct onder de formule, met enkel de nieuwe of verwarbare symbolen. Dezelfde lijst krimpt dan van 7 naar 2 regels zonder informatieverlies:

> _met $M$ het koppel [N·m], $N$ het aantal windingen [-], $S$ de lusoppervlakte [m²] en $\theta$ de hoek tussen de normaal op het spoelvlak en $\mathbf{B}$ [rad]._

Een simpele regel die het beste van beide werelden combineert voor `writing-style`:

1. **1–2 nieuwe symbolen:** benoem ze gewoon in de zin vóór de formule (geen `met:` nodig).
    
2. **3+ nieuwe of verraderlijke symbolen:** zet ze in één doorlopende `met`-zin (of een compacte 2-kolomslegende in Typst) direct onder de formule, en sla bekende/evidente symbolen over.
    
3. **Alleen in het losse formularium:** zet daar wél elk symbool compact onder de formule, omdat een formularium zonder omliggende tekst leesbaar moet zijn.


ik heb al vaak gehadmet skill of algemeen dat ik zeg tegen de AI je mag echt stukken herschrijven, structuur herdenken en verkorten en dan doet die maar 1 of twee stukken

Dat komt door vier concrete remmen die tegelijk werken — waarvan er twee rechtstreeks in je eigen prompt en skill zitten.

## Waarom een agent toch maar 1 à 2 stukken aanpast

- **Je eigen skill trapt op de rem:** In `SKILL.md` staat _"Een goede zin van Ruben wijzig je pas na akkoord"_ en in `condense.md` staat _"herschrijf pas na akkoord"_. Als die voorzichtige regel in zijn context zit naast jouw losse _"je mag echt hele stukken herschrijven"_, kiest het model de veiligste route: zo min mogelijk stukmaken.
    
- **"Mag" en "zoals X" werken als magneet:** In je notitie staat _"zoals de torque en tegen em k formules"_ en _"je mag echt hele stukken herschrijven, verkorten etc"_. _"Mag"_ leest een model als optioneel, en het concrete voorbeeld (_"zoals..."_) kaapt de aandacht: het fixt exact die twee formules, plakt er misschien nog één cosmetische edit bij, en beschouwt de taak als af.
    
- **Ankereffect bij in-place bewerken:** Zolang de agent met `Edit`-calls in het bestaande `.typ`/`.tex`-bestand werkt, ziet elke alinea er op zichzelf wel "oké" uit. Een LLM gooit zelden de structuur van een bestaand document om als de oude tekst recht voor zijn neus ligt.
    
- **Lazy stopping bij lange bestanden:** Een volledige samenvatting grondig herdenken kost veel output-tokens en tool-calls. Zonder harde dekkingseis per hoofdstuk stopt de agent na de eerste 2–3 zichtbare fixes.
    

## Hoe je wél afdwingt dat hij alles grondig herwerkt

### 1. Vervang vrijblijvende tekst door een harde opdracht in je fix-notitie

Zet in plaats van _"je mag echt hele stukken herschrijven, verkorten etc"_ een korte instructie die expliciet het akkoord geeft en het anker weghaalt:

Markdown

```markdown
## Werkwijze (verplicht)
- Akkoord voor grote herwerking is bij deze gegeven: je MOET elk hoofdstuk volledig doorlopen, niet enkel de genoemde voorbeelden.
- Werk hoofdstuk per hoofdstuk (1 hoofdstuk per stap/worker, nooit de hele file in één pass).
- Herbouw elk zwak hoofdstuk vanuit een nieuw sectieplan (slides + video-transcripts + huidige tekst als bron), niet met kleine zins-edits op de oude structuur.
- Rapporteer na afloop een tabel met ALLE hoofdstukken: oud aantal woorden → nieuw aantal woorden, wat structureel veranderd is, en welke punten uit de transcripts/fixes verwerkt zijn. Een hoofdstuk mag enkel op "ongewijzigd" staan met expliciete reden.
```

### 2. Knip het werk op in 2 gescheiden fases (anders blijft hij patchen)

Vraag nooit in één beurt _"herdenk de structuur én herschrijf de hele samenvatting"_.

1. **Fase 1 (alleen structuurplan):** Laat de agent eerst per hoofdstuk alle slides + transcripts vergelijken met de huidige inhoudsopgave en enkel een nieuw `PLAN.md` schrijven (welke secties weg, samen, omgegooid, nieuw vanuit transcript + streef-woordenaantal per hoofdstuk). Jij keurt dat plan in 2 minuten goed.
    
2. **Fase 2 (per hoofdstuk herschrijven):** Stuur per hoofdstuk een aparte pass of sub-agent met alleen dat deel van `PLAN.md`, de bijhorende slides/transcripts en de oude hoofdstukfile. Een sub-agent met scope "Herschrijf enkel Hoofdstuk 2 van 2400 naar ~1600 woorden volgens dit plan" levert bijna altijd wél een echte herstructurering af.
    

### 3. Voeg één anti-luiheidsregel toe aan `full-summary.md`

Voeg onder sectie 1 van `full-summary.md` één zin toe:

> _Bij een grote herwerking mag je pas stoppen wanneer elk hoofdstuk in het plan expliciet afgewerkt is met een voor/na-woordentelling (via `stijlcheck.py`) en een korte diff-samenvatting; behandel voorbeelden uit de prompt nooit als de volledige takenlijst._

Wil je dat ik de instructie op je screenshot voor _Elektrische Machines_ meteen herschrijf naar zo'n afdwingbare prompt die je direct in je fix-document kunt plakken?