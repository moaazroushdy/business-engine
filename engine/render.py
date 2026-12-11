"""Write the six documents. Every number and every claim passes through the
context, so the gate can re-check the files afterwards."""
from __future__ import annotations

import json
from pathlib import Path

from . import campaign, economics, offer
from .model import ASSUMED, HYPOTHESIS, VERIFIED, Context

HERE = Path(__file__).parent
COUNTRY_NAMES = {"EG": "Egypt", "SA": "Saudi Arabia", "AE": "the UAE", "US": "the US", "GB": "the UK"}

PACK = json.loads((HERE / "markets" / "egypt.json").read_text(encoding="utf-8"))

HOW_TO_READ = """**How to read this.** Every statement that matters carries one tag:

- `VERIFIED` - checked against a source, and the link is on the line.
- `ASSUMED` - the owner told us, or the plan chose it. Confirm it before you spend on it.
- `HYPOTHESIS` - arithmetic on the two above, with the formula written next to it.

No invented market figures, no competitor price and no revenue projection appears here
unless it came with a link or with the arithmetic that produced it. Where a number was
missing, you will find a question instead of a guess."""


def write_all(ctx: Context, out_dir: Path, brief_path: str = "") -> list:
    out_dir.mkdir(parents=True, exist_ok=True)
    L = ctx.ledger
    import datetime
    today = datetime.date.today()
    L.literal("run_date", f"{today.day} {today:%B %Y}", "the day the plan was generated")
    docs = {
        "PLAN.md": doc_plan(ctx, brief_path),
        "OFFERS.md": doc_offers(ctx),
        "CAMPAIGN.md": doc_campaign(ctx),
        "HOOKS.md": doc_hooks(ctx),
        "EVIDENCE.md": doc_evidence(ctx),
        "QUESTIONS.md": doc_questions(ctx),
        "PITCH.md": doc_pitch(ctx),
        "LANDING.md": doc_landing(ctx),
    }
    written = []
    for name, text in docs.items():
        p = out_dir / name
        p.write_text(text, encoding="utf-8")
        written.append(str(p))
    reg = {"entries": [{"key": e.key, "value": e.value, "unit": e.unit, "formula": e.formula,
                        "label": e.label, "note": e.note, "structural": e.structural,
                        "literal": e.literal} for _, e in L.items()]}
    (out_dir / "plan.json").write_text(json.dumps(plan_json(ctx), ensure_ascii=False, indent=2), encoding="utf-8")
    written.append(str(out_dir / "plan.json"))
    (out_dir / "ledger.json").write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")
    written.append(str(out_dir / "ledger.json"))
    brief_out = out_dir / "brief.filled.json"
    brief_out.write_text(json.dumps(ctx.brief.as_json(), ensure_ascii=False, indent=2), encoding="utf-8")
    written.append(str(brief_out))
    return written


def _pack_claim(ctx: Context, pid: str) -> str:
    for e in PACK["verified"]:
        if e["id"] == pid:
            return ctx.say(e["claim"], label=VERIFIED, source=e["source"],
                           note=f"published {e['published']}")
    raise KeyError(pid)


def doc_plan(ctx: Context, brief_path: str) -> str:
    b, L = ctx.brief, ctx.ledger
    name = b.get("business.name", "The business")
    country = b.get("business.country", "")
    city = b.get("business.city", "")
    unit = b.get("business.unit", "unit")
    cc = b.get("business.country", "").upper()
    country = COUNTRY_NAMES.get(cc, country)
    L.literal("unit_name", unit, "the unit name from the brief")
    if b.get("business.sells"):
        L.literal("sells_text", b.get("business.sells"))
    out = [f"# {name}: the plan", "",
           f"_Generated from `{Path(brief_path).name if brief_path else 'the brief'}` on {L.entry('run_date').literal}._", "",
           HOW_TO_READ, ""]
    ph = b.get("placeholders") or []
    if ph:
        L.literal("placeholder_list", " ".join(str(x) for x in ph))
        out += ["", "> **This run used placeholders.** These inputs came from the brief and are not measured: "
                    + ", ".join(f"`{x}`" for x in ph) + ". Replace them and rerun; the arithmetic follows.", ""]
    economics.unit_economics(ctx)
    economics.capacity_ceiling(ctx)
    out += ["---", "", "## 🎯 WHO", ""]
    customer = b.get("market.customer")
    if customer:
        out.append(ctx.say(f"The buyer, in one sentence: {customer}", path="market.customer"))
        out.append("")
        out.append("Everything downstream is addressed to that person: the hooks use their words, the objections are "
                   "the ones they raise, and the content answers what they are already asking.")
    else:
        out.append("_No avatar in the brief. Hooks written without one are generic, and generic hooks do not stop a "
                   "scroll. This is a blocking gap, listed in `QUESTIONS.md`._")
    if b.get("market.alternative"):
        out += ["", ctx.say(f"What they buy instead today: {b.get('market.alternative')}. That is what every hook and "
                            f"every objection in this plan is arguing against.", path="market.alternative")]

    out += ["", "## 🧩 WHAT", ""]
    price_txt = L.fmt("price", "money") if L.has("price") else "a price that is not in the brief yet"
    out.append(ctx.say(f"**{name}** sells {b.get('business.sells', '')} in {city}, {country}, at {price_txt} per {unit}.",
                       path="economics.price"))
    if b.get("business.mechanism"):
        out += ["", ctx.say(f"What it actually is: {b.get('business.mechanism')}", path="business.mechanism")]
    out += ["", "Three tiers, each price anchored to a named number: one unit, a multi-unit course, and a standing "
                "order. The full stack, the anchors and the guarantee are in `OFFERS.md`.", ""]

    out += ["## ❓ WHY", ""]
    ev = b.get("market.demand_evidence") or []
    if ev:
        out.append("**Demand evidence in the brief:**")
        out.append("")
        for e in ev:
            if e.get("url"):
                out.append("- " + ctx.say(e["claim"], label=VERIFIED, source=e["url"], note=e.get("date", "")))
            else:
                out.append("- " + ctx.say(e["claim"], label=ASSUMED, note="owner's claim, no link"))
    else:
        out.append("**No demand evidence is in the brief.** That is not a reason to stop; it is the first thing to "
                   "fix. The cheapest version: ten conversations with people who match the avatar, asking what they "
                   "buy now and what they paid for it. Write down their words, not your summary of them.")
    if cc == "EG":
        out += ["", "**Where this sits in the Egyptian market:**", "",
                "- " + _pack_claim(ctx, "cod_share"),
                "- " + _pack_claim(ctx, "min_wage")]

    campaign.posts_per_week(ctx)
    out += ["", "## 📍 WHERE", ""]
    plats = campaign.platforms(ctx)
    if plats:
        out.append("| Platform | Shape | How discovery works there | What it is for |")
        out.append("| --- | --- | --- | --- |")
        for p in plats:
            out.append(f"| {p['name']} | {p['shape']} | {p['discovery']} | {p['best_for']} |")
        out.append("")
        out.append(f"Start with **{plats[0]['name']}** and let it prove itself for two weeks before adding the second. "
                   f"A person with {L.fmt('hours_week', 'int')} hours a week does not run several channels.")
    else:
        out.append("_No channels in the brief._")

    out += ["", "## 💰 HOW MUCH", ""]
    ue = economics.unit_economics(ctx)
    if L.has("margin_unit"):
        out.append(f"- Margin on one {unit}: **{L.fmt('margin_unit', 'money')}**, which is {L.fmt('margin_pct', 'pct')} "
                   f"of the price **[HYPOTHESIS]** · {L.entry('margin_unit').formula}")
    else:
        out.append("**Margin is not computable yet.** Unit cost is missing from the brief, so the honest output is a "
                   "range, not a number:")
        out.append("")
        out.append("| If cost is this share of price | Margin per unit | Margin % |")
        out.append("| --- | --- | --- |")
        for level, mkey, pkey in ue.get("scenarios", []):
            out.append(f"| {level}% | {L.fmt(mkey, 'money')} | {L.fmt(pkey, 'pct')} |")
        out.append("")
        out.append("Those rows are scenarios the plan chose to show the range, not measurements. One number from you "
                   "replaces the whole table with a fact.")
    out.append("")
    if L.has("orders_for_target"):
        out.append(f"- Orders a month to hit the stated revenue target: **{L.fmt('orders_for_target', 'int')}** "
                   f"**[HYPOTHESIS]** · {L.entry('orders_for_target').formula}")
    if L.has("breakeven_units"):
        out.append(f"- Break-even on fixed costs: **{L.fmt('breakeven_units', 'int')}** orders a month "
                   f"**[HYPOTHESIS]** · {L.entry('breakeven_units').formula}")
    if L.has("capacity_month"):
        out.append(f"- Fulfilment ceiling: **{L.fmt('capacity_month', 'int')}** orders a month at the stated capacity "
                   f"**[HYPOTHESIS]** · {L.entry('capacity_month').formula}")
    if L.has("max_refund_pct"):
        out.append(f"- The guarantee can absorb refunds up to **{L.fmt('max_refund_pct', 'pct')}** of orders before it "
                   f"eats the whole margin **[HYPOTHESIS]** · {L.entry('max_refund_pct').formula}")
    out.append("")
    if L.has("orders_for_target") and L.has("capacity_month") and L.value("orders_for_target") > L.value("capacity_month"):
        out.append(f"**The target is above the ceiling.** {L.fmt('orders_for_target', 'int')} orders a month against "
                   f"{L.fmt('capacity_month', 'int')} deliverable at the stated capacity. Three ways out, and this plan "
                   f"cannot choose for you: raise the price so fewer orders carry the target, raise capacity, or move "
                   f"the target. Everything else in this document is downstream of that choice.")
        out.append("")
    for g in ue.get("gaps", []):
        out.append(f"- _Gap:_ {g}")
    out.append("")

    out += ["## 🗓 WHEN", ""]
    out.append("| Day | Phase | What ships | Gate to the next phase |")
    out.append("| --- | --- | --- | --- |")
    for p in campaign.roadmap(ctx):
        out.append(f"| {p['day']} | {p['title']} | {'; '.join(p['work'])} | {p['gate']} |")
    out += ["", "The day counts are the plan's structure. The gates are the numbers the plan can compute; where a "
                "gate says it needs a measurement, that measurement is the work of the phase before it.", ""]

    out += ["## ⚙️ HOW", ""]
    n = campaign.posts_per_week(ctx)
    out.append(f"**The content engine.** At the hours in the brief this plan can hold {L.fmt('posts_week', 'int')} "
               f"finished posts a week, which is {L.fmt('posts_month')} a month. The rule sits next to the number in "
               f"`CAMPAIGN.md`; if the real week is tighter, the calendar drops before the quality does.")
    out.append("")
    out.append(f"**The first asset to build:** {_first_asset(ctx)}")
    out.append("")
    pay = b.get("economics.payment")
    if pay:
        out.append(ctx.say(f"Payment today: {pay}.", path="economics.payment"))
        out.append("")
    if cc == "EG":
        out.append("Payment routes at this price, in order of what they cost you:")
        out.append("")
        for r in PACK["payment_routes"]:
            out.append(f"- **{r['name']}** - {r['note']}")
        out += ["", "- " + _pack_claim(ctx, "wallets"), ""]
        out.append("Keep delivery payment, because that is what the buyer expects, and add one prepaid route: a "
                   "prepaid order is the only order you can plan stock around.")
        out.append("")
    out += ["**The first three moves.**", "",
            "- Put the label, the maker and the registration number on the page above the price.",
            f"- Ship {L.fmt('posts_week', 'int')} posts a week from the calendar in `CAMPAIGN.md`, using the hooks in "
            f"`HOOKS.md` in rank order.",
            "- Record every order and where it came from, starting with the first one. Without that line, the next "
            "version of this plan is another guess.", ""]

    out += ["## 🧠 The three decisions", ""]
    d1 = ("**Price or volume.** At the margin above, the revenue target needs more orders than the stated capacity. "
          "Pick one: a higher price with the same volume, or the same price with more capacity." if
          (L.has("orders_for_target") and L.has("capacity_month") and L.value("orders_for_target") > L.value("capacity_month"))
          else "**Price.** Hold the current price until the page carries the proof, then test one higher price for a "
               "month against it.")
    out += [f"- {d1}",
            "- **One channel, two weeks.** Start where the avatar already scrolls, and do not add a second platform "
            "until the first produces orders, not just views.",
            "- **Proof before spend.** Nothing paid runs until there is one asset a stranger can check. Until then the "
            "money buys reach for a claim nobody believes.", ""]

    out += ["## 🚧 What is still open", ""]
    if ctx.questions:
        for q in ctx.questions:
            out.append(f"- {q.ask} _({q.why})_")
    if ph:
        out.append("- These inputs are still placeholders, not measurements: "
                   + ", ".join(f"`{x}`" for x in ph) + ".")
    if not ctx.questions and not ph:
        out.append("None: the brief answered everything this engine asks.")
    out += ["", "## 🔍 Sources", ""]
    seen = set()
    any_v = False
    for c in ctx.claims:
        if c.label == VERIFIED and c.source and c.source not in seen:
            seen.add(c.source)
            any_v = True
            out.append(f"- <{c.source}> - {c.text[:110]}")
    if not any_v:
        out.append("_No verified claim in this run: every statement came from the brief. That is the honest state of a "
                   "plan built without research._")
    out.append("")
    return "\n".join(out)


def _first_asset(ctx: Context) -> str:
    if not ctx.brief.get("assets.proof"):
        return ("proof. Until there is something a stranger can check, every claim in this plan is an assertion. "
                "The cheapest real proof for a physical product: photograph the actual batch and the registration "
                "number, and ask the first ten buyers one question at delivery.")
    return ("a page that carries the proof you already hold, in the buyer's order of belief: registration, maker, "
            "other buyers, then price.")


def doc_offers(ctx: Context) -> str:
    b, L = ctx.brief, ctx.ledger
    tiers = offer.build(ctx)
    name = b.get("business.name", "The business")
    out = [f"# {name}: three offers", "", HOW_TO_READ, "", "---", ""]
    if not tiers:
        out.append("_No tiers could be built: the brief is missing the price or the target that a tier is priced "
                   "from. See `QUESTIONS.md`._")
        return "\n".join(out)
    for i, t in enumerate(tiers, start=1):
        price = L.fmt(t.price_key, "money")
        out += [f"## {i}. {t.name}", "",
                f"**Price: {price}**", "",
                f"- Who it is for: {t.who}",
                f"- What is in it: {', '.join(t.includes)}",
                f"- What the price is anchored to: {t.anchor}",
                f"- Who does the work: {t.effort}",
                f"- Value score: {L.fmt(t.value['key'])} **[ASSUMED]** · {L.entry(t.value['key']).formula} - the four scores come from stated rules, not from a survey",
                ""]
    g = offer.guarantee(ctx)
    out += ["## The guarantee", ""]
    if "gap" in g:
        out.append(f"_{g['gap']}. Do not promise a refund until the margin is known: the promise is a cost._")
    else:
        out.append(g["text"])
        out.append("")
        out.append(f"_{g['warning']}_")
    vg = offer.value_gap(ctx)
    out += ["", "## Price against value", ""]
    if "gap" in vg:
        out.append(f"_{vg['gap']}. Without it, this plan can say what the price is anchored to, but not whether it "
                   f"is a bargain in the buyer's own arithmetic._")
    else:
        out.append(f"The buyer pays {L.fmt('alt_cost', 'money')} today and would pay {L.fmt('price', 'money')} here, "
                   f"a ratio of **{L.fmt('value_multiple')}x** **[HYPOTHESIS]**.")
    out += ["", "## How to test the tiers before committing to them", "",
            "- Put the single unit on the page first. The bundle appears at the reorder, not at the first sale.",
            "- Run the standing order as an option on the confirmation page, not as a second product.",
            "- Change one price at a time, and write down the week it changed.", ""]
    return "\n".join(out)


def doc_campaign(ctx: Context) -> str:
    b, L = ctx.brief, ctx.ledger
    plats = campaign.platforms(ctx)
    hooks = __import__("engine.hooks", fromlist=["generate"]).generate(ctx)
    rows = campaign.calendar(ctx, plats, hooks)
    name = b.get("business.name", "The business")
    out = [f"# {name}: the campaign", "", HOW_TO_READ, "", "---", "",
           "## Where this runs", ""]
    if plats:
        out.append("| Platform | Shape | How discovery works there | What it is for |")
        out.append("| --- | --- | --- | --- |")
        for p in plats:
            out.append(f"| {p['name']} | {p['shape']} | {p['discovery']} | {p['best_for']} |")
        out.append("")
        out.append("_Platform behaviour above is a planning default, not platform documentation. Confirm the current "
                   "formats and limits in each platform's own docs before building a calendar around them._")
    else:
        out.append("_No channels in the brief. The plan defaulted to the two where a stranger can still find you._")

    out += ["", "## The five pillars", "",
            "Every post is one of five jobs. A calendar that is all offers sells to nobody who has not decided yet.", ""]
    for pid, job in campaign.PILLARS:
        out.append(f"- **{pid}** - {job}")
    out += ["", "## The cadence, and why it is that number", "",
            f"{L.fmt('posts_week', 'int')} posts a week, which is {L.fmt('posts_month')} a month. "
            f"The rule: {L.entry('posts_week').formula}. It is a planning rule, not a measurement; "
            f"the number that matters is the one you actually ship for two weeks running.", ""]

    out += ["## The first two weeks", "",
            "| # | Platform | Pillar | Hook | Format | Call to action |",
            "| --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        out.append(f"| {r['n']} | {r['platform']} | {r['pillar']} | {r['hook']} | {r['format']} | {r['cta']} |")
    out.append("")
    out.append("The Arabic line for every hook is in `HOOKS.md`, next to the English.")

    cm = campaign.content_math(ctx)
    out += ["", "## What content can and cannot promise", "",
            f"`{cm['formula']}`", "",
            f"- Known: {cm['known']}.",
            f"- Unknown: {', '.join(cm['unknown'])}.",
            f"- {cm['note']}", ""]

    out += ["## The 7/30/60/90", "",
            "| Day | Phase | What ships | Gate | Measure |",
            "| --- | --- | --- | --- | --- |"]
    for p in campaign.roadmap(ctx):
        out.append(f"| {p['day']} | {p['title']} | {'; '.join(p['work'])} | {p['gate']} | {p['measure']} |")

    if b.get("business.country", "").upper() == "EG":
        out += ["", "## Before you publish anything", "",
                f"- {_pack_claim(ctx, 'ad_rules')}", ""]
        banned = b.get("constraints.banned_claims") or []
        if banned:
            L.structural("banned_count", len(banned), "words the brief forbids in a claim")
            out.append(f"**The brief lists {L.fmt('banned_count', 'int')} words this campaign must never use as a claim.** "
                       f"They are not printed here on purpose: the gate fails the build if any of them appears in a "
                       f"generated hook or post.")
            out.append("")
        req = b.get("constraints.required_disclosures") or []
        if req:
            for i, d in enumerate(req):
                L.literal(f"disclosure_{i}", d, "a required disclosure from the brief")
            out.append("**Must appear in the ad, every time:** " + "; ".join(req))
            out.append("")
        out.append("The gate in this repo fails the build if a banned claim appears in a generated hook or post, "
                   "or if a required disclosure is missing from this file.")
    out.append("")
    return "\n".join(out)


def doc_hooks(ctx: Context) -> str:
    hooks_mod = __import__("engine.hooks", fromlist=["generate"])
    hooks = hooks_mod.generate(ctx)
    L = ctx.ledger
    out = ["# Hooks, ranked", "", HOW_TO_READ, "",
           f"{L.fmt('hook_count', 'int')} hooks across {L.fmt('archetype_count', 'int')} archetypes. The rank is "
           f"computed from what the brief actually contains: avatar named, pain named, a deadline, and proof in hand. "
           f"A hook that needs something the brief does not have is printed as blocked, not as true. Ties are broken by "
           f"archetype order: which archetype actually pulls is the first thing to test, not something this plan can "
           f"know in advance.", ""]
    out.append("| Rank | Archetype | Score | Status |")
    out.append("| --- | --- | --- | --- |")
    for i, h in enumerate(hooks, start=1):
        out.append(f"| {i} | {h.archetype} | {h.score} | {h.status} |")
    out.append("")
    for i, h in enumerate(hooks, start=1):
        out += [f"### {i}. {h.archetype} · score {h.score} · {h.status}", "",
                f"**EN** {h.english}", "",
                f"**AR** {h.arabic}", "",
                f"_{h.why}_", ""]
    hits = hooks_mod.banned_hits(ctx, hooks)
    out += ["## Claim check", ""]
    if hits:
        out.append("Banned claim words found: " + ", ".join(f"{hid}: {w}" for hid, w in hits))
    else:
        out.append("No banned claim words from the brief appear in any hook.")
    out.append("")
    return "\n".join(out)


def doc_evidence(ctx: Context) -> str:
    out = ["# Evidence register", "",
           "Every statement this run made, with its label and its source. Anything marked ASSUMED is a decision or "
           "an owner statement waiting to be confirmed; anything marked HYPOTHESIS is arithmetic on the two above.", "",
           "| # | Label | Statement | Source |", "| --- | --- | --- | --- |"]
    seen = set()
    n = 0
    for c in ctx.claims:
        key = (c.text, c.label)
        if key in seen:
            continue
        seen.add(key)
        n += 1
        src = c.source if c.source else (c.note or "")
        text = c.text.replace("|", "/")
        out.append(f"| {n} | {c.label} | {text} | {src} |")
    out.append("")
    out.append(f"_{n} statements, each one traceable to a line above._")
    out.append("")
    return "\n".join(out)


def doc_questions(ctx: Context) -> str:
    ph = ctx.brief.get("placeholders") or []
    out = ["# What the brief did not answer", "",
           "The engine asks at most five questions, and only the ones the brief left open. Here is what is still "
           "standing between this plan and a measured one.", ""]
    if ctx.questions:
        for i, q in enumerate(ctx.questions, start=1):
            out += [f"## {i}. {q.ask}", "", f"_Why it matters:_ {q.why}", "", f"_Where it goes:_ `{q.path}`", ""]
    else:
        out += ["**No structural question is open:** the brief answered every field this engine asks for.", ""]
    if ph:
        out += ["## Inputs that are still placeholders", "",
                "These came from the brief and were not measured. Each one moves a number in the plan:", ""]
        for x in ph:
            out.append(f"- `{x}`")
        out.append("")
    out += ["## Answers that would change the plan most", "",
            "- Unit cost: turns the margin from a placeholder into a measured number.",
            "- A revenue target: turns the roadmap gates into real order counts.",
            "- One proof asset: unblocks the proof hooks, which are the ones that carry numbers.",
            ""]
    return "\n".join(out)

def doc_pitch(ctx: Context) -> str:
    from . import pitch
    p = pitch.three_lengths(ctx)
    out = ["# The pitch, at three lengths", "", HOW_TO_READ, "", "---", "", "## 20 seconds", "", p["short"], "",
           "## Two minutes", ""]
    out += [f"{i}. {line}" for i, line in enumerate(p["medium"], start=1)]
    out += ["", "## The full narrative", ""]
    out += [f"{i}. {line}" for i, line in enumerate(p["long"], start=1)]
    out += ["", "_Anything in square brackets is a hole in the brief, not a line to improvise._", ""]
    return "\n".join(out)


def doc_landing(ctx: Context) -> str:
    from . import landing, offer as offer_mod
    tiers = offer_mod.build(ctx)
    out = ["# The page, section by section", "", HOW_TO_READ, "",
           "The order a stranger reads it in. Write the sections in this order and do not move the proof below the "
           "price.", "", "---", ""]
    for i, (title, body) in enumerate(landing.sections(ctx, tiers), start=1):
        out += [f"## {i}. {title}", "", body, ""]
    out += ["## The openers you will actually send", ""]
    for line in landing.openers(ctx):
        out.append(f"- {line}")
    out += ["", "---", "", "Before this page goes live: every number on it must be one this repo can account for, "
            "every claim must be on the label, and the registration number must be visible.", ""]
    return "\n".join(out)


def plan_json(ctx: Context) -> dict:
    from . import campaign, hooks as hooks_mod, offer as offer_mod
    tiers = offer_mod.build(ctx)
    hs = hooks_mod.generate(ctx)
    return {
        "business": ctx.brief.get("business", {}),
        "price": ctx.ledger.value("price") if ctx.ledger.has("price") else None,
        "currency": ctx.brief.get("economics.currency"),
        "tiers": [{"key": t.key, "name": t.name, "price": ctx.ledger.value(t.price_key),
                   "anchor": t.anchor, "includes": t.includes} for t in tiers],
        "hooks_top": [{"rank": i + 1, "archetype": h.archetype, "en": h.english, "ar": h.arabic,
                       "status": h.status, "score": h.score} for i, h in enumerate(hs[:10])],
        "roadmap": campaign.roadmap(ctx),
        "open_questions": [q.ask for q in ctx.questions],
        "claims": [{"label": c.label, "text": c.text, "source": c.source} for c in ctx.claims],
    }
