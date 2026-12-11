"""Load-bearing requirements beyond the five gaps."""
from common import *
import copy

def mk(iid, typ, adapter, when=None, requires=()):
    return {"id": iid, "ri": "RI-X", "repo": "method-layer",
            "path": "experimental/instrument-dispatch/x_%s.py" % iid, "pin": None,
            "finder_entry": None, "function": "f", "when": when or [{"field": "type", "op": "==", "value": typ}],
            "requires": list(requires), "vocabulary": "v", "adapter": adapter}
ok = lambda p, m: ({"n": 1}, E.PRESENT, "ok", "OK", [])

# --- X1 failure isolation
def boom(p, m): raise RuntimeError("adapter blew up")
def iso(reg):
    rec = D.dispatch({"event_id": "x1", "type": "T", "payload": {}}, registry=reg)
    return [(r["instrument_id"], r["status"]) for r in rec["records"]], \
           [(e["instrument_id"], e["finding"], e["assessment_outcome"]) for e in rec["envelopes"]]
arm("X1", "adapter raises: others still run, failed has no finding/outcome",
    lambda: iso([mk("a", "T", ok), mk("b", "T", boom), mk("c", "T", ok)]),
    ([("a", "EXECUTED"), ("b", "EXECUTION_FAILED"), ("c", "EXECUTED")],
     [("a", {"state": "PRESENT", "statement": "ok"}, "OK"), ("b", None, None), ("c", {"state": "PRESENT", "statement": "ok"}, "OK")]))
arm("X1", "negative: no failing adapter",
    lambda: iso([mk("a", "T", ok), mk("c", "T", ok)])[0], [("a", "EXECUTED"), ("c", "EXECUTED")])
# routing-layer failure (bad clause) -- is it isolated?
bad_op = mk("bad", "T", ok, when=[{"field": "type", "op": "~=", "value": "T"}])
arm("X1", "routing failure: unknown clause op in one entry", lambda: iso([mk("a", "T", ok), bad_op, mk("c", "T", ok)]), "isolated")
bad_in = mk("bad2", "T", ok, when=[{"field": "type", "op": "in", "value": 5}])
arm("X1", "routing failure: 'in' clause with non-container value", lambda: iso([mk("a", "T", ok), bad_in])[0], "isolated")
# adapter mutating the shared payload
def mut(p, m):
    p["x"] = "TAMPERED"; return ({}, E.PRESENT, "m", "M", [])
seen = {}
def reader(p, m):
    seen["x"] = p.get("x"); return ({}, E.PRESENT, "r", "R", [])
def mut_test():
    ev = {"event_id": "x1m", "type": "T", "payload": {"x": "orig"}}
    D.dispatch(ev, registry=[mk("m", "T", mut), mk("r", "T", reader)])
    return (seen["x"], ev["payload"]["x"])
arm("X1", "adapter mutates payload: does next instrument / caller see it", mut_test, ("orig", "orig"))

# --- X2 native output carried unaltered
CIT = load_sim("term-drift-citation/citation.py", "rev_cit")
c = {"term": "capacity", "source": "s", "referent_at_measurement": "rated",
     "load_bearing": ["sizing"], "present_referent": "delivered",
     "load_bearing_now": "REMOVED", "status": "CARRIED", "declared_by": "rev"}
def native_ri04():
    rec = D.dispatch({"event_id": "x2", "type": "TERM_TRANSLATION", "payload": {"citation": c}})
    env = [e for e in rec["envelopes"] if e["instrument_id"] == "ri04.citation_transfer"][0]
    return env["native_output"] == CIT.Citation(**c).transfers(), E.native_intact(env)
arm("X2", "ri04 native == instrument return verbatim", native_ri04, (True, True))
CR = load_sim("claim-record/record.py", "rev_cr")
clock = {"time_constant": {"value": 3, "units": "years", "basis": "syn"},
         "rate_ceiling": {"state": "UNMEASURED", "why": "syn"},
         "coupling": {"value": 0.5, "units": "1", "basis": "syn"},
         "measured_on": "2020-01-01", "measured_on_frame": "iso_date"}
def native_clock():
    rec = D.dispatch({"event_id": "x2c", "type": "ANY", "payload": {"clock": clock, "as_of": "2026-01-01"}})
    env = [e for e in rec["envelopes"] if e["instrument_id"] == "ri05.claim_clock"]
    if not env:
        return [r for r in rec["records"] if r["instrument_id"] == "ri05.claim_clock"][0]["status"]
    raw = CR.derive_clock({"clock": clock})
    return {"native_equals_raw": env[0]["native_output"] == raw,
            "raw_keys": sorted(raw), "native_keys": sorted(env[0]["native_output"]),
            "findings_types_raw": sorted({type(f).__name__ for f in raw.get("findings", [])})}
arm("X2", "ri05.claim_clock native vs derive_clock return", native_clock, None)
def tamper():
    env = E.wrap("i", "v", "e", [], [], E.finding(E.PRESENT, "s"), native_output={"a": 1})
    env["native_output"]["a"] = 2
    return E.native_intact(env)
arm("X2", "native_intact catches post-wrap edit (can fail)", tamper, False)
arm("X2", "native_intact on untouched (negative)",
    lambda: E.native_intact(E.wrap("i", "v", "e", [], [], E.finding(E.PRESENT, "s"), native_output={"a": 1})), True)

# --- X3 absence states
arm("X3", "envelope refuses state outside vocabulary", lambda: E.finding("ABSENT", "x"), "EnvelopeError")
arm("X3", "six states distinct", lambda: len(set(E.FINDING_STATES)), 6)
def ri01_undeclared_all_clean():
    rec = D.dispatch({"event_id": "x3", "type": "CLAIM_SUPPORT",
                      "payload": {"sources": [{"id": "a", "shared_nodes": []}, {"id": "b", "shared_nodes": []}]}})
    env = [e for e in rec["envelopes"] if e["instrument_id"] == "ri01.effective_redundancy"][0]
    return env["finding"]["state"], env["operating_boundaries"]
arm("X3", "ri01 'no collapse' state while instrument says undeclared nodes invisible", ri01_undeclared_all_clean, None)
RM_GRADES = ["MEASURED_PRESENT", "MEASURED_ABSENT", "UNMEASURED", "UNDERPOWERED", "IMPOSED", "MEASURED_DISCARDED"]
def ri06(grade, asserted):
    lay = {"measurand": "c", "range": "r", "instrument": "i", "grade": grade, "resolution": 1}
    if grade == "MEASURED_DISCARDED": lay["discard_rule"] = "x"
    if grade == "IMPOSED": lay["reason"] = "x"
    rec = D.dispatch({"event_id": "x3g", "type": "ABSENCE_INFERENCE", "payload": {"layer": lay, "asserted": asserted}})
    e = [x for x in rec["envelopes"] if x["instrument_id"] == "ri06.register_grade"]
    return (e[0]["finding"]["state"], e[0]["native_output"]["layer_state"], e[0]["evidence_basis"]) if e else \
        [r for r in rec["records"] if r["instrument_id"] == "ri06.register_grade"][0]["status"]
for g in RM_GRADES:
    arm("X3", "ri06 asserted=absent on %s" % g, lambda g=g: ri06(g, "absent"), None)
arm("X3", "ri06 asserted=<garbage> on UNMEASURED", lambda: ri06("UNMEASURED", "maybe"), "refused")
# evidence_basis / validity / revalidation fields: constant across executed envelopes?
def constant_fields():
    evs = [{"event_id": "k1", "type": "CLAIM_SUPPORT", "payload": {"sources": [{"id": "a", "shared_nodes": ["K"]}, {"id": "b", "shared_nodes": ["K"]}]}},
           {"event_id": "k2", "type": "TERM_TRANSLATION", "payload": {"citation": c}},
           {"event_id": "k3", "type": "ABSENCE_INFERENCE", "payload": {"layer": {"measurand": "c", "range": "r", "instrument": "i", "grade": "MEASURED_ABSENT", "resolution": 1}, "asserted": "absent"}}]
    vals = {}
    for ev in evs:
        for e in D.dispatch(ev)["envelopes"]:
            for k in ("evidence_basis", "measurement_validity", "revalidation_requirements", "evidence_provenance", "unresolved_conditions"):
                vals.setdefault(k, set()).add(json.dumps(e[k], sort_keys=True))
    return {k: sorted(v) for k, v in vals.items()}
arm("X3", "WP-B fields across 3 instruments' executed envelopes", constant_fields, None)

# --- X4 recursion guard / depth
def emitter(nxt):
    return lambda p, m: ({"followup_events": [{"type": nxt}]}, E.PRESENT, "e", "E", [])
def self_loop():
    rec = D.dispatch({"event_id": "x4", "type": "T", "payload": {}}, registry=[mk("s", "T", emitter("T"))])
    f = rec["followups"][0]
    return rec["records"][0]["status"], f["records"][0]["status"], len(f["followups"])
arm("X4", "instrument re-emitting its own type", self_loop, ("EXECUTED", "NOT_EXECUTED:RECURSION_BLOCKED", 0))
def two_cycle():
    reg = [mk("x", "T1", emitter("T2")), mk("y", "T2", emitter("T1"))]
    rec = D.dispatch({"event_id": "x4b", "type": "T1", "payload": {}}, registry=reg)
    out = []
    def walk(r, d):
        for e in r["records"]:
            if e["status"] != "NOT_APPLICABLE": out.append((d, e["instrument_id"], e["status"]))
        for f in r["followups"]: walk(f, d + 1)
    walk(rec, 0); return out
arm("X4", "two-instrument cycle T1->T2->T1", two_cycle, [(0, "x", "EXECUTED"), (1, "y", "EXECUTED"), (2, "x", "NOT_EXECUTED:RECURSION_BLOCKED")])
def chain():
    reg = [mk("i%d" % k, "T%d" % k, emitter("T%d" % (k + 1))) for k in range(8)]
    rec = D.dispatch({"event_id": "x4c", "type": "T0", "payload": {}}, registry=reg)
    out = []
    def walk(r, d):
        for e in r["records"]:
            if e["status"] != "NOT_APPLICABLE": out.append((d, e["status"]))
        for f in r["followups"]: walk(f, d + 1)
    walk(rec, 0); return out
arm("X4", "linear chain of distinct types: where depth stops (MAX_DEPTH=%d)" % D.MAX_DEPTH, chain, None)
def same_type_new_inst():
    # inst a on T emits T; inst b on T (different instrument) -- does b run in the follow-up?
    reg = [mk("a", "T", emitter("T")), mk("b", "T", ok)]
    rec = D.dispatch({"event_id": "x4d", "type": "T", "payload": {}}, registry=reg)
    return [(e["instrument_id"], e["status"]) for e in rec["followups"][0]["records"]]
arm("X4", "follow-up of same type: other instrument re-runs?", same_type_new_inst, None)

# --- X5 revalidation rules
A = {"assumption_id": "rev-A", "category": "transportation_substitution_capacity",
     "original_formulation": "f", "calibration_interval": {"start": "2020-01-01", "end": "2022-12-31"},
     "last_verified": {"date": "2022-06-01", "conditions": {"v": 400}}, "evidence": ["e"],
     "dependents": ["calc1"], "expiry_conditions": [{"variable": "v", "op": "<", "threshold": 250, "basis": "b"}]}
o = lambda v, d, g="MEASURED_PRESENT", s="src": {"v": {"value": v, "as_of": d, "grade": g, "source": s}}
V = lambda rec, obs, asof: RV.revalidate(rec, obs, asof)["verdict"]
arm("X5", "old (as_of 2040) but fresh measured within bounds", lambda: V(A, o(300, "2039-01-01"), "2040-01-01"), "APPLICABLE")
arm("X5", "old, only stale measured within bounds (age alone)", lambda: V(A, o(300, "2022-07-01"), "2040-01-01"), "REQUIRES_REVALIDATION")
arm("X5", "no expiry conditions (acceptance alone)", lambda: V(dict(A, expiry_conditions=[]), {}, "2022-07-01"), "UNRESOLVED")
arm("X5", "crossed on measured evidence", lambda: V(A, o(180, "2022-07-01"), "2022-08-01"), "INVALIDATED_BY_EVIDENCE")
arm("X5", "crossed on UNMEASURED grade", lambda: V(A, o(180, "2022-07-01", g="UNMEASURED"), "2022-08-01"), "REQUIRES_REVALIDATION")
arm("X5", "crossed, measured, but observation PREDATES last verification",
    lambda: V(A, o(180, "2018-01-01"), "2022-08-01"), "REQUIRES_REVALIDATION")
arm("X5", "measured grade but empty source", lambda: V(A, o(180, "2022-07-01", s=""), "2022-08-01"), "REQUIRES_REVALIDATION")
arm("X5", "observation dated AFTER as_of (future evidence)", lambda: V(A, o(180, "2030-01-01"), "2022-08-01"), "REQUIRES_REVALIDATION")
arm("X5", "merged 'procurement' category refused",
    lambda: RV.validate(dict(A, category="procurement")) and "accepted", "RecordError")
def crossed_ungraded():
    return V(A, {"v": {"value": 180, "as_of": "2022-07-01"}}, "2022-08-01")
arm("X5", "crossed, no grade field at all", crossed_ungraded, "REQUIRES_REVALIDATION")
def ri05_dispatch_followup():
    rec = D.dispatch({"event_id": "x5", "type": "INHERITED_ASSUMPTION",
                      "payload": {"record": A, "observations": o(180, "2022-07-01"), "as_of": "2022-08-01"}})
    return sorted(D.activated(rec)), [(e["instrument_id"], e["finding"]["state"]) for f in rec["followups"] for e in f["envelopes"]]
arm("X5", "dispatch: invalidation emits dependent review follow-up", ri05_dispatch_followup, None)
def unchanged_input():
    rec_in = copy.deepcopy(A); obs = o(180, "2022-07-01")
    ev = {"event_id": "x5u", "type": "INHERITED_ASSUMPTION", "payload": {"record": rec_in, "observations": obs, "as_of": "2022-08-01"}}
    before = json.dumps(ev, sort_keys=True); D.dispatch(ev)
    return json.dumps(ev, sort_keys=True) == before
arm("X5", "dispatch leaves event unchanged (real adapters)", unchanged_input, True)

# --- X6 insufficient input and missed/unnecessary scoring
def insuff():
    rec = D.dispatch({"event_id": "x6", "type": "BOUNDARY_TRANSFER", "payload": {"frame_a": {}}})
    return rec["applicable_unexecuted"]
arm("X6", "missing required field -> INSUFFICIENT_INPUT", insuff, [{"instrument_id": "ri03.declared_frame", "reason": "INSUFFICIENT_INPUT"}])
def missing_sim():
    os.environ["SIMULATORS_PATH"] = "/nonexistent"
    D._MOD_CACHE.clear()
    import importlib
    try:
        rec = D.dispatch({"event_id": "x6b", "type": "BOUNDARY_TRANSFER", "payload": {"frame_a": {}, "frame_b": {}}})
        return rec["applicable_unexecuted"], [r.get("version") for r in rec["records"] if r["instrument_id"] == "ri03.declared_frame"]
    finally:
        os.environ["SIMULATORS_PATH"] = SIM; D._MOD_CACHE.clear()
arm("X6", "Simulators unreachable -> DEPENDENCY_NOT_PRESENT", missing_sim, None)
def evaluate_unnecessary():
    rec = D.dispatch({"event_id": "x6c", "type": "UNRELATED", "payload": {"evidence": [{"value": "1", "source_text": "1", "locator": {"doc": "d", "line_no": 1}, "span": [0, 1]}]}})
    return D.evaluate(rec, [])
arm("X6", "evidence key alone triggers sourced_gate on unrelated event; evaluate flags unnecessary", evaluate_unnecessary, None)

json.dump(RESULTS, open(os.path.join(os.path.dirname(__file__), "out_extra.json"), "w"), indent=1, default=repr)
