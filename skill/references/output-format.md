# Output format

One answer. Not a pile of analysis, not fourteen documents. The owner should be able to read it once and act today.

## The 5W + H answer

Six blocks, each with an emoji signpost. The emoji is a wayfinding mark, not decoration: the reader learns the six marks in the first ten seconds and then knows where they are.

| mark | block | what goes in it |
| --- | --- | --- |
| 🎯 | **Who** | the buyer as a person: their job, their week, the sentence they say when it hurts |
| 🧩 | **What** | the offer, three tiers, prices with their anchors, guarantee |
| ❓ | **Why** | why this buyer, why now, why this beats what they do instead |
| 📍 | **Where** | the one channel, the accounts they follow, the place the conversation happens |
| 🗓 | **When** | the 7/30/60/90 roadmap, one line per action |
| ⚙️ | **How** | the first three moves, the ranked hooks, the video plan |

Then, after the six:

- **🧠 The three decisions** - the three choices that change the most, each with the option recommended
- **🚧 What is still open** - the questions that would sharpen the plan, at most five, each with a suggested answer
- **🔍 Sources** - every verified claim with its URL and read date, in one list

If the work ran as three lenses with a debate, the debate goes between 🧩 and ❓: where the lenses disagree, both sides, and which one is wrong. A debate with no disagreement is a section to delete.

## The label legend

Every factual claim carries one of three labels. Print the legend at the top of any plan that has more than a handful of claims, so the reader knows the convention before meeting it.

```
[verified]   read from a source; the URL and the read date are on the line
[assumed]    a working number the owner gave, or a default standing in for one
[hypothesis] a strategic bet; the plan says what would prove it
```

Examples:

```
[verified]  blast-media.net lists a reel at 200-800 EGP per video (read 2026-12-11,
            https://blast-media.net/ar/blog/video-editing-prices-egypt/)
[assumed]   delivery cost of 900 EGP per film, from the owner's own time estimate
[hypothesis] a mechanism-led hook will beat a price-led hook on DM starts; check after 9 films
```

A number with no label is a defect the owner will eventually repeat to a customer.

## The plan files

The generator writes three files into `build/plans/`.

### `<slug>.marketing.md`

The plan a person reads. Order: the 5W+H blocks, the three decisions, the open questions, the sources list, then appendices (the full objection table, the full hook list, the per-platform content plan, the video plan table, the roadmap).

### `<slug>.marketing.json`

The same facts, structured, so a later step or another agent can read them without parsing prose.

```json
{
  "slug": "acme",
  "generated_at": "2026-12-11 18:02:11",
  "business": {"name": "...", "country": "EG", "currency": "EGP", "stage": "A"},
  "buyer": {"who": "...", "problem": "..."},
  "bottleneck": "...",
  "offers": [{"tier": "entry", "name": "...", "price": 2000, "currency": "EGP",
              "anchored_to": "...", "guarantee": "...", "deliverables": ["..."]}],
  "objections": [{"said": "...", "root": "self", "belief": "...", "response": "..."}],
  "hooks": [{"rank": 1, "text": "...", "archetype": "call-out", "label": "hypothesis"}],
  "platforms": [{"name": "tiktok", "format": "...", "cadence": "3/week", "route": "..."}],
  "roadmap": {"d7": ["..."], "d30": ["..."], "d60": ["..."], "d90": ["..."]},
  "videos": [{"film": "acme-v1", "plan_file": "build/plans/acme-v1.plan.json",
              "source_video": "8TRNiaYDchM", "source_views": "40M views",
              "cite": ["story-and-hook/L1", "edit-and-rhythm/L1"]}],
  "evidence": [{"claim": "...", "label": "verified", "source": "https://..."}],
  "questions": ["..."],
  "missing": ["ad spend", "competitor price"]
}
```

### `<film>.plan.json`

Written by `build/plan.py`, not by this skill. The film pipeline reads it, `gate.py` checks it, and it carries the library hash so a film cannot pass on a stale plan. The marketing plan only references it.

## The video plan table

One row per film, readable without opening the JSON:

| film | platform | angle | hook | source (measured) | cites | next step |
| --- | --- | --- | --- | --- | --- | --- |
| acme-v1 | tiktok | mechanism | "3 خطوات..." | 8TRNiaYDchM, 40M views | story-and-hook/L1, edit-and-rhythm/L1 | DM for the template |

The source column is the honesty check: a row with no measured source is a row that cannot be filmed.

## Length and register

- The whole answer fits on one screen of scrolling per block. Detail goes in appendices.
- Plain words: "fix" not "resolve", "use" not "utilise".
- No framework names in the deliverable unless the owner used them first. "Value equation" is for the working notes; "why this is worth the price" is for the owner.
- Egyptian businesses get EGP, local payment rails and local competitors throughout, and Arabic where the owner writes Arabic, in the owner's register.
- No motivational lines. The plan is a work order.

## The three decisions

Not a summary of the plan. Three choices, each with a fork:

```
1. Which tier is the offer. Recommend the core tier at 8,500 EGP/month, because the entry
   tier trains buyers to expect piecework and the premium tier exceeds current capacity.
2. Which channel for 90 days. Recommend Instagram Reels plus WhatsApp, because the buyers
   already DM the owner there and no new account has to be warmed.
3. Whether to raise the price before or after proof. Recommend after three documented cases,
   with the founding-client price written as a deadline that exists.
```

## Checklist before the plan is delivered

- [ ] six blocks, in order, each with its emoji
- [ ] every claim labelled, every verified claim with a URL and read date
- [ ] three tiers, each with an anchor
- [ ] objections with four fields each
- [ ] hooks ranked, numbers labelled
- [ ] one channel, one format, one route
- [ ] roadmap in 7/30/60/90, each action one line with a success measure
- [ ] a video plan whose every row names a measured source
- [ ] at most five open questions, each with a suggested answer
- [ ] nothing invented: no market size, no competitor price without a URL, no projection without inputs

