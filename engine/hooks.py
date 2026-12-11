"""Thirty hooks across ten archetypes, ranked by a score you can recompute.

A hook that needs proof the brief does not have is not printed as if it were
true. It is printed as blocked, with the exact thing it needs.
"""
from __future__ import annotations

from dataclasses import dataclass

from .model import ASSUMED, Context

ARCHETYPES = [
    {
        "id": "callout",
        "name": "Call-out + outcome",
        "needs": ["avatar"],
        "templates": [
            "If you are {avatar} and {pain}, this is for you.",
            "For {avatar} who have already tried {alternative} and got nowhere.",
            "{avatar}? One thing nobody tells you about {outcome}.",
        ],
        "ar": [
            "لو انت {avatar} و{pain}، الفيديو ده ليك.",
            "لكل {avatar} جرّبوا {alternative} ومافيش نتيجة.",
            "{avatar}؟ الحاجة الوحيدة اللي محدش بيقولها عن {outcome}.",
        ],
    },
    {
        "id": "contrarian",
        "name": "Contrarian / myth-buster",
        "needs": [],
        "templates": [
            "Stop buying {category} before you check these three things.",
            "The advice about {pain} that keeps failing people, and why.",
            "Cheap {category} is not the saving you think it is.",
        ],
        "ar": [
            "بلاش تشتري {category} قبل ما تشوف التلاتة دول.",
            "النصيحة اللي الكل بيقولها عن {pain} وبتفشل، وليه.",
            "{category} الرخيص مش توفير زي ما انت فاكر.",
        ],
    },
    {
        "id": "numbers",
        "name": "Specific numbers / proof",
        "needs": ["proof"],
        "templates": [
            "{proof_line} - here is exactly what changed.",
            "We did {number_claim}. Here is the receipt.",
            "The number that moved: {proof_line}.",
        ],
        "ar": [
            "{proof_line} - وده اللي اتغير بالظبط.",
            "عملنا {number_claim}، والدليل أهو.",
            "الرقم اللي اتحرك: {proof_line}.",
        ],
    },
    {
        "id": "howto",
        "name": "Time-compressed how-to",
        "needs": ["pain"],
        "templates": [
            "The {minutes}-minute routine that replaces {pain}.",
            "How to get to {outcome} without {sacrifice}.",
            "One habit, {days} days, and what to expect on each.",
        ],
        "ar": [
            "روتين {minutes} دقيقة بدل {pain}.",
            "إزاي توصل لـ{outcome} من غير {sacrifice}.",
            "عادة واحدة، {days} يوم، وإيه اللي هيحصل في كل مرحلة.",
        ],
    },
    {
        "id": "inaction",
        "name": "Cost-of-inaction warning",
        "needs": ["alternative_cost"],
        "templates": [
            "{avatar} spend {alt_cost} a month on {alternative} and still have {pain}.",
            "What staying on {alternative} costs over a year.",
            "The quiet cost of doing nothing about {pain}.",
        ],
        "ar": [
            "{avatar} بيدفعوا {alt_cost} في الشهر على {alternative} ولسه {pain}.",
            "اللي بتدفعه في {alternative} على مدار سنة.",
            "التكلفة الهادية إنك ماتعملش حاجة في {pain}.",
        ],
    },
    {
        "id": "secret",
        "name": "Curiosity / mechanism",
        "needs": ["mechanism"],
        "templates": [
            "The part of {product} that does the work, and the part that is decoration.",
            "What is actually inside {category}, read off the label.",
            "Why {mechanism} is the only line on the label that matters.",
        ],
        "ar": [
            "الجزء اللي بيعمل الشغل في {product}، والجزء اللي ديكور.",
            "اللي جوه {category} فعلاً، مقروء من العلبة.",
            "ليه {mechanism} هو السطر الوحيد المهم على العلبة.",
        ],
    },
    {
        "id": "beforeafter",
        "name": "Before / after bridge",
        "needs": ["proof"],
        "templates": [
            "{days} ago: {pain}. Today: {outcome}. What changed in between.",
            "From {pain} to {outcome}, in the buyer's own words.",
            "The same person, before and after {timeframe}.",
        ],
        "ar": [
            "من {days} يوم: {pain}. النهاردة: {outcome}. اللي اتغير في النص.",
            "من {pain} لـ{outcome}، بكلام اللي جرّبه.",
            "نفس الشخص، قبل وبعد {timeframe}.",
        ],
    },
    {
        "id": "antipitch",
        "name": "Negative / anti-pitch",
        "needs": [],
        "templates": [
            "Do not buy {product} if you want {wrong_reason}.",
            "Three reasons to skip {category}, and one to try it.",
            "This is not for you if {not_for}.",
        ],
        "ar": [
            "ماتشتريش {product} لو انت عايز {wrong_reason}.",
            "تلات أسباب إنك تسيب {category}، وسبب واحد تجربه.",
            "ده مش ليك لو {not_for}.",
        ],
    },
    {
        "id": "identity",
        "name": "Identity / status challenge",
        "needs": ["avatar"],
        "templates": [
            "Two kinds of {avatar} exist right now.",
            "{avatar} who read the label, and {avatar} who read the price.",
            "The version of you that handles {pain} looks different.",
        ],
        "ar": [
            "نوعين من {avatar} موجودين دلوقتي.",
            "{avatar} اللي بيقرا العلبة، و{avatar} اللي بيقرا السعر.",
            "النسخة منك اللي بتتعامل مع {pain} شكلها مختلف.",
        ],
    },
    {
        "id": "gift",
        "name": "Direct gift / lead magnet",
        "needs": ["gift"],
        "templates": [
            "Steal the {gift} we use before buying anything.",
            "Free: the {gift}. No email, no call.",
            "Take the {gift} and decide later.",
        ],
        "ar": [
            "خد {gift} اللي بنستخدمه قبل ما تشتري أي حاجة.",
            "ببلاش: {gift}. من غير إيميل ولا مكالمة.",
            "خد {gift} وقرر بعدين.",
        ],
    },
]


@dataclass
class Hook:
    hid: str
    archetype: str
    english: str
    arabic: str
    needs: list
    status: str
    score: int
    why: str


SLOTS = {
    "avatar": "market.customer",
    "pain": "market.pain",
    "outcome": "market.outcome",
    "alternative": "market.alternative",
    "alternative_cost": "market.alternative_cost",
    "mechanism": "business.mechanism",
    "proof": "assets.proof",
    "gift": "assets.gift",
}


def _value(ctx: Context, slot: str):
    path = SLOTS.get(slot)
    if not path:
        return None
    return ctx.brief.get(path)


def _fill(template: str, ctx: Context, extra: dict, lang: str = "en") -> tuple:
    b = ctx.brief
    short = b.get("market.avatar_short") or _short_avatar(b.get("market.customer"))
    pain_short = b.get("market.pain_short") or b.get("market.pain") or ""
    values = {
        "avatar": short,
        "product": b.get("business.name", "this"),
        "category": b.get("business.category", "this kind of product"),
        "minutes": "10",
        "days": "30",
        "timeframe": b.get("goal.deadline", "a month"),
        "sacrifice": b.get("market.sacrifice", "changing everything at once"),
        "wrong_reason": b.get("market.wrong_reason", "a quick fix"),
        "not_for": b.get("market.not_for", "you want it to do the work for you"),
        "number_claim": b.get("assets.number_claim", ""),
        "proof_line": b.get("assets.proof_line", ""),
    }
    for slot, path in SLOTS.items():
        if slot == "avatar" and short:
            values["avatar"] = short
            continue
        if slot == "pain" and pain_short:
            values["pain"] = pain_short
            continue
        if slot == "alternative" and b.get("market.alternative_short"):
            values["alternative"] = b.get("market.alternative_short")
            continue
        v = b.get(path)
        if isinstance(v, list):
            v = v[0] if v else None
        if isinstance(v, (int, float)):
            v = str(v)
        values[slot] = v or ""
    if lang == "ar":
        for slot in ("avatar", "pain", "outcome", "alternative"):
            ar = b.get(f"market.{slot}_ar")
            if ar:
                values[slot] = ar
    values["alt_cost"] = values.get("alternative_cost", "")
    values.update(extra)
    missing = [k for k, v in values.items() if v == "" and "{" + k + "}" in template]
    for k in missing:
        values[k] = f"[needs: {k}]"
    return template.format(**values), missing


def generate(ctx: Context) -> list:
    b, L = ctx.brief, ctx.ledger
    L.structural("archetype_count", len(ARCHETYPES), "the ten hook archetypes this engine ships")
    L.structural("hooks_per_archetype", 3, "three variants per archetype")
    L.structural("hook_count", len(ARCHETYPES) * 3, "archetypes x variants")
    has_proof = bool(b.get("assets.proof"))
    has_alt_cost = bool(b.get("market.alternative_cost"))
    out = []
    n = 0
    for a in ARCHETYPES:
        for i in range(3):
            n += 1
            extra = {}
            english, missing = _fill(a["templates"][i], ctx, extra)
            arabic, _ = _fill(a["ar"][i], ctx, extra, lang="ar")
            blocked = [s for s in a["needs"] if _value(ctx, s) in (None, "", [])]
            blocked += [m for m in missing if m not in blocked]
            status = "ready" if not blocked else "blocked: needs " + ", ".join(blocked)
            score = _score(ctx, a, blocked)
            why = _why(ctx, a, blocked)
            out.append(Hook(f"h{n:02d}", a["name"], english, arabic, a["needs"], status, score, why))
    out.sort(key=lambda h: (-h.score, h.hid))
    return out


def _short_avatar(customer) -> str:
    if not customer:
        return ""
    words = str(customer).split()
    return " ".join(words[:9]).rstrip(",") + ("..." if len(words) > 9 else "")


def _score(ctx: Context, a: dict, blocked: list) -> int:
    b = ctx.brief
    s = 0
    if b.get("market.customer"):
        s += 2
    if b.get("market.pain"):
        s += 2
    if b.get("goal.deadline"):
        s += 1
    if b.get("assets.proof"):
        s += 1
    s -= 3 * len(blocked)
    return max(0, min(6, s))


def _why(ctx: Context, a: dict, blocked: list) -> str:
    parts = []
    parts.append("avatar named" if ctx.brief.get("market.customer") else "no avatar in the brief")
    parts.append("pain named" if ctx.brief.get("market.pain") else "no pain in the brief")
    if blocked:
        parts.append("blocked on " + ", ".join(blocked))
    return "; ".join(parts)


def banned_hits(ctx: Context, hooks: list) -> list:
    banned = ctx.brief.get("constraints.banned_claims") or []
    hits = []
    for h in hooks:
        for word in banned:
            if word and (word in h.english or word in h.arabic):
                hits.append((h.hid, word))
    return hits


# --- memoised entry points: one run must not register a number twice ---
_generate_impl = generate


def generate(*a, **k):
    ctx = a[0]
    return ctx.cached('hooks', lambda: _generate_impl(*a, **k))

