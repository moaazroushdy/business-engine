"""Ask only what the brief did not answer, and never more than five questions."""
from __future__ import annotations

from dataclasses import dataclass

from .model import ASSUMED, Brief, Claim, Context


@dataclass
class Question:
    path: str
    ask: str
    why: str
    priority: int
    default: object = None
    default_note: str = ""

    def answered(self, brief: Brief) -> bool:
        v = brief.get(self.path)
        if v is None:
            return False
        if isinstance(v, str) and not v.strip():
            return False
        if isinstance(v, list) and not v:
            return False
        return True


QUESTIONS = [
    Question(
        "economics.unit_cost",
        "What does one unit cost you to make or buy, before delivery?",
        "Every margin, break-even and price anchor below is arithmetic on this number. Without it the plan can only show scenarios.",
        1,
    ),
    Question(
        "market.customer",
        "Who exactly buys this, in their words? One sentence, the person not the demographic.",
        "Hooks, objections and the content pillars are all addressed to this person. A generic avatar makes generic copy.",
        2,
    ),
    Question(
        "economics.price",
        "What do you charge for one unit today, in the local currency?",
        "Price is the anchor for every tier and the denominator of the value equation.",
        3,
    ),
    Question(
        "goal.target_month",
        "How much revenue do you want in a month, and by when?",
        "Sets the break-even target and the size of the campaign. Without it the roadmap has no finish line.",
        4,
    ),
    Question(
        "economics.capacity_per_week",
        "How many orders can you actually fulfil in a week without breaking?",
        "Caps the content plan and the paid push. A campaign that outruns fulfilment loses the customers it wins.",
        5,
    ),
    Question(
        "market.alternative",
        "What does this customer buy today instead of you?",
        "The real competitor is the current behaviour, not the nearest brand. Objections and comparisons hang on it.",
        6,
    ),
    Question(
        "assets.proof",
        "What proof do you have that this works - results, reviews, a lab test, a registration number?",
        "Proof-bearing hooks stay blocked until there is something real to point at.",
        7,
    ),
    Question(
        "goal.hours_per_week",
        "How many hours a week can you give this, yourself?",
        "Decides whether the plan is a 3-post week or a 15-post week.",
        8,
    ),
]

MAX_QUESTIONS = 5


def open_questions(brief: Brief) -> list:
    qs = [q for q in QUESTIONS if not q.answered(brief)]
    qs.sort(key=lambda q: q.priority)
    return qs


def ask(ctx: Context, interactive: bool = False) -> list:
    """Return the questions to put to the owner (max five) and record them."""
    qs = open_questions(ctx.brief)
    ctx.questions = qs
    asked = qs[:MAX_QUESTIONS]
    if interactive:
        for q in asked:
            try:
                answer = input(f"\n{q.ask}\n  why: {q.why}\n  > ").strip()
            except EOFError:
                break
            if answer:
                if q.path.startswith("economics.") and answer.replace(".", "", 1).isdigit():
                    answer = float(answer)
                elif q.path == "assets.proof":
                    answer = [a.strip() for a in answer.split(";") if a.strip()]
                ctx.brief.set(q.path, answer)
    # anything still open is carried into the plan as a named gap, never filled with a guess
    return asked


def apply_defaults(ctx: Context) -> None:
    """Only for choices, never for facts. Facts stay gaps."""
    b = ctx.brief
    for path, value, note in [
        ("assets.channels", ["instagram", "tiktok"], "chosen by the plan from where the avatar already scrolls; confirm"),
        ("goal.hours_per_week", 5, "placeholder capacity; the roadmap scales with the real number"),
    ]:
        if not b.has(path):
            b.set(path, value)
            b.sources.pop(path, None)
            ctx.claims.append(Claim(f"{path} = {value}", ASSUMED, "", note))
