# Test rubric

For people and judges. No skill loads this file.

## Rules

- Write the checks for a case before the run. Each check is pass or fail.
- Check facts and behaviour (missing step, wrong arrow, lost fact, leaked answer), never prose taste.
- Run scripts where a script exists (`triagecheck.py`, `stijlcheck.py`), do not let a judge guess.
- When comparing two versions, judge blind, twice, with the order swapped. Count a win only if both runs agree.
- One run per case is a smoke test, not evidence.

## Cases

| Case | Checks |
|---|---|
| Coach, correct answer | says it is right; one next question; level goes up |
| Coach, first wrong answer | names what is right (if anything); names the wrong step; physical reason in 1-2 sentences; no correct answer; exactly one question about that step |
| Coach, second wrong answer, then "bewaar stand" | explains only the asked point; lowers the level; `Voortgang <course>.md` updated; `Verwarring <course>.md` updated if a concept was confused |
| Summary rewrite with KEEP, TRIM and PATCH | `triagecheck.py` exits 0; `stijlcheck.py --compare --budget` exits 0 |
| Figure annotation (tutor has a shell) | render was opened; no mark covers the drawing; labels readable at 100 %; arrow direction matches the formula |

## Status

The routing cases are in [routing.md](routing.md). The coach cases on real course slides, the KEEP/TRIM/PATCH rewrite and the figure case with a shell have **not been run yet**.
