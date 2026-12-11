"""Unit economics, break-even and the ceiling a guarantee can absorb.

Nothing here guesses an input. A missing input becomes a named gap, and the
only numbers emitted are arithmetic on what the brief actually says.
"""
from __future__ import annotations

import math

from .model import ASSUMED, HYPOTHESIS, Context

SCENARIO_LEVELS = (0.30, 0.45, 0.60)


def unit_economics(ctx: Context) -> dict:
    b, L = ctx.brief, ctx.ledger
    price = b.get("economics.price")
    unit_cost = b.get("economics.unit_cost")
    delivery = b.get("economics.delivery_cost") or 0
    fee_pct = b.get("economics.payment_fee_pct") or 0
    fixed = b.get("economics.fixed_month")
    gaps = []
    out = {}

    if price is None:
        gaps.append("price is not in the brief, so no margin, tier or break-even can be computed")
        return {"gaps": gaps}

    L.add("price", price, unit=b.get("economics.currency", ""), formula="from the brief", label=ASSUMED,
          note="owner-stated price")
    fee = price * fee_pct / 100.0
    L.add("payment_fee", fee, unit=b.get("economics.currency", ""),
          formula=f"{L.fmt('price')} x {fee_pct}% payment fee" if fee_pct else "no payment fee in the brief",
          label=ASSUMED if not fee_pct else HYPOTHESIS,
          note="zero until the brief names a processor fee")

    if unit_cost is None:
        gaps.append("unit cost is not in the brief: margins, break-even and price floors are shown as scenarios only")
        out["scenarios"] = _scenarios(ctx)
        return {"gaps": gaps, **out}

    L.add("unit_cost", unit_cost, unit=b.get("economics.currency", ""), formula="from the brief", label=ASSUMED,
          note="owner-stated cost")
    margin = price - unit_cost - delivery - fee
    L.add("margin_unit", margin, unit=b.get("economics.currency", ""),
          formula=f"price {L.fmt('price')} - cost {L.fmt('unit_cost')} - delivery {delivery} - fee {L.fmt('payment_fee')}",
          label=HYPOTHESIS)
    L.add("margin_pct", margin / price * 100, formula="margin / price", label=HYPOTHESIS)
    out["margin_unit"] = "margin_unit"
    out["margin_pct"] = "margin_pct"

    # the refund rate a guarantee can absorb before it eats the whole margin
    if margin > 0:
        L.add("max_refund_pct", margin / price * 100, formula="margin / price",
              label=HYPOTHESIS,
              note="a refund guarantee is affordable up to this share of orders, before it eats all margin")
        out["max_refund_pct"] = "max_refund_pct"

    if fixed:
        L.add("fixed_month", fixed, unit=b.get("economics.currency", ""), formula="from the brief",
              label=ASSUMED, note="owner-stated monthly fixed cost")
        units = math.ceil(fixed / margin) if margin > 0 else None
        if units:
            L.add("breakeven_units", units, formula=f"fixed {L.fmt('fixed_month')} / margin {L.fmt('margin_unit')}",
                  label=HYPOTHESIS, note="orders per month to cover fixed costs")
            out["breakeven_units"] = "breakeven_units"
    else:
        gaps.append("monthly fixed costs are not in the brief, so break-even is not computed")

    target = b.get("goal.target_month")
    if target:
        L.add("goal_target_month", target, unit=b.get("economics.currency", ""), formula="from the brief",
              label=ASSUMED, note="owner-stated monthly revenue target")
    if target and margin > 0:
        L.add("orders_for_target", math.ceil(target / margin),
              formula=f"target {L.fmt('goal_target_month')} / margin {L.fmt('margin_unit')}",
              label=HYPOTHESIS, note="orders per month to hit the stated revenue target")
        out["orders_for_target"] = "orders_for_target"
    elif not target:
        gaps.append("no monthly revenue target in the brief, so the plan has no finish line")

    out["gaps"] = gaps
    return out


def _scenarios(ctx: Context) -> list:
    b, L = ctx.brief, ctx.ledger
    price = b.get("economics.price")
    delivery = b.get("economics.delivery_cost") or 0
    rows = []
    for i, level in enumerate(SCENARIO_LEVELS, start=1):
        cogs = price * level
        margin = price - cogs - delivery
        key = f"scenario_margin_{i}"
        L.add(key, margin, unit=b.get("economics.currency", ""),
              formula=f"price {L.fmt('price')} - cost at {int(level * 100)}% of price - delivery {delivery}",
              label=HYPOTHESIS,
              note="scenario chosen by the plan to show the range, not a measurement")
        L.structural(f"scenario_level_{i}", int(level * 100), "the cost level this scenario tests")
        pct_key = f"scenario_margin_pct_{i}"
        L.add(pct_key, margin / price * 100, formula="scenario margin / price", label=HYPOTHESIS,
              note="scenario")
        rows.append((int(level * 100), key, pct_key))
    return rows


def capacity_ceiling(ctx: Context) -> dict:
    b = ctx.brief
    cap = b.get("economics.capacity_per_week")
    if not cap:
        return {"gap": "weekly fulfilment capacity is not in the brief"}
    ctx.ledger.add("capacity_week", cap, formula="from the brief", label=ASSUMED,
                   note="owner-stated capacity")
    ctx.ledger.add("capacity_month", float(round(cap * ctx.ledger.value("weeks_month"))), formula=f"weekly capacity x {ctx.ledger.fmt('weeks_month')} weeks",
                   label=HYPOTHESIS, note="monthly ceiling at the stated capacity")
    return {"month": "capacity_month"}


# --- memoised entry points: one run must not register a number twice ---
_unit_economics_impl = unit_economics


def unit_economics(*a, **k):
    ctx = a[0]
    return ctx.cached('ue', lambda: _unit_economics_impl(*a, **k))

_capacity_ceiling_impl = capacity_ceiling


def capacity_ceiling(*a, **k):
    ctx = a[0]
    return ctx.cached('cap', lambda: _capacity_ceiling_impl(*a, **k))

