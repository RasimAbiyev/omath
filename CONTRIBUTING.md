# Contributing to omath

Anyone can contribute: write a lesson, fix a mistake, translate, or improve the tool.

## Write a lesson (easiest way to help)
1. Pick a planned module in `omath roadmap` (source: `omath/data/roadmap.yaml`).
2. Copy an existing lesson, e.g. `omath/data/lessons/en/calculus/derivative-power-rule.md`, to `omath/data/lessons/en/<track>/<name>.md`. The id is `<track>/<name>` and must match the roadmap.
3. Format: YAML front matter (`title`, `exercises`) then a Markdown body.
   Exercise fields: `q`, `a`, optional `kind` (`expr` default, `number`, `set`), `hint`, `solution`.
4. Good lessons: start from intuition, give a worked example, 3+ exercises with increasing difficulty, double-check every answer.
5. Run `python -m pytest` and try `omath learn <id>`.

## Translate
Same file path under `omath/data/lessons/<lang>/` (tr, az, ru, ...). Missing translations fall back to English.

## Code changes
Keep it simple: rich + sympy + pyyaml only. Code, comments and output in English. Add a test for every bug fix.

## Review
Math correctness matters most: check definitions, examples and every exercise answer.
