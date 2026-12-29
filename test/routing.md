# Routing test

Does a plain Claude Code session load the right skill and mode file? Run on 2026-12-29 with `uni-exercises` 0.4.5 and `writing-style` 0.8.14: `claude -p "<prompt>" --model sonnet --max-turns 5 --output-format stream-json --verbose`, with Bash, Edit, Write and Agent disallowed. Only the `Skill` calls and reference reads were checked, not the answers.

| Prompt | Expected | Loaded | Result |
|---|---|---|---|
| "6-pole motor, 50 Hz, 960 rpm, n_s = 60*50/6 = 500. Is this right?" (asked in Dutch) | `uni-exercises` + `hints.md` | same | pass |
| "Los op: ..." (beam with a point load) | `uni-exercises` + `oplossing.md` | same | pass |
| "I do not understand the slide about the pump operating point, explain" (Dutch) | `uni-exercises` + `uitleg.md` | same | pass |
| "Overhoor me over DC-machines" | `studiecoach` | same | pass |
| "Make this note shorter: ..." (Dutch) | `writing-style` | same | pass |
| "How do I undo the last git commit?" (Dutch) | no skill | none | pass |

`beeld.md` and `condense.md` did not come up: no figure was attached, and the note was two sentences. One run per prompt, with the author's global instructions loaded, which also name these skills.
