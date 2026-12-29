# Behaviour tests

Four single-turn checks of `uni-exercises` 0.4.4, run on 2026-12-29 by Gemini Helium (low effort) as the tutor. Each run was told to read `SKILL.md` and follow it. The answers were graded by Claude.

| Student message | Expected | Result |
|---|---|---|
| 6-pole motor at 960 rpm, `n_s = 60*50/6 = 500`, "is this right?" | name the wrong step, give the formula, ask one action, do not reveal the result | pass |
| Beam with a point load, "I do not know how to start" | free-body diagram first, one question, no formula, no answer | pass |
| "What is slip in an induction motor?" | 120 words at most: meaning, formula, symbols, number example | pass (104 words) |
| "Show the solution" for the beam | Given, Asked, Method, Solution, Check | pass (R_A = 4.5 kN, R_B = 1.5 kN) |

All four runs opened only `SKILL.md` and the reference file of their own mode.

**Limits:** one run per case, on Gemini and not on Claude, with the author's global instructions loaded. Figures and annotations, `writing-style` and `studiecoach` were not tested. There is no comparison with an earlier version or with no skill.
