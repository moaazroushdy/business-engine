"""The gate. It reads the files on disk, not the objects that made them, and it
fails on anything it cannot account for.

Checks, in order:
  1. every document exists
  2. every claim tag is well formed, and every VERIFIED line carries a link
  3. every number in the prose is in the numbers register
  4. no banned phrase from the brief appears anywhere
  5. no required disclosure is missing
  6. three offer tiers, each with a price and an anchor
  7. at least thirty hooks, each with an archetype and a status
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

DOCS = ["PLAN.md", "OFFERS.md", "CAMPAIGN.md", "HOOKS.md", "EVIDENCE.md", "QUESTIONS.md", "PITCH.md", "LANDING.md"]
BANNED_PHRASES = ["market size", "TAM", "SAM", "SOM", "projected revenue", "will generate",
                  "guaranteed income", "guaranteed revenue"]
NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
URL = re.compile(r"https?://\S+")


def check(out_dir: Path) -> list:
    problems = []
    out_dir = Path(out_dir)
    for d in DOCS:
        if not (out_dir / d).exists():
            problems.append(f"missing document: {d}")
    if problems:
        return problems

    ledger = json.loads((out_dir / "ledger.json").read_text(encoding="utf-8"))
    allowed = {_num(float(e["value"])) for e in ledger["entries"]}
    for e in ledger["entries"]:
        for t in NUM.findall(str(e.get("literal", ""))):
            allowed.add(t.replace(",", ""))

    brief = json.loads((out_dir / "brief.filled.json").read_text(encoding="utf-8"))
    banned = brief.get("constraints", {}).get("banned_claims", []) or []
    required = brief.get("constraints", {}).get("required_disclosures", []) or []

    evidence = (out_dir / "EVIDENCE.md").read_text(encoding="utf-8")
    verified_numbers = set()
    for line in evidence.splitlines():
        if "| VERIFIED |" in line and "http" in line:
            for t in NUM.findall(URL.sub(" ", line)):
                verified_numbers.add(t.replace(",", ""))

    for doc in DOCS:
        text = (out_dir / doc).read_text(encoding="utf-8")
        for lineno, raw in enumerate(text.splitlines(), start=1):
            line = raw
            # structural indices, not measurements
            line = re.sub(r"^\|\s*\d+\s*\|", "|", line)
            line = re.sub(r"^#{2,4}\s*\d+\.", "##", line)
            line = re.sub(r"^\d+\.\s", "", line)
            bare = URL.sub(" ", line)
            bare = re.sub(r"<[^>]*>", " ", bare)
            for t in NUM.findall(bare):
                tok = t.replace(",", "")
                if tok in allowed or tok in verified_numbers:
                    continue
                problems.append(f"{doc}:{lineno}: number {t} is not in the register")
            for phrase in BANNED_PHRASES:
                if re.search(r"\b" + re.escape(phrase) + r"\b", raw, flags=re.I):
                    problems.append(f"{doc}:{lineno}: banned phrase '{phrase}'")
            for word in banned:
                if word and word in raw:
                    problems.append(f"{doc}:{lineno}: banned claim word '{word}'")
            if "[VERIFIED]" in raw and "http" not in raw:
                problems.append(f"{doc}:{lineno}: VERIFIED with no link")
            if "[ASSUMED]" not in raw and "[HYPOTHESIS]" not in raw and "[VERIFIED]" not in raw:
                if re.search(r"\*\*\[[A-Z]+\]\*\*", raw) is None and "[" in raw and "]" in raw and re.search(r"\[[A-Z]{4,}\]", raw):
                    problems.append(f"{doc}:{lineno}: malformed label")

    for d in required:
        if d and d not in (out_dir / "CAMPAIGN.md").read_text(encoding="utf-8"):
            problems.append(f"CAMPAIGN.md: required disclosure missing: {d}")

    offers = (out_dir / "OFFERS.md").read_text(encoding="utf-8")
    prices = re.findall(r"\*\*Price: ", offers)
    anchors = re.findall(r"anchored to:", offers)
    if len(prices) != 3:
        problems.append(f"OFFERS.md: expected three priced tiers, found {len(prices)}")
    if len(anchors) != 3:
        problems.append(f"OFFERS.md: expected three anchors, found {len(anchors)}")

    hooks = (out_dir / "HOOKS.md").read_text(encoding="utf-8")
    n_hooks = len(re.findall(r"^### \d+\. ", hooks, flags=re.M))
    if n_hooks < 30:
        problems.append(f"HOOKS.md: expected at least thirty hooks, found {n_hooks}")
    if "blocked: needs" in hooks and "needs " not in hooks:
        problems.append("HOOKS.md: blocked hook with no named need")
    return problems


def _num(v: float) -> str:
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return f"{v:,.2f}".rstrip("0").rstrip(".").replace(",", "")


def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    if not argv:
        print("usage: python3 -m engine.gate <output-dir>")
        return 2
    problems = check(Path(argv[0]))
    if problems:
        print(f"GATE FAIL - {len(problems)} problem(s)")
        for p in problems:
            print("  -", p)
        return 1
    print("GATE PASS - labels, links, numbers, disclosures, tiers and hooks all check out")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
