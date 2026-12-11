"""The eight things a buyer says before no, and the part of the offer that answers each."""
from __future__ import annotations

from dataclasses import dataclass

from .model import ASSUMED, HYPOTHESIS, Context


@dataclass
class Objection:
    oid: str
    words_en: str
    words_ar: str
    why: str
    answer: str
    answers_with: str
    label: str


def build(ctx: Context, tiers: list) -> list:
    b, L = ctx.brief, ctx.ledger
    cur = b.get("economics.currency", "")
    alt = b.get("market.alternative", "the usual alternative")
    price = L.fmt("price", "money") if L.has("price") else "the price"
    out = []

    out.append(Objection(
        "o1", f"I can get {alt} for less.", f"أجيب {alt} أرخص.",
        "the buyer always compares against what they already buy, not against another brand like you",
        f"Answer the comparison on the thing that differs, not on price: what one {b.get('business.unit', 'unit')} actually contains, "
        f"who makes it, and what is printed on the label. Show the label, do not describe it.",
        "the mechanism hook and the label photograph", ASSUMED))

    if not b.get("assets.proof"):
        out.append(Objection(
            "o2", "How do I know it does anything?", "أعرف منين إنه بيعمل حاجة؟",
            "there is no proof in the brief, so this objection is currently unanswered",
            "This one stays open until there is something real: a batch test, the registration number, "
            "photographs of the actual packaging, or ten named customers who reordered. "
            "Do not write a testimonial that does not exist.",
            "nothing yet - this is the first asset to build", HYPOTHESIS))
    else:
        out.append(Objection(
            "o2", "How do I know it does anything?", "أعرف منين إنه بيعمل حاجة؟",
            "the buyer has been disappointed by something in this category before",
            "Lead with the proof you actually hold, in the buyer's order of belief: registration, maker, "
            "then other buyers. Never a health claim the label does not carry.",
            "the proof asset and the label", ASSUMED))

    if b.get("business.stage") in ("pre-launch", "new"):
        out.append(Objection(
            "o3", "I have never heard of you.", "عمري ما سمعت عنكم.",
            "a new storefront with no reviews reads as a risk, and cash on delivery means the buyer risks a trip to the door",
            "Put the maker and the registration number above the fold, publish a real address and a real phone number, "
            "and let the first buyers pay on delivery. Trust is built from specifics, not from a badge.",
            "the storefront trust block and the delivery terms", ASSUMED))

    pay = (b.get("economics.payment") or "").lower()
    if "cod" in pay or "cash" in pay:
        out.append(Objection(
            "o4", "Cash on delivery only? I wanted to pay by card.", "الدفع عند الاستلام بس؟ كنت عايز أدفع بالكارت.",
            "card and wallet habits are growing, and a buyer with no cash at the door cancels",
            "Keep delivery payment, and add one prepaid route for the buyers who prefer it. "
            "Prepaid orders are the ones you can plan stock around, so make the prepaid option the one with a reason to pick it.",
            "the payment block on the page", ASSUMED))

    out.append(Objection(
        "o5", "I will think about it.", "هفكر فيها.",
        "no deadline and no reason to decide today",
        f"Give a reason that is true: a first batch that is actually limited, or a standing order that can be stopped any month. "
        f"A countdown that resets is a lie the buyer notices.",
        "the standing order tier and an honest first-batch note", ASSUMED))

    out.append(Objection(
        "o6", "What if I do not like it?", "لو ماعجبنيش؟",
        "the money is small, but the decision to try something new is not",
        "A refund on request inside the first week, stated in one line next to the price. "
        "It costs nothing until refunds pass the ceiling the margin allows.",
        "the guarantee", HYPOTHESIS))

    out.append(Objection(
        "o7", "How long before I notice anything?", "هحس بفرق امتى؟",
        "the label's directions are daily use, and the buyer wants a date",
        "State what the label says and nothing more. Show the daily routine, the pack size, and what the course tier covers. "
        "A promised date you cannot support is the claim that gets the page taken down.",
        "the course tier and the routine content", ASSUMED))

    out.append(Objection(
        "o8", f"Why would I buy three at {L.fmt('tier2_price', 'money') if L.has('tier2_price') else 'a bundle price'} when I have not tried one?",
        "أشتري تلاتة ليه وأنا لسه مجربتش واحدة؟",
        "the bundle asks for trust before it has been earned",
        "Never lead with the bundle. Lead with one, and let the bundle appear on the order confirmation and in the follow-up. "
        "The second purchase is where the bundle belongs.",
        "the single tier first, the bundle at the point of reorder", ASSUMED))

    return out


# --- memoised entry points: one run must not register a number twice ---
_build_impl = build


def build(*a, **k):
    ctx = a[0]
    return ctx.cached('objs', lambda: _build_impl(*a, **k))

