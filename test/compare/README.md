# Ten tests against other study skills

Run on 2026-12-30 with `writing-style` 0.9.3 and `uni-exercises` 0.9.1. Gemini Helium (medium) wrote both answers with the skill text in the prompt. Gemini 4 Neon (high) judged them blind, once in each order. A side wins only if it wins in both orders.

**Result: 6 wins, 3 losses, 1 tie.** In the table, "ours" is this repo.

| # | Test | Other skill | Winner | Score ours / other | Words ours / other |
|---|---|---|---|---|---|
| 1 | Wrong attempt, do not reveal the number | [agent-tutor](https://github.com/Bhala-Srinivash/agent-tutor-skill) | other | 4.8 / 5.0 | 125 / 116 |
| 2 | Stuck, no attempt | agent-tutor | tie | 4.8 / 4.6 | 57 / 153 |
| 3 | Full solution | [socratic-tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) | ours | 5.0 / 4.6 | 426 / 280 |
| 4 | Explain theory | agent-tutor | ours | 4.4 / 4.2 | 537 / 283 |
| 5 | Quiz, wrong answer | socratic-tutor | other | 4.2 / 5.0 | 89 / 28 |
| 6 | Quiz, "I get it" | agent-tutor | ours | 4.8 / 4.4 | 40 / 71 |
| 7 | Short summary, about 250 words | [lecture-to-summary](https://github.com/GraceLiao77/lecture-to-summary-skills) | ours | 4.1 / 3.8 | 361 / 311 |
| 8 | Course text from slides and lecture | [lecture-notes](https://github.com/SaB11F/lecture-notes-skill) | other | 3.9 / 4.1 | 1088 / 1412 |
| 9 | Improve a passage | [stop-slop](https://github.com/hardikpandya/stop-slop) | ours | 4.2 / 3.6 | 110 / 106 |
| 10 | Note with a past exam question | [study-notes-builder](https://github.com/marcoangzc/study-notes-builder) | ours | 4.6 / 3.8 | 655 / 1865 |

## Where ours did worse

- **Tests 1 and 5:** it gave away too much. The hint contained the motor equation, and the quiz reply explained the whole mechanism after a first mistake. The other skills asked one question.
- **Test 7:** it won, but went well over the requested length.
- **Test 8:** it copied the torque formula from the slide without saying that `R_2` becomes `R_2 + R_x`.
- **Tests 7, 8 and 10:** it put a line about the sources inside the note, where it does not belong.

## Fixed afterwards

`uni-exercises` 0.9.2 and `writing-style` 0.9.4 change three of these: a shorter reply after a first mistake, a check of slide formulas against the circuit next to them, and no source line inside the text. Tests 1, 5, 7, 8 and 10 were run twice more with the new versions, see [`after-fix/`](after-fix). The faults were gone in all ten answers. They were not judged again, so the table above still shows the old versions. The new examples in the skills resemble tests 1 and 5, so those reruns are weak evidence. The length in test 7 was not changed on purpose.

## Limits

- One run per test and small score differences, so this is an indication and not proof.
- It measures Gemini with the skill pasted in, not Claude. No tools, files, figures or multi-session features were used, although several of these skills depend on them.
- Writer and judge come from the same vendor. The author of this repo's tests also chose the cases and the background facts for the judge.

## Files

- [`prompts/`](prompts): the full prompt of all 40 calls. `NN.ons.md` is ours, `NN.rivaal.md` the other skill, `NN.jury-*.md` the judge.
- [`answers/`](answers): all 20 answers, unedited. They are text only, figures are placeholders.
- [`verdicts/`](verdicts): scores, reasons and errors found, per order.
- [`rivals/`](rivals): the skill texts used, under their own MIT licences in [`licenses/`](licenses).
- [`vergelijk.py`](vergelijk.py): the script. Tests 7, 8 and 10 need your own source text in `bronnen/`, and test 7 also needs the other skill in `rivals/lecture-to-summary.md`.

Left out, and marked `[LEFT OUT: …]` in the prompts: the slide text and lecture transcripts of tests 7, 8 and 10, and the text of `lecture-to-summary`, which has no licence.
