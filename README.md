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

## What is different here

- **Goal is passing an exam without the text or the AI.** The writing repos above aim at natural or unambiguous text. This one adds worked examples, symbols before use, exam questions per chapter and a check of whether the text alone answers them.
- **Dutch and English**, with course terms and symbols kept exactly as on the slides.
- **Prose for reasoning.** Lists only for items that do not explain each other.
- **Very short is not the target.** A link in the reasoning is never cut to save words.
- **Tutoring holds back.** It gives one hint and one question, and the full solution only when asked.
- **Rules need evidence to change.** Weak or missing evidence is marked as such.

Borrowed: checking facts in both directions comes from `blader/humanizer` and `Dodaios/ste80-humanizer`. Letting a fresh reader answer the exam questions comes from `AminBlg/SimpleEnglish`.

**Not shown:** that these skills are better. No study tested them, and they have not been benchmarked against the repos above. The comparison rests on the opening parts of the writing skills' `SKILL.md` files and only on the descriptions of the tutoring repos.

## License

[MIT](LICENSE): free to use, change and share, as long as the license notice stays in.
