"""Create GitHub issues for every planned lesson and missing translation.

Usage (from the repo root):
    python scripts/create_issues.py                # dry run: only prints what would be created
    python scripts/create_issues.py --create       # really create issues (needs GitHub CLI: gh auth login)
Options: --repo OWNER/NAME  (default: RasimAbiyev/omath)  --langs az ru tr
Safe to re-run: issues whose title already exists are skipped.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "omath" / "data"
BEGINNER_TRACKS = 3  # tracks 0-2 get "good first issue"
ADVANCED_TRACKS = (9, 10)  # analysis, abstract algebra & topology also get "advanced"
LANG_NAMES = {"az": "Azerbaijani", "ru": "Russian", "tr": "Turkish", "es": "Spanish", "fr": "French"}


def run(cmd, check=True):
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def ready_ids():
    base = DATA / "lessons" / "en"
    return {p.relative_to(base).with_suffix("").as_posix() for p in base.rglob("*.md")}


def translated_ids(lang):
    base = DATA / "lessons" / lang
    if not base.exists():
        return set()
    return {p.relative_to(base).with_suffix("").as_posix() for p in base.rglob("*.md")}


def lesson_issue(track_index, track, module, previous, repo):
    lid = module["id"]
    prereq = f"`{previous['id']}` ({previous['title']})" if previous else "none (start of the track)"
    body = f"""## Write lesson: {module['title']}

**Module id:** `{lid}`
**File to create:** `omath/data/lessons/en/{lid}.md`
**Track:** {track['title']}
**Previous module (assumed known):** {prereq}

### What to do
1. Copy `omath/data/lessons/en/calculus/derivative-power-rule.md` as a template.
2. Write the lesson: intuition first, definition, a worked example, then 3+ exercises with increasing difficulty (fields: `q`, `a`, optional `kind`, `hint`, `solution`).
3. Run `python -m pytest` and `omath learn {lid}`.
4. Open a pull request.

### Checklist for a good lesson
- [ ] Starts from intuition, not from formulas
- [ ] At least one fully worked example
- [ ] 3+ exercises, every answer double-checked
- [ ] Only uses ideas from earlier modules
- [ ] Hints that guide without giving the answer away

See [CONTRIBUTING.md](https://github.com/{repo}/blob/main/CONTRIBUTING.md). Comment here before starting so two people do not write the same lesson.
"""
    labels = ["lesson", "help wanted"]
    labels.append("good first issue" if track_index < BEGINNER_TRACKS else "")
    if track_index in ADVANCED_TRACKS:
        labels.append("advanced")
    return f"Write lesson: {module['title']}", body, [l for l in labels if l]


def translation_issue(lang, ids, repo):
    name = LANG_NAMES.get(lang, lang)
    checklist = "\n".join(f"- [ ] `{i}`" for i in sorted(ids))
    body = f"""## Translate lessons into {name} (`{lang}`)

Copy each English lesson to the same path under `omath/data/lessons/{lang}/` and translate the title, body, exercise questions, hints and solutions. **Do not change** the exercise answers (`a`) or math notation.

{checklist}

Missing translations fall back to English, so partial work is welcome: one lesson per pull request is perfect.
Test with `omath --lang {lang} learn <id>`. See [CONTRIBUTING.md](https://github.com/{repo}/blob/main/CONTRIBUTING.md).
"""
    return f"Translate lessons: {name} ({lang})", body, ["translation", "help wanted", "good first issue"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="RasimAbiyev/omath")
    ap.add_argument("--langs", nargs="*", default=["az", "ru", "tr"])
    ap.add_argument("--create", action="store_true", help="actually create issues (default: dry run)")
    args = ap.parse_args()

    roadmap = yaml.safe_load((DATA / "roadmap.yaml").read_text(encoding="utf-8"))
    ready = ready_ids()
    planned = []
    for ti, track in enumerate(roadmap["tracks"]):
        previous = None
        for module in track["modules"]:
            if module["id"] not in ready:
                planned.append(lesson_issue(ti, track, module, previous, args.repo))
            previous = module
    for lang in args.langs:
        missing = ready - translated_ids(lang)
        if missing:
            planned.append(translation_issue(lang, missing, args.repo))

    existing = set()
    if args.create:
        if run(["gh", "--version"], check=False).returncode != 0:
            sys.exit("GitHub CLI not found. Install: winget install GitHub.cli  then: gh auth login")
        out = run(["gh", "issue", "list", "-R", args.repo, "--state", "all", "--limit", "1000", "--json", "title"])
        existing = {i["title"] for i in json.loads(out.stdout)}
        for label, color in (("lesson", "1d76db"), ("translation", "0e8a16"), ("advanced", "b60205")):
            run(["gh", "label", "create", label, "-R", args.repo, "--color", color, "--force"], check=False)

    created = skipped = 0
    for title, body, labels in planned:
        if title in existing:
            skipped += 1
            print(f"skip   {title}")
            continue
        if not args.create:
            print(f"DRY    {title}   [{', '.join(labels)}]")
            continue
        cmd = ["gh", "issue", "create", "-R", args.repo, "--title", title, "--body", body]
        for label in labels:
            cmd += ["--label", label]
        result = run(cmd, check=False)
        if result.returncode != 0:
            print(f"FAILED {title}: {result.stderr.strip()}")
            continue
        created += 1
        print(f"created {title}  {result.stdout.strip()}")
        time.sleep(1.5)  # be gentle with GitHub's rate limits
    mode = "created" if args.create else "would create"
    print(f"\n{mode}: {len(planned) - skipped if not args.create else created}, skipped: {skipped}, total planned: {len(planned)}")
    if not args.create:
        print("Dry run only. Re-run with --create to open the issues.")


if __name__ == "__main__":
    main()
