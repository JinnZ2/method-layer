"""Tests for rendering_audit.py. All fixtures are CONSTRUCTED: invented language labels and
features. No real language is described anywhere in this file."""
import ast
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import rendering_audit as R  # noqa: E402

F = R.Finding


def base(**kw):
    d = dict(source_lang="LANG-X", source_text="u", rendering="e")
    d.update(kw)
    return R.Input(**d)


def findings(inp):
    return [(i.finding, i.subject) for i in R.audit(inp).items]


class Features(unittest.TestCase):
    def test_kept_changed_dropped_added(self):
        inp = base(source_features=(R.SourceFeature("a", "1", token="t1"),
                                    R.SourceFeature("b", "2", token="t2"),
                                    R.SourceFeature("c", "3")),
                   rendering_features=(R.RenderingFeature("a", "one", token="t1"),
                                       R.RenderingFeature("b", "nine", token="t9"),
                                       R.RenderingFeature("c", None), R.RenderingFeature("d", "4")),
                   source_features_complete=True)
        got = findings(inp)
        self.assertIn((F.KEPT, "a"), got)
        self.assertIn((F.CHANGED, "b"), got)
        self.assertIn((F.DROPPED, "c"), got)
        self.assertIn((F.ADDED, "d"), got)

    def test_undeclared_is_not_dropped(self):
        got = findings(base(source_features=(R.SourceFeature("a", "1"),)))
        self.assertIn((F.UNDECLARED, "a"), got)
        self.assertNotIn((F.DROPPED, "a"), got)

    def test_rendering_none_without_source_is_not_added(self):
        got = findings(base(rendering_features=(R.RenderingFeature("z", None),)))
        self.assertEqual(got, [])

    def test_duplicate_feature_rejected(self):
        with self.assertRaises(ValueError):
            base(source_features=(R.SourceFeature("a", "1"), R.SourceFeature("a", "2")))


    def test_prose_is_never_compared(self):
        """Kimi K3 W-1: same value phrased twice must not read CHANGED; different values phrased
        alike must not read KEPT. Without tokens both are UNCOMPARED."""
        same_value = base(source_features=(R.SourceFeature("a", "deficit-first: the head is 不闭合"),),
                          rendering_features=(R.RenderingFeature("a", "deficit-first: 'non-closure'"),))
        same_string = base(source_features=(R.SourceFeature("a", "x"),),
                           rendering_features=(R.RenderingFeature("a", "x"),))
        for inp in (same_value, same_string):
            got = findings(inp)
            self.assertIn((F.UNCOMPARED, "a"), got)
            self.assertNotIn((F.CHANGED, "a"), got)
            self.assertNotIn((F.KEPT, "a"), got)

    def test_added_needs_source_declared_complete(self):
        """Kimi K3 G-T7: a rendering feature with no source entry is ADDED only if the source side
        was declared complete; otherwise NOT_CHECKED_IN_SOURCE."""
        rf = (R.RenderingFeature("d", "4"),)
        self.assertIn((F.NOT_CHECKED_IN_SOURCE, "d"), findings(base(rendering_features=rf)))
        self.assertIn((F.ADDED, "d"),
                      findings(base(rendering_features=rf, source_features_complete=True)))

    def test_token_without_value_rejected(self):
        with self.assertRaises(ValueError):
            R.RenderingFeature("a", None, token="t")


class Counts(unittest.TestCase):
    def test_many_to_one_and_one_to_many(self):
        got = findings(base(source_terms_to_this_english=2, english_terms_for_this_source=3))
        self.assertIn((F.MANY_TO_ONE, "counts"), got)
        self.assertIn((F.ONE_TO_MANY, "counts"), got)

    def test_one_is_not_a_finding_and_none_is_void(self):
        self.assertEqual(findings(base(source_terms_to_this_english=1)), [])
        a = R.audit(base())
        self.assertIn("source_terms_to_this_english", a.void_slots)

    def test_bad_count_rejected(self):
        for bad in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                base(source_terms_to_this_english=bad)


class Chain(unittest.TestCase):
    def test_direct_chain_no_relay_no_break(self):
        got = findings(base(chain=(R.Link("LANG-X", "en", "r", R.AgentKind.HUMAN),)))
        self.assertNotIn((F.CHAIN_BROKEN, "chain"), got)
        self.assertNotIn((F.RELAYED_VIA, "chain"), got)

    def test_relay_named(self):
        a = R.audit(base(chain=(R.Link("LANG-X", "LANG-Y", "r1", R.AgentKind.PUBLISHED),
                                R.Link("LANG-Y", "LANG-Z", "r2", R.AgentKind.PUBLISHED),
                                R.Link("LANG-Z", "en", "r3", R.AgentKind.MODEL))))
        relay = [i for i in a.items if i.finding == F.RELAYED_VIA]
        self.assertEqual(relay[0].detail, "LANG-Y, LANG-Z")

    def test_broken_chain_cases(self):
        cases = [(R.Link("LANG-Q", "en", "r", R.AgentKind.HUMAN),),
                 (R.Link("LANG-X", "LANG-Y", "r", R.AgentKind.HUMAN),),
                 (R.Link("LANG-X", "LANG-Y", "r", R.AgentKind.HUMAN),
                  R.Link("LANG-Z", "en", "r", R.AgentKind.HUMAN))]
        for c in cases:
            self.assertIn((F.CHAIN_BROKEN, "chain"), findings(base(chain=c)))

    def test_unknown_agent_flagged_per_link(self):
        got = findings(base(chain=(R.Link("LANG-X", "en"),)))
        self.assertIn((F.AGENT_UNKNOWN, "link[0]"), got)


class Witness(unittest.TestCase):
    def test_single_renderer(self):
        got = findings(base(chain=(R.Link("LANG-X", "en", "r", R.AgentKind.HUMAN),),
                            alternatives=(R.Alternative("e2", "r"),)))
        self.assertIn((F.SINGLE_RENDERER, "witness"), got)

    def test_two_renderers_not_single(self):
        got = findings(base(chain=(R.Link("LANG-X", "en", "r1", R.AgentKind.HUMAN),),
                            alternatives=(R.Alternative("e2", "r2"),)))
        self.assertNotIn((F.SINGLE_RENDERER, "witness"), got)
        self.assertIn((F.WITNESS_BY_NAME, "witness"), got)

    def test_aliases_with_one_id_are_one_renderer(self):
        """Kimi K3 W-2: three spellings of one agent counted as three witnesses."""
        got = findings(base(
            chain=(R.Link("LANG-X", "en", "Kimi K3", R.AgentKind.MODEL, agent_id="kimi-k3"),),
            alternatives=(R.Alternative("e2", "Kimi K3 (literal, 2026-12-03)", "kimi-k3"),
                          R.Alternative("e3", "Kimi K3 (2026-12-03)", "kimi-k3"))))
        self.assertIn((F.SINGLE_RENDERER, "witness"), got)
        self.assertNotIn((F.WITNESS_BY_NAME, "witness"), got)

    def test_origins_stay_one_however_many_renderings(self):
        alts = tuple(R.Alternative(f"e{k}", f"r{k}") for k in range(10))
        self.assertEqual(R.audit(base(alternatives=alts)).independent_origins, 1)


class Declarer(unittest.TestCase):
    def test_single_declarer_fires_only_with_features(self):
        got = findings(base(declared_by="reader-1", source_features=(R.SourceFeature("a", "1"),)))
        self.assertIn((F.SINGLE_DECLARER, "declarer"), got)
        self.assertNotIn((F.SINGLE_DECLARER, "declarer"), findings(base(declared_by="reader-1")))

    def test_mapping_by_another_is_a_link(self):
        got = findings(base(declared_by="reader-1", schema_mapped_by="mapper-2"))
        self.assertIn((F.MAPPED_BY_OTHER, "mapping"), got)
        self.assertNotIn((F.MAPPED_BY_OTHER, "mapping"),
                         findings(base(declared_by="r", schema_mapped_by="r")))

    def test_rendering_feature_status_void_until_given(self):
        a = R.audit(base(rendering_features=(R.RenderingFeature("a", "1"),)))
        self.assertIn("rendering_features[0].status", a.void_slots)
        b = R.audit(base(rendering_features=(R.RenderingFeature("a", "1", "e", R.Status.PROPOSED),)))
        self.assertNotIn("rendering_features[0].status", b.void_slots)


class Contract(unittest.TestCase):
    def test_round_trip(self):
        f = R.fixture()
        self.assertEqual(R.Input.from_dict(json.loads(json.dumps(f.to_dict()))), f)

    def test_unknown_key_rejected(self):
        d = R.fixture().to_dict()
        d["verdict"] = "x"
        with self.assertRaises(ValueError):
            R.Input.from_dict(d)

    def test_text_fields_reach_no_finding(self):
        """Findings depend on declarations only, never on the strings of the unit or rendering."""
        f = R.fixture()
        want = [i.to_dict() for i in R.audit(f).items]
        for s in ("x", "y", "z"):
            d = f.to_dict()
            d["source_text"], d["rendering"] = s, s + s
            got = [i.to_dict() for i in R.audit(R.Input.from_dict(d)).items]
            strip = lambda xs: [{k: v for k, v in x.items() if k != "detail"} for x in xs]
            self.assertEqual(strip(got), strip(want))

    def test_not_interpretable_passes_through_untouched(self):
        a = R.audit(base(not_interpretable="caller says: not interpretable atm"))
        self.assertEqual(a.to_dict()["not_interpretable"], "caller says: not interpretable atm")
        self.assertIsNone(R.audit(base()).to_dict()["not_interpretable"])

    def test_alternatives_kept_in_order_unranked(self):
        alts = (R.Alternative("b", "r1"), R.Alternative("a", "r2"))
        d = R.audit(base(alternatives=alts)).to_dict()
        self.assertEqual([x["rendering"] for x in d["input"]["alternatives"]], ["b", "a"])

    def test_module_produces_no_translation_vocabulary(self):
        """AST guard: no function or name that would emit a rendering ('translate', 'best', ...)."""
        tree = ast.parse(open(os.path.join(ROOT, "rendering_audit.py"), encoding="utf-8").read())
        banned = {"translate", "best", "correct", "recommend", "preferred", "choose", "rank"}
        names = {n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        names |= {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        self.assertEqual(names & banned, set())

    def test_guard_fires_on_planted_name(self):
        planted = "def translate(x):\n    return x\n"
        tree = ast.parse(planted)
        names = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
        self.assertIn("translate", names)

    def test_selftest_and_cli(self):
        self.assertEqual(R.selftest()[1], 0)
        out = subprocess.run([sys.executable, os.path.join(ROOT, "rendering_audit.py"), "selftest"],
                             capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)


class P2Repairs(unittest.TestCase):
    """v1.3: defects found by Perplexity WO-P2 (P2_INSTRUMENT_FINDINGS, IF-04..IF-08) on v1.2."""

    def test_per_feature_coverage_split(self):
        """IF-04: one feature examined-absent, another never examined, in one record."""
        inp = base(source_features=(R.SourceFeature("p", coverage=R.Coverage.ABSENT),
                                    R.SourceFeature("q", coverage=R.Coverage.NOT_EXAMINED)),
                   rendering_features=(R.RenderingFeature("p", "1"), R.RenderingFeature("q", "2")))
        got = findings(inp)
        self.assertIn((F.ADDED, "p"), got)
        self.assertIn((F.NOT_CHECKED_IN_SOURCE, "q"), got)
        self.assertIn("source_features[1].coverage=not_examined", R.audit(inp).void_slots)

    def test_coverage_absent_and_rendering_none_is_silent(self):
        inp = base(source_features=(R.SourceFeature("p", coverage="absent"),),
                   rendering_features=(R.RenderingFeature("p", None),))
        self.assertEqual(findings(inp), [])

    def test_coverage_value_rules(self):
        with self.assertRaises(ValueError):
            R.SourceFeature("p")  # present needs a value
        with self.assertRaises(ValueError):
            R.SourceFeature("p", coverage="absent", token="t")
        with self.assertRaises(ValueError):
            R.SourceFeature("p", "v", coverage="maybe")

    def test_void_is_a_status(self):
        """IF-06: VOID was rejected."""
        self.assertEqual(R.SourceFeature("a", "1", status="VOID").status, R.Status.VOID)

    def test_items_carry_input_classes(self):
        """IF-06: a DROPPED on PROPOSED and one on OBSERVED were indistinguishable in the output."""
        def dropped(st):
            a = R.audit(base(source_features=(R.SourceFeature("a", "1", status=st),),
                             rendering_features=(R.RenderingFeature("a", None, status="DERIVED"),)))
            return a.items[0].to_dict()
        self.assertEqual(dropped("PROPOSED")["source_status"], "PROPOSED")
        self.assertEqual(dropped("OBSERVED")["source_status"], "OBSERVED")
        self.assertEqual(dropped("OBSERVED")["rendering_status"], "DERIVED")

    def test_nothing_compared_is_not_divergent_zero_alone(self):
        """IF-08 G2: 'divergent: 0' printed both for all-kept and for nothing-compared."""
        a = R.audit(base(source_features=(R.SourceFeature("a", "1"),),
                         rendering_features=(R.RenderingFeature("a", "x"),)))
        d = a.to_dict()
        self.assertEqual((d["divergent_count"], d["compared_count"], d["not_compared_count"]),
                         (0, 0, 1))
        self.assertIn("nothing was compared", R.render(a))
        k = R.audit(base(source_features=(R.SourceFeature("a", "1", token="t"),),
                         rendering_features=(R.RenderingFeature("a", "x", token="t"),)))
        self.assertEqual(k.to_dict()["compared_count"], 1)
        self.assertNotIn("nothing was compared", R.render(k))

    def test_target_language_parameter(self):
        """IF-08 G3: target fixed to English; en -> zh and zh -> zh could not be recorded."""
        en_zh = dict(source_lang="en", source_text="u", rendering="e",
                     chain=(R.Link("en", "zh", "r", R.AgentKind.HUMAN),))
        self.assertIn((F.CHAIN_BROKEN, "chain"), findings(R.Input(**en_zh)))
        self.assertNotIn((F.CHAIN_BROKEN, "chain"), findings(R.Input(**en_zh, target_lang="zh")))
        zh_zh = R.Input("zh", "u", "e", target_lang="zh",
                        chain=(R.Link("zh", "zh", "r", R.AgentKind.HUMAN),))
        got = findings(zh_zh)
        self.assertNotIn((F.CHAIN_BROKEN, "chain"), got)
        self.assertNotIn((F.RELAYED_VIA, "chain"), got)
        self.assertTrue(R.render(R.audit(zh_zh)).startswith("source [zh] 'u' -> zh"))

    def test_schema_string_checked(self):
        """IF-08 G6: '9.9' was accepted."""
        d = R.fixture().to_dict()
        for bad in ("9.9", "1", "", "1.3"):
            with self.assertRaises(ValueError):
                R.Input.from_dict({**d, "schema": bad})
        self.assertEqual(R.Input.from_dict({**d, "schema": "1.0"}).schema_declared, "1.0")
        d.pop("schema")
        self.assertIn("schema", R.audit(R.Input.from_dict(d)).void_slots)

    def test_rendering_evidence_void_until_given(self):
        """IF-05 / E06: rendering evidence was not listed as void."""
        a = R.audit(base(rendering_features=(R.RenderingFeature("a", "1", status="PROPOSED"),)))
        self.assertIn("rendering_features[0].evidence", a.void_slots)

    def test_stored_case_files_still_load(self):
        cases = os.path.join(ROOT, "rendering_audit_cases")
        for name in ("K3_records.json", "K3_records_normalized.json",
                     "indus_hindi_2026-12-02.json", "relay_iu_oj_2026-12-02.json"):
            data = json.load(open(os.path.join(cases, name), encoding="utf-8"))
            for d in (data if isinstance(data, list) else [data]):
                R.audit(R.Input.from_dict(d))


class LinkOperation(unittest.TestCase):
    """v1.4: what each hop did (Kimi K3 G-T6)."""

    def test_operation_defaults_unknown_and_is_void(self):
        a = R.audit(base(chain=(R.Link("LANG-X", "en", "r", R.AgentKind.HUMAN),)))
        self.assertIn("chain[0].operation", a.void_slots)
        b = R.audit(base(chain=(R.Link("LANG-X", "en", "r", R.AgentKind.HUMAN, operation="calque"),)))
        self.assertNotIn("chain[0].operation", b.void_slots)

    def test_substitution_and_omission_are_divergent(self):
        inp = base(chain=(R.Link("LANG-X", "LANG-Y", operation="convention_substitution"),
                          R.Link("LANG-Y", "en", operation="omission")))
        a = R.audit(inp)
        got = [(i.finding, i.subject) for i in a.items]
        self.assertIn((F.SUBSTITUTED_AT_HOP, "link[0]"), got)
        self.assertIn((F.OMITTED_AT_HOP, "link[1]"), got)
        self.assertEqual(len([i for i in a.divergent if i.subject.startswith("link")]), 2)

    def test_other_operations_raise_no_finding(self):
        for op in ("translation", "calque", "loan", "transliteration", "gloss", "paraphrase", "summary"):
            got = findings(base(chain=(R.Link("LANG-X", "en", "r", R.AgentKind.HUMAN, operation=op),)))
            self.assertEqual([g for g in got if g[1].startswith("link")], [], op)

    def test_bad_operation_rejected_and_round_trip(self):
        with self.assertRaises(ValueError):
            R.Link("a", "b", operation="improve")
        f = base(chain=(R.Link("LANG-X", "en", operation="loan"),))
        self.assertEqual(R.Input.from_dict(json.loads(json.dumps(f.to_dict()))), f)


if __name__ == "__main__":
    unittest.main()
