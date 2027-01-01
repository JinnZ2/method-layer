#!/usr/bin/env python3
"""Independent Phase 1 synthetic tests for method-layer PR #50 at 4d62424.
Lives OUTSIDE both repositories. Imports the code under review read-only.
Each test has a FIRE arm (condition of interest should be present) and a
NOFIRE arm (should be absent). 'ran' = the arm executed without a harness
exception; 'detected' = the predicate for the condition of interest held.
Fixtures authored by the reviewer (Perplexity / Claude Opus 5.5)."""
import copy, json, os, sys
ROOT = os.environ.get("ID_ROOT", "/home/user/workspace/ml-review/method-layer/experimental/instrument-dispatch")
sys.path.insert(0, ROOT)
import dispatcher as D, envelope as E, registry as R, revalidation as RV
REG = R.by_id()
RESULTS = []

def arm(tid, ir, which, fn, pred, note=""):
    try:
        obs = fn()
        ran = True
    except Exception as exc:
        obs, ran = "HARNESS_EXC %s: %s" % (type(exc).__name__, exc), False
    try:
        det = bool(pred(obs)) if ran else None
    except Exception as exc:
        det = None
        obs = "%r | PRED_EXC %s" % (obs, exc)
    RESULTS.append({"id": tid, "ir": ir, "arm": which, "ran": ran, "detected": det,
                    "observed": obs if isinstance(obs, (str, int, float, bool, type(None))) else json.loads(json.dumps(obs, default=repr)),
                    "note": note})

def env_of(rec, iid):
    for e in rec["envelopes"]:
        if e["instrument_id"] == iid:
            return e
    return None

def rec_of(rec, iid):
    return next(r for r in rec["records"] if r["instrument_id"] == iid)

def local(iid, adapter, observable=True, when=None, requires=()):
    return {"id": iid, "ri": "T", "repo": "method-layer",
            "path": "experimental/instrument-dispatch/x.py", "pin": None,
            "finder_entry": None, "function": "t",
            "when": when or [{"field": "type", "op": "==", "value": "T"}],
            "requires": list(requires), "vocabulary": "t", "adapter": adapter,
            "state_map": "t", "absence_observable": observable, "observability_reason": "t"}

def ev(t, payload, eid="rv"):
    return {"event_id": eid, "type": t, "payload": payload}

# ---------------------------------------------------------------- IR-02
def a_state(state):
    return lambda p, m: ({"n": 1}, state, "s", "OUT", [])

def t_guard(observable):
    r = D.dispatch(ev("T", {}), [local("t.g", a_state(E.ESTABLISHED_ABSENT), observable)])
    e = env_of(r, "t.g")
    return {"state": e["finding"]["state"], "outcome": e["assessment_outcome"],
            "guard": [u for u in e["unresolved_conditions"] if u.startswith("OBSERVABILITY_GUARD")]}
arm("T02a guard downgrades ESTABLISHED_ABSENT from non-observable", "IR-02", "FIRE",
    lambda: t_guard(False), lambda o: o["state"] == "EXCLUDED" and o["guard"])
arm("T02a guard downgrades ESTABLISHED_ABSENT from non-observable", "IR-02", "NOFIRE",
    lambda: t_guard(True), lambda o: o["state"] == "EXCLUDED" and o["guard"])

def t_floor(observable):
    r = D.dispatch(ev("T", {}), [local("t.f", a_state(E.BELOW_DETECTION_FLOOR), observable)])
    e = env_of(r, "t.f")
    return {"state": e["finding"]["state"], "unresolved": e["unresolved_conditions"]}
arm("T02b non-observable instrument may report BELOW_DETECTION_FLOOR unguarded", "IR-02", "FIRE",
    lambda: t_floor(False), lambda o: o["state"] == "BELOW_DETECTION_FLOOR" and not o["unresolved"])
arm("T02b non-observable instrument may report BELOW_DETECTION_FLOOR unguarded", "IR-02", "NOFIRE",
    lambda: t_floor(True), lambda o: o["state"] == "BELOW_DETECTION_FLOOR" and not o["unresolved"],
    note="NOFIRE arm: observable instrument; BELOW_DETECTION_FLOOR legitimately unguarded, predicate also true -> this arm shows the guard does not distinguish the two")

def t_excluded_two_sources():
    # adapter-native EXCLUDED vs guard-produced EXCLUDED
    r = D.dispatch(ev("T", {}), [local("t.native_excl", a_state(E.EXCLUDED), False),
                                 local("t.guard_excl", a_state(E.ESTABLISHED_ABSENT), False)])
    a, b = env_of(r, "t.native_excl"), env_of(r, "t.guard_excl")
    return {"native_excl": {"state": a["finding"]["state"], "unresolved": a["unresolved_conditions"]},
            "guard_excl": {"state": b["finding"]["state"], "unresolved": b["unresolved_conditions"]}}
arm("T02c EXCLUDED from constitution vs EXCLUDED from guard: same state, distinguished only by unresolved text", "IR-02", "FIRE",
    t_excluded_two_sources, lambda o: o["native_excl"]["state"] == o["guard_excl"]["state"] == "EXCLUDED")
arm("T02c EXCLUDED from constitution vs EXCLUDED from guard: same state, distinguished only by unresolved text", "IR-02", "NOFIRE",
    lambda: {"a": env_of(D.dispatch(ev("T", {}), [local("t.p", a_state(E.PRESENT))]), "t.p")["finding"]["state"]},
    lambda o: o["a"] == "EXCLUDED")

def t_five_conditions():
    good = local("t.ok", a_state(E.PRESENT))
    need = local("t.need", a_state(E.PRESENT), requires=["x"])
    boom = local("t.boom", lambda p, m: 1 / 0)
    na = local("t.na", a_state(E.PRESENT), when=[{"field": "type", "op": "==", "value": "OTHER"}])
    rf = local("t.rf", a_state(E.PRESENT), when=[{"field": "type", "op": "~", "value": "T"}])
    noobs = local("t.noobs", a_state(E.ESTABLISHED_ABSENT), False)
    absent = local("t.abs", a_state(E.ESTABLISHED_ABSENT), True)
    r = D.dispatch(ev("T", {}), [good, need, boom, na, rf, noobs, absent])
    out = {}
    for i in ["t.ok", "t.need", "t.boom", "t.na", "t.rf", "t.noobs", "t.abs"]:
        e = env_of(r, i)
        out[i] = {"status": rec_of(r, i)["status"],
                  "finding": (e["finding"]["state"] if e and e["finding"] else None),
                  "has_env": e is not None}
    out["applicable_unexecuted"] = r["applicable_unexecuted"]
    out["routing_failures"] = [x["instrument_id"] for x in r["routing_failures"]]
    return out
def five_distinct(o):
    keys = [(o[i]["status"], o[i]["finding"]) for i in ["t.need", "t.boom", "t.na", "t.noobs", "t.abs", "t.rf"]]
    return len(set(keys)) == len(keys)
arm("T02d five conditions (+routing failure) remain distinguishable", "IR-02", "FIRE", t_five_conditions, five_distinct,
    note="predicate true = distinguishable (desired)")
arm("T02d five conditions (+routing failure) remain distinguishable", "IR-02", "NOFIRE",
    lambda: {k: {"status": "X", "finding": None} for k in ["t.need", "t.boom", "t.na", "t.noobs", "t.abs", "t.rf"]},
    five_distinct, note="harness control: all-identical input must read not distinguishable")

def t_native_lost(state):
    r = D.dispatch(ev("T", {}), [local("t.bad", lambda p, m: ({"instrument": "result"}, state, "s", "OUT", []))])
    e = env_of(r, "t.bad")
    return {"execution": e["execution"], "native_output": e["native_output"], "unresolved": e["unresolved_conditions"]}
arm("T02e invalid adapter state discards the instrument's native output", "IR-02", "FIRE",
    lambda: t_native_lost("ABSENT"), lambda o: o["execution"] == "EXECUTION_FAILED" and o["native_output"] is None)
arm("T02e invalid adapter state discards the instrument's native output", "IR-02", "NOFIRE",
    lambda: t_native_lost(E.PRESENT), lambda o: o["execution"] == "EXECUTION_FAILED" and o["native_output"] is None)

def t_ri06_meaning(layer_grade, asserted):
    lay = {"measurand": "m", "range": "r", "instrument": "i", "grade": layer_grade, "resolution": 1}
    r = D.dispatch(ev("ABSENCE_INFERENCE", {"layer": lay, "asserted": asserted}), [REG["ri06.register_grade"]])
    e = env_of(r, "ri06.register_grade")
    return {"finding": e["finding"]["state"], "statement": e["finding"]["statement"], "evidence_basis": e["evidence_basis"]}
arm("T02f ESTABLISHED_ABSENT means 'no discrepancy', also on a layer graded MEASURED_PRESENT", "IR-02", "FIRE",
    lambda: t_ri06_meaning("MEASURED_PRESENT", "present"), lambda o: o["finding"] == "ESTABLISHED_ABSENT")
arm("T02f ESTABLISHED_ABSENT means 'no discrepancy', also on a layer graded MEASURED_PRESENT", "IR-02", "NOFIRE",
    lambda: t_ri06_meaning("UNMEASURED", "present"), lambda o: o["finding"] == "ESTABLISHED_ABSENT")

# ---------------------------------------------------------------- IR-03
def ri01(sources):
    r = D.dispatch(ev("CLAIM_SUPPORT", {"sources": sources}), [REG["ri01.effective_redundancy"]])
    e = env_of(r, "ri01.effective_redundancy")
    if e is None:
        return {"status": rec_of(r, "ri01.effective_redundancy")["status"]}
    return {"execution": e["execution"], "state": e["finding"]["state"] if e["finding"] else None,
            "outcome": e["assessment_outcome"], "groups": (e["native_output"] or {}).get("groups"),
            "unresolved": e["unresolved_conditions"]}
arm("T03a same node name, declared different origins -> grouped anyway (naming-only inference)", "IR-03", "FIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": ["lab-K"], "origin": "Kyoto lab K"},
                  {"id": "s2", "shared_nodes": ["lab-K"], "origin": "Kansas lab K"}]),
    lambda o: o["state"] == "PRESENT", note="no field exists to express origin; extra key ignored")
arm("T03a same node name, declared different origins -> grouped anyway (naming-only inference)", "IR-03", "NOFIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["lab-Z"]}]),
    lambda o: o["state"] == "PRESENT")
arm("T03b different names, same origin -> not grouped, not established absent", "IR-03", "FIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["Lab K"]}]),
    lambda o: o["state"] == "EXCLUDED", note="EXCLUDED is the honest no-claim; predicate true = no false absence")
arm("T03b different names, same origin -> not grouped, not established absent", "IR-03", "NOFIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["lab-K"]}]),
    lambda o: o["state"] == "EXCLUDED")
arm("T03c missing declaration masks an established collapse as UNKNOWN", "IR-03", "FIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["lab-K"]}, {"id": "s3"}]),
    lambda o: o["state"] == "UNKNOWN" and o["groups"] and any(len(g) > 1 for g in o["groups"]))
arm("T03c missing declaration masks an established collapse as UNKNOWN", "IR-03", "NOFIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["lab-K"]}, {"id": "s3", "shared_nodes": []}]),
    lambda o: o["state"] == "UNKNOWN")
arm("T03d shared_nodes: null is treated as a declaration (not undeclared)", "IR-03", "FIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": None}, {"id": "s2", "shared_nodes": None}]),
    lambda o: o["state"] == "EXCLUDED")
arm("T03d shared_nodes: null is treated as a declaration (not undeclared)", "IR-03", "NOFIRE",
    lambda: ri01([{"id": "s1"}, {"id": "s2"}]), lambda o: o["state"] == "EXCLUDED")
arm("T03e duplicate source id manufactures a shared origin with no shared node", "IR-03", "FIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": []}, {"id": "s1", "shared_nodes": []}]),
    lambda o: o["state"] == "PRESENT")
arm("T03e duplicate source id manufactures a shared origin with no shared node", "IR-03", "NOFIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": []}, {"id": "s2", "shared_nodes": []}]),
    lambda o: o["state"] == "PRESENT")
arm("T03f explicitly declared shared origin is reported PRESENT", "IR-03", "FIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["lab-K"]}]),
    lambda o: o["state"] == "PRESENT")
arm("T03f explicitly declared shared origin is reported PRESENT", "IR-03", "NOFIRE",
    lambda: ri01([{"id": "s1", "shared_nodes": []}, {"id": "s2", "shared_nodes": []}]),
    lambda o: o["state"] == "PRESENT")

# ---------------------------------------------------------------- IR-04
A = {"assumption_id": "rv-A", "category": "environmental_conditions",
     "original_formulation": "reviewer synthetic: river flow stays above 50",
     "calibration_interval": {"start": "2020-01-01", "end": "2025-12-31"},
     "last_verified": {"date": "2024-06-01", "conditions": {"flow": 80}},
     "evidence": ["rv-e1"], "dependents": ["rv-calc"],
     "expiry_conditions": [{"variable": "flow", "op": "<", "threshold": 50, "basis": "reviewer synthetic"}]}
def o(v, d, g="MEASURED_PRESENT", s="rv-gauge"):
    return {"flow": {"value": v, "as_of": d, "grade": g, "source": s}}
def rv(rec, obs, asof):
    r = RV.revalidate(rec, obs, asof)
    return {"verdict": r["verdict"], "why": [c.get("why") for c in r["conditions"]], "notes": r["notes"]}
cases04 = [
    ("T04a pre-verification, within bounds -> needs revalidation", o(70, "2024-01-01"), "2025-06-01", RV.REQUIRES_REVALIDATION, o(70, "2024-09-01"), "2025-06-01"),
    ("T04b pre-verification, crossed -> needs revalidation, not invalidated", o(30, "2024-01-01"), "2025-06-01", RV.REQUIRES_REVALIDATION, o(30, "2024-09-01"), "2025-06-01"),
    ("T04c within interval after verification, crossed -> invalidated", o(30, "2024-09-01"), "2025-06-01", RV.INVALIDATED, o(70, "2024-09-01"), "2025-06-01"),
    ("T04d within interval after verification, within bounds -> applicable", o(70, "2024-09-01"), "2025-06-01", RV.APPLICABLE, o(70, "2024-01-01"), "2025-06-01"),
    ("T04e after as_of -> refused, not invalidated", o(30, "2025-09-01"), "2025-06-01", RV.UNRESOLVED, o(30, "2025-03-01"), "2025-06-01"),
    ("T04f past calibration end, old-but-valid evidence -> revalidation, not invalidation (age alone)", o(70, "2025-03-01"), "2030-01-01", RV.REQUIRES_REVALIDATION, o(70, "2026-03-01"), "2030-01-01"),
]
for name, fo, fa, want, no, na in cases04:
    arm(name, "IR-04", "FIRE", lambda fo=fo, fa=fa: rv(A, fo, fa), lambda r, want=want: r["verdict"] == want)
    arm(name, "IR-04", "NOFIRE", lambda no=no, na=na: rv(A, no, na), lambda r, want=want: r["verdict"] == want)
Afut = dict(A, last_verified={"date": "2026-01-01", "conditions": {"flow": 80}})
arm("T04g last_verified after as_of is not flagged (asymmetric with P1-18b)", "IR-04", "FIRE",
    lambda: rv(Afut, o(70, "2025-03-01"), "2025-06-01"),
    lambda r: not any("after as_of" in (w or "") or "last_verified" in (w or "") for w in r["why"] + r["notes"]))
arm("T04g last_verified after as_of is not flagged (asymmetric with P1-18b)", "IR-04", "NOFIRE",
    lambda: rv(A, o(70, "2025-09-01"), "2025-06-01"),
    lambda r: not any("after as_of" in (w or "") for w in r["why"] + r["notes"]),
    note="control: a future-dated OBSERVATION is flagged, so predicate should be false here")
def t_vague_date(d):
    r = D.dispatch(ev("INHERITED_ASSUMPTION", {"record": A, "observations": o(70, d), "as_of": "2025-06-01"}),
                   [REG["ri05.assumption_revalidation"]])
    e = env_of(r, "ri05.assumption_revalidation")
    return {"execution": e["execution"], "unresolved": e["unresolved_conditions"],
            "finding": e["finding"]["state"] if e["finding"] else None}
arm("T04h imprecise observation date (year only) fails the whole run instead of a visible temporal-uncertainty state", "IR-04", "FIRE",
    lambda: t_vague_date("2025"), lambda o_: o_["execution"] == "EXECUTION_FAILED")
arm("T04h imprecise observation date (year only) fails the whole run instead of a visible temporal-uncertainty state", "IR-04", "NOFIRE",
    lambda: t_vague_date("2025-01-15"), lambda o_: o_["execution"] == "EXECUTION_FAILED")
def t_history():
    # one observation slot per variable: an older crossed reading and a newer within-bounds reading cannot both be passed
    obs = {"flow": [{"value": 30, "as_of": "2024-09-01", "grade": "MEASURED_PRESENT", "source": "g"},
                    {"value": 70, "as_of": "2025-03-01", "grade": "MEASURED_PRESENT", "source": "g"}]}
    try:
        return rv(A, obs, "2025-06-01")
    except Exception as exc:
        return {"verdict": "RAISED %s" % type(exc).__name__}
arm("T04i an observation history (list) per variable is not accepted", "IR-04", "FIRE", t_history,
    lambda r: str(r["verdict"]).startswith("RAISED"))
arm("T04i an observation history (list) per variable is not accepted", "IR-04", "NOFIRE",
    lambda: rv(A, o(70, "2025-03-01"), "2025-06-01"), lambda r: str(r["verdict"]).startswith("RAISED"))

# ---------------------------------------------------------------- IR-05
SIM = os.environ.get("SIMULATORS_PATH")
def t_native(iid, event, direct):
    r = D.dispatch(event, [REG[iid]])
    e = env_of(r, iid)
    d = direct()
    return {"env_native_keys": sorted(e["native_output"].keys()) if isinstance(e["native_output"], dict) else repr(type(e["native_output"])),
            "direct_keys": sorted(d.keys()) if isinstance(d, dict) else repr(type(d)),
            "equal": E.canonical(e["native_output"]) == E.canonical(d),
            "native_intact": E.native_intact(e)}
ri04_mod = D._module("Simulators", "term-drift-citation/citation.py")
CIT = {"term": "capacity", "source": "rv-1990", "referent_at_measurement": "nameplate",
       "load_bearing": ["sizing"], "present_referent": "delivered", "load_bearing_now": "REMOVED",
       "status": "CARRIED", "declared_by": "reviewer"}
arm("T05a ri04 envelope native_output equals the instrument's own return", "IR-05", "NOFIRE",
    lambda: t_native("ri04.citation_transfer", ev("TERM_TRANSLATION", {"citation": CIT}),
                     lambda: ri04_mod.Citation(**CIT).transfers()),
    lambda o_: not o_["equal"], note="predicate = adapter-built content labelled native")
ri01_mod = D._module("Simulators", "effective-redundancy-audit/effective_redundancy.py")
def ri01_direct():
    ch = [ri01_mod.Channel("s1", False), ri01_mod.Channel("s2", False)]
    c = ri01_mod.Case("event", "event", "held", {"lab-K"}, ch)
    return {"n_eff": c.n_eff}
arm("T05b ri01 envelope native_output is adapter-built (union-find groups), not the instrument's return", "IR-05", "FIRE",
    lambda: t_native("ri01.effective_redundancy",
                     ev("CLAIM_SUPPORT", {"sources": [{"id": "s1", "shared_nodes": ["lab-K"]}, {"id": "s2", "shared_nodes": ["lab-K"]}]}),
                     ri01_direct),
    lambda o_: not o_["equal"])
arm("T05c ri05.dependent_review native_output is entirely adapter-built", "IR-05", "FIRE",
    lambda: t_native("ri05.dependent_review", ev("ASSUMPTION_INVALIDATED", {"dependents": ["c1"]}),
                     lambda: {"no canonical instrument": True}),
    lambda o_: not o_["equal"])
def t_prov(with_dispatch):
    evid = [{"value": "42", "source_text": "yield 42 t", "locator": {"doc": "rv", "line_no": 1}, "span": [6, 8]}]
    if with_dispatch:
        sm = D._module("Simulators", "tools/sourced.py")
        r = D.dispatch(ev("X", {"evidence": evid}), [REG["ri07.sourced_gate"]], sourced_mod=sm)
        e = env_of(r, "ri07.sourced_gate")
        return {"evidence_provenance": e["evidence_provenance"], "native": e["native_output"]}
    sm = D._module("Simulators", "tools/sourced.py")
    s = sm.Sourced("42", "yield 42 t", sm.Locator("rv", 1), span=(6, 8))
    e = E.wrap("x", "v", "e", [], [], E.finding(E.PRESENT, "s"), evidence=[s], sourced_mod=sm)
    return {"evidence_provenance": e["evidence_provenance"]}
arm("T05d dispatcher never populates evidence_provenance, even for the evidence-gate instrument with sourced_mod supplied", "IR-05", "FIRE",
    lambda: t_prov(True), lambda o_: o_["evidence_provenance"]["items"] == [] and o_["evidence_provenance"]["gate"] == [])
arm("T05d dispatcher never populates evidence_provenance, even for the evidence-gate instrument with sourced_mod supplied", "IR-05", "NOFIRE",
    lambda: t_prov(False), lambda o_: o_["evidence_provenance"]["items"] == [] and o_["evidence_provenance"]["gate"] == [],
    note="control: envelope.wrap called directly with evidence fills the field")
def t_drift(pin_ok):
    inst = copy.copy(REG["ri03.declared_frame"])
    if not pin_ok:
        inst["pin"] = "0" * 64
    F = {"boundary": "b", "horizon": "h", "who_counts": "w", "sign_source": "s", "logic": "deductive", "observer_access": "direct"}
    r = D.dispatch(ev("BOUNDARY_TRANSFER", {"frame_a": F, "frame_b": F}), [inst])
    e = env_of(r, inst["id"])
    flat = json.dumps(e, default=repr)
    return {"record_version_state": rec_of(r, inst["id"])["version"]["state"],
            "envelope_mentions_drift": "VERSION_DRIFT" in flat, "execution": e["execution"]}
arm("T05e VERSION_DRIFT visible in record but absent from the envelope; instrument still executes", "IR-05", "FIRE",
    lambda: t_drift(False), lambda o_: o_["record_version_state"] == "VERSION_DRIFT" and not o_["envelope_mentions_drift"] and o_["execution"] == "EXECUTED")
arm("T05e VERSION_DRIFT visible in record but absent from the envelope; instrument still executes", "IR-05", "NOFIRE",
    lambda: t_drift(True), lambda o_: o_["record_version_state"] == "VERSION_DRIFT" and not o_["envelope_mentions_drift"] and o_["execution"] == "EXECUTED")

# ---------------------------------------------------------------- IR-06
def t_eval_unexecuted():
    r = D.dispatch(ev("BOUNDARY_TRANSFER", {"frame_a": {}}), [REG["ri03.declared_frame"]])
    return {"eval": D.evaluate(r, ["ri03.declared_frame"]), "activated": sorted(D.activated(r)),
            "status": rec_of(r, "ri03.declared_frame")["status"]}
arm("T06a evaluate() scores an applicable-but-NOT_EXECUTED instrument as 'correct'", "IR-06", "FIRE",
    t_eval_unexecuted, lambda o_: "ri03.declared_frame" in o_["eval"]["correct"] and not o_["activated"])
def t_eval_ran():
    F = {"boundary": "b", "horizon": "h", "who_counts": "w", "sign_source": "s", "logic": "deductive", "observer_access": "direct"}
    r = D.dispatch(ev("BOUNDARY_TRANSFER", {"frame_a": F, "frame_b": F}), [REG["ri03.declared_frame"]])
    return {"eval": D.evaluate(r, ["ri03.declared_frame"]), "activated": sorted(D.activated(r))}
arm("T06a evaluate() scores an applicable-but-NOT_EXECUTED instrument as 'correct'", "IR-06", "NOFIRE",
    t_eval_ran, lambda o_: "ri03.declared_frame" in o_["eval"]["correct"] and not o_["activated"])
def t_missed_ri02(n):
    ops = [{"name": "S", "series_id": "S", "period": "2025-01", "release_date": "2025-02-01", "value": 100}]
    if n == 2:
        ops.append({"name": "T", "series_id": "T", "period": "2025-01", "release_date": "2026-02-01", "value": 5})
    vers = [{"series_id": "S", "period": "2025-01", "release_date": "2025-02-01", "value": 100},
            {"series_id": "S", "period": "2025-01", "release_date": "2026-02-01", "value": 92},
            {"series_id": "T", "period": "2025-01", "release_date": "2026-02-01", "value": 5}]
    r = D.dispatch(ev("VALUE_COMBINATION", {"operands": ops, "versions": vers, "as_of": "2026-03-01"}), [REG["ri02.vintage_as_of"]])
    return {"status": rec_of(r, "ri02.vintage_as_of")["status"],
            "eval_vs_reviewer_reference": D.evaluate(r, ["ri02.vintage_as_of"])}
arm("T06b missed activation: one operand from a superseded vintage (reviewer reference says RI-02 applies)", "IR-06", "FIRE",
    lambda: t_missed_ri02(1), lambda o_: o_["status"] == "NOT_APPLICABLE")
arm("T06b missed activation: one operand from a superseded vintage (reviewer reference says RI-02 applies)", "IR-06", "NOFIRE",
    lambda: t_missed_ri02(2), lambda o_: o_["status"] == "NOT_APPLICABLE")
def t_unnecessary(evidence):
    r = D.dispatch(ev("CLAIM_SUPPORT", {"evidence": evidence}), [REG["ri07.sourced_gate"]])
    return {"status": rec_of(r, "ri07.sourced_gate")["status"]}
arm("T06c evidence given as reference strings activates the gate, which then fails", "IR-06", "FIRE",
    lambda: t_unnecessary(["doc-1"]), lambda o_: o_["status"] == "EXECUTION_FAILED")
arm("T06c evidence given as reference strings activates the gate, which then fails", "IR-06", "NOFIRE",
    lambda: t_unnecessary([{"value": "42", "source_text": "yield 42 t", "locator": {"doc": "rv", "line_no": 1}, "span": [6, 8]}]),
    lambda o_: o_["status"] == "EXECUTION_FAILED")
def t_distinct(srcs):
    inst = local("t.d", a_state(E.PRESENT), when=[{"field": "payload.s", "op": "distinct>=", "value": 2, "key": "lab"}])
    r = D.dispatch(ev("T", {"s": srcs}), [inst])
    return {"status": rec_of(r, "t.d")["status"]}
arm("T06d distinct>= counts a missing key as a distinct value 'None' (latent; op unused by registry)", "IR-06", "FIRE",
    lambda: t_distinct([{"lab": "K"}, {}]), lambda o_: o_["status"] == "EXECUTED")
arm("T06d distinct>= counts a missing key as a distinct value 'None' (latent; op unused by registry)", "IR-06", "NOFIRE",
    lambda: t_distinct([{"lab": "K"}, {"lab": "K"}]), lambda o_: o_["status"] == "EXECUTED")
def t_coverage(t):
    r = D.dispatch(ev(t, {"text": "x"}))
    flat = json.dumps(r, default=repr)
    return {"all_not_applicable": all(x["status"] == "NOT_APPLICABLE" for x in r["records"]),
            "says_completeness_not_assessed": "COMPLETENESS" in flat.upper() or "NOT_ASSESSED" in flat.upper()}
arm("T06e event no instrument covers: record does not state completeness was not assessed", "IR-06", "FIRE",
    lambda: t_coverage("ENERGY_DENOMINATOR_CLAIM"), lambda o_: o_["all_not_applicable"] and not o_["says_completeness_not_assessed"])
def t_routing_fail_visible():
    rf = local("t.rf", a_state(E.PRESENT), when=[{"field": "type", "op": "~", "value": "T"}])
    r = D.dispatch(ev("T", {}), [rf])
    return {"in_applicable_unexecuted": any(x["instrument_id"] == "t.rf" for x in r["applicable_unexecuted"]),
            "in_routing_failures": any(x["instrument_id"] == "t.rf" for x in r["routing_failures"]),
            "eval": D.evaluate(r, ["t.rf"])}
arm("T06f routing failure visible as missed and in routing_failures", "IR-06", "FIRE",
    t_routing_fail_visible, lambda o_: o_["in_routing_failures"] and "t.rf" in o_["eval"]["missed"])

# ---------------------------------------------------------------- IR-07
def t_basis(iid, event):
    r = D.dispatch(event, [REG[iid]])
    e = env_of(r, iid)
    return {"evidence_basis": e["evidence_basis"], "measurement_validity": e["measurement_validity"]}
arm("T07a ri06 UNMEASURED layer -> evidence_basis UNMEASURED (not NOT_DECLARED)", "IR-07", "FIRE",
    lambda: t_basis("ri06.register_grade", ev("ABSENCE_INFERENCE", {"layer": {"measurand": "m", "range": "r", "instrument": "i", "grade": "UNMEASURED", "resolution": 1}, "asserted": "absent"})),
    lambda o_: o_["evidence_basis"] == "UNMEASURED")
arm("T07a ri06 UNMEASURED layer -> evidence_basis UNMEASURED (not NOT_DECLARED)", "IR-07", "NOFIRE",
    lambda: t_basis("ri03.declared_frame", ev("BOUNDARY_TRANSFER", {"frame_a": {"boundary": "b"}, "frame_b": {"boundary": "b"}})),
    lambda o_: o_["evidence_basis"] == "UNMEASURED", note="adapter with no grade must read NOT_DECLARED")
arm("T07b ri06 MEASURED_ABSENT grade accepted with no cells / no evidence present -> ESTABLISHED_ABSENT", "IR-07", "FIRE",
    lambda: t_ri06_meaning("MEASURED_ABSENT", "absent"),
    lambda o_: o_["finding"] == "ESTABLISHED_ABSENT" and o_["evidence_basis"] == "MEASURED_ABSENT")
arm("T07b ri06 MEASURED_ABSENT grade accepted with no cells / no evidence present -> ESTABLISHED_ABSENT", "IR-07", "NOFIRE",
    lambda: t_ri06_meaning("UNMEASURED", "absent"),
    lambda o_: o_["finding"] == "ESTABLISHED_ABSENT" and o_["evidence_basis"] == "MEASURED_ABSENT")
arm("T07c revalidation accepts a MEASURED grade whose source is not among the record's evidence", "IR-07", "FIRE",
    lambda: rv(A, o(70, "2024-09-01", s="not-in-record"), "2025-06-01"), lambda r: r["verdict"] == RV.APPLICABLE)
arm("T07c revalidation accepts a MEASURED grade whose source is not among the record's evidence", "IR-07", "NOFIRE",
    lambda: rv(A, o(70, "2024-09-01", s=""), "2025-06-01"), lambda r: r["verdict"] == RV.APPLICABLE,
    note="control: empty source is refused as unmeasured")
def t_default_bounds(given):
    e = E.wrap("x", "v", "e", [], [], E.finding(E.PRESENT, "s"), operating_boundaries=({"limits": ["l"]} if given else None))
    return {"operating_boundaries": e["operating_boundaries"], "measurement_validity": e["measurement_validity"]}
arm("T07d an unfilled operating_boundaries defaults to UNKNOWN, while unfilled measurement_validity defaults to NOT_DECLARED", "IR-07", "FIRE",
    lambda: t_default_bounds(False), lambda o_: o_["operating_boundaries"] == {"state": "UNKNOWN"} and o_["measurement_validity"] == {"state": "NOT_DECLARED"})
arm("T07d an unfilled operating_boundaries defaults to UNKNOWN, while unfilled measurement_validity defaults to NOT_DECLARED", "IR-07", "NOFIRE",
    lambda: t_default_bounds(True), lambda o_: o_["operating_boundaries"] == {"state": "UNKNOWN"} and o_["measurement_validity"] == {"state": "NOT_DECLARED"})
def t_failed_env_bounds():
    r = D.dispatch(ev("T", {}), [local("t.boom", lambda p, m: 1 / 0)])
    e = env_of(r, "t.boom")
    return {"operating_boundaries": e["operating_boundaries"], "evidence_basis": e["evidence_basis"]}
arm("T07e EXECUTION_FAILED envelope carries operating_boundaries UNKNOWN (finding vocabulary) for a field nobody filled", "IR-07", "FIRE",
    t_failed_env_bounds, lambda o_: o_["operating_boundaries"] == {"state": "UNKNOWN"})

print(json.dumps(RESULTS, indent=1, sort_keys=True, default=repr))
