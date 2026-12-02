#!/usr/bin/env python3
"""K3 independent verification probes for reconciliation-01 claims.
My own fixtures (rv-), should-fire + should-not-fire arms. Repos untouched."""
import json, os, shutil, subprocess, sys, tempfile

ID = os.environ.get("ID_PATH", "<METHOD-LAYER-CHECKOUT>/experimental/instrument-dispatch")  # set to your checkout
sys.path.insert(0, ID)
import dispatcher as D, envelope as E, registry as R, revalidation as RV

OUT = []
def rep(tid, ran, fired, detail):
    OUT.append((tid, ran, fired, detail))
    print("%-58s ran=%-5s fired=%-5s %s" % (tid, ran, fired, detail))

REG = R.by_id()

def local(iid, adapter, typ="RV"):
    return {"id": iid, "ri": "RV", "repo": "method-layer",
            "path": "experimental/instrument-dispatch/registry.py", "pin": None,
            "finder_entry": None, "function": "p", "requires": [], "vocabulary": "p",
            "when": [{"field": "type", "op": "==", "value": typ}], "adapter": adapter,
            "absence_observable": True, "observability_reason": "p"}

def ri01(sources):
    rec = D.dispatch({"event_id": "r", "type": "CLAIM_SUPPORT",
                      "payload": {"sources": sources}}, [REG["ri01.effective_redundancy"]])
    env = rec["envelopes"][0]
    return env["finding"]["state"], env["native_output"]

# REC-01: unreachable baseline exits 0 (standalone copy, no git history)
tmp = tempfile.mkdtemp()
shutil.copytree(ID, os.path.join(tmp, "x", "y"))
r = subprocess.run([sys.executable, os.path.join(tmp, "x", "y", "baseline_check.py")],
                   capture_output=True, text=True, cwd=tmp)
rep("REC-01 unreachable baseline exits nonzero? (should fire: it doesn't)",
    True, r.returncode == 0 and "BASELINE_NOT_REACHABLE" in r.stdout,
    "rc=%d" % r.returncode)
shutil.rmtree(tmp)

# REC-03: null vs missing key (both arms)
st, _ = ri01([{"id": "n1", "shared_nodes": None}, {"id": "n2", "shared_nodes": []}])
st2, n2 = ri01([{"id": "n1"}, {"id": "n2", "shared_nodes": []}])
rep("REC-03 null reads declared-empty / missing reads UNKNOWN", True,
    st == E.EXCLUDED and st2 == E.UNKNOWN, "null->%s missing->%s" % (st, st2))

# REC-04: duplicate id manufactures collapse (fire) / distinct ids control
st, nat = ri01([{"id": "dup", "shared_nodes": ["nA"]}, {"id": "dup", "shared_nodes": ["nB"]}])
st2, _ = ri01([{"id": "d1", "shared_nodes": ["nA"]}, {"id": "d2", "shared_nodes": ["nB"]}])
rep("REC-04 duplicate id -> PRESENT collapse / distinct ids -> EXCLUDED", True,
    st == E.PRESENT and nat["groups"] == [["dup", "dup"]] and st2 == E.EXCLUDED,
    "dup->%s %s" % (st, nat["groups"]))

# REC-06: malformed follow-up erases completed parent finding (fire);
# well-formed follow-up (control); string follow-up (fire2); sibling survives
ok_sib = local("rv.sib", lambda p, m, **k: ({"sib": 1}, E.PRESENT, "s", "s", []))
def mkparent(fu):
    return local("rv.parent", lambda p, m, **k: ({"followup_events": [fu], "done": 1},
                                                 E.PRESENT, "done", "done", []))
rec = D.dispatch({"event_id": "r", "type": "RV", "payload": {}},
                 [mkparent({"missing": "type"}), ok_sib])
envs = {e["instrument_id"]: e for e in rec["envelopes"]}
fire1 = (rec["records"][0]["status"] == "EXECUTION_FAILED"
         and envs["rv.parent"]["finding"] is None
         and envs["rv.sib"]["finding"]["state"] == E.PRESENT)
rec2 = D.dispatch({"event_id": "r", "type": "RV", "payload": {}},
                  [mkparent({"type": "WELL_FORMED"})])
ctrl = rec2["records"][0]["status"] == "EXECUTED"
rec3 = D.dispatch({"event_id": "r", "type": "RV", "payload": {}},
                  [mkparent("JUST_A_STRING")])
fire2 = rec3["records"][0]["status"] == "EXECUTION_FAILED"
rep("REC-06 malformed follow-up erases completed parent; control intact", True,
    fire1 and ctrl and fire2,
    "fire=%s ctrl=%s fire2=%s" % (fire1, ctrl, fire2))

# REC-07: adapter completed, invalid finding state -> native output erased (fire);
# valid state keeps native (control)
bad = local("rv.bad", lambda p, m, **k: ({"completed": "native"}, "NOT_A_STATE", "x", "x", []))
good = local("rv.good", lambda p, m, **k: ({"completed": "native"}, E.PRESENT, "x", "x", []))
envb = D.dispatch({"event_id": "r", "type": "RV", "payload": {}}, [bad])["envelopes"][0]
envg = D.dispatch({"event_id": "r", "type": "RV", "payload": {}}, [good])["envelopes"][0]
rep("REC-07 completed native erased on invalid state; control keeps it", True,
    envb["execution"] == "EXECUTION_FAILED" and envb["native_output"] is None
    and envg["native_output"] == {"completed": "native"},
    "bad native=%r good native=%r" % (envb["native_output"], envg["native_output"]))

# REC-09/10: temporal inversions
A = {"assumption_id": "rv", "category": "legal_institutional_access",
     "original_formulation": "permit window remains open",
     "calibration_interval": {"start": "2020-01-01", "end": "2025-12-31"},
     "last_verified": {"date": "2024-06-01", "conditions": {}}, "evidence": ["rv"],
     "dependents": ["rv-c"], "expiry_conditions": [{"variable": "v", "op": "<",
                                                    "threshold": 250, "basis": "rv"}]}
def ob(v, d): return {"v": {"value": v, "as_of": d, "grade": "MEASURED_PRESENT", "source": "rv"}}
r = RV.revalidate(dict(A, last_verified={"date": "2030-01-01", "conditions": {}}),
                  ob(300, "2025-01-01"), "2025-06-01")
rep("REC-09 last_verified after as_of: flagged? (should fire: unflagged)", True,
    not any("last_verified" in n for n in r["notes"]), "verdict=%s notes=%s" % (r["verdict"], r["notes"]))
r = RV.revalidate(dict(A, last_verified={"date": "2026-03-01", "conditions": {}}),
                  ob(300, "2026-01-15"), "2026-06-01")
rep("REC-10 pre-verification evidence fresh past cal_end -> APPLICABLE", True,
    r["verdict"] == RV.APPLICABLE, r["verdict"])
# REC-11: inverted interval accepted (probe caveat: re-implemented to assert no refusal)
try:
    r = RV.revalidate(dict(A, calibration_interval={"start": "2026-01-01",
                                                    "end": "2020-01-01"}),
                      ob(300, "2025-01-01"), "2025-06-01")
    rep("REC-11 inverted calibration interval accepted (no refusal)", True,
        r["verdict"] == RV.APPLICABLE, r["verdict"])
except RV.RecordError as exc:
    rep("REC-11 inverted calibration interval accepted (no refusal)", True, False,
        "refused: %s" % exc)
# REC-12: NaN direct AND via the JSON CLI boundary
r = RV.revalidate(A, ob(float("nan"), "2025-01-01"), "2025-06-01")
ev_path = os.path.join(tempfile.mkdtemp(), "ev.json")
ev = {"event_id": "rv-nan", "type": "INHERITED_ASSUMPTION",
      "payload": {"record": A, "observations": ob(float("nan"), "2025-01-01"),
                  "as_of": "2025-06-01"}}
open(ev_path, "w").write(json.dumps(ev))  # python json emits NaN token
rr = subprocess.run([sys.executable, os.path.join(ID, "dispatcher.py"), ev_path],
                    capture_output=True, text=True, env=dict(os.environ))
cli_state = None
if rr.returncode == 0:
    for e in json.loads(rr.stdout)["envelopes"]:
        if e["instrument_id"] == "ri05.assumption_revalidation":
            cli_state = e["finding"]["state"]
rep("REC-12 NaN -> APPLICABLE direct; reachable via CLI JSON boundary", True,
    r["verdict"] == RV.APPLICABLE and cli_state == "ESTABLISHED_ABSENT",
    "direct=%s cli=%s" % (r["verdict"], cli_state))

# REC-17 / REC-18: envelope defaults and failed-finding admission
e = E.wrap("i", "v", "e", [], [], E.finding(E.PRESENT, "x"))
rep("REC-17 undeclared operating_boundaries reads UNKNOWN (not NOT_DECLARED)", True,
    e["operating_boundaries"] == {"state": "UNKNOWN"}, json.dumps(e["operating_boundaries"]))
try:
    E.wrap("i", "v", "e", [], [], E.finding(E.ESTABLISHED_ABSENT, "x"), execution=E.EXEC_FAILED)
    acc = True
except E.EnvelopeError:
    acc = False
rep("REC-18 failed envelope may carry an absence finding (admitted)", True, acc,
    "accepted" if acc else "refused")

print("\ntotal=%d" % len(OUT))
