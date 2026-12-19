# How the engine keeps itself honest

Three mechanisms, in the order they act.

## 1. One door for prose

`Context.say()` is the only function that turns a fact into a sentence with a label. It refuses a `VERIFIED` claim with no source at the moment the claim is built, not later. Every document in `engine/render.py` writes through it.

## 2. One door for numbers

A number reaches the page only through `Ledger.fmt()`. Adding an entry requires a value, a formula, and a label. A `HYPOTHESIS` is arithmetic on inputs that are themselves in the ledger, so the formula can always be printed next to the number.

That is why the offer tiers carry their anchors as sentences: "three units at full price, the buyer saves EGP 90 in delivery" is a computation, not a claim about the market.

## 3. A gate that reads the files, not the objects

`engine/gate.py` takes the finished directory and checks it cold:

- every number in the prose is in `ledger.json`, or appears inside a `VERIFIED` line in `EVIDENCE.md`;
- every `VERIFIED` line carries a link;
- no banned phrase from the brief appears anywhere;
- required disclosures appear in the campaign;
- three tiers exist, each with a price and an anchor;
- thirty hooks exist, each with an archetype and a status.

A number that is not in the register is a number somebody made up. The gate does not care that the model was confident.

## What the labels mean in practice

- `VERIFIED` is a claim read from a source, with the URL and the date. In this repo that means the Egypt pack, or a link the brief supplied.
- `ASSUMED` is the owner's own statement or a planning constant. It says what would replace it: one number from the owner, one week of measurement.
- `HYPOTHESIS` is arithmetic, or a strategic bet. The formula is printed next to it, and the bet says what would prove it.

## Where the gate is weak, on purpose

It checks that numbers are traceable, not that they are right. A wrong input in the brief produces a plan that is internally consistent and externally wrong. That is the brief's problem to fix, and `QUESTIONS.md` names the inputs that would change the most.

It also cannot tell whether a hook is good. It can only tell whether the hook used a number it was not allowed to use.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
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
