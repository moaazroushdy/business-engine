"""The twelve sections of a landing page, written from the brief.

Where the brief cannot supply a section, the section says what is missing
instead of inventing a line. A page with an honest hole is one you can fill;
a page with a made-up number is one you have to apologise for.
"""
from __future__ import annotations

from . import objections, offer
from .model import Context


def sections(ctx: Context, tiers: list) -> list:
    b, L = ctx.brief, ctx.ledger
    name = b.get("business.name", "the business")
    avatar = b.get("market.customer") or "[needs: the buyer, in one sentence]"
    pain = b.get("market.pain") or "[needs: the pain in their words]"
    outcome = b.get("market.outcome") or "[needs: the outcome in the buyer's words]"
    mech = b.get("business.mechanism") or "[needs: the mechanism]"
    alt = b.get("market.alternative") or "[needs: what they do instead]"
    proof = b.get("assets.proof") or []
    unit = b.get("business.unit", "unit")
    price = L.fmt("price", "money") if L.has("price") else "[needs: the price]"

    proof_block = ("- " + "\n- ".join(proof)) if proof else \
        ("[needs: proof] Nothing here yet that a stranger can check. Publish the maker, the registration, and the "
         "first buyers' own words as they arrive. Until then, say plainly what is still being built.")

    stack = []
    for t in tiers:
        stack.append(f"- **{t.name}** - {L.fmt(t.price_key, 'money')} - {', '.join(t.includes)}")

    objs = objections.build(ctx, tiers)[:4]
    faq = [f"- **{o.words_en}** - {o.answer}" for o in objs]

    return [
        ("Pre-headline call-out", f"For {avatar}."),
        ("Hero headline and subheadline",
         f"Headline: {outcome}.\nSubheadline: {mech}, at {price} per {unit}."),
        ("Primary CTA with a micro-commitment",
         "Order one, pay on delivery, and nothing is charged until it is in your hand."),
        ("Problem agitation and root cause",
         f"{pain[:1].upper() + pain[1:]}. The usual answer is {alt}, and it fails for a reason that is not the buyer's fault."),
        ("Mechanism reveal", mech),
        ("Proof", proof_block),
        ("Value stack", "\n".join(stack) if stack else "[needs: the tiers]"),
        ("Objection-killing bonuses",
         "[needs: one bonus per obstacle, each cheap to deliver and expensive to value]"),
        ("Price reveal and anchor",
         "\n".join(f"- {t.name}: {L.fmt(t.price_key, 'money')} - anchored to {t.anchor}" for t in tiers)
         if tiers else "[needs: the tiers]"),
        ("Guarantee box", offer.guarantee(ctx).get("text", "[needs: a guarantee the margin can afford]")),
        ("FAQ", "\n".join(faq) if faq else "[needs: the objections]"),
        ("Final close",
         f"The same action as the top: order one {unit} from {name}, pay on delivery, keep it or send it back."),
    ]


def openers(ctx: Context) -> list:
    b = ctx.brief
    avatar = b.get("market.customer") or "[needs: the buyer]"
    pain = b.get("market.pain") or "[needs: the pain]"
    return [
        f"WhatsApp opener: 'سؤال سريع - انت من الناس اللي {pain}؟ عندي حاجة يمكن تفيدك، وأقدر أبعتها لك بالتفصيل.'",
        f"DM opener: 'You look like {avatar}. One question: what did you try before this, and what did it cost you?'",
        "Follow-up, day three: 'Still thinking about it? Here is the one thing people ask before ordering: <the "
        "objection that comes up most>.'",
        "Follow-up, day seven: 'Last note from me. If the answer is no, that is fine - tell me why, and I will stop "
        "sending.'",
    ]
