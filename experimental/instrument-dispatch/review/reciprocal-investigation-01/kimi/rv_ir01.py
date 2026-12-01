#!/usr/bin/env python3
"""Reviewer IR-01 probe: run MY OWN P1-03/P1-04-style inputs against the
modules found at --root (baseline extraction or fix tree). Independent of
baseline_check.py / corrective_cases.py."""
import json, os, sys

root = os.path.abspath(sys.argv[2]) if sys.argv[1] == "--root" else None
sys.path.insert(0, root)
import dispatcher as D  # noqa
import registry as R    # noqa

out = {}
reg = R.by_id()

def env_of(rec, iid):
    for e in rec["envelopes"]:
        if e["instrument_id"] == iid:
            return e
    return None

# rv-1: distinct declared nodes (lab-K vs lab-Z) must NOT read as shared origin
ev = {"event_id": "rv-1", "type": "CLAIM_SUPPORT", "payload": {"sources": [
    {"id": "r1", "shared_nodes": ["lab-K"]}, {"id": "r2", "shared_nodes": ["lab-Z"]},
    {"id": "r3", "shared_nodes": []}]}}
try:
    e = env_of(D.dispatch(ev, [reg["ri01.effective_redundancy"]]), "ri01.effective_redundancy")
    out["rv-1 distinct-nodes"] = {"ran": True, "state": e["finding"]["state"]}
except Exception as exc:
    out["rv-1 distinct-nodes"] = {"ran": False, "error": "%s: %s" % (type(exc).__name__, exc)}

# rv-2: all-declared-empty nodes must not read ESTABLISHED_ABSENT
ev = {"event_id": "rv-2", "type": "CLAIM_SUPPORT", "payload": {"sources": [
    {"id": "r1", "shared_nodes": []}, {"id": "r2", "shared_nodes": []}]}}
try:
    e = env_of(D.dispatch(ev, [reg["ri01.effective_redundancy"]]), "ri01.effective_redundancy")
    out["rv-2 empty-nodes"] = {"ran": True, "state": e["finding"]["state"],
                               "unresolved": e.get("unresolved_conditions")}
except Exception as exc:
    out["rv-2 empty-nodes"] = {"ran": False, "error": "%s: %s" % (type(exc).__name__, exc)}

print(json.dumps(out, indent=1, sort_keys=True))
