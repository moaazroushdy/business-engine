"""Three tiers, each price anchored to something named, and a value score built
from stated rules rather than from a feeling."""
from __future__ import annotations

from dataclasses import dataclass, field

from .model import ASSUMED, HYPOTHESIS, Context


@dataclass
class Tier:
    key: str
    name: str
    who: str
    includes: list
    price_key: str
    anchor: str
    effort: str
    value: dict = field(default_factory=dict)


def build(ctx: Context) -> list:
    b = ctx.brief
    if b.get("business.type") == "service":
        return _service_tiers(ctx)
    return _product_tiers(ctx)


def _product_tiers(ctx: Context) -> list:
    b, L = ctx.brief, ctx.ledger
    price = L.value("price")
    cur = b.get("economics.currency", "")
    delivery = b.get("economics.delivery_cost")
    unit = b.get("business.unit", "unit")

    L.add("tier1_price", price, unit=cur, formula="the current single-unit price, unchanged",
          label=ASSUMED, note="owner-stated price")
    L.add("tier2_price", price * 3, unit=cur,
          formula=f"3 x {L.fmt('tier1_price')} with delivery charged once",
          label=HYPOTHESIS, note="bundle at full unit price: the saving is delivery, not a discount")
    L.add("tier3_price", price, unit=cur, formula="one unit per month at the same unit price",
          label=HYPOTHESIS, note="standing order: no discount, the value is that it never runs out")

    t1 = Tier("single", f"One {unit}", "first-time buyer who wants to test it before committing",
              [f"one {unit}", "the label's own directions, unedited"],
              "tier1_price", _anchor_single(ctx), "owner ships one parcel")
    t2 = Tier("course", f"Three x {unit}, delivered once",
              "buyer who already knows they will keep going past the first month",
              [f"three {unit}", "delivery charged once instead of three times", "a written when-to-take-it card"],
              "tier2_price", _anchor_bundle(ctx, delivery), "owner ships one heavier parcel")
    t3 = Tier("standing", f"One {unit} a month, standing order",
              "repeat buyer who does not want to remember to reorder",
              [f"one {unit} a month", "delivery included", "skip or stop any month, no call needed"],
              "tier3_price", _anchor_standing(ctx, delivery), "owner ships on a fixed monthly date")

    tiers = [t1, t2, t3]
    for t in tiers:
        t.value = score_value(ctx, t)
    return tiers


def _anchor_single(ctx: Context) -> str:
    L = ctx.ledger
    if L.has("unit_cost"):
        floor = L.value("unit_cost") + (ctx.brief.get("economics.delivery_cost") or 0)
        ctx.ledger.add("tier1_floor", floor, unit=ctx.brief.get("economics.currency", ""),
                       formula="unit cost + delivery", label=HYPOTHESIS,
                       note="the price below which an order loses money")
        return f"the current price, and the floor under it is {L.fmt('tier1_floor', 'money')} (cost plus delivery)"
    return "the current price; the floor under it cannot be computed until unit cost is in the brief"


def _anchor_bundle(ctx: Context, delivery) -> str:
    L = ctx.ledger
    if delivery:
        L.add("tier2_saving", delivery * 2, unit=ctx.brief.get("economics.currency", ""),
              formula="two deliveries not charged", label=HYPOTHESIS,
              note="the only saving in this bundle is delivery")
        return f"three units at full price; the buyer saves {L.fmt('tier2_saving', 'money')} in delivery"
    return "three units at full price; the saving is delivery, which the brief does not price yet"


def _anchor_standing(ctx: Context, delivery) -> str:
    L = ctx.ledger
    if delivery:
        L.add("tier3_saving", delivery, unit=ctx.brief.get("economics.currency", ""),
              formula="one delivery dropped each month", label=HYPOTHESIS,
              note="the only saving in a standing order is delivery")
        return f"the same unit price each month, with {L.fmt('tier3_saving', 'money')} of delivery dropped per month"
    return "the same unit price each month, with delivery included"


def _service_tiers(ctx: Context) -> list:
    b, L = ctx.brief, ctx.ledger
    target = b.get("goal.target_month")
    hours = b.get("goal.hours_per_week")
    cur = b.get("economics.currency", "")
    if not (target and hours):
        return []
    L.structural("working_days_month", 20, "standard working days, a planning constant")
    L.add("billable_hours_month", hours * L.value("weeks_month"), formula=f"hours per week x {L.fmt('weeks_month')}", label=HYPOTHESIS)
    L.add("day_rate", target / 20, unit=cur,
          formula=f"target {L.fmt('goal_target_month')} / {L.fmt('working_days_month', 'int')} working days",
          label=HYPOTHESIS, note="the day rate that delivers the stated target at full occupancy")
    tiers = [
        Tier("diy", "Do it yourself", "owner with time and no budget",
             ["recorded walkthrough", "templates", "one review pass"],
             "tier_diy", "a third of the day rate, because the buyer supplies the labour", "buyer does the work"),
        Tier("dwy", "Do it with you", "owner with a budget and no time",
             ["weekly working session", "review of what shipped", "the templates, applied for them"],
             "tier_dwy", "two day rates, because it is scoped work, not a course", "shared"),
        Tier("dfy", "Done for you", "owner who wants the result and not the process",
             ["the whole delivery", "weekly report", "one named person accountable"],
             "tier_dfy", "four day rates, priced against what the outcome is worth to them", "mine"),
    ]
    mult = {"diy": 0.33, "dwy": 2, "dfy": 4}
    for t in tiers:
        L.add(t.price_key, L.value("day_rate") * mult[t.key], unit=cur,
              formula=f"day rate x {mult[t.key]}", label=HYPOTHESIS,
              note="a pricing decision to test, not a market fact")
        t.value = score_value(ctx, t)
    return tiers


RULE = "score from a stated rule, not from a measurement"


def score_value(ctx: Context, tier: Tier) -> dict:
    """The value equation, with every score traceable to a rule."""
    L = ctx.ledger
    has_proof = bool(ctx.brief.get("assets.proof"))
    dream = {"single": 6, "course": 7, "standing": 8, "diy": 4, "dwy": 6, "dfy": 8}[tier.key]
    likelihood = 5 + (2 if has_proof else 0)
    days = {"single": 3, "course": 7, "standing": 30, "diy": 30, "dwy": 14, "dfy": 3}[tier.key]
    hours = {"single": 0.2, "course": 0.2, "standing": 0.1, "diy": 30, "dwy": 10, "dfy": 1}[tier.key]
    time_score = max(0.1, float(days))
    effort_score = max(0.1, float(hours))
    value = (dream * likelihood) / (time_score * effort_score)
    k = f"value_{tier.key}"
    L.structural(f"v_dream_{tier.key}", dream, "score from a stated rule, not a measurement")
    L.structural(f"v_like_{tier.key}", likelihood, "score from a stated rule, not a measurement")
    L.add(f"v_time_{tier.key}", round(time_score, 2), formula="days until the buyer gets the result", label=ASSUMED, note=RULE)
    L.add(f"v_effort_{tier.key}", round(effort_score, 2), formula="hours the buyer has to spend", label=ASSUMED, note=RULE)
    L.add(k, value, formula=f"({L.fmt(f'v_dream_{tier.key}')} x {L.fmt(f'v_like_{tier.key}')}) / "
                            f"({L.fmt(f'v_time_{tier.key}')} x {L.fmt(f'v_effort_{tier.key}')})",
          label=ASSUMED, note=RULE)
    return {"dream": dream, "likelihood": likelihood, "time": round(time_score, 2),
            "effort": round(effort_score, 2), "value": value, "key": k}


def guarantee(ctx: Context) -> dict:
    L = ctx.ledger
    if not L.has("max_refund_pct"):
        return {"gap": "no margin, so the refund rate a guarantee can absorb is unknown"}
    pct = L.value("max_refund_pct")
    return {
        "text": (f"A refund on request, no questions, inside the first week. "
                 f"It costs nothing until refunds pass {L.fmt('max_refund_pct', 'pct')} of orders, "
                 f"which is where it starts eating the whole margin."),
        "ceiling_key": "max_refund_pct",
        "warning": "above this rate the guarantee is paid for out of the business, not the margin",
    }


def value_gap(ctx: Context, tiers: list) -> dict:
    """Price-to-value: needs the buyer's current cost, which is rarely in a brief."""
    alt = ctx.brief.get("market.alternative_cost")
    if not alt:
        return {"gap": "the buyer's current cost is not in the brief, so price-to-value is unmeasured"}
    L = ctx.ledger
    L.add("alt_cost", alt, unit=ctx.brief.get("economics.currency", ""),
          formula="from the brief", label=ASSUMED, note="owner-stated")
    L.add("value_multiple", alt / L.value("price"),
          formula="what the buyer pays today / what we charge", label=HYPOTHESIS,
          note="a ratio of two stated numbers, not a market study")
    return {"multiple": "value_multiple"}


# --- memoised entry points: one run must not register a number twice ---
_build_impl = build


def build(*a, **k):
    ctx = a[0]
    return ctx.cached('tiers', lambda: _build_impl(*a, **k))

_guarantee_impl = guarantee


def guarantee(*a, **k):
    ctx = a[0]
    return ctx.cached('guar', lambda: _guarantee_impl(*a, **k))

_value_gap_impl = value_gap


def value_gap(ctx, tiers=None):
    return ctx.cached('vgap', lambda: _value_gap_impl(ctx, tiers or []))

