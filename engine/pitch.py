"""The pitch at three lengths, from the same facts as everything else."""
from __future__ import annotations

from .model import Context


def three_lengths(ctx: Context) -> dict:
    b, L = ctx.brief, ctx.ledger
    name = b.get("business.name", "the business")
    avatar = b.get("market.customer") or "[needs: the buyer, in one sentence]"
    outcome = b.get("market.outcome") or "[needs: the outcome in the buyer's words]"
    timeframe = b.get("goal.deadline") or "[needs: how fast]"
    sacrifice = b.get("market.sacrifice") or "[needs: what they give up today]"
    mechanism = b.get("business.mechanism") or "[needs: the mechanism]"
    alt = b.get("market.alternative") or "[needs: what they do instead]"
    pain = b.get("market.pain") or "[needs: the pain in their words]"
    price = L.fmt("price", "money") if L.has("price") else "[needs: the price]"
    proof = (b.get("assets.proof") or ["[needs: one thing a stranger can check]"])[0]

    short = (f"I help {avatar} get {outcome} in {timeframe} without {sacrifice}, "
             f"using {mechanism}. It is {price}.")
    medium = [
        f"Hook: {pain}.",
        f"Agitate: the usual answer is {alt}, and it keeps failing for the same reason - it does not change "
        f"what the person does on an ordinary day.",
        f"Mechanism: {mechanism}, in the open, with the label and the maker named.",
        f"Proof: {proof}.",
        f"CTA: one question back - do you want the single unit or the course? Nothing to pay on this message.",
    ]
    long = [
        "Pattern interrupt: the one thing about this category nobody puts on the page.",
        f"Problem and cost of inaction: {pain}, month after month, paid for in {alt}.",
        "Failed alternatives: what the buyer already tried, and the specific reason each failed.",
        f"The mechanism: {mechanism}, step by step.",
        "The value stack: what is in each tier, itemised, before the price.",
        f"The price anchor: {price}, and the number it is anchored to.",
        "The guarantee, in one sentence, with the condition.",
        "The close: one action, the smallest one that starts it.",
    ]
    return {"short": short, "medium": medium, "long": long}
