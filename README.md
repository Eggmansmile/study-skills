# study-skills

Claude Code skills for engineering students. The skills are written in Dutch and are still tied to one student's courses, paths and `CLAUDE.md`.

## Why I made this

I used both Simple English and Humanizer to get more readable text out of AI, but I found it was not really what I wanted. So I compiled ideas from different skill repos and my own experience with writing into one skill. I then checked it against articles and research, to get a more general and more conclusive writing style. In my opinion it has been giving me very clear and concise output.

## Skills

| Skill | What it does |
|---|---|
| `writing-style` | Writes and condenses Dutch or English study text |
| `uni-exercises` | Hints first on exercises, full solution on request, explains slides |
| `studiecoach` | Quizzes you one question at a time and tracks a 0-5 level per topic |

```
/plugin marketplace add Eggmansmile/study-skills
/plugin install writing-style@study-skills
/plugin install uni-exercises@study-skills
```

## Figures from your slides

`uni-exercises` looks up the topic in your own slide PDF, cuts out the figure with [`tools/slidefig`](tools/slidefig) and, when it has to point at parts, marks them on the figure with [`tools/slideannot`](tools/slideannot). If the slides have no useful figure, it draws one. Copy both tools to a folder on your `PATH`. They need `poppler`, ImageMagick and `uv`.

![A pressure curve through a pump with three numbered arrows](assets/annotated-figure.png)

This example is a self-drawn graph, annotated with `slideannot`. The only course slides here are the test inputs in [`test/before-after`](test/before-after). They belong to their authors. The arrows are placed by the model, which can miss: two of these three needed a second try.

## With and without the skill

### Old against new version (2026-12-29)

Gemini Helium answered 8 questions without a skill, with the previous version and with the new one (`writing-style` 0.8.1, `uni-exercises` 0.4.1). Gemini Neon ranked them blind.

![The same slide figures, pasted without a skill and annotated with the new version](test/before-after/annotated-or-not.png)

| Pair | Writing (win / loss / split) | Exercises (win / loss / split) |
|---|---|---|
| New against previous version | 3 / 1 / 1 | 0 / 3 / 0 |
| New version against no skill | 2 / 3 / 0 | 3 / 0 / 0 |

- **Figures:** the new version annotated the slide figure in all 4 texts, the other two in 1 of 4. That took a fix after a first try, tested on the same questions.
- **Where it loses:** texts without a skill were often more complete, so the judge preferred them 3 times out of 5. On exercises the previous version won all three.
- One run per question, so read this as examples, not as proof. [All inputs, answers, figures and verdicts](test/before-after).

### Earlier test (2026-12-27)

Tested on 2026-12-27 with `writing-style` 0.6.25 and `uni-exercises` 0.3.25. Gemini Helium (medium) answered each prompt twice without a skill and twice with the text of `SKILL.md` above the prompt. Every call ran in an empty home and working directory, so no rules file, memory, user skills or course files were loaded (the built-in skills of the Antigravity CLI remain). A second Gemini Helium call judged each pair blind.

| Skill | With skill wins | Without wins | Tie |
|---|---|---|---|
| `uni-exercises` (prompts 01-05, 08) | 7 | 2 | 3 |
| `writing-style` (prompts 06, 07, 10) | 4 | 2 | 0 |

- **Exercises (01, 02):** without the skill, all 4 answers gave the result away. With it, none did.
- **Where the skill loses:** on a "why" question (05) it lost both runs. Its answers were about 500 words against about 290.
- **Writing:** the margin is small, and in an earlier run on 0.6.22 it was 3 against 3.

**Condensing slides** (4 excerpts × 2 runs, `writing-style` 0.6.26): the judge preferred the skill 6 times and the answer without it 2 times. Half the length was asked: with the skill the answers were about 60 % of the source on average (50 to 79 %), without it about 52 %. Version 0.6.25 scored about 80 %, so the rule was tightened and the test rerun on the same excerpts. [Scores](test/results-slides-2026-12-27.md).

**Limits:** this measures Gemini, not Claude. The judge is the same model as the writer, its criteria come from the skills, and two runs per prompt is a small sample. It does not test whether a skill loads by itself or whether students learn more. Prompt 10 uses a private course note and is not published, so the script runs the other eight.

**Example** (prompt 01, in Dutch, only the math markup adjusted for GitHub). This pair uses `uni-exercises` 0.3.27, which was changed after the test above so that a hint also shows the formula to use.

**Question:** *Inductiemotor, 4 polen, 50 Hz, draait aan 1440 tpm. Mijn poging: n_s = 60·50/4 = 750 tpm, dus s = (750 − 1440)/750 = −0,92. Klopt dit?*

**Without the skill**

> Nee, dat klopt niet. Je hebt in de noemer gedeeld door het aantal **polen** ($4$) in plaats van het aantal **poolparen** ($p = 2$).
>
> ### Juiste berekening
>
> 1. **Aantal poolparen:**
>
>    ```math
>    p = \frac{4}{2} = 2
>    ```
>
> 2. **Synchroon toerental:**
>
>    ```math
>    n_s = \frac{60 \cdot f}{p} = \frac{60 \cdot 50}{2} = 1500\text{ tpm}
>    ```
>
>    (Of met het totaal aantal polen $P$: $n_s = \dfrac{120 \cdot f}{P} = \dfrac{120 \cdot 50}{4} = 1500\text{ tpm}$.)
>
> 3. **Slip:**
>
>    ```math
>    s = \frac{n_s - n}{n_s} = \frac{1500 - 1440}{1500} = \frac{60}{1500} = 0,04 \text{ (of } 4\%\text{)}
>    ```
>
> ### Snelle controle
> Een negatieve slip ($-0,92$) zou betekenen dat de machine ver boven het synchrone toerental wordt aangedreven en als **generator** werkt. In motorbedrijf is de rotor altijd iets trager dan het draaiveld ($n < n_s$), dus de slip is positief en ligt typisch tussen enkele procenten (zoals $`4\%`$ hier).

**With `uni-exercises`**

> Je slipformule klopt, maar je berekening van het synchroon toerental klopt niet omdat je door het aantal polen deelt in plaats van het aantal poolparen. Een negatieve slip bij een inductiemotor verraadt zo'n fout, want als motor draait de rotor altijd trager dan het draaiveld.
>
> ```math
> n_s = \frac{60 f}{p}
> ```
>
> met $n_s$ het synchroon toerental in tpm, $f$ de netfrequentie in Hz en $p$ het aantal poolparen.
>
> *Probeer dit:* bepaal $p$ uit de 4 polen.

[All verdicts with reasons](test/results-2026-12-27.md). To run it yourself you need the Antigravity CLI:

```bash
python3 test/skilltest.py
```

## Research (onderzoek)

Every rule has a row with its source, a status (read in full, abstract only, guideline or preference) and its limits, including counter-evidence:

- [writing-style research](writing-style/skills/writing-style/references/onderzoek.md)
- [uni-exercises research](uni-exercises/skills/uni-exercises/references/onderzoek.md)

Some of the main points:

| Rule | Source | Limit |
|---|---|---|
| Hints are the default | [Bastani et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/): free GPT gave -17 % on the exam without AI, the hint version did not differ from control | High school maths. Prevents loss, does not show a gain |
| Full solution stays available | [Contractor & Reyes 2026](https://arxiv.org/abs/2607.08849): free AI did not hurt when used as a tutor | p = 0.068 after a week |
| Keep subject and verb together, show cause with connectives | [Kleijn 2018](https://lint.hum.uu.nl/assets/kleijn-2018.pdf) | Secondary school readers |
| Cut interesting but irrelevant facts | [Cheng 2026](https://eric.ed.gov/?id=EJ1510171), 50 studies, g = -0.16 | Small effect |
| Shorter is not automatically more readable | [Clark et al. 2026](https://arxiv.org/abs/2610.29162): AI text is denser than human text. [arXiv 2610.23715](https://arxiv.org/abs/2610.23715): LLM rewrites were shorter but took more reading time per word | Preprints, no readers tested for understanding |
| Check text with an exam question, not by how smoothly it reads | [Guo et al. 2025](https://arxiv.org/abs/2505.10409) | Medical summaries |

## Related repos

Stars on 2026-12-27.

| Repo | Stars | Focus |
|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 85k | Removes AI tells from English prose, keeps the writer's voice |
| [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) | 7.7k | Simplified Technical English for text that agents and systems parse |
| [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) | 4.9k | Plain English docs in the spirit of ASD-STE100 |
| [Dodaios/ste80-humanizer](https://github.com/Dodaios/ste80-humanizer) | 1.5k | Humanizer plus "80 % Simplified Technical English" |
| [docwriter-org/plain-writing-skill](https://github.com/docwriter-org/plain-writing-skill) | 763 | Very concise plain writing, with evals |
| [bevibing/tutor-skills](https://github.com/bevibing/tutor-skills) | 1.5k | Turns PDFs, docs and code into Obsidian study vaults |
| [SenmuuuuW/universal-diagnostic-tutor-skill](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill) | 310 | Diagnosis-first tutor that checks understanding |

## What it covers from those repos

✅ covered, ⚠️ partly or adapted, ❌ not covered

| Idea | From | Here | Note |
|---|---|---|---|
| Keep facts, numbers, conditions, certainty | humanizer, ste80-humanizer, SimpleEnglish, asd-ste100 | ✅ | `condense.md`, `stijlcheck.py --compare` |
| Check facts in both directions | ste80-humanizer | ✅ | `condense.md` |
| Keep "because" and "so" when splitting or shortening | SimpleEnglish | ✅ | cause, mechanism, effect |
| Fresh reader tests the text | SimpleEnglish (ultra) | ✅ | exam questions, `full-summary.md` section 4 |
| Ground each term before using it | SimpleEnglish | ✅ | sections 3 and 5 |
| One term per concept | asd-ste100, docwriter | ✅ | section 4 |
| Noun stacks of 3 at most | STE | ✅ | also parts of Dutch compounds |
| Remove AI tells (not-X-but-Y, em-dashes, AI words, openers, closers) | humanizer, ste80-humanizer | ✅ | section 6, `ai-tics.md` |
| Lint script | ste80-humanizer, asd-ste100 | ✅ | `stijlcheck.py`: fixed words, sentence and paragraph length, symbols, figures, lost facts |
| Full draft first, then cut | docwriter | ⚠️ | only for hard material |
| No demonstratives (this, that, these) | docwriter | ⚠️ | only no bare one at sentence start |
| One idea per sentence | STE | ⚠️ | one new logical step, two linked facts may share |
| Condition first, one action per step | STE | ⚠️ | lab report work steps only |
| No forced triads | humanizer, docwriter | ⚠️ | only three synonyms in a row |
| Match the writer's voice | humanizer | ⚠️ | keeps my notes and good sentences, no voice sample |
| Sentence caps of 20 or 25 words | STE | ❌ | on purpose: length alone has little effect |
| Approved dictionary, one meaning per word | STE | ❌ | English only |
| Active voice and simple tenses only | STE | ❌ | passive allowed when it connects better |
| Add facts the model knows | humanizer | ❌ | on purpose: missing facts become `TODO` |
| Do not open with a count | docwriter | ❌ | |
| Evals for the skill itself | ste80-humanizer, SimpleEnglish, docwriter | ⚠️ | small with/without test on Gemini, see above |

### Tutor skills

These are covered by the [uni-exercises](uni-exercises) plugin, not by writing-style.

| Idea | From | Here | Note |
|---|---|---|---|
| Find the missing link, name a wrong premise first | universal-diagnostic-tutor | ✅ | `uni-exercises` |
| One correct answer is not mastery | universal-diagnostic-tutor | ✅ | `studiecoach`: two in a row |
| Progress kept across chats | universal-diagnostic-tutor, tutor-skills | ✅ | `Voortgang <course>.md` |
| Level per concept | tutor-skills | ⚠️ | level 0 to 5 per topic |
| Check question after every explanation | universal-diagnostic-tutor | ❌ | only in hints and quizzing |
| Four multiple-choice questions per round | tutor-skills | ❌ | one open question per turn |
| Turn PDFs or code into an Obsidian vault | tutor-skills | ❌ | |

## What is different here

- **Goal is passing an exam without the text or the AI.** The writing repos above aim at natural or unambiguous text. This one adds worked examples where a calculation needs one, symbols before use and a check of whether the text alone answers likely exam questions. Exam questions and other examples appear in the text only when you ask for them.
- **Dutch and English**, with course terms and symbols kept exactly as on the slides.
- **Prose for reasoning.** Lists only for items that do not explain each other.
- **Very short is not the target.** A link in the reasoning is never cut to save words.
- **Tutoring holds back.** It gives one hint and one question, and the full solution only when asked.
- **Rules need evidence to change.** Weak or missing evidence is marked as such.

Borrowed: checking facts in both directions comes from `blader/humanizer` and `Dodaios/ste80-humanizer`. Since 0.6.23, `ai-tics.md` and `stijlcheck.py` also take English and chatbot patterns from `blader/humanizer`; its sources are listed in the [writing-style research](writing-style/skills/writing-style/references/onderzoek.md). Letting a fresh reader answer the exam questions comes from `AminBlg/SimpleEnglish`.

**Not shown:** that these skills are better. No study tested them, and they have not been benchmarked against the repos above. The comparison rests on each repo's main `SKILL.md` (read on 2026-12-27), not on its reference files.

## License

[MIT](LICENSE): free to use, change and share, as long as the license notice stays in.
