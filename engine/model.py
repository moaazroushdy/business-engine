"""Core types: claim labels, the numbers ledger, the brief, and the run context.

The one rule this file enforces: prose and numbers reach an output file only
through Context.say() and Ledger.fmt(). Anything else cannot be rendered, and
the gate re-checks the rendered files afterwards.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field

VERIFIED = "VERIFIED"
ASSUMED = "ASSUMED"
HYPOTHESIS = "HYPOTHESIS"
LABELS = (VERIFIED, ASSUMED, HYPOTHESIS)


class BriefError(Exception):
    pass


def _num(v: float) -> str:
    if abs(v - round(v)) < 1e-9:
        return f"{int(round(v)):,}"
    return f"{v:,.2f}".rstrip("0").rstrip(".")


def _norm(s: str) -> str:
    return s.replace(",", "")


@dataclass
class Entry:
    key: str
    value: float
    unit: str = ""
    formula: str = ""
    inputs: dict = field(default_factory=dict)
    label: str = HYPOTHESIS
    note: str = ""
    structural: bool = False
    literal: str = ""


class Ledger:
    """Every number allowed to appear in an output file is registered here."""

    def __init__(self) -> None:
        self._entries: dict[str, Entry] = {}

    def add(self, key, value, unit="", formula="", inputs=None, label=HYPOTHESIS, note=""):
        if key in self._entries:
            raise KeyError(f"ledger key already used: {key}")
        if value is None:
            raise ValueError(f"ledger value for {key} is None")
        self._entries[key] = Entry(key, float(value), unit, formula, inputs or {}, label, note)
        return self._entries[key]

    def structural(self, key, value, why=""):
        e = self.add(key, value, label=ASSUMED, note=why or "structural count, not a measurement")
        e.structural = True
        return e

    def literal(self, key, text, why=""):
        """Register a fixed string (a date, a version) so its digits are allowed."""
        e = self.add(key, 0.0, label=ASSUMED, note=why or "fixed text, not a measurement")
        e.structural = True
        e.literal = text
        return text

    def has(self, key):
        return key in self._entries

    def value(self, key):
        if key not in self._entries:
            raise KeyError(f"no ledger entry named {key}")
        return self._entries[key].value

    def entry(self, key) -> Entry:
        return self._entries[key]

    def items(self):
        return self._entries.items()

    def fmt(self, key, style="plain") -> str:
        e = self._entries[key]
        if style == "money":
            return f"{e.unit} {_num(e.value)}".strip()
        if style == "pct":
            return f"{_num(e.value)}%"
        if style == "int":
            return str(int(round(e.value)))
        return _num(e.value)

    def tokens(self) -> set:
        import re
        out = {_norm(_num(e.value)) for e in self._entries.values()}
        for e in self._entries.values():
            if e.literal:
                out.update(_norm(t) for t in re.findall(r"\d[\d,]*(?:\.\d+)?", e.literal))
        return out


@dataclass
class Claim:
    text: str
    label: str
    source: str = ""
    note: str = ""

    def render(self) -> str:
        if self.label == VERIFIED:
            return f"{self.text} **[{VERIFIED}]** · <{self.source}>"
        if self.label == ASSUMED:
            tail = f" · {self.note}" if self.note else ""
            return f"{self.text} **[{ASSUMED}]**{tail}"
        tail = f" · {self.note}" if self.note else ""
        return f"{self.text} **[{HYPOTHESIS}]**{tail}"


_MISSING = object()


class Brief:
    def __init__(self, data: dict, path: str = ""):
        self.data = data
        self.path = path
        self.sources: dict = data.get("sources", {}) or {}

    @classmethod
    def load(cls, path):
        with open(path, encoding="utf-8") as f:
            return cls(json.load(f), str(path))

    def get(self, path, default=None):
        cur = self.data
        for part in path.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return default
            cur = cur[part]
        return cur

    def has(self, path):
        return self.get(path, _MISSING) is not _MISSING

    def source(self, path):
        return self.sources.get(path, "")

    def label(self, path):
        if self.has(path) and self.source(path):
            return VERIFIED
        return ASSUMED

    def set(self, path, value, source=""):
        parts = path.split(".")
        cur = self.data
        for p in parts[:-1]:
            cur = cur.setdefault(p, {})
        cur[parts[-1]] = value
        if source:
            self.sources[path] = source
        return value

    def as_json(self):
        out = dict(self.data)
        out["sources"] = self.sources
        return out


class Context:
    """Shared state for one run: brief, numbers, and every labelled claim."""

    def __init__(self, brief: Brief):
        self.brief = brief
        self.ledger = Ledger()
        self.claims: list[Claim] = []
        self.questions: list = []
        self._cache: dict = {}

    def cached(self, key, producer):
        if key not in self._cache:
            self._cache[key] = producer()
        return self._cache[key]

    def say(self, text, path=None, label=None, source=None, note=None, register=True) -> str:
        """Render one labelled statement. This is the only way prose gets a tag."""
        if label is None:
            if source:
                label = VERIFIED
            elif path and self.brief.source(path):
                label, source = VERIFIED, self.brief.source(path)
            else:
                label = ASSUMED
        if label == VERIFIED and not source:
            raise ValueError(f"VERIFIED claim with no source: {text[:60]}")
        if note is None and label == ASSUMED:
            note = "owner-stated, confirm before launch"
        c = Claim(text, label, source or "", note or "")
        if register:
            self.claims.append(c)
        return c.render()
