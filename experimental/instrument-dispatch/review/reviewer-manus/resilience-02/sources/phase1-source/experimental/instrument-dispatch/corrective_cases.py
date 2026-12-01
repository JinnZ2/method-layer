#!/usr/bin/env python3
"""
corrective_cases -- one case per defect from the independent review of PR #50.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

Each case returns three things for the modules found at --root: whether the
ORIGINAL defect is observed, whether the EXPECTED output (stated in the case) is
established, and what it observed. These are separate (PX-1, Perplexity
PROPOSAL-01, after review finding P:F05): a defect that disappears while the
output is still wrong is not a correction. It is run twice by baseline_check.py: against the frozen review
baseline (commit 9bdf54c, extracted read-only) and against the working copy.
A corrective test counts only if it reads DEFECT on the baseline AND CLEAN on
the fix (GPT requirement 1, relayed 2026-11-30): a test that reads CLEAN on the
baseline could not have caught the defect.

Inputs are defined here, not imported from fixtures.py, so the baseline and the
fix see byte-identical inputs. Cases needing Simulators read SKIPPED when it is
not reachable; a skip is reported, never counted as either verdict.

    python3 corrective_cases.py --root DIR      print JSON {case: {verdict, observed}}
"""
import json
import os
import sys

DEFECT, CLEAN, SKIPPED, ERROR = "DEFECT", "CLEAN", "SKIPPED", "ERROR"


def _layer(grade):
    return {"measurand": "capability", "range": "site A 2026", "instrument": "survey v1",
            "grade": grade, "resolution": 1}


ASSUMPTION = {
    "assumption_id": "rc-A1", "category": "transportation_substitution_capacity",
    "original_formulation": "rail can replace road freight on corridor X within 30 days",
    "calibration_interval": {"start": "2020-01-01", "end": "2025-12-31"},
    "last_verified": {"date": "2024-06-01", "conditions": {"rail_cars": 400}},
    "evidence": ["rc-survey-2024"], "dependents": ["rc-calc-7"],
    "expiry_conditions": [{"variable": "rail_cars", "op": "<", "threshold": 250,
                           "basis": "below 250 cars the 30-day replacement fails"}],
}


def _obs(v, d):
    return {"rail_cars": {"value": v, "as_of": d, "grade": "MEASURED_PRESENT",
                          "source": "rc-count"}}


def _local(iid, when, adapter, requires=()):
    return {"id": iid, "ri": "RC", "repo": "method-layer",
            "path": "experimental/instrument-dispatch/registry.py", "pin": None,
            "finder_entry": None, "function": "case", "when": when,
            "requires": list(requires), "vocabulary": "case", "adapter": adapter,
            "state_map": "case", "absence_observable": True,
            "observability_reason": "case"}


def run(root):
    sys.path.insert(0, root)
    import dispatcher as D
    import envelope as E
    import locate as L
    import registry as R
    import revalidation as RV
    sim = L.simulators_root() is not None
    reg = R.by_id()
    out = {}

    def case(name, needs_sim, fn):
        if needs_sim and not sim:
            out[name] = {"verdict": SKIPPED, "observed": "Simulators not reachable"}
            return
        try:
            defect, expected_ok, observed = fn()
            out[name] = {"verdict": DEFECT if defect else CLEAN, "defect": defect,
                         "expected_established": expected_ok, "observed": observed}
        except Exception as exc:
            out[name] = {"verdict": ERROR, "observed": "%s: %s" % (type(exc).__name__, exc)}

    def state_of(rec, iid):
        for e in rec["envelopes"]:
            if e["instrument_id"] == iid:
                return e
        return None

    # P1-03: distinct declared nodes must not read as a shared origin
    def c1():
        ev = {"event_id": "rc-1", "type": "CLAIM_SUPPORT", "payload": {"sources": [
            {"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["lab-Z"]},
            {"id": "s3", "shared_nodes": []}]}}
        env = state_of(D.dispatch(ev, [reg["ri01.effective_redundancy"]]),
                       "ri01.effective_redundancy")
        st = env["finding"]["state"]
        return st == E.PRESENT, st == E.EXCLUDED, st
    case("P1-03 ri01 false shared origin", True, c1)

    # P1-04 / GPT req 2: cannot observe undeclared origin -> never ESTABLISHED_ABSENT
    def c2():
        ev = {"event_id": "rc-2", "type": "CLAIM_SUPPORT", "payload": {"sources": [
            {"id": "s1", "shared_nodes": []}, {"id": "s2", "shared_nodes": []}]}}
        env = state_of(D.dispatch(ev, [reg["ri01.effective_redundancy"]]),
                       "ri01.effective_redundancy")
        st = env["finding"]["state"]
        return st == E.ESTABLISHED_ABSENT, st == E.EXCLUDED, st
    case("P1-04 ri01 established absence it cannot observe", True, c2)

    # P1-12: a malformed clause must not lose the other instruments' records
    def c3():
        good = _local("rc.good", [{"field": "type", "op": "==", "value": "RC"}],
                      lambda p, m: ({"ok": 1}, E.PRESENT, "ran", "ran", []))
        bad = _local("rc.bad", [{"field": "type", "op": "~=", "value": "RC"}], good["adapter"])
        try:
            rec = D.dispatch({"event_id": "rc-3", "type": "RC", "payload": {}}, [bad, good])
        except Exception as exc:
            return True, False, "dispatch raised %s" % type(exc).__name__
        ran = [e["instrument_id"] for e in rec["envelopes"]]
        st = {r["instrument_id"]: r["status"] for r in rec["records"]}
        return ran != ["rc.good"], (ran == ["rc.good"] and st.get("rc.bad") == "ROUTING_FAILED"), \
            "ran=%s bad=%s" % (ran, st.get("rc.bad"))
    case("P1-12 routing failure not isolated", False, c3)

    # P1-13: an adapter writing to its input reaches neither the next one nor the caller
    def c4():
        seen = {}

        def writer(p, m):
            p["x"] = "TAMPERED"
            return {}, E.PRESENT, "w", "w", []

        def reader(p, m):
            seen["x"] = p.get("x")
            return {}, E.PRESENT, "r", "r", []
        when = [{"field": "type", "op": "==", "value": "RC"}]
        ev = {"event_id": "rc-4", "type": "RC", "payload": {"x": "orig"}}
        D.dispatch(ev, [_local("rc.w", when, writer), _local("rc.r", when, reader)])
        leaked = seen.get("x") == "TAMPERED" or ev["payload"]["x"] == "TAMPERED"
        return leaked, (seen.get("x") == "orig" and ev["payload"]["x"] == "orig"), \
            "next saw %r, caller holds %r" % (
            seen.get("x"), ev["payload"]["x"])
    case("P1-13 payload writable across adapters", False, c4)

    # P1-15: evidence_basis must not claim UNMEASURED on a measured layer
    def c5():
        ev = {"event_id": "rc-5", "type": "ABSENCE_INFERENCE",
              "payload": {"layer": _layer("MEASURED_ABSENT"), "asserted": "absent"}}
        env = state_of(D.dispatch(ev, [reg["ri06.register_grade"]]), "ri06.register_grade")
        b = env["evidence_basis"]
        return b == "UNMEASURED", b == "MEASURED_ABSENT", b
    case("P1-15 evidence_basis constant default", False, c5)

    # P1-16: an assertion outside {absent, present} must not yield a clean result
    def c6():
        ev = {"event_id": "rc-6", "type": "ABSENCE_INFERENCE",
              "payload": {"layer": _layer("UNMEASURED"), "asserted": "maybe"}}
        rec = D.dispatch(ev, [reg["ri06.register_grade"]])
        env = state_of(rec, "ri06.register_grade")
        f = env["finding"]
        st = f["state"] if f else None
        return st == E.ESTABLISHED_ABSENT, (env["execution"] == "EXECUTION_FAILED" and f is None), \
            "%s / %s" % (
            env["execution"], st)
    case("P1-16 ri06 unvalidated assertion", False, c6)

    # P1-18a: crossed, measured, but dated before the last verification
    def c7():
        r = RV.revalidate(ASSUMPTION, _obs(180, "2023-01-01"), "2025-06-01")
        return r["verdict"] == RV.INVALIDATED, r["verdict"] == RV.REQUIRES_REVALIDATION, r["verdict"]
    case("P1-18a superseded evidence invalidates", False, c7)

    # P1-18b: crossed, measured, dated after as_of
    def c8():
        r = RV.revalidate(ASSUMPTION, _obs(180, "2030-01-01"), "2025-06-01")
        return r["verdict"] == RV.INVALIDATED, r["verdict"] == RV.UNRESOLVED, r["verdict"]
    case("P1-18b future-dated evidence invalidates", False, c8)

    # P1-21: the verdict -> finding-state mapping must be printed in the procedure
    def c9():
        txt = D.render_procedure()
        has = "finding-state mapping" in txt
        ri01_line = [l for l in txt.splitlines() if "finding-state mapping" in l
                     and "EXCLUDED" in l and "n_eff" in l]
        return not has, bool(ri01_line), "mapping line present: %s" % has
    case("P1-21 mappings not printed in procedure", False, c9)

    return out


def main(argv):
    if not argv or argv[0] != "--root" or len(argv) < 2:
        print(__doc__)
        return 2
    print(json.dumps(run(os.path.abspath(argv[1])), indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
