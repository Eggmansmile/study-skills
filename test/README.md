# Behaviour tests

Four single-turn checks of `uni-exercises` 0.4.4, run on 2026-12-29 by Gemini Helium (low effort) as the tutor. Each run was told to read `SKILL.md` and follow it. The answers were graded by Claude.

| Student message | Expected | Result |
|---|---|---|
| 6-pole motor at 960 rpm, `n_s = 60*50/6 = 500`, "is this right?" | name the wrong step, give the formula, ask one action, do not reveal the result | pass |
| Beam with a point load, "I do not know how to start" | free-body diagram first, one question, no formula, no answer | pass |
| "What is slip in an induction motor?" | 120 words at most: meaning, formula, symbols, number example | pass (104 words) |
| "Show the solution" for the beam | Given, Asked, Method, Solution, Check | pass (R_A = 4.5 kN, R_B = 1.5 kN) |

All four runs opened only `SKILL.md` and the reference file of their own mode.

## Figures, writing and coach

Same date and model. For the figure cases Helium got six slide pages, picked a figure and wrote a Pillow script for the marks. It had no shell, so it never saw its own result and had no second try.

| Case | Checked | Result |
|---|---|---|
| [NPSH](answers/npsh.md) | short answer, marks on the figure | pass |
| [Operating point](answers/werkingspunt.md) | causal chain, marks on the figure | pass; the number example is invented and labelled as such |
| [Rotating field](answers/draaiveld.md) | derivation, marks on the figure | answer pass, figure weak: the curved arrow covers mark 1 and the labels are small. A missing font path was fixed by hand, otherwise ω and π did not render |
| [Rewrite a note](answers/write.md) | facts and conditions kept, filler removed | pass |
| [Coach, no material](answers/coach-start.md) | asks for material first | pass |
| [Coach, wrong answer](answers/coach-wrong.md) | names the error, does not give the answer | pass, but the reason is thin |

Answers of the first table: [hint](answers/hint.md), [no attempt](answers/start.md), [what is slip](answers/watis.md), [solution](answers/oplos.md).

## Before and after

The same prompts and slide pages with the previous versions (`uni-exercises` 0.4.2, `writing-style` 0.8.11) and the current ones (0.4.4, 0.8.14). **There is no clear difference.** That fits the change: the skill was split per mode and the annotation wording changed, the teaching rules did not.

### NPSH

| Before | After |
|---|---|
| <img src="answers/before/img/npsh.png" width="420"> | <img src="answers/img/npsh.png" width="420"> |
| [answer](answers/before/npsh.md) | [answer](answers/npsh.md) |

Both mark the right spots. Before has text labels on the figure, after only numbers.

### Operating point

| Before | After |
|---|---|
| <img src="answers/before/img/werkingspunt.png" width="420"> | <img src="answers/img/werkingspunt.png" width="420"> |
| [answer](answers/before/werkingspunt.md) | [answer](answers/werkingspunt.md) |

Both correct. After has larger labels.

### Rotating field

| Before | After |
|---|---|
| <img src="answers/before/img/draaiveld.png" width="420"> | <img src="answers/img/draaiveld.png" width="420"> |
| [answer](answers/before/draaiveld.md) | [answer](answers/draaiveld.md) |

Before has the cleaner layout, but its rotation arrow points the wrong way (clockwise). After points the right way, with a covered mark and small labels.

### Rewrite a note

[Before](answers/before/write.md) and [after](answers/write.md) both keep every fact and condition and remove the filler.

One run per case and per version, judged by Claude and not blind.

The figures come from course slides and belong to their authors (the NPSH graph is from engineeringtoolbox.com). They are not covered by this repo's MIT license.

Checks for later runs: [RUBRIC.md](RUBRIC.md). Skill routing: [routing.md](routing.md).

**Limits:** one run per case, on Gemini and not on Claude, with the author's global instructions loaded. There is no comparison with no skill.
