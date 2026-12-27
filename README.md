# study-skills

Claude Code skills for engineering students. The skills are written in Dutch and are still tied to one student's courses, paths and `CLAUDE.md`.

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
