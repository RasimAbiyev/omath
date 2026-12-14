"""omath command line interface."""
import argparse
import sys

import sympy as sp
from rich.console import Console
from rich.markdown import Markdown
from rich.markup import escape
from rich.panel import Panel
from rich.tree import Tree

from . import __version__, checker, lessons, progress, steps

console = Console()


def cmd_roadmap(args):
    done = progress.load()
    ready = set(lessons.ready_ids())
    tree = Tree("[bold]omath roadmap[/bold]  (✔ done, ▶ ready, · planned)")
    for track in lessons.roadmap()["tracks"]:
        branch = tree.add(f"[bold cyan]{track['title']}[/bold cyan]")
        for m in track["modules"]:
            lid = m["id"]
            if done.get(lid, {}).get("done"):
                mark = "[green]✔[/green]"
            elif lid in ready:
                mark = "[yellow]▶[/yellow]"
            else:
                mark = "[dim]·[/dim]"
            branch.add(f"{mark} {m['title']}  [dim]{lid}[/dim]")
    console.print(tree)


def cmd_lessons(args):
    ready = lessons.ready_ids()
    done = progress.load()
    for lid in ready:
        meta = lessons.load(lid, args.lang)
        flag = "✔" if done.get(lid, {}).get("done") else " "
        console.print(f"[{flag}] {lid:40s} {meta['title']}")


def _ask(prompt):
    try:
        return console.input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        console.print()
        return ":quit"


def cmd_learn(args):
    lid = args.lesson
    if lid is None:  # next unfinished ready lesson in roadmap order
        done = progress.load()
        ready = set(lessons.ready_ids())
        order = [m["id"] for t in lessons.roadmap()["tracks"] for m in t["modules"]]
        pending = [i for i in order if i in ready and not done.get(i, {}).get("done")]
        if not pending:
            console.print("All available lessons completed. Contribute more!")
            return
        lid = pending[0]
    meta = lessons.load(lid, args.lang)
    if meta is None:
        console.print(f"[red]Unknown lesson:[/red] {lid}. See: omath lessons")
        return 1
    console.print(Panel(Markdown(meta["body"]), title=meta["title"], border_style="cyan"))
    exercises = meta.get("exercises", [])
    console.print("[dim]Commands: :hint  :solution  :skip  :quit[/dim]\n")
    solved = 0
    for n, ex in enumerate(exercises, 1):
        console.print(f"[bold]Exercise {n}/{len(exercises)}[/bold]: {escape(ex['q'])}")
        while True:
            ans = _ask("> ")
            if ans == ":quit":
                progress.mark(lid, solved, len(exercises))
                return
            if ans == ":skip":
                break
            if ans == ":hint":
                console.print(f"[yellow]Hint:[/yellow] {escape(ex.get('hint', 'No hint.'))}")
                continue
            if ans == ":solution":
                console.print(f"[magenta]Answer:[/magenta] {escape(ex['a'])}\n{escape(ex.get('solution', ''))}")
                break
            if not ans:
                continue
            ok, msg = checker.check(ex.get("kind", "expr"), ans, ex["a"])
            if ok:
                console.print("[green]Correct![/green]\n")
                solved += 1
                break
            console.print(f"[red]Not yet.[/red] {escape(msg)}")
    progress.mark(lid, solved, len(exercises))
    console.print(Panel(f"Solved {solved}/{len(exercises)}", border_style="green"))


def cmd_derive(args):
    x = sp.Symbol(args.var)
    expr = checker.parse(args.expr)
    console.print(f"[bold]Differentiating[/bold] {expr} w.r.t. {x}\n")
    for line in steps.trace(expr, x):
        console.print(line, markup=False, highlight=False)
    console.print(f"\n[green]Result:[/green] {sp.simplify(sp.diff(expr, x))}")


def cmd_integrate(args):
    x = sp.Symbol(args.var)
    console.print(f"[green]Result:[/green] {sp.integrate(checker.parse(args.expr), x)} + C")


def cmd_solve(args):
    x = sp.Symbol(args.var)
    text = args.expr
    if "=" in text:
        left, right = text.split("=", 1)
        eq = sp.Eq(checker.parse(left), checker.parse(right))
    else:
        eq = checker.parse(text)
    console.print(f"[green]Solutions:[/green] {sp.solve(eq, x)}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="omath", description="Free terminal math course, from zero to graduate level.")
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("--lang", default="en", help="lesson language (en, tr, ...); falls back to en")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("roadmap", help="show the full curriculum map").set_defaults(fn=cmd_roadmap)
    sub.add_parser("lessons", help="list available lessons").set_defaults(fn=cmd_lessons)
    s = sub.add_parser("learn", help="start a lesson (default: next unfinished)")
    s.add_argument("lesson", nargs="?")
    s.set_defaults(fn=cmd_learn)
    for name, fn, helptext in (
        ("derive", cmd_derive, "derivative with rule-by-rule steps"),
        ("integrate", cmd_integrate, "indefinite integral"),
        ("solve", cmd_solve, "solve an equation, e.g. 'x^2-5x+6=0'"),
    ):
        s = sub.add_parser(name, help=helptext)
        s.add_argument("expr")
        s.add_argument("--var", default="x")
        s.set_defaults(fn=fn)
    args = p.parse_args(argv)
    if not args.cmd:
        p.print_help()
        return 0
    return args.fn(args) or 0


if __name__ == "__main__":
    sys.exit(main())
