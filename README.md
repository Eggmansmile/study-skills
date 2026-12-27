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

This example is a self-drawn graph, annotated with `slideannot`. Course slides are not published here, because they belong to their authors. The arrows are placed by the model, which can miss: two of these three needed a second try.

## Before and after

A question from a fluid machinery course, answered by Claude Sonnet, once without and once with `writing-style`. Both runs used `claude -p --safe-mode`, so no `CLAUDE.md`, memory, plugins or other skills were loaded. Both answers are unedited, from a single run.

**Question:** *Why does cavitation occur in a centrifugal pump, and what does NPSH tell you? Answer in at most 180 words.*

**Without the skill**

> Cavitation happens when the local pressure in the liquid falls to its vapour pressure. In a centrifugal pump, the lowest pressure is near the impeller eye, just behind the leading edges of the vanes. Pressure drops along the way because of suction lift, pipe friction and fitting losses, and then further as the flow accelerates into the impeller. Vapour bubbles form there, are swept into higher-pressure regions and collapse violently. This causes noise, vibration, pitted surfaces and reduced head.
>
> NPSH (net positive suction head) measures the margin above vapour pressure, expressed as head of liquid.
>
> - **NPSHa (available)** is set by your system: the absolute total head at the pump suction minus vapour pressure head. It rises with tank pressure and liquid level above the pump, and falls with suction lift, friction and temperature.
> - **NPSHr (required)** is set by the pump and supplied by the manufacturer, usually as the value at which head has already dropped by 3%. It generally rises steeply at high flow.
>
> You need NPSHa to exceed NPSHr with a sensible margin. Because of the 3% definition, some cavitation can occur even when the two are equal.

**With `writing-style`**

> **Cavitation** occurs when the local pressure in the liquid drops to its vapour pressure. In a centrifugal pump, the lowest pressure is at the *impeller eye*, just after the leading edges of the blades. The pressure falls on the way there because of suction lift, friction in the suction pipe and acceleration of the liquid into the impeller. If it reaches the vapour pressure, the liquid boils locally and forms vapour bubbles. The impeller then carries these bubbles to a higher-pressure region, where they collapse violently. The collapses erode the blades, cause noise and vibration, and reduce the pump head.
>
> **NPSH** (*Net Positive Suction Head*) expresses the margin above vapour pressure at the pump inlet, as a head:
>
> $$\mathrm{NPSH}_A = \frac{p_s}{\rho g} + \frac{v_s^2}{2g} - \frac{p_v}{\rho g}$$
>
> with: absolute suction pressure $p_s$, suction velocity $v_s$, vapour pressure $p_v$, liquid density $\rho$ and gravitational acceleration $g$.
>
> The *available* value, NPSH$_A$, depends on your installation. The *required* value, NPSH$_R$, is specified by the manufacturer and usually rises with flow rate. You need NPSH$_A$ > NPSH$_R$, preferably with a safety margin. To raise NPSH$_A$, you can lower the pump, shorten or widen the suction pipe, or cool the liquid.

The skill added the formula, defined every symbol and said how to raise NPSHa. The difference is modest. Both answers went over the 180-word limit (191 and 196 words).

For a longer test, see [rewriting a rough note](examples/cavitation-rewrite.md).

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
| Keep facts, numbers, conditions, certainty | humanizer, ste80-humanizer, SimpleEnglish, asd-ste100 | ✅ | section 7 |
| Check facts in both directions | ste80-humanizer | ✅ | section 7 |
| Keep "because" and "so" when splitting or shortening | SimpleEnglish | ✅ | cause, mechanism, effect |
| Fresh reader tests the text | SimpleEnglish (ultra) | ✅ | exam questions, section 9 |
| Ground each term before using it | SimpleEnglish | ✅ | sections 3 and 5 |
| One term per concept | asd-ste100, docwriter | ✅ | section 4 |
| Noun stacks of 3 at most | STE | ✅ | also parts of Dutch compounds |
| Remove AI tells (not-X-but-Y, em-dashes, AI words, openers, closers) | humanizer, ste80-humanizer | ✅ | section 6, `ai-tics.md` |
| Lint script | ste80-humanizer, asd-ste100 | ✅ | `stijlcheck.py`, fixed words only |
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
| Evals for the skill itself | ste80-humanizer, SimpleEnglish, docwriter | ❌ | no A/B tests here |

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

- **Goal is passing an exam without the text or the AI.** The writing repos above aim at natural or unambiguous text. This one adds worked examples, symbols before use, exam questions per chapter and a check of whether the text alone answers them.
- **Dutch and English**, with course terms and symbols kept exactly as on the slides.
- **Prose for reasoning.** Lists only for items that do not explain each other.
- **Very short is not the target.** A link in the reasoning is never cut to save words.
- **Tutoring holds back.** It gives one hint and one question, and the full solution only when asked.
- **Rules need evidence to change.** Weak or missing evidence is marked as such.

Borrowed: checking facts in both directions comes from `blader/humanizer` and `Dodaios/ste80-humanizer`. Letting a fresh reader answer the exam questions comes from `AminBlg/SimpleEnglish`.

**Not shown:** that these skills are better. No study tested them, and they have not been benchmarked against the repos above. The comparison rests on each repo's main `SKILL.md` (read on 2026-12-27), not on its reference files.

## License

[MIT](LICENSE): free to use, change and share, as long as the license notice stays in.
