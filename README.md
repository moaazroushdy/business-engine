# business-engine

**A brief goes in. A plan, a campaign and an offer set come out — and a gate refuses the output if a single number cannot be accounted for.**

This is not a prompt. It is a small Python engine (standard library only) that turns a business brief into eight documents you can act on, then checks its own work.

```
brief.json  ->  PLAN.md  OFFERS.md  CAMPAIGN.md  HOOKS.md  PITCH.md  LANDING.md  EVIDENCE.md  QUESTIONS.md
                + plan.json + ledger.json
```

## Why it exists

Most AI marketing output fails in one of two ways: it is generic, or it invents a number. This engine is built against both. It refuses to print a figure that is not in the brief or computed from it, labels every statement `VERIFIED`, `ASSUMED` or `HYPOTHESIS`, and then a separate gate re-reads the finished files and fails the build if any number on the page cannot be traced to the register that produced it.

A plan with an honest hole is usable. A plan with a filled-in guess is a trap the owner repeats to a customer.

## Quickstart

```bash
python3 -m engine run examples/mepapple.brief.json --out out/mepapple
python3 -m engine check out/mepapple          # the gate, on the files, after they are written
python3 -m engine questions examples/mepapple.brief.json   # what the brief did not answer
```

No dependencies. Python 3.10 or newer.

Run it interactively and it asks at most five questions, only the ones the brief left open:

```bash
python3 -m engine run my-brief.json --out out/mine --interactive
```

## What comes out

The plan is in the 5W + H shape, each block with an emoji signpost, written for a person who has never read a strategy book:

| mark | block | what is in it |
| --- | --- | --- |
| 🎯 | Who | the buyer in one sentence, and what they buy instead today |
| 🧩 | What | the product or service, the mechanism, the three tiers |
| ❓ | Why | demand evidence with links, or an honest statement that there is none |
| 📍 | Where | the channels, how discovery works on each, and which one to start with |
| 💰 | How much | margin, break-even, the order count the target needs, the capacity ceiling |
| 🗓 | When | the 7/30/60/90 roadmap, each phase with a gate |
| ⚙️ | How | the first three moves, the content cadence, the payment routes |

Then three decisions, the open questions, and the source list.

The other files go deeper on one thing each: the three offers with their anchors (`OFFERS.md`), the platform calendar (`CAMPAIGN.md`), thirty ranked hooks in English and Egyptian Arabic (`HOOKS.md`), the pitch at three lengths (`PITCH.md`), the landing page section by section (`LANDING.md`), every claim with its label and link (`EVIDENCE.md`), and what the brief still owes (`QUESTIONS.md`).

`plan.json` carries the same facts structured, so another tool can read the plan without parsing prose. `ledger.json` is the register of every number the run was allowed to use, with its formula.

## The four rules the code enforces

1. **Every claim carries one label.** `VERIFIED` needs a link. `ASSUMED` says what would replace it. `HYPOTHESIS` shows the arithmetic. The renderer has no other way to emit a sentence: prose goes through `Context.say()`.
2. **Every number comes from the ledger.** A number enters the output only through `Ledger.fmt()`, with its formula and its label. The gate then re-reads the files and fails any number that is not in `ledger.json`.
3. **Refusals are structural.** No invented market size, competitor price, follower count, conversion rate or revenue projection. If the brief does not carry it, the output says `missing` and names what would settle it. A competitor price appears only with a URL, and only if the brief supplied one.
4. **Banned claim words are checked.** A brief can list words its campaign must never use (a health claim, a guarantee, a regulatory phrase). The gate fails the build if one appears in any generated hook or post.

The gate also checks that three tiers exist with a price and an anchor each, that at least thirty hooks exist, that every `VERIFIED` line carries a link, and that required disclosures appear in the campaign.

```
$ python3 -m engine check out/mepapple
GATE PASS - labels, links, numbers, disclosures, tiers and hooks all check out
```

Break a rule and it says where:

```
$ python3 -m engine check out/broken
GATE FAIL - 2 problem(s)
  - PLAN.md:44: number 12,000 is not in the register
  - OFFERS.md:23: VERIFIED with no link
```

## What it does not do

- **It does not research.** It has no web access. Verified claims come from the brief and from the Egypt pack that ships with it. If you want a competitor price in the plan, put the competitor's URL in the brief; the engine will not go and find one.
- **It does not know your market.** The avatar, the pain and the alternatives are only as good as what the brief says. A thin brief produces a thin plan with visible holes, which is the point.
- **It does not promise results.** There is no revenue projection anywhere, because the inputs for one do not exist. Where content cannot promise an order count, `CAMPAIGN.md` says which of the four factors are unknown.
- **Platform notes are planning defaults, not platform documentation.** Confirm formats and limits in each platform's own docs.
- **The Egypt pack is small and dated.** Six sourced facts, each with a link and a publication date. It is a starting point, not a market study.

## Egypt mode

When the brief says the business is Egyptian, the plan switches to EGP, quotes the payment routes that actually clear (cash on delivery, InstaPay, mobile wallets, card, instalments), and puts the regulatory line in front of the campaign: a food product must be registered with the National Food Safety Authority, the registration number must be stated throughout the ad, and the ad must match the product's label. That last one decides the words in every hook for a supplement.

Each of those claims carries its URL and date in `engine/markets/egypt.json`.

## Where the thinking comes from

The frameworks are Alex Hormozi's (offers, value, pricing, objections) and Gary Vaynerchuk's (attention, content, distribution), applied as public doctrine. Neither is quoted as an authority, and neither's private data is claimed. The doctrine layer is the `titan-business-growth` skill, lifted whole into `skill/` — it was written for this user's video studio and is reproduced here as the seed.

Five open repos were read before this was designed; `CREDITS.md` says what each one contributed and under which licence.

## Layout

```
skill/              the doctrine: SKILL.md and eight references (offers, pricing, objections,
                    hooks, landing page, attention, market audit, output format)
engine/
  model.py          labels, the numbers ledger, the brief, the run context
  intake.py         at most five questions, only what the brief did not answer
  economics.py      margin, break-even, capacity, the refund ceiling
  offer.py          three tiers, each price anchored to a named number, value scores from rules
  objections.py     the eight things a buyer says before no
  hooks.py          thirty hooks across ten archetypes, ranked, with Egyptian Arabic lines
  campaign.py       per-platform calendar and the 7/30/60/90 roadmap
  pitch.py          the pitch at three lengths
  landing.py        the twelve landing-page sections
  render.py         writes the documents; the only path from facts to prose
  gate.py           re-reads the files and fails what it cannot account for
  markets/egypt.json  six sourced facts, with links and dates
  platforms.json    planning defaults per platform
examples/           a real brief, and the output it produced
tests/              the gate's own tests
```

## Licence

MIT. See `LICENSE` and `CREDITS.md`.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** business
- **Stage map:** audience/pain → offer → pricing/unit economics → channel/message → sales process → final business case
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.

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

## Abdo Builds Things skills in this pipeline (owner order 2026-12-19)

Extracted by studying the Abdo Builds Things channel; canonical source: https://github.com/moaazroushdy/abdo-builds-things-skills (money figures there are the creator's claims pre-expenses, never profit promises). Invoke each skill at its pipeline stage, not as parked files:

- `skills/abdo-builds-things/ai-ad-sample-outreach/SKILL.md` — offer/outreach stage: 10s sample for a chosen brand before pitching a full paid ad.
- `skills/abdo-builds-things/revision-pricing-credits/SKILL.md` — quote stage before production, and at every client change request (price what a revision regenerates).
- `skills/abdo-builds-things/guides-lead-magnet/SKILL.md` — publish/distribution stage: every video/experiment becomes a tools page + calculator that captures leads.
- `skills/abdo-builds-things/content-money-math/SKILL.md` — Stage 0 greenlight: RPM/break-even after subscription+time before producing content.
- `skills/abdo-builds-things/build-for-one-real-person/SKILL.md` — discovery/MVP scope: one real person, scattered-data pain, silent test before scaling.
- `skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md` — pre-delivery gate: contact sheet, reference comparison, invented-items file before owner sees output.

Hard gates stay: approved start/proof frame before render, agent QC before delivery, break-even math before production spend, no invented numbers.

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
