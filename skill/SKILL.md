---
name: titan-business-growth
description: Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architecture, value and pricing, objections, then sales narrative, hooks and landing page - and only then the attention and distribution layer. Load it when a business needs positioning, three priced offer tiers, objection responses, ranked hooks, a per-platform content plan and a 7/30/60/90 roadmap, or when a studio film needs the marketing that surrounds it. Frameworks here are doctrine, not measurement: every claim in an output is labelled verified, assumed or hypothesis, and anything that needed a source carries its URL.
---

> **This copy carries the doctrine, not the generator.** The skill was written for the shorts-studio repo, where `generate.py` and `film_handoff.py` live. Here the executable layer is `engine/` at the repo root: it enforces the same rules in code and adds the gate in `engine/gate.py`, which re-reads the finished files. Read this file and its references for the frameworks; run `python3 -m engine` for the output.

# TITAN business growth

A business becomes sellable when one person with one problem can see the outcome, believe it, get it fast, and do almost nothing to receive it. This skill finds that person, builds that offer, prices it, answers the objections, and writes the marketing that carries it - in that order, because a hook written before the offer is a guess.

The frameworks are Alex Hormozi's (offers, value, pricing, objections) and Gary Vaynerchuk's (attention, content, distribution), applied as public doctrine. Neither man is quoted as an authority and neither's private data is claimed. A framework tells you what to look at. It never tells you a number.

## The one law: frameworks are doctrine, not measurement

A framework is a question, not an answer. The value equation tells you to raise perceived likelihood; it does not tell you the buyer's willingness to pay. Nothing in this skill may produce a fact that was not read somewhere.

Never write, in any output, a number that came from the framework instead of a source:

- a market size, TAM, growth rate or "the market is worth X"
- a competitor's price, package, follower count or revenue
- a conversion rate, CAC, LTV, ROAS or churn figure
- a revenue projection, even as a range
- a follower, view or engagement target presented as expected
- a testimonial, case study or client result that did not happen

If a plan needs one of those and the brief does not carry it, the plan says `missing` and names what would settle it. A plan with an honest hole is usable. A plan with a filled-in guess is a trap the owner will repeat to a customer.

## Evidence labels

Every claim in an output carries exactly one label. There are three, and the label is part of the sentence, not a footnote.

- **verified** - read from a source, with the URL and the date it was read. A price on a competitor's own page is verified. A repo file is verified. A view count on a video page is verified, with the read time.
- **assumed** - a working number the owner supplied, or a reasoned default the plan needs to proceed. The plan says what it is standing in for and what would replace it.
- **hypothesis** - a strategic bet: "this angle will outpull that one". Say it as a bet, say what would prove it, and say when it gets checked.

A number with no label is a defect. A verified claim with no URL is not verified; downgrade it to assumed and say so.

## Intake: stage, then at most five questions

Read the brief first and classify the stage. The stage decides where the work starts.

| Stage | What the brief looks like | Start at |
| --- | --- | --- |
| A - raw idea | a skill, a rough concept, no buyer named | Phase 1 |
| B - weak offer | a real business, an offer that does not convert | Phase 2 |
| C - service scaling | delivery works, it depends on the founder | Phase 3 |
| D - needs the sales layer | offer and price are settled | Phase 5 |

Then ask questions. At most five, and only ones the brief did not answer. Order them by how much the answer changes the plan: buyer, outcome, current price, delivery capacity, proof. Every question comes with your own suggested answer, so the owner can reply "yes" instead of writing an essay. If the brief answers everything that matters, ask nothing and start.

Never ask a question whose answer is already in the brief, in the repo, or in the user's own memory. `python3 skills/titan-business-growth/generate.py --brief <brief>.json --questions` prints the questions the brief left open, in that order, so the list is mechanical rather than improvised.

## Phase 1 - Market and business model

Work in `references/market-and-competitor-audit.md`.

1. Name the buyer as a person with a job, a day and a problem, not a demographic.
2. Test the crowd on the four indicators: massive pain, purchasing power, easy to target, growing. A crowd that fails purchasing power is a hobby, not a market.
3. Write the pain map: the five to ten bleeding-neck problems, what they already tried, why it failed.
4. Look for demand that already spends money. Someone paying for a worse solution is the only demand signal that counts.
5. Check competitors from their own pages, with prices and URLs. A competitor price remembered from training is not a price.
6. Name the business model and its margin shape before any tactic: 1-on-1, cohort, productized service, digital asset, or software.
7. Name the single biggest growth bottleneck. One. The plan attacks that first.

Output: the buyer, the pain map, the competitor table, the model, the bottleneck.

## Phase 2 - Offer architecture

Work in `references/offer-construction.md`.

1. State the dream outcome in the buyer's words: status, money, health or time.
2. List every obstacle before, during and after buying - including the ones that only appear after they pay.
3. Reverse each obstacle into a deliverable. An obstacle with no deliverable is a refund waiting to happen.
4. Trim and stack: cut what is expensive to deliver and cheap to value; keep what is cheap to deliver and expensive to value.
5. Build three tiers: entry (low friction), core (the profitable one), premium (high margin, low effort for the buyer). DFY, DWY, DIY is one way to shape them; use it when delivery is a service.
6. Score the offer honestly on the six audit dimensions before writing a word of copy.
7. Name it with M-A-G-I-C, or leave the name and say why it is still open.

Output: three tiers with deliverables, price, guarantee, and the objection each tier is built to survive.

## Phase 3 - Value and pricing

Work in `references/pricing-and-guarantees.md`.

1. Price against the value of the outcome, not the hours. A price with no anchor is a number the buyer negotiates.
2. Every price in the plan names what it is anchored to: the cost of the problem per month, a salary or agency it replaces, a competitor's published price, or an itemized value stack.
3. Compute what the brief allows - gross margin, contribution margin, break-even units, CAC if ad spend is known - and label the inputs. Where an input is missing, say which one and skip the calculation instead of inventing it.
4. Pick a guarantee the business can honour at its capacity. A guarantee that would bankrupt delivery is a promise to fail.
5. Scarcity and urgency come from real capacity: onboarding slots per week, cohort seats, a deadline that exists. Never a countdown that resets.
6. Egypt mode: price in EGP, against Egyptian purchasing power, with the payment habits that actually clear - cash on delivery, Vodafone Cash, InstaPay, bank transfer, and instalments where the ticket justifies them.

Output: prices with anchors, margin math where the inputs exist, one guarantee per tier, honest scarcity.

## Phase 4 - Objections

Work in `references/objection-handling.md`.

For each objection, four fields: what they say, the belief underneath it, the reframe that moves the belief, and the words to answer with. Sort each into circumstance, other people, or self. Answer with the mechanism and the proof, never with pressure. If the honest answer is "this is not for you", write that; a plan that qualifies buyers out is worth more than one that argues with everyone.

Output: the top five to eight objections, each with a reply the owner can send today.

## Phase 5 - Sales narrative, hooks and landing page

Work in `references/hooks-and-angles.md` and `references/landing-page-copy.md`.

1. Write the pitch at three lengths: 20 seconds, two minutes, and a full sales narrative.
2. Generate hooks across the ten archetypes, then rank them. Rank on one thing: does the specific buyer recognize themselves in the first four words. An unranked list of thirty hooks is a writing exercise.
3. Mark any hook that quotes a number as verified, assumed or hypothesis, exactly like any other claim.
4. Write the landing page section by section, in the order a stranger reads it.
5. Write the DM and WhatsApp openers the owner will actually send.

Output: pitch at three lengths, ranked hooks, the page, the openers.

## Phase 6 - Attention and distribution

Work in `references/attention-and-content.md`. This runs last because attention aimed at a broken offer just spends money faster.

1. Name where the buyers already are, specifically: which platform, which format, which accounts they follow. Not "social media".
2. Pick one channel to start. One person with limited hours cannot run four.
3. Choose one repeatable format that converts: it must show the mechanism, prove it, and end in a next step. Views are not the objective.
4. Build the content-to-revenue route: what a viewer does after watching, and what they get for it.
5. Turn one core idea into the pieces each platform needs, rather than inventing a new idea per post.
6. Write the video plan in the shape the studio's pipeline consumes, and hand each film to `build/plan.py`. The video plan is the distribution layer made concrete: which film, for which platform, carrying which hook, citing which measured rules.

## The three lenses and the debate

When the brief is big enough to deserve it, run three separate passes and keep them separate: offer and economics, attention and distribution, market and verdict. Do not let a later pass rewrite an earlier one. Then write the disagreement: where the lenses contradict each other, both sides, and which lens you think is wrong. Three lenses that agree on everything mean the thinking did not happen. The verdict is a score out of ten and one of three words: business, small business, or none.

## Output

`references/output-format.md` holds the shape. In short: one answer, not a pile of analysis. 5W plus H, each with an emoji signpost, plain enough to act on today:

- 🎯 **Who** - the buyer, in one line
- 🧩 **What** - the offer and the three tiers with prices and anchors
- ❓ **Why** - why this buyer, why now, why this beats what they do instead
- 📍 **Where** - the channel and the place the attention already is
- 🗓 **When** - the 7/30/60/90 roadmap
- ⚙️ **How** - the first three moves, the hooks, the video plan

Then: the three decisions that matter most, and the questions still open. Every claim keeps its label and its URL. Egyptian businesses get EGP, local purchasing power and local payment rails throughout.

## The generator

`generate.py` turns a brief into the actual plan. It is the enforcement of every rule above: it refuses a verified claim with no URL, refuses a price with no anchor, refuses a citation that is not in the measured library, and prints at most five questions when the brief is thin.

```
python3 skills/titan-business-growth/generate.py --brief my-brief.json --slug acme
python3 skills/titan-business-growth/generate.py --brief my-brief.json --questions
python3 skills/titan-business-growth/generate.py --brief my-brief.json --check
```

It writes three things into `build/plans/`: `<slug>.marketing.md` (the plan a person reads), `<slug>.marketing.json` (the same facts, structured), and one `<film>.plan.json` per video in the brief, written by `build/plan.py` itself so the film pipeline reads it with no adapter. A brief whose video names a source video the library has not measured is refused, exactly as `build/plan.py` refuses it.

`briefs/shorts-studio.brief.json` is a worked example with real, cited numbers.

## Refusals

- No invented market size, competitor price, follower count, conversion rate or revenue projection. Ever.
- No guarantee the business cannot honour, and no scarcity that is not capacity.
- No fabricated testimonial, case study or client result.
- No hook that quotes a number with no label.
- No plan that ships a video without a measured source and the rules it obeys.
- No claim about the user's own accounts, customers or results that the user did not supply.

## Files

| file | what it holds |
| --- | --- |
| `references/offer-construction.md` | value equation, obstacle reversal, trim and stack, three tiers, offer audit, MAGIC naming, bonus stack, eight angles |
| `references/pricing-and-guarantees.md` | value-anchored pricing, anchor narratives, guarantee architecture, margins and break-even, ethical scarcity, Egypt rails |
| `references/objection-handling.md` | three root categories, the four-field map, the seven standard objections, scripts |
| `references/hooks-and-angles.md` | the ten hook archetypes with formulas, ranking, hook-to-film handoff |
| `references/landing-page-copy.md` | the twelve sections, DM and WhatsApp openers, email follow-up |
| `references/attention-and-content.md` | attention arbitrage, one idea many pieces, platform table, content-to-revenue route |
| `references/market-and-competitor-audit.md` | starving crowd, pain map, demand signals, competitor table, ten-score audit, moat vs theatre |
| `references/output-format.md` | the 5W+H answer, the label legend, the plan file shape, the video plan shape |
| `generate.py` | brief to plan, with the refusals enforced |
| `briefs/shorts-studio.brief.json` | worked example, real numbers, every one cited |

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **titan-business-growth** — Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architecture, value and pricing, objections, then sales narrative, hooks and l
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: objection/offer/proof list fills toward the decision.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: pain/identity/objection-first opening toward the decision. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
