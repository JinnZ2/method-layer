"""Mechanics tests for truth_cost_map on SYNTHETIC records.

No record here is a real person or a published source.
"""

import json
import unittest

from truth_cost_map import (
    Direction,
    Evidence,
    Field,
    Level,
    OddsOutcome,
    Penalty,
    Priority,
    Record,
    Status,
    TruthCostError,
    Weighting,
    evaluate,
    selftest,
    synthetic_record,
)

SRC = "SYNTHETIC FIXTURE -- not a source"


def obs(v):
    return Field(v, Status.OBSERVED, SRC)


def ev(eid, lo, hi, **kw):
    kw.setdefault("status", Status.OBSERVED)
    kw.setdefault("source", SRC)
    kw.setdefault("shares_bias", False)
    return Evidence(eid, kw.pop("kind", "DOCUMENT_DRIFT"), "synthetic", lo, hi, **kw)


class FieldStatus(unittest.TestCase):
    def test_absent_with_value_raises(self):
        with self.assertRaises(TruthCostError):
            Field(0, Status.ABSENT)

    def test_observed_needs_source(self):
        with self.assertRaises(TruthCostError):
            Field(1, Status.OBSERVED)

    def test_inferred_needs_thinness(self):
        with self.assertRaises(TruthCostError):
            Field(1, Status.INFERRED)
        self.assertEqual(Field(1, Status.INFERRED, thinness=3).thinness, 3)

    def test_void_is_not_zero(self):
        r = evaluate(Record("x"))
        self.assertIn("citation_load", r.void_fields)
        self.assertEqual(r.priority, Priority.UNKNOWN)


class Weights(unittest.TestCase):
    def test_unknown_penalty_widens(self):
        r = evaluate(Record("x", penalties=(Penalty("social", Field()),)))
        self.assertEqual(r.weighting, Weighting.WIDEN)

    def test_low_penalty_normal(self):
        r = evaluate(Record("x", penalties=(Penalty("social", obs(Level.LOW)),)))
        self.assertEqual(r.weighting, Weighting.NORMAL)

    def test_no_remove_weighting_exists(self):
        self.assertNotIn("REMOVE", [w.value for w in Weighting])
        self.assertTrue(evaluate(synthetic_record()).record_returned)

    def test_opposing_direction_void(self):
        r = evaluate(Record("x", direction=obs(Direction.OPPOSING)))
        self.assertIsNone(r.direction)
        self.assertTrue(any(f.startswith("F3") for f in r.flags))


class Refusals(unittest.TestCase):
    def test_priority_key_refused(self):
        with self.assertRaises(TruthCostError):
            Record.from_dict({"record_id": "x", "priority": "LATER"})

    def test_inferred_prior_refused(self):
        with self.assertRaises(TruthCostError):
            Record("x", prior_odds_low=Field(0.1, Status.INFERRED, thinness=1),
                   prior_odds_high=Field(0.1, Status.INFERRED, thinness=1))

    def test_unknown_key_refused(self):
        with self.assertRaises(TruthCostError):
            Record.from_dict({"record_id": "x", "weight": 1})

    def test_half_lr_refused(self):
        with self.assertRaises(TruthCostError):
            Evidence("e", "OTHER", "", 2.0, None, Status.OBSERVED, SRC)


class EvidenceRules(unittest.TestCase):
    def test_shared_bias_excluded_not_dropped(self):
        r = evaluate(Record("x", evidence=(ev("a", 4, 4), ev("b", 9, 9, shares_bias=True))))
        self.assertEqual(r.lr_product, (4.0, 4.0))
        self.assertIn("b", [u.eid for u in r.evidence_use])

    def test_consolidation_checked_keeps_range(self):
        r = evaluate(Record("x", evidence=(
            ev("p", 2, 3, kind="RESIDUAL_PRACTICE", consolidation_checked=True),)))
        self.assertEqual(r.lr_product, (2.0, 3.0))

    def test_consolidation_unchecked_includes_one(self):
        r = evaluate(Record("x", evidence=(ev("p", 2, 3, kind="RESIDUAL_PRACTICE"),)))
        self.assertEqual(r.lr_product, (1.0, 3.0))

    def test_same_basis_not_multiplied(self):
        r = evaluate(Record("x", evidence=(ev("a", 3, 5), ev("b", 4, 4, basis="a"))))
        self.assertEqual(r.lr_product, (4.0, 5.0))


class Odds(unittest.TestCase):
    def rec(self, lo, hi, t):
        return Record("x", prior_odds_low=obs(lo), prior_odds_high=obs(hi),
                      comfort_threshold=t, evidence=(ev("a", 10, 10),))

    def test_above(self):
        self.assertEqual(evaluate(self.rec(1, 1, 0.8)).odds_outcome, OddsOutcome.ABOVE_THRESHOLD)

    def test_below(self):
        self.assertEqual(evaluate(self.rec(0.01, 0.01, 0.8)).odds_outcome,
                         OddsOutcome.BELOW_THRESHOLD)

    def test_straddles(self):
        self.assertEqual(evaluate(self.rec(0.1, 1, 0.8)).odds_outcome, OddsOutcome.STRADDLES)

    def test_no_threshold(self):
        self.assertEqual(evaluate(self.rec(1, 1, None)).odds_outcome, OddsOutcome.NO_THRESHOLD)

    def test_no_evidence(self):
        self.assertEqual(evaluate(Record("x")).odds_outcome, OddsOutcome.NO_EVIDENCE)


class RoundTrip(unittest.TestCase):
    def test_fixture_roundtrip(self):
        rec = synthetic_record()
        back = Record.from_dict(json.loads(json.dumps(rec.to_dict())))
        self.assertEqual(evaluate(back).to_dict(), evaluate(rec).to_dict())

    def test_selftest_green(self):
        import io
        from contextlib import redirect_stdout
        with redirect_stdout(io.StringIO()):
            self.assertEqual(selftest(), 0)


if __name__ == "__main__":
    unittest.main()
