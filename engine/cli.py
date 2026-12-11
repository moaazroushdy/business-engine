"""Command line: run a brief into documents, then check them."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import constants, gate, intake, render
from .model import Brief, Context


def cmd_run(args) -> int:
    brief = Brief.load(args.brief)
    ctx = Context(brief)
    constants.seed(ctx)
    _register_brief_literals(ctx)
    intake.apply_defaults(ctx)
    asked = intake.ask(ctx, interactive=args.interactive)
    files = render.write_all(ctx, Path(args.out), args.brief)
    print(f"wrote {len(files)} files to {args.out}")
    for f in files:
        print("  ", f)
    if asked:
        print(f"\n{len(asked)} question(s) still open, written to QUESTIONS.md")
    problems = gate.check(Path(args.out))
    if problems:
        print(f"\nGATE FAIL - {len(problems)} problem(s)")
        for p in problems:
            print("  -", p)
        return 1
    print("\nGATE PASS")
    return 0


def _register_brief_literals(ctx: Context) -> None:
    """Owner statements may contain digits; register them so the gate knows
    they are quoted input, not a number the engine made up."""
    L = ctx.ledger
    i = 0

    def walk(node):
        nonlocal i
        if isinstance(node, dict):
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
        elif isinstance(node, (int, float)):
            i += 1
            L.structural(f"brief_num_{i}", node, "a number supplied by the brief")
        elif isinstance(node, str):
            if any(ch.isdigit() for ch in node):
                i += 1
                L.literal(f"brief_str_{i}", node, "text supplied by the brief")

    walk({k: v for k, v in ctx.brief.data.items() if k not in ("placeholders",)})


def cmd_check(args) -> int:
    problems = gate.check(Path(args.dir))
    if problems:
        print(f"GATE FAIL - {len(problems)} problem(s)")
        for p in problems:
            print("  -", p)
        return 1
    print("GATE PASS - labels, links, numbers, disclosures, tiers and hooks all check out")
    return 0


def cmd_questions(args) -> int:
    brief = Brief.load(args.brief)
    ctx = Context(brief)
    constants.seed(ctx)
    for i, q in enumerate(intake.open_questions(brief), start=1):
        print(f"{i}. {q.ask}\n   why: {q.why}\n   where: {q.path}\n")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="engine", description="Brief in, plan out.")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="generate the documents from a brief")
    r.add_argument("brief")
    r.add_argument("--out", required=True)
    r.add_argument("--interactive", action="store_true", help="ask the open questions at the terminal")
    r.set_defaults(func=cmd_run)
    c = sub.add_parser("check", help="run the gate on a generated folder")
    c.add_argument("dir")
    c.set_defaults(func=cmd_check)
    q = sub.add_parser("questions", help="print what the brief did not answer")
    q.add_argument("brief")
    q.set_defaults(func=cmd_questions)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
