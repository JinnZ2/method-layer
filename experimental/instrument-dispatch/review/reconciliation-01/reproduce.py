#!/usr/bin/env python3
"""Implementer-side reproduction of reviewer-claimed defects against frozen 4d62424.
Each probe states EXPECTED (contract behaviour) and OBSERVED. REPRODUCED means the
observed behaviour departs from expected as the reviewer claimed. Run:
  SIMULATORS_PATH=... python3 reproduce.py ROOT_OF_instrument-dispatch"""
import json, math, os, shutil, subprocess, sys, tempfile

ROOT = os.path.abspath(sys.argv[1])
sys.path.insert(0, ROOT)
import dispatcher as D, envelope as E, registry as R, revalidation as RV, locate as L  # noqa

REG = R.by_id()
out = []


def probe(pid, claims, expected, fn):
    try:
        observed, reproduced = fn()
    except Exception as exc:
        observed, reproduced = "%s: %s" % (type(exc).__name__, exc), None
    out.append({"id": pid, "claims": claims, "expected": expected, "observed": observed,
                "status": {True: "REPRODUCED", False: "NOT_REPRODUCED",
                           None: "PROBE_ERROR"}[reproduced]})


def ri01(sources):
    rec = D.dispatch({"event_id": "r", "type": "CLAIM_SUPPORT", "payload": {"sources": sources}},
                     [REG["ri01.effective_redundancy"]])
    env = rec["envelopes"][0]
    return env["finding"]["state"] if env["finding"] else env["execution"], env["native_output"]


def local(iid, adapter, typ="RC"):
    return {"id": iid, "ri": "RC", "repo": "method-layer",
            "path": "experimental/instrument-dispatch/registry.py", "pin": None,
            "finder_entry": None, "function": "p", "requires": [], "vocabulary": "p",
            "when": [{"field": "type", "op": "==", "value": typ}], "adapter": adapter,
            "absence_observable": True, "observability_reason": "p"}


A = {"assumption_id": "x", "category": "transportation_substitution_capacity",
     "original_formulation": "f", "calibration_interval": {"start": "2020-01-01", "end": "2025-12-31"},
     "last_verified": {"date": "2024-06-01", "conditions": {}}, "evidence": [], "dependents": ["d"],
     "expiry_conditions": [{"variable": "v", "op": "<", "threshold": 250, "basis": "b"}]}


def ob(v, d):
    return {"v": {"value": v, "as_of": d, "grade": "MEASURED_PRESENT", "source": "s"}}


# --- baseline harness
def p_unreach():
    tmp = tempfile.mkdtemp()
    shutil.copytree(ROOT, os.path.join(tmp, "x", "y"))
    r = subprocess.run([sys.executable, os.path.join(tmp, "x", "y", "baseline_check.py")],
                       capture_output=True, text=True, cwd=tmp)
    shutil.rmtree(tmp)
    return "rc=%d %s" % (r.returncode, r.stdout.strip()[-60:]), r.returncode == 0
probe("REC-01", "P:F02 M:IR-01-F3", "unreachable baseline -> nonzero exit (failure to reproduce)", p_unreach)


def p_discovery():
    env = dict(os.environ); env.pop("SIMULATORS_PATH", None)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "baseline_check.py")],
                       capture_output=True, text=True, env=env)
    last = r.stdout.strip().splitlines()[-1]
    fix_sees = L.simulators_root() is not None
    return "fix-side sibling found=%s; %s" % (fix_sees, last), fix_sees and "skipped: 0" not in last
probe("REC-02", "P:F04", "both sides discover Simulators the same way", p_discovery)

# --- RI-01 input integrity
probe("REC-03", "P:F16", "shared_nodes: null -> UNKNOWN (undeclared)",
      lambda: (lambda s: (s[0], s[0] != E.UNKNOWN))(ri01([{"id": "a", "shared_nodes": None},
                                                         {"id": "b", "shared_nodes": []}])))
probe("REC-04", "P:F17", "duplicate source id refused or reported, not a manufactured collapse",
      lambda: (lambda s: ("%s groups=%s" % (s[0], s[1]["groups"]), s[0] == E.PRESENT))(
          ri01([{"id": "s1", "shared_nodes": ["a"]}, {"id": "s1", "shared_nodes": ["b"]}])))
probe("REC-05", "K:F-06", "bare string shared_nodes refused, not iterated per character",
      lambda: (lambda s: ("%s groups=%s" % (s[0], s[1]["groups"]), s[0] == E.PRESENT))(
          ri01([{"id": "a", "shared_nodes": "lab-K"}, {"id": "b", "shared_nodes": "lab-Z"}])))


# --- downstream failure
def p_followup():
    parent = local("rc.parent", lambda p, m: ({"followup_events": [{"no_type": 1}]},
                                              E.PRESENT, "done", "done", []))
    rec = D.dispatch({"event_id": "r", "type": "RC", "payload": {}}, [parent])
    st = rec["records"][0]["status"]
    return st, st != E.EXEC_OK
probe("REC-06", "M:IR02-F1 M:IR-06-1 P:F11(rel)", "malformed follow-up leaves parent EXECUTED",
      p_followup)


def p_badstate():
    a = local("rc.bad", lambda p, m: ({"payload": "native"}, "NOT_A_STATE", "x", "x", []))
    env = D.dispatch({"event_id": "r", "type": "RC", "payload": {}}, [a])["envelopes"][0]
    return "%s native=%r" % (env["execution"], env["native_output"]), env["native_output"] is None
probe("REC-07", "P:F11", "invalid adapter state keeps native output in the failure record", p_badstate)


def p_relation():
    lay = {"measurand": "m1", "range": "r", "instrument": "i", "grade": "MEASURED_PRESENT",
           "resolution": 1}
    rel = {"from_measurand": "m1", "to_measurand": "m2", "declared_by": "x", "basis": "b"}
    rec = D.dispatch({"event_id": "r", "type": "PREMISE_PROMOTION",
                      "payload": {"layer_a": lay, "layer_b": dict(lay, measurand="m2"),
                                  "relations": [rel]}}, [REG["ri07.register_join"]])
    env = rec["envelopes"][0]
    msg = "; ".join(env["unresolved_conditions"])
    return "%s %s" % (env["execution"], msg[:80]), "from_dict" in msg
probe("REC-08", "M:IR-05-F1", "a declared Relation is passed to can_join", p_relation)

# --- revalidation temporal
probe("REC-09", "P:F20 M:IR-04-F1", "last_verified after as_of is flagged or refused",
      lambda: (lambda r: ("%s notes=%s" % (r["verdict"], r["notes"]),
                          not any("last_verified" in n for n in r["notes"])))(
          RV.revalidate(dict(A, last_verified={"date": "2030-01-01", "conditions": {}}),
                        ob(300, "2025-01-01"), "2025-06-01")))
probe("REC-10", "M:IR-04-F1", "evidence older than last_verified is not fresh, even past cal_end",
      lambda: (lambda r: (r["verdict"], r["verdict"] == RV.APPLICABLE))(
          RV.revalidate(dict(A, last_verified={"date": "2026-03-01", "conditions": {}}),
                        ob(300, "2026-01-15"), "2026-06-01")))
probe("REC-11", "M:IR-04-F2", "inverted calibration interval refused",
      lambda: (lambda r: (r["verdict"], True))(
          RV.revalidate(dict(A, calibration_interval={"start": "2026-01-01", "end": "2020-01-01"}),
                        ob(300, "2025-01-01"), "2025-06-01")))
probe("REC-12", "M:IR-07-F3", "NaN observation refused, not APPLICABLE",
      lambda: (lambda r: (r["verdict"], r["verdict"] == RV.APPLICABLE))(
          RV.revalidate(A, ob(float("nan"), "2025-01-01"), "2025-06-01")))
probe("REC-13", "K:F-08", "(contract) MEASURED_DISCARDED evidence invalidates?",
      lambda: (lambda r: (r["verdict"], r["verdict"] == RV.INVALIDATED))(
          RV.revalidate(A, {"v": {"value": 100, "as_of": "2025-01-01",
                                  "grade": "MEASURED_DISCARDED", "source": "s"}}, "2025-06-01")))


# --- routing
def p_dup():
    a = local("rc.dup", lambda p, m: ({}, E.PRESENT, "x", "x", []))
    rec = D.dispatch({"event_id": "r", "type": "RC", "payload": {}}, [a, a])
    ev = D.evaluate(rec, ["rc.dup"])
    return "executions=%d evaluate=%s" % (len(rec["envelopes"]), ev), \
        len(rec["envelopes"]) == 2 and ev["correct"] == ["rc.dup"]
probe("REC-14", "K:F-11", "duplicate registry id refused or exposed by evaluate", p_dup)
probe("REC-15", "P:F30", "items missing the key do not count as a distinct value",
      lambda: (lambda h: ("holds=%s" % h, h))(D.clause_holds(
          {"payload": {"xs": [{"k": "a"}, {}]}},
          {"field": "payload.xs", "op": "distinct>=", "value": 2, "key": "k"})))


# --- envelope fields
def p_reval_fields():
    rec = D.dispatch({"event_id": "r", "type": "INHERITED_ASSUMPTION",
                      "payload": {"record": dict(A, last_verified={"date": "2024-06-01", "conditions": {}}),
                                  "observations": ob(300, "2023-01-01"), "as_of": "2025-06-01"}},
                     [REG["ri05.assumption_revalidation"]])
    env = rec["envelopes"][0]
    return "outcome=%s revalidation_requirements=%s provenance=%s" % (
        env["assessment_outcome"], env["revalidation_requirements"],
        env["evidence_provenance"]), \
        env["assessment_outcome"] == RV.REQUIRES_REVALIDATION and not env["revalidation_requirements"]
probe("REC-16", "P:F25 M:IR-05-F3 M:IR-07-F4 K:F-10",
      "REQUIRES_REVALIDATION verdict populates revalidation_requirements; evidence populates provenance",
      p_reval_fields)
probe("REC-17", "P:F37", "undeclared operating boundaries read NOT_DECLARED, not UNKNOWN",
      lambda: (lambda e: (e["operating_boundaries"], e["operating_boundaries"] == {"state": E.UNKNOWN}))(
          E.wrap("i", "v", "e", [], [], E.finding(E.PRESENT, "x"))))


def p_failed_absent():
    try:
        E.wrap("i", "v", "e", [], [], E.finding(E.ESTABLISHED_ABSENT, "x"),
               execution=E.EXEC_FAILED)
        return "accepted", True
    except E.EnvelopeError as exc:
        return "refused: %s" % exc, False
probe("REC-18", "M:IR02-F2", "(contract) a failed execution carrying an absence finding is refused",
      p_failed_absent)

for o in out:
    print("%-7s %-11s %-38s %s" % (o["id"], o["status"], o["claims"], o["observed"]))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reproduce_results.json"), "w"), indent=1)
