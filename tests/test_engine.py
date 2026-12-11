"""The gate's own tests: prove it fails when it should, not only that it passes."""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from engine import constants, gate, hooks, intake, offer, render  # noqa: E402
from engine.cli import _register_brief_literals  # noqa: E402
from engine.model import ASSUMED, VERIFIED, Brief, Context  # noqa: E402

BRIEF = ROOT / "examples" / "mepapple.brief.json"


def build(tmp: Path, brief_path: Path = BRIEF):
    brief = Brief.load(brief_path)
    ctx = Context(brief)
    constants.seed(ctx)
    _register_brief_literals(ctx)
    intake.apply_defaults(ctx)
    intake.ask(ctx)
    render.write_all(ctx, tmp, str(brief_path))
    return ctx


class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.ctx = build(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_a_clean_run_passes(self):
        self.assertEqual(gate.check(self.tmp), [])

    def test_an_invented_number_fails(self):
        p = self.tmp / "PLAN.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nRevenue will reach 45,000 EGP in month three.\n",
                     encoding="utf-8")
        problems = gate.check(self.tmp)
        self.assertTrue(any("45,000" in x for x in problems), problems)

    def test_a_verified_claim_without_a_link_fails(self):
        p = self.tmp / "PLAN.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nThe market is ready **[VERIFIED]**.\n", encoding="utf-8")
        problems = gate.check(self.tmp)
        self.assertTrue(any("VERIFIED with no link" in x for x in problems), problems)

    def test_a_banned_claim_word_fails(self):
        p = self.tmp / "HOOKS.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nThis treats the cause.\n", encoding="utf-8")
        problems = gate.check(self.tmp)
        self.assertTrue(any("banned claim word" in x for x in problems), problems)

    def test_a_missing_document_fails(self):
        (self.tmp / "OFFERS.md").unlink()
        problems = gate.check(self.tmp)
        self.assertTrue(any("missing document" in x for x in problems), problems)


class ShapeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.ctx = build(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_three_tiers_each_with_a_price_and_an_anchor(self):
        tiers = offer.build(self.ctx)
        self.assertEqual(len(tiers), 3)
        for t in tiers:
            self.assertGreater(self.ctx.ledger.value(t.price_key), 0)
            self.assertTrue(t.anchor.strip())

    def test_thirty_hooks_and_blocked_ones_name_what_they_need(self):
        hs = hooks.generate(self.ctx)
        self.assertEqual(len(hs), 30)
        blocked = [h for h in hs if h.status.startswith("blocked")]
        for h in blocked:
            self.assertNotIn("needs \n", h.status)
            self.assertGreater(len(h.status), len("blocked: needs "))

    def test_intake_asks_at_most_five(self):
        brief = Brief.load(BRIEF)
        ctx = Context(brief)
        asked = intake.ask(ctx)
        self.assertLessEqual(len(asked), intake.MAX_QUESTIONS)

    def test_a_verified_claim_cannot_be_built_without_a_source(self):
        with self.assertRaises(ValueError):
            self.ctx.say("a fact", label=VERIFIED)

    def test_plan_json_is_parseable_and_carries_the_tiers(self):
        data = json.loads((self.tmp / "plan.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["tiers"]), 3)
        self.assertIn("roadmap", data)


class HonestyTests(unittest.TestCase):
    def test_missing_unit_cost_yields_scenarios_not_a_margin(self):
        brief = Brief.load(BRIEF)
        brief.data["economics"].pop("unit_cost", None)
        brief.sources.pop("economics.unit_cost", None)
        ctx = Context(brief)
        constants.seed(ctx)
        _register_brief_literals(ctx)
        tmp = Path(tempfile.mkdtemp())
        try:
            render.write_all(ctx, tmp, str(BRIEF))
            self.assertFalse(ctx.ledger.has("margin_unit"))
            plan = (tmp / "PLAN.md").read_text(encoding="utf-8")
            self.assertIn("Margin is not computable yet", plan)
            self.assertIn("scenarios", plan.lower())
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
