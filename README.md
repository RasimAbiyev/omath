# omath

**Free, offline, open-source math course in your terminal. From zero to graduate level.**
No account, no subscription, no internet needed after install. Built so that anyone can learn math without paying.

## Install
```bash
pip install -e .        # from this folder
omath roadmap           # full curriculum map (arithmetic -> algebraic topology)
omath learn             # start / continue the next lesson
```

## Commands
| Command | What it does |
|---|---|
| `omath roadmap` | Whole curriculum tree with progress (✔ done, ▶ ready, · planned) |
| `omath lessons` | Lessons available now |
| `omath learn [id]` | Read a lesson, solve exercises (`:hint`, `:solution`, `:skip`, `:quit`) |
| `omath derive "x^2*sin(3x)"` | Derivative with the rule used at each step |
| `omath integrate "x*exp(x)"` | Indefinite integral |
| `omath solve "x^2-5x+6=0"` | Solve equations |
| `omath --lang tr learn ...` | Lesson language (falls back to English) |

Answers are checked **symbolically** with SymPy: `4+6x` and `6*x + 4` are both correct.
Matrices: `[[1,2],[3,4]]`, vectors: `[1,2,3]`.

## Add a lesson (anyone can!)
1. Create `omath/data/lessons/en/<track>/<name>.md`, copy an existing lesson as a template.
2. Make sure its id (`<track>/<name>`) is in `omath/data/roadmap.yaml`.
3. `python -m pytest` verifies every stated answer passes its own checker.

Translations: same path under `omath/data/lessons/<lang>/` (e.g. `tr`, `az`, `ru`).

## Status
Roadmap: 12 tracks, ~50 modules. Written so far: 5 lessons (+2 Turkish). Help wanted on everything else.

## Security note
Answer parsing uses SymPy's `parse_expr` (uses `eval`). Fine for a local learning tool; do not expose it as a web service as is.

MIT License.
