#!/usr/bin/env python3
"""
selftest -- the work order's validation list (section 7), every item a check.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only.

Software execution success and methodological detection success are counted
SEPARATELY (work order 7): `exec` checks ask whether the code ran and produced a
well-formed record; `detect` checks ask whether the instrument separated a
known-positive from a known-negative. Simulators-backed checks are skipped
(and counted as skipped) when Simulators is not reachable, so this passes in
method-layer CI with the skipped count printed.

    python3 selftest.py
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import correspondence as C   # noqa: E402
import dispatcher as D       # noqa: E402
import envelope as E         # noqa: E402
import find as FND           # noqa: E402
import fixtures as F         # noqa: E402
import locate as L           # noqa: E402
import registry as R         # noqa: E402
import revalidation as RV    # noqa: E402

SIM = L.simulators_root() is not None
results = {"exec": [0, 0], "detect": [0, 0], "skipped": 0}
fails = []


def check(kind, name, cond):
    results[kind][0] += 1
    if not cond:
        results[kind][1] += 1
        fails.append("%s: %s" % (kind, name))


def needs_sim(inst_ids):
    return any(R.by_id()[i]["repo"] == "Simulators" for i in inst_ids)


# 1. routing on every fixture: correct / missed / unnecessary
for ev in F.EVENTS:
    rec = D.dispatch(F.strip(ev))
    ev_eval = D.evaluate(rec, ev["expected_applicable"])
    check("exec", "%s routing missed none" % ev["event_id"], not ev_eval["missed"])
    check("exec", "%s routing nothing unnecessary" % ev["event_id"], not ev_eval["unnecessary"])
    envs = {e["instrument_id"]: e for e in rec["envelopes"]}
    for f in rec["followups"]:
        envs.update({e["instrument_id"]: e for e in f["envelopes"]})
    for iid, want in ev["expected_state"].items():
        if needs_sim([iid]) and not SIM:
            results["skipped"] += 1
            continue
        got = envs.get(iid, {}).get("finding") or {}
        check("detect", "%s %s state %s" % (ev["event_id"], iid, want), got.get("state") == want)

# 2. missed and unnecessary activation are DETECTABLE (a mis-built registry)
bad = copy.deepcopy(R.INSTRUMENTS)
for i in bad:
    if i["id"] == "ri03.declared_frame":
        i["when"] = [{"field": "type", "op": "==", "value": "BOUNDARY_TRANSFR"}]   # typo
    if i["id"] == "ri04.citation_transfer":
        i["when"] = [{"field": "type", "op": "exists"}]                          # over-broad
ev3 = F.by_id("syn-03-boundary")
r3 = D.evaluate(D.dispatch(F.strip(ev3), registry=bad), ev3["expected_applicable"])
check("exec", "typo'd clause shows as MISSED", r3["missed"] == ["ri03.declared_frame"])
check("exec", "over-broad clause shows as UNNECESSARY", "ri04.citation_transfer" in r3["unnecessary"])

# 3. insufficient inputs: applicable, reported, not run, no finding
r8 = D.dispatch(F.strip(F.by_id("syn-08-insufficient")))
check("exec", "insufficient input reported as applicable-unexecuted",
      r8["applicable_unexecuted"] == [{"instrument_id": "ri03.declared_frame",
                                       "reason": D.INSUFFICIENT_INPUT}])
check("exec", "insufficient input produced no envelope", r8["envelopes"] == [])

# 4. multiple simultaneous triggers each run independently
if SIM:
    r7 = D.dispatch(F.strip(F.by_id("syn-07-multi")))
    check("exec", "two instruments ran on one event", len(r7["envelopes"]) == 2)
else:
    results["skipped"] += 1

# 5. routing failure isolation: one adapter raises, the other is untouched
def boom(payload, mod, **kw):
    raise RuntimeError("synthetic adapter failure")
iso = copy.deepcopy(R.INSTRUMENTS)
for i in iso:
    if i["id"] == "ri07.register_join":
        i["adapter"] = boom
rf = D.dispatch(F.strip(F.by_id("syn-07-multi")), registry=iso)
envs = {e["instrument_id"]: e for e in rf["envelopes"]}
check("exec", "failed adapter recorded EXECUTION_FAILED",
      envs["ri07.register_join"]["execution"] == E.EXEC_FAILED)
check("exec", "failed adapter carries no finding and no outcome",
      envs["ri07.register_join"]["finding"] is None
      and envs["ri07.register_join"]["assessment_outcome"] is None)
if SIM:
    check("exec", "sibling instrument unaffected by the failure",
          envs["ri07.sourced_gate"]["finding"]["state"] == E.PRESENT)
else:
    results["skipped"] += 1

# 6. recursive activation prevention
def echo(payload, mod, **kw):
    return ({"followup_events": [{"type": "LOOP"}]}, E.PRESENT, "echo", "ECHO", [])
loop = [{"id": "loop.a", "ri": "T", "repo": "method-layer",
         "path": "experimental/instrument-dispatch/registry.py", "pin": None,
         "finder_entry": None, "function": "echo", "vocabulary": "ECHO",
         "when": [{"field": "type", "op": "in", "value": ["START", "LOOP"]}],
         "requires": [], "adapter": echo}]
rl = D.dispatch({"event_id": "syn-loop", "type": "START", "payload": {}}, registry=loop)
depth, node = 0, rl
while node["followups"]:
    node, depth = node["followups"][0], depth + 1
check("exec", "recursion blocked on second visit to the same event type",
      node["applicable_unexecuted"] == [{"instrument_id": "loop.a",
                                         "reason": D.RECURSION_BLOCKED}])
check("exec", "recursion stopped within MAX_DEPTH", depth <= D.MAX_DEPTH)

# 7. follow-up event from an invalidated assumption reaches dependents
r10 = D.dispatch(F.strip(F.by_id("syn-10-invalidated")))
check("detect", "invalidated assumption emits a follow-up to dependent review",
      r10["followups"] and r10["followups"][0]["envelopes"][0]["native_output"]["dependents"]
      == ["syn-calc-7", "syn-calc-9"])

# 8. shared output fidelity and native preservation
for ev in F.EVENTS:
    for env in D.dispatch(F.strip(ev))["envelopes"]:
        check("exec", "%s envelope validates" % env["instrument_id"], E.validate(env) is env)
        check("exec", "%s native output intact" % env["instrument_id"], E.native_intact(env))
tamper = D.dispatch(F.strip(F.by_id("syn-09-still-valid")))["envelopes"][0]
tamper["native_output"]["verdict"] = "APPLICABLE_EDITED"
check("exec", "native tamper is detectable", not E.native_intact(tamper))
try:
    E.finding("NOT_A_STATE", "x")
    check("exec", "unknown finding state refused", False)
except E.EnvelopeError:
    check("exec", "unknown finding state refused", True)
check("exec", "five absence states kept distinct",
      len({E.UNKNOWN, E.UNMEASURED, E.EXCLUDED, E.BELOW_DETECTION_FLOOR,
           E.ESTABLISHED_ABSENT}) == 5)

# 9. revalidation rules from the order
A = F.ASSUMPTION
old = RV.revalidate(A, F.obs(300, "2026-03-01"), "2026-06-01")      # past cal end, fresh obs
check("detect", "age alone does not invalidate (fresh measured obs past calibration end)",
      old["verdict"] == RV.APPLICABLE)
stale = RV.revalidate(A, F.obs(300, "2025-03-01"), "2026-06-01")    # past cal end, stale obs
check("detect", "past calibration end with no fresh observation -> REQUIRES_REVALIDATION",
      stale["verdict"] == RV.REQUIRES_REVALIDATION)
check("detect", "acceptance alone does not retain (no conditions -> UNRESOLVED)",
      RV.revalidate(dict(A, expiry_conditions=[]), {}, "2025-06-01")["verdict"] == RV.UNRESOLVED)
check("detect", "unobserved condition -> UNRESOLVED",
      RV.revalidate(A, {}, "2025-06-01")["verdict"] == RV.UNRESOLVED)
check("detect", "crossed on unmeasured evidence -> REQUIRES_REVALIDATION not INVALIDATED",
      RV.revalidate(A, F.obs(180, "2025-03-01", grade="UNMEASURED"), "2025-06-01")["verdict"]
      == RV.REQUIRES_REVALIDATION)
check("detect", "crossed on measured evidence -> INVALIDATED_BY_EVIDENCE",
      RV.revalidate(A, F.obs(180, "2025-03-01"), "2025-06-01")["verdict"] == RV.INVALIDATED)
check("exec", "original formulation carried verbatim",
      old["original_formulation"] == A["original_formulation"])
try:
    RV.validate(dict(A, category="procurement"))
    check("exec", "merged procurement category refused", False)
except RV.RecordError:
    check("exec", "merged procurement category refused", True)
axes = RV.procurement_axes([dict(A, category="economic_purchasing_authority")],
                           F.obs(300, "2025-03-01"), "2025-06-01")
check("exec", "undeclared procurement axes read NOT_DECLARED, never inherited",
      axes["physical_industrial_capacity"] == "NOT_DECLARED"
      and axes["functional_completion"] == "NOT_DECLARED")
check("exec", "procurement axes carry no combined verdict key",
      set(axes) == set(RV.PROCUREMENT_AXES))

# 10. claim-record clock extension inside revalidation
if SIM:
    clock = {"time_constant": {"value": 3, "units": "years", "basis": "syn"},
             "rate_ceiling": {"state": "UNMEASURED", "why": "syn"},
             "coupling": {"value": 1.0, "units": "1", "basis": "syn"},
             "measured_on": "2020-01-01", "measured_on_frame": "iso_date"}
    cm = D._module("Simulators", "claim-record/record.py")
    rc = RV.revalidate(dict(A, clock=clock), F.obs(300, "2025-03-01"), "2025-06-01",
                       clock_fn=cm.derive_clock)
    check("detect", "within-bounds condition but claim-record clock past next_check "
          "-> REQUIRES_REVALIDATION", rc["verdict"] == RV.REQUIRES_REVALIDATION)
else:
    results["skipped"] += 1

# 11. correspondence matrix is honest about what it could not reach
m = C.matrix()
check("exec", "every operation carries a status in vocabulary",
      all(r["status"] in C.STATUSES for r in m["operations"]))
if not SIM:
    check("exec", "Simulators-backed operations read NOT_TESTED without Simulators",
          all(r["status"] == C.NOT_TESTED for r in m["operations"]
              if "Simulators" in r["tested_against"] or "labor" in r["tested_against"]))
check("exec", "candidate-only operations read NOT_TESTED, never COVERED",
      all(r["status"] == C.NOT_TESTED for r in m["operations"]
          if "(candidate)" in r["tested_against"]))

# 12. generated documents match the registry
check("exec", "DISPATCH_PROCEDURE.md matches --procedure",
      open(os.path.join(HERE, "DISPATCH_PROCEDURE.md"), encoding="utf-8").read()
      == D.render_procedure())
if SIM:
    idx = json.load(open(os.path.join(HERE, "activation_index.json"), encoding="utf-8"))
    check("exec", "activation_index.json matches --index", idx == D.build_index())
    check("exec", "every named finder entry exists in the canonical index",
          all(i["finder_entry_found"] is not False for i in idx["instruments"]))
    check("exec", "find.py word search returns register_map",
          any(e["name"] == "register_map" for e in FND.search(["register"], FND.finder_entries())))
else:
    results["skipped"] += 3
check("exec", "find.py --event lists applicable without executing",
      [a["instrument_id"] for a in FND.applicable_for(F.strip(F.by_id("syn-03-boundary")))]
      == ["ri03.declared_frame"])

# 13. no write path: dispatcher and adapters never open a file for writing
import ast
for fn in ("dispatcher.py", "registry.py", "envelope.py", "revalidation.py"):
    tree = ast.parse(open(os.path.join(HERE, fn), encoding="utf-8").read())
    writes = [n for n in ast.walk(tree) if isinstance(n, ast.Call)
              and getattr(n.func, "id", None) == "open"
              and any(isinstance(a, ast.Constant) and isinstance(a.value, str)
                      and ("w" in a.value or "a" in a.value) for a in n.args[1:2])]
    check("exec", "%s has no write-mode open" % fn, not writes)

# 14. observability guard (review P1-04 / GPT requirement 2): an instrument that
#     declares absence unobservable cannot emit ESTABLISHED_ABSENT; one that
#     declares it observable can. Both arms, so the guard is shown able to fail.
def _absent(payload, mod, **kw):
    return {}, E.ESTABLISHED_ABSENT, "absent", "absent", []


for obs_flag, want in ((False, E.EXCLUDED), (True, E.ESTABLISHED_ABSENT)):
    inst = {"id": "guard.%s" % obs_flag, "ri": "T", "repo": "method-layer",
            "path": "experimental/instrument-dispatch/registry.py", "pin": None,
            "finder_entry": None, "function": "t",
            "when": [{"field": "type", "op": "==", "value": "GUARD"}],
            "requires": [], "vocabulary": "t", "adapter": _absent,
            "absence_observable": obs_flag, "observability_reason": "test arm"}
    env = D.dispatch({"event_id": "g", "type": "GUARD", "payload": {}}, [inst])["envelopes"][0]
    check("detect", "guard absence_observable=%s -> %s" % (obs_flag, want),
          env["finding"]["state"] == want
          and (("OBSERVABILITY_GUARD" in " ".join(env["unresolved_conditions"])) == (not obs_flag)))
check("exec", "every registered instrument declares absence_observable with a reason",
      all(isinstance(i.get("absence_observable"), bool) and i.get("observability_reason")
          for i in R.INSTRUMENTS))

print("exec checks:   %d   failed: %d" % tuple(results["exec"]))
print("detect checks: %d   failed: %d" % tuple(results["detect"]))
print("skipped (Simulators not reachable): %d" % results["skipped"])
for f in fails:
    print("  FAIL", f)
print("checks: %d   failed: %d" % (results["exec"][0] + results["detect"][0],
                                   results["exec"][1] + results["detect"][1]))
sys.exit(1 if fails else 0)
