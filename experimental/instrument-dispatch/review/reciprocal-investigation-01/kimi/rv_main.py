#!/usr/bin/env python3
"""Reviewer Phase-1 synthetic tests, IR-02..IR-07, against method-layer@4d62424.
All fixtures authored by this reviewer (prefix rv-), before reading README/review/.
Prints one line per test: id | ran | fired (True/False/NA) | detail.
'fired' = the guard/status/behaviour under test was exhibited (for should-not-fire
controls, fired=False is the PASS)."""
import copy, json, os, sys

ID = os.environ.get("ID_PATH", "<METHOD-LAYER-CHECKOUT>/experimental/instrument-dispatch")
sys.path.insert(0, ID)
import dispatcher as D
import envelope as E
import registry as R
import revalidation as RV
import locate as L

OUT = []
def rep(tid, ran, fired, detail):
    OUT.append({"test": tid, "ran": bool(ran), "fired": fired, "detail": detail})

def mk(iid, when, adapter, requires=(), ao=True, repo="method-layer",
       path="experimental/instrument-dispatch/registry.py"):
    return {"id": iid, "ri": "RV", "repo": repo, "path": path, "pin": None,
            "finder_entry": None, "function": "rv", "when": when,
            "requires": list(requires), "vocabulary": "rv", "adapter": adapter,
            "state_map": "rv", "absence_observable": ao, "observability_reason": "rv"}

W = lambda t: [{"field": "type", "op": "==", "value": t}]

# ---------------------------------------------------------- IR-02 observability
def ir02():
    absent = lambda p, m, **k: ({}, E.ESTABLISHED_ABSENT, "absent", "absent", [])
    # should fire: guard downgrades ESTABLISHED_ABSENT -> EXCLUDED when not observable
    env = D.dispatch({"event_id": "rv-g1", "type": "G", "payload": {}},
                     [mk("rv.g", W("G"), absent, ao=False)])["envelopes"][0]
    rep("IR-02 guard fires (ao=False)", True,
        env["finding"]["state"] == E.EXCLUDED and
        any("OBSERVABILITY_GUARD" in u for u in env["unresolved_conditions"]),
        env["finding"]["state"])
    # should not fire: observable absence stands
    env = D.dispatch({"event_id": "rv-g2", "type": "G", "payload": {}},
                     [mk("rv.g", W("G"), absent, ao=True)])["envelopes"][0]
    rep("IR-02 guard quiet (ao=True)", True,
        env["finding"]["state"] == E.ESTABLISHED_ABSENT and not env["unresolved_conditions"],
        env["finding"]["state"])
    # NOT_EXECUTED reasons, all five
    rec = D.dispatch({"event_id": "rv-n1", "type": "G", "payload": {}},
                     [mk("rv.need", W("G"), absent, requires=("missing_field",))])
    st = rec["records"][0]["status"]
    rep("IR-02 INSUFFICIENT_INPUT", True,
        st == "NOT_EXECUTED:INSUFFICIENT_INPUT" and rec["envelopes"] == []
        and rec["records"][0].get("missing") == ["missing_field"]
        and rec["applicable_unexecuted"] == [{"instrument_id": "rv.need",
                                              "reason": "INSUFFICIENT_INPUT"}], st)
    rec = D.dispatch({"event_id": "rv-n2", "type": "G", "payload": {}},
                     [mk("rv.noad", W("G"), None)])
    rep("IR-02 NO_ADAPTER", True, rec["records"][0]["status"] == "NOT_EXECUTED:NO_ADAPTER",
        rec["records"][0]["status"])
    rec = D.dispatch({"event_id": "rv-n3", "type": "G", "payload": {}},
                     [mk("rv.dep", W("G"), absent, repo="Simulators",
                         path="no/such/file.py")])
    st = rec["records"][0]["status"]
    rep("IR-02 DEPENDENCY_NOT_PRESENT", True, st == "NOT_EXECUTED:DEPENDENCY_NOT_PRESENT"
        and "dependency_error" in rec["records"][0], st)
    # RECURSION_BLOCKED + DEPTH_LIMIT in one chain
    def loop(p, m, **k):
        return ({"followup_events": [{"type": "SPIN"}]}, E.PRESENT, "s", "S", [])
    def spin(p, m, **k):
        return ({"followup_events": [{"type": "SPIN2"}]}, E.PRESENT, "s", "S", [])
    la = mk("rv.loop", W("SPIN"), loop); la["when"] = [{"field": "type", "op": "in", "value": ["GO", "SPIN"]}]
    rec = D.dispatch({"event_id": "rv-r", "type": "GO", "payload": {}}, [la])
    node = rec
    while node["followups"]:
        node = node["followups"][0]
    rep("IR-02 RECURSION_BLOCKED", True,
        node["applicable_unexecuted"] == [{"instrument_id": "rv.loop",
                                           "reason": "RECURSION_BLOCKED"}],
        str(node["applicable_unexecuted"]))
    # depth chain: distinct types, distinct instruments, 8 deep
    insts = []
    for i in range(8):
        nxt = "D%d" % (i + 1)
        def mkd(nxt=nxt):
            return lambda p, m, **k: ({"followup_events": [{"type": nxt}]}, E.PRESENT, "d", "D", [])
        insts.append(mk("rv.d%d" % i, W("D%d" % i), mkd()))
    rec = D.dispatch({"event_id": "rv-d", "type": "D0", "payload": {}}, insts)
    depths, node = [(0, "EXECUTED")], None
    node = rec
    blocked = None
    while node["followups"]:
        node = node["followups"][0]
        depths.append((node["depth"], node["records"][0]["status"]))
        if node["applicable_unexecuted"]:
            blocked = node["applicable_unexecuted"]
    rep("IR-02 DEPTH_LIMIT", True, blocked is not None and
        blocked[0]["reason"] == "DEPTH_LIMIT",
        "statuses by depth=%s blocked=%s MAX_DEPTH=%d" % (depths, blocked, D.MAX_DEPTH))
    # EXECUTION_FAILED: adapter raises
    def boom(p, m, **k):
        raise RuntimeError("rv boom")
    ok = mk("rv.ok", W("G"), lambda p, m, **k: ({"ok": 1}, E.PRESENT, "ran", "ran", []))
    rec = D.dispatch({"event_id": "rv-f", "type": "G", "payload": {}},
                     [mk("rv.boom", W("G"), boom), ok])
    envs = {e["instrument_id"]: e for e in rec["envelopes"]}
    rep("IR-02 EXECUTION_FAILED isolated", True,
        envs["rv.boom"]["execution"] == "EXECUTION_FAILED"
        and envs["rv.boom"]["finding"] is None
        and envs["rv.boom"]["assessment_outcome"] is None
        and envs["rv.ok"]["finding"]["state"] == E.PRESENT,
        "boom=%s ok=%s" % (envs["rv.boom"]["execution"], envs["rv.ok"]["finding"]["state"]))
    # ROUTING_FAILED: unknown op in clause
    bad = mk("rv.bad", [{"field": "type", "op": "~=", "value": "G"}], ok["adapter"])
    rec = D.dispatch({"event_id": "rv-q", "type": "G", "payload": {}}, [bad, ok])
    sts = {r["instrument_id"]: r["status"] for r in rec["records"]}
    rep("IR-02 ROUTING_FAILED isolated", True,
        sts["rv.bad"] == "ROUTING_FAILED" and sts["rv.ok"] == "EXECUTED"
        and rec["routing_failures"][0]["instrument_id"] == "rv.bad", str(sts))
    # NOT_APPLICABLE names the failing clause
    rec = D.dispatch({"event_id": "rv-a", "type": "OTHER", "payload": {}}, [ok])
    r0 = rec["records"][0]
    rep("IR-02 NOT_APPLICABLE names clause", True,
        r0["status"] == "NOT_APPLICABLE"
        and r0["rationale"][0]["holds"] is False
        and r0["rationale"][0]["clause"]["field"] == "type", r0["status"])
    # all statuses pairwise distinct (distinguishability)
    states = {"EXCLUDED", "ESTABLISHED_ABSENT", "NOT_APPLICABLE", "ROUTING_FAILED",
              "EXECUTION_FAILED", "NOT_EXECUTED:INSUFFICIENT_INPUT",
              "NOT_EXECUTED:NO_ADAPTER", "NOT_EXECUTED:DEPENDENCY_NOT_PRESENT",
              "NOT_EXECUTED:RECURSION_BLOCKED", "NOT_EXECUTED:DEPTH_LIMIT"}
    rep("IR-02 statuses distinct", True, len(states) == 10, str(len(states)))

# ---------------------------------------------------------- IR-03 shared origin
def ir03():
    mod = D._module("Simulators", "effective-redundancy-audit/effective_redundancy.py")
    ri01 = R.by_id()["ri01.effective_redundancy"]
    def run(sources):
        ev = {"event_id": "rv-o", "type": "CLAIM_SUPPORT", "payload": {"sources": sources}}
        return D.dispatch(ev, [ri01])["envelopes"][0]
    # explicitly established shared origin (same name, same intended referent)
    e = run([{"id": "a", "shared_nodes": ["site-7"]}, {"id": "b", "shared_nodes": ["site-7"]}])
    rep("IR-03 established shared origin collapses", True,
        e["finding"]["state"] == E.PRESENT and e["native_output"]["n_eff"] == 1,
        json.dumps(e["native_output"]["groups"]))
    # same name, DIFFERENT origin (authorial ground truth: two different 'mill-3')
    e = run([{"id": "a", "shared_nodes": ["mill-3"]}, {"id": "b", "shared_nodes": ["mill-3"]},
             {"id": "c", "shared_nodes": []}])
    rep("IR-03 same name, different origin (truth: 3 origins)", True,
        e["native_output"]["n_eff"] == 2,
        "n_eff=%s -- schema has no node identity beyond the name string" % e["native_output"]["n_eff"])
    # different names, SAME origin (truth: one origin, two labels)
    e = run([{"id": "a", "shared_nodes": ["mill-3"]}, {"id": "b", "shared_nodes": ["mill-three"]}])
    rep("IR-03 different names, same origin (truth: 1 origin)", True,
        e["finding"]["state"] == E.EXCLUDED and e["native_output"]["n_eff"] == 2,
        "state=%s n_eff=%s" % (e["finding"]["state"], e["native_output"]["n_eff"]))
    # missing declarations
    e = run([{"id": "a", "shared_nodes": ["x"]}, {"id": "b"}])
    rep("IR-03 missing declaration -> UNKNOWN, named", True,
        e["finding"]["state"] == E.UNKNOWN and e["native_output"]["undeclared"] == ["b"],
        e["finding"]["statement"])
    # control: distinct declared nodes, nothing should collapse
    e = run([{"id": "a", "shared_nodes": ["x"]}, {"id": "b", "shared_nodes": ["y"]},
             {"id": "c", "shared_nodes": ["z"]}])
    rep("IR-03 control: no collapse, EXCLUDED not ABSENT", True,
        e["finding"]["state"] == E.EXCLUDED and e["native_output"]["n_eff"] == 3
        and e["native_output"]["collapsed"] == [],
        e["finding"]["state"])
    # transitivity: a-x, b-x+y, c-y => one group
    e = run([{"id": "a", "shared_nodes": ["x"]}, {"id": "b", "shared_nodes": ["x", "y"]},
             {"id": "c", "shared_nodes": ["y"]}])
    rep("IR-03 union-find transitivity", True,
        e["native_output"]["groups"] == [["a", "b", "c"]] and e["native_output"]["n_eff"] == 1,
        json.dumps(e["native_output"]["groups"]))
    # type confusion: shared_nodes as bare string
    try:
        e = run([{"id": "a", "shared_nodes": "lab-K"}, {"id": "b", "shared_nodes": "lab-K"}])
        rep("IR-03 shared_nodes as string", True, e["native_output"]["n_eff"] == 1,
            "string iterated char-wise; groups=%s" % json.dumps(e["native_output"]["groups"]))
    except Exception as exc:
        rep("IR-03 shared_nodes as string", False, None, "%s: %s" % (type(exc).__name__, exc))
    # per-node canonical vs adapter n_eff agreement on a multi-node case
    e = run([{"id": "a", "shared_nodes": ["x"]}, {"id": "b", "shared_nodes": ["x", "y"]},
             {"id": "c", "shared_nodes": ["y"]}, {"id": "d", "shared_nodes": []}])
    rep("IR-03 canonical per-node exposed", True,
        e["native_output"]["n_eff_per_node_canonical"] is not None,
        json.dumps(e["native_output"]["n_eff_per_node_canonical"]))

# ---------------------------------------------------------- IR-04 temporal
def ir04():
    A = {"assumption_id": "rv-A", "category": "material_availability_compatibility",
         "original_formulation": "stock of gaskets covers one winter",
         "calibration_interval": {"start": "2020-01-01", "end": "2025-12-31"},
         "last_verified": {"date": "2024-06-01", "conditions": {"gaskets": 400}},
         "evidence": ["rv-count-2024"], "dependents": ["rv-calc-1"],
         "expiry_conditions": [{"variable": "gaskets", "op": "<", "threshold": 50,
                                "basis": "below 50 the winter reserve fails"}]}
    def obs(v, d, grade="MEASURED_PRESENT", source="rv-count"):
        return {"gaskets": {"value": v, "as_of": d, "grade": grade, "source": source}}
    r = RV.revalidate(A, obs(20, "2023-01-01"), "2025-06-01")
    rep("IR-04 crossed, measured, predates verification -> REVALIDATE", True,
        r["verdict"] == RV.REQUIRES_REVALIDATION, r["verdict"])
    r = RV.revalidate(A, obs(20, "2025-03-01"), "2025-06-01")
    rep("IR-04 crossed, measured, fresh -> INVALIDATED", True,
        r["verdict"] == RV.INVALIDATED and r["followup_events"], r["verdict"])
    r = RV.revalidate(A, obs(20, "2030-01-01"), "2025-06-01")
    rep("IR-04 future-dated observation refused -> UNRESOLVED", True,
        r["verdict"] == RV.UNRESOLVED, r["conditions"][0]["why"])
    r = RV.revalidate(A, obs(300, "2025-03-01"), "2025-06-01")
    rep("IR-04 within bounds, measured, fresh -> APPLICABLE", True,
        r["verdict"] == RV.APPLICABLE, r["verdict"])
    r = RV.revalidate(A, obs(300, "2025-03-01"), "2026-06-01")
    rep("IR-04 past cal-end, stale obs -> REVALIDATE (age noted, not invalidated)", True,
        r["verdict"] == RV.REQUIRES_REVALIDATION and any("age alone" in n for n in r["notes"]),
        "%s | %s" % (r["verdict"], r["notes"]))
    r = RV.revalidate(A, obs(20, "2026-03-01"), "2026-06-01")
    rep("IR-04 past cal-end, crossed on post-interval measured obs -> INVALIDATED", True,
        r["verdict"] == RV.INVALIDATED, r["verdict"])
    r = RV.revalidate(A, obs(20, "2025-03-01", grade="UNMEASURED"), "2025-06-01")
    rep("IR-04 crossed on UNMEASURED -> REVALIDATE not INVALIDATED", True,
        r["verdict"] == RV.REQUIRES_REVALIDATION, r["verdict"])
    r = RV.revalidate(A, obs(20, "2025-03-01", grade="MEASURED_DISCARDED"), "2025-06-01")
    rep("IR-04 crossed on MEASURED_DISCARDED", True, r["verdict"] == RV.INVALIDATED,
        "%s -- a DISCARDED measurement counts as evidence" % r["verdict"])
    r = RV.revalidate(A, obs(20, "2025-03-01", source=None), "2025-06-01")
    rep("IR-04 measured grade but no source -> REVALIDATE", True,
        r["verdict"] == RV.REQUIRES_REVALIDATION, r["verdict"])
    r = RV.revalidate(A, obs(20, "2024-06-01"), "2025-06-01")
    rep("IR-04 obs exactly at last_verified counts fresh", True,
        r["verdict"] == RV.INVALIDATED, r["verdict"])
    r = RV.revalidate(dict(A, expiry_conditions=[]), {}, "2025-06-01")
    rep("IR-04 no conditions -> UNRESOLVED (not retained on acceptance)", True,
        r["verdict"] == RV.UNRESOLVED, r["verdict"])
    r = RV.revalidate(A, {}, "2025-06-01")
    rep("IR-04 unobserved condition -> UNRESOLVED", True, r["verdict"] == RV.UNRESOLVED,
        r["verdict"])
    # aggregation: UNRESOLVED + INVALIDATED -> INVALIDATED; APPLICABLE + UNRESOLVED -> UNRESOLVED
    A2 = dict(A, expiry_conditions=A["expiry_conditions"] + [
        {"variable": "sealant", "op": "<", "threshold": 10, "basis": "rv"}])
    r = RV.revalidate(A2, obs(20, "2025-03-01"), "2025-06-01")
    rep("IR-04 aggregation keeps worst (INVALIDATED over UNRESOLVED)", True,
        r["verdict"] == RV.INVALIDATED, r["verdict"])
    r = RV.revalidate(A2, obs(300, "2025-03-01"), "2025-06-01")
    rep("IR-04 aggregation UNRESOLVED over APPLICABLE", True,
        r["verdict"] == RV.UNRESOLVED, r["verdict"])
    # dependents listed only when not APPLICABLE
    rep("IR-04 dependents gated on verdict", True,
        RV.revalidate(A, obs(300, "2025-03-01"), "2025-06-01")["dependents_to_review"] == []
        and RV.revalidate(A, obs(20, "2025-03-01"), "2025-06-01")["dependents_to_review"] == ["rv-calc-1"],
        "ok")

# ---------------------------------------------------------- IR-05 fidelity
def ir05():
    reg = R.by_id()
    # dispatch one applicable event per instrument; compare native_output to direct call
    fm = D._module("Simulators", "declared-frame/v2/check_frame.py")
    fa = {"boundary": "b1", "horizon": "h", "who_counts": "w", "sign_source": "s",
          "logic": "deductive", "observer_access": "direct"}
    fb = dict(fa, boundary="b2")
    ev = {"event_id": "rv-f1", "type": "BOUNDARY_TRANSFER", "payload": {"frame_a": fa, "frame_b": fb}}
    env = [e for e in D.dispatch(ev)["envelopes"] if e["instrument_id"] == "ri03.declared_frame"][0]
    direct = fm.compare(fa, fb)
    rep("IR-05 ri03 native == direct compare()", True,
        env["native_output"] == {"verdict": direct[0], "why": direct[1]},
        "native=%s" % json.dumps(env["native_output"]))
    cm = D._module("Simulators", "term-drift-citation/citation.py")
    cit = {"term": "capacity", "source": "rv-p", "referent_at_measurement": "nameplate",
           "load_bearing": ["sizing"], "present_referent": "delivered",
           "load_bearing_now": "REMOVED", "status": "CARRIED", "declared_by": "rv"}
    ev = {"event_id": "rv-f2", "type": "TERM_TRANSLATION", "payload": {"citation": cit}}
    env = [e for e in D.dispatch(ev)["envelopes"] if e["instrument_id"] == "ri04.citation_transfer"][0]
    direct = cm.Citation(**cit).transfers()
    rep("IR-05 ri04 native == direct transfers()", True, env["native_output"] == direct,
        "native verdict=%s finding=%s" % (direct.get("verdict"), env["finding"]["state"]))
    # ri01: envelope 'native_output' vs the instrument's actual native return
    em = D._module("Simulators", "effective-redundancy-audit/effective_redundancy.py")
    ev = {"event_id": "rv-f3", "type": "CLAIM_SUPPORT", "payload": {"sources": [
        {"id": "a", "shared_nodes": ["x"]}, {"id": "b", "shared_nodes": ["x", "y"]},
        {"id": "c", "shared_nodes": ["y"]}]}}
    env = [e for e in D.dispatch(ev)["envelopes"] if e["instrument_id"] == "ri01.effective_redundancy"][0]
    native = env["native_output"]
    rep("IR-05 ri01 'native_output' is adapter-built", True,
        set(native) == {"n_nominal", "n_eff", "groups", "collapsed", "undeclared",
                        "n_eff_per_node_canonical"}
        and not isinstance(native, (int, float)),
        "Case.n_eff returns a number; envelope carries adapter dict: keys=%s" % sorted(native))
    # ri06: native built by adapter; evidence_basis carried in 6th field
    rm = D._module("method-layer", "premise-traceability/register_map.py")
    lay = {"measurand": "rv-cap", "range": "site A", "instrument": "rv", "grade": "UNMEASURED",
           "resolution": 1}
    ev = {"event_id": "rv-f4", "type": "ABSENCE_INFERENCE",
          "payload": {"layer": lay, "asserted": "absent"}}
    env = [e for e in D.dispatch(ev)["envelopes"] if e["instrument_id"] == "ri06.register_grade"][0]
    direct = rm.load_layer(lay)
    rep("IR-05 ri06 'native_output' is adapter-built, evidence_basis from layer", True,
        env["native_output"].get("grade") == direct.grade.value
        and env["evidence_basis"] == "UNMEASURED"
        and set(env["native_output"]) == {"grade", "layer_state", "blanks", "asserted"},
        "native keys=%s basis=%s" % (sorted(env["native_output"]), env["evidence_basis"]))
    # every registered envelope: provenance and revalidation fields populated?
    import fixtures as F
    empty_prov, empty_reval, intact = 0, 0, True
    n = 0
    for fev in F.EVENTS:
        for e in D.dispatch(F.strip(fev))["envelopes"]:
            n += 1
            if e["evidence_provenance"] == {"items": [], "gate": []}:
                empty_prov += 1
            if e["revalidation_requirements"] == []:
                empty_reval += 1
            intact = intact and E.native_intact(e)
    rep("IR-05 provenance/revalidation fields never populated via dispatch", True,
        empty_prov == n and empty_reval == n and n > 0,
        "%d/%d envelopes empty provenance, %d/%d empty revalidation_requirements"
        % (empty_prov, n, empty_reval, n))
    rep("IR-05 envelope does not alter what adapter handed it (native_intact)", True,
        intact, "n=%d" % n)
    # ri05 revalidation: verdict REQUIRES_REVALIDATION yet revalidation_requirements []
    ev = copy.deepcopy(F.by_id("syn-09-still-valid"))
    ev["payload"] = dict(ev["payload"], observations=F.obs(300, "2025-03-01"), as_of="2026-06-01")
    env = [e for e in D.dispatch(F.strip(ev))["envelopes"]
           if e["instrument_id"] == "ri05.assumption_revalidation"][0]
    rep("IR-05 ri05 verdict REVALIDATE but envelope revalidation_requirements empty", True,
        env["native_output"]["verdict"] == "REQUIRES_REVALIDATION"
        and env["revalidation_requirements"] == [],
        "verdict=%s revalidation_requirements=%s"
        % (env["native_output"]["verdict"], env["revalidation_requirements"]))
    # ri07 sourced: native gate rows are adapter strings, not the gate's objects
    sm = D._module("Simulators", "tools/sourced.py")
    ev = {"event_id": "rv-f5", "type": "PREMISE_PROMOTION",
          "payload": {"layer_a": {"measurand": "m", "range": "r", "instrument": "i",
                                  "grade": "MEASURED_PRESENT", "resolution": 1},
                      "layer_b": {"measurand": "m", "range": "r", "instrument": "i",
                                  "grade": "MEASURED_PRESENT", "resolution": 1},
                      "evidence": [{"value": "42", "source_text": "yield 42 t",
                                    "locator": {"doc": "rv-doc", "line_no": 3},
                                    "span": [6, 8]}]}}
    env = [e for e in D.dispatch(ev)["envelopes"] if e["instrument_id"] == "ri07.sourced_gate"][0]
    loc = sm.Locator("rv-doc", 3)
    direct = sm.gate(sm.Sourced("42", "yield 42 t", loc, span=(6, 8)))
    rep("IR-05 ri07.sourced native is adapter strings over gate()", True,
        env["native_output"] == {"gate": ["PASS"]} and direct is not None,
        "native=%s direct type=%s" % (env["native_output"], type(direct).__name__))
    # ri02: rows adapter-built
    ev = F.strip(F.by_id("syn-02-vintage"))
    env = [e for e in D.dispatch(ev)["envelopes"] if e["instrument_id"] == "ri02.vintage_as_of"][0]
    rep("IR-05 ri02 'native_output' adapter-built rows", True,
        set(env["native_output"]) == {"as_of", "rows", "operand_releases"},
        "keys=%s" % sorted(env["native_output"]))

# ---------------------------------------------------------- IR-06 routing completeness
def ir06():
    reg = R.by_id()
    # independent reference: my own events, my own hand-computed expectations
    cases = [
        ({"event_id": "rv-c1", "type": "CLAIM_SUPPORT",
          "payload": {"sources": [{"id": "a", "shared_nodes": ["x"]},
                                  {"id": "b", "shared_nodes": ["x"]}]}},
         {"ri01.effective_redundancy"}),
        ({"event_id": "rv-c2", "type": "CLAIM_SUPPORT",
          "payload": {"sources": [{"id": "a", "shared_nodes": ["x"]}]}},
         set()),  # len<2: reference says NOT applicable
        ({"event_id": "rv-c3", "type": "TERM_RENAME", "payload": {"citation": {}}},
         {"ri04.citation_transfer"}),
        ({"event_id": "rv-c4", "type": "PREMISE_PROMOTION",
          "payload": {"layer_a": 1, "layer_b": 2,
                      "evidence": [{"value": "1", "source_text": "s 1",
                                    "locator": {"doc": "d", "line_no": 1}, "span": [2, 3]}]}},
         {"ri07.register_join", "ri07.sourced_gate"}),
        ({"event_id": "rv-c5", "type": "ASSUMPTION_INVALIDATED",
          "payload": {"dependents": ["rv-x"]}},
         {"ri05.dependent_review"}),
    ]
    ok = True
    det = []
    for ev, exp in cases:
        got = D.evaluate(D.dispatch(ev), exp)
        det.append((ev["event_id"], got))
        ok = ok and not got["missed"] and not got["unnecessary"]
    rep("IR-06 independent reference: correct activations", True, ok, json.dumps(det))
    # missed activation shown against reference (clause typo)
    bad = copy.deepcopy(R.INSTRUMENTS)
    for i in bad:
        if i["id"] == "ri01.effective_redundancy":
            i["when"] = [{"field": "type", "op": "==", "value": "CLAIM_SUPORT"}]
    got = D.evaluate(D.dispatch(cases[0][0], registry=bad), cases[0][1])
    rep("IR-06 missed activation demonstrated by reference", True,
        got["missed"] == ["ri01.effective_redundancy"], json.dumps(got))
    # unnecessary activation
    bad = copy.deepcopy(R.INSTRUMENTS)
    for i in bad:
        if i["id"] == "ri04.citation_transfer":
            i["when"] = [{"field": "type", "op": "exists"}]
    got = D.evaluate(D.dispatch(cases[0][0], registry=bad), cases[0][1])
    rep("IR-06 incorrect activation shown as unnecessary", True,
        "ri04.citation_transfer" in got["unnecessary"], json.dumps(got))
    # execution of everything activated says nothing about completeness:
    rec = D.dispatch(cases[0][0])
    no_completeness_field = not any("complet" in k.lower() for k in rec)
    all_exec = all(r["status"] in ("EXECUTED", "NOT_APPLICABLE") for r in rec["records"])
    rep("IR-06 full execution carries no completeness claim", True,
        no_completeness_field and all_exec,
        "record keys=%s" % sorted(rec))
    # duplicate registry entry: same id twice -> both execute; evaluate() sets hide it
    dup = [reg["ri01.effective_redundancy"], reg["ri01.effective_redundancy"]]
    rec = D.dispatch(cases[0][0], registry=dup)
    n_run = sum(1 for r in rec["records"] if r["status"] == "EXECUTED")
    rep("IR-06 duplicate id runs twice, evaluate() set collapses it", True,
        n_run == 2 and len(D.applicable(rec)) == 1,
        "executed=%d applicable_set=%d" % (n_run, len(D.applicable(rec))))

# ---------------------------------------------------------- IR-07 evidence basis
def ir07():
    reg = R.by_id()
    import fixtures as F
    # default: no 6th field -> NOT_DECLARED, never UNMEASURED
    ev = F.strip(F.by_id("syn-03-boundary"))
    env = D.dispatch(ev)["envelopes"][0]
    rep("IR-07 unset evidence_basis is NOT_DECLARED, distinct from UNMEASURED", True,
        env["evidence_basis"] == E.NOT_DECLARED and env["evidence_basis"] != E.UNMEASURED,
        env["evidence_basis"])
    # ri06 assigns the layer's own grade (present in the input)
    for g in ("MEASURED_ABSENT", "UNMEASURED", "MEASURED_PRESENT"):
        lay = {"measurand": "rv", "range": "r", "instrument": "i", "grade": g, "resolution": 1}
        env = D.dispatch({"event_id": "rv-e", "type": "ABSENCE_INFERENCE",
                          "payload": {"layer": lay, "asserted": "absent"}})["envelopes"][0]
        rep("IR-07 ri06 basis == grade in input (%s)" % g, True,
            env["evidence_basis"] == g, env["evidence_basis"])
    # envelope does NOT check a claimed basis against evidence: synthetic adapter lies
    liar = {"id": "rv.liar", "ri": "RV", "repo": "method-layer",
            "path": "experimental/instrument-dispatch/registry.py", "pin": None,
            "finder_entry": None, "function": "rv",
            "when": [{"field": "type", "op": "==", "value": "L"}],
            "requires": [], "vocabulary": "rv",
            "adapter": lambda p, m, **k: ({}, E.PRESENT, "s", "o", [],
                                          {"evidence_basis": "MEASURED_PRESENT"}),
            "state_map": "rv", "absence_observable": True, "observability_reason": "rv"}
    env = D.dispatch({"event_id": "rv-l", "type": "L", "payload": {}}, [liar])["envelopes"][0]
    rep("IR-07 envelope accepts basis with zero evidence items (no check)", True,
        env["evidence_basis"] == "MEASURED_PRESENT"
        and env["evidence_provenance"] == {"items": [], "gate": []},
        "basis=%s provenance=%s" % (env["evidence_basis"], env["evidence_provenance"]))
    # ri06 invalid assertion refused loudly, no finding
    lay = {"measurand": "rv", "range": "r", "instrument": "i", "grade": "UNMEASURED",
           "resolution": 1}
    rec = D.dispatch({"event_id": "rv-v", "type": "ABSENCE_INFERENCE",
                      "payload": {"layer": lay, "asserted": "undetermined"}})
    env = rec["envelopes"][0]
    rep("IR-07 assertion outside vocabulary -> EXECUTION_FAILED, no finding", True,
        env["execution"] == "EXECUTION_FAILED" and env["finding"] is None,
        env["execution"])
    # measurement_validity default
    ev = F.strip(F.by_id("syn-03-boundary"))
    env = D.dispatch(ev)["envelopes"][0]
    rep("IR-07 measurement_validity defaults NOT_DECLARED", True,
        env["measurement_validity"] == {"state": "NOT_DECLARED"},
        json.dumps(env["measurement_validity"]))

for fn in (ir02, ir03, ir04, ir05, ir06, ir07):
    try:
        fn()
    except Exception as exc:
        rep(fn.__name__ + " HARNESS-ERROR", False, None, "%s: %s" % (type(exc).__name__, exc))

for o in OUT:
    print("%-64s ran=%-5s fired=%-5s %s" % (o["test"], o["ran"], o["fired"], o["detail"]))
print("\ntotal=%d ran=%d" % (len(OUT), sum(o["ran"] for o in OUT)))
