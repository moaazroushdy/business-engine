"""Per-platform content plan and the 7/30/60/90 roadmap, both bounded by capacity."""
from __future__ import annotations

import json
import math
from pathlib import Path

from .model import ASSUMED, HYPOTHESIS, Context

HERE = Path(__file__).parent

PILLARS = [
    ("proof", "what is actually in it, photographed, read off the label"),
    ("problem", "the daily thing the buyer already complains about"),
    ("objection", "one objection answered straight, on camera"),
    ("story", "the maker, the batch, the reason it exists"),
    ("offer", "the price and what it includes, said plainly"),
]


def posts_per_week(ctx: Context) -> int:
    b, L = ctx.brief, ctx.ledger
    hours = b.get("goal.hours_per_week") or 0
    rule = 2
    L.structural("min_posts", 3, "floor: a channel that posts less than this is not a channel")
    L.structural("max_posts", 15, "ceiling: above this a solo operator drops quality")
    n = max(3, min(15, int(round(hours * rule))))
    L.structural("hours_week", hours, "from the brief")
    L.structural("posts_per_hour", rule, "planning rule: two finished short posts per working hour")
    L.add("posts_week", n, formula=f"hours {L.fmt('hours_week', 'int')} x {rule} per hour, floor {L.fmt('min_posts', 'int')}, ceiling {L.fmt('max_posts', 'int')}",
          label=ASSUMED, note="a planning rule, not a measurement")
    L.add("posts_month", float(round(n * L.value("weeks_month"))), formula=f"posts per week x {L.fmt('weeks_month')}, rounded", label=HYPOTHESIS)
    return n


def platforms(ctx: Context) -> list:
    ids = ctx.brief.get("assets.channels") or []
    cfg = json.loads((HERE / "platforms.json").read_text(encoding="utf-8"))["platforms"]
    out = []
    for pid in ids:
        p = cfg.get(pid)
        if p:
            out.append({"id": pid, **p})
    return out


def calendar(ctx: Context, plats: list, hooks: list) -> list:
    b, L = ctx.brief, ctx.ledger
    per_week = int(L.value("posts_week"))
    ready = [h for h in hooks if h.status == "ready"] or hooks
    rows = []
    L.structural("calendar_weeks", 2, "two weeks shown; the calendar repeats after that")
    total = per_week * 2
    L.structural("calendar_posts", total, "posts per week x weeks shown")
    for i in range(total):
        pillar = PILLARS[i % len(PILLARS)]
        hook = ready[i % len(ready)]
        plat = plats[i % len(plats)] if plats else {"id": "instagram", "name": "Instagram", "shape": "vertical video"}
        rows.append({
            "n": i + 1,
            "platform": plat["name"],
            "pillar": pillar[0],
            "job": pillar[1],
            "hook": hook.english,
            "hook_ar": hook.arabic,
            "hook_id": hook.hid,
            "format": plat["shape"],
            "cta": _cta(ctx, i),
        })
    return rows


def _cta(ctx: Context, i: int) -> str:
    b = ctx.brief
    name = b.get("business.name", "the page")
    ctas = [
        f"the link in bio, {name}",
        "reply with the word for the price list",
        "save this one for when you order",
        "the pinned comment has the link",
    ]
    return ctas[i % len(ctas)]


def content_math(ctx: Context) -> dict:
    L = ctx.ledger
    posts = L.value("posts_month")
    return {
        "formula": "orders = posts x views per post x click rate x order rate",
        "known": f"{L.fmt('posts_month')} posts a month at the current capacity",
        "unknown": ["views per post", "click rate", "order rate"],
        "note": "three of the four are unknown, so this plan does not promise an order count from content. "
                "Measure the three for two weeks and the fourth becomes arithmetic.",
    }


def roadmap(ctx: Context) -> list:
    b, L = ctx.brief, ctx.ledger
    WORK = [
        ["the page carries the label, the maker and the registration number",
         "one prepaid payment route live next to delivery",
         "the tracking sheet that records every order and where it came from",
         "the first ten conversations with people who match the avatar"],
        ["publish at the capacity set above, every week, no gaps",
         "answer the top three objections on camera",
         "ask every buyer one question at delivery",
         "watch which pillar brings orders, not which brings likes"],
        ["turn the buyers into the proof: a photo, a reorder, a sentence",
         "put the bundle at the reorder moment, not at the first sale",
         "one referral mechanism that does not need an app",
         "kill the two pillars that produced nothing"],
        ["double the pillar that produced orders",
         "raise the price only after the value is visible on the page",
         "add the second product only if the first is repeatable",
         "write down what would make you stop"],
    ]
    TITLES = ["Set the ground", "First sales", "Repeat and referral", "Scale what worked"]
    DAYS = [7, 30, 60, 90]
    RAMP = [None, 0.3, 0.6, 1.0]
    weekly_need = None
    if L.has("orders_for_target"):
        L.add("weekly_orders_need", L.value("orders_for_target") / L.value("weeks_month"),
              formula=f"monthly orders for the target / {L.fmt('weeks_month')} weeks", label=HYPOTHESIS,
              note="the pace the target needs, spread evenly")
        weekly_need = L.value("weekly_orders_need")
    for i, d in enumerate(DAYS, start=1):
        L.structural(f"phase_days_{i}", d, "a phase boundary in the roadmap")

    phases = []
    for i in range(4):
        gate = "the page live, one prepaid route, and the first order traced to where it came from"
        if weekly_need and RAMP[i]:
            key = f"gate_orders_{i + 1}"
            L.add(key, float(math.ceil(weekly_need * RAMP[i])),
                  formula=f"weekly need x {RAMP[i]} of the ramp, rounded up", label=HYPOTHESIS,
                  note="ramp chosen by the plan; change it to what your first weeks actually do")
            gate = f"{L.fmt(key, 'int')} orders a week"
        phases.append({
            "phase": i + 1,
            "day": DAYS[i],
            "title": TITLES[i],
            "work": WORK[i],
            "gate": gate,
            "measure": "orders per week, by pillar, from the tracking sheet",
        })
    return phases


# --- memoised entry points: one run must not register a number twice ---
_posts_per_week_impl = posts_per_week


def posts_per_week(*a, **k):
    ctx = a[0]
    return ctx.cached('ppw', lambda: _posts_per_week_impl(*a, **k))

_platforms_impl = platforms


def platforms(*a, **k):
    ctx = a[0]
    return ctx.cached('plats', lambda: _platforms_impl(*a, **k))

_calendar_impl = calendar


def calendar(*a, **k):
    ctx = a[0]
    return ctx.cached('cal', lambda: _calendar_impl(*a, **k))

_roadmap_impl = roadmap


def roadmap(*a, **k):
    ctx = a[0]
    return ctx.cached('road', lambda: _roadmap_impl(*a, **k))

_content_math_impl = content_math


def content_math(*a, **k):
    ctx = a[0]
    return ctx.cached('cmat', lambda: _content_math_impl(*a, **k))

