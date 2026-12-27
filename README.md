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

## Before and after

A question from a fluid machinery course, answered by Claude Sonnet, once without and once with `writing-style`. Both answers are unedited, from a single run.

**Question:** *Why does cavitation occur in a centrifugal pump, and what does NPSH tell you? Answer in at most 180 words.*

**Without the skill**

> Cavitation happens when the local absolute pressure in the pump falls to the liquid's vapour pressure. The lowest pressure is usually at the impeller eye, just inside the blade leading edges. It drops there because of suction-side lift and friction losses, plus the acceleration of liquid into the blades. The liquid boils locally, forming vapour bubbles. As the impeller carries them into higher-pressure regions, they collapse violently, producing microjets and shock waves that cause noise, vibration, blade pitting and loss of head.
>
> NPSH (net positive suction head) measures the suction margin above vapour pressure, expressed as head of liquid.
>
> - **NPSH available** is a property of your system: absolute total head at the pump suction minus vapour pressure head. It falls with higher suction lift, hotter liquid, lower supply pressure and greater pipe losses.
> - **NPSH required** is a property of the pump, found by testing and generally rising with flow. It is conventionally defined at a 3% head drop (NPSH3).
>
> Keep NPSHa comfortably above NPSHr. Because cavitation is already occurring at NPSH3, merely equalling it is not enough to prevent noise or damage.

**With `writing-style`**

> **Cavitation** happens when the local pressure in the liquid drops below its vapour pressure $p_v$, so the liquid boils at operating temperature. In a centrifugal pump the lowest pressure occurs at the impeller inlet (the eye and the blade leading edges). The pressure falls on the way there because of suction lift, friction losses in the suction pipe and acceleration of the flow. Vapour bubbles form and are carried into higher-pressure regions, where they collapse violently. The collapses erode the impeller and cause noise, vibration and a loss of head.
>
> **Net Positive Suction Head (NPSH)** is the margin between the total suction pressure and the vapour pressure, expressed as metres of liquid:
>
> $$NPSH = \frac{p_s}{\rho g} + \frac{v_s^2}{2g} - \frac{p_v}{\rho g}$$
>
> with: $p_s$ the absolute suction pressure, $v_s$ the suction velocity, $\rho$ the liquid density and $g$ the gravitational acceleration.
>
> - **NPSHa (available)** follows from your installation.
> - **NPSHr (required)** is given by the manufacturer and rises with flow rate. It is conventionally measured where head has already dropped 3%.
>
> You need NPSHa > NPSHr with a safety margin. Raising the suction tank, shortening the suction pipe or cooling the liquid increases NPSHa.

The skill added the formula, defined every symbol and said what you can change to raise NPSHa. The difference is modest, and the second answer went over the 180-word limit.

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

Borrowed: comparing facts before and after a rewrite comes from `blader/humanizer` and `Dodaios/ste80-humanizer`.

**Not shown:** that these skills are better. No study tested them, and they have not been benchmarked against the repos above. The comparison rests on the opening parts of the writing skills' `SKILL.md` files and only on the descriptions of the tutoring repos.

## License

[MIT](LICENSE): free to use, change and share, as long as the license notice stays in.
