#!/usr/bin/env python3
"""cycle_probes -- PPX-10 loss / reconstruction / return cycles, using resilience_tests.build/investigate
(so these cycles DEPEND on the RESILIENCE-01 fixture structure; recorded as such). Ground truth for each
world is held here, outside the instruments. Expectations in EXP written before first run."""
import json, os, shutil, sys
sys.path.insert(0, os.environ["AP_DIR"]); import resilience_tests as T, reconstruct as R
TRUE = {"x": 1, "y": 1, "z": 1}
EXP = {"C1_history_lost": {"closure": "NO_HISTORY", "determination": "UNDERDETERMINED", "true_state_in_region": True},
 "C2_anchors_lost": {"determination": "UNCONSTRAINED", "closure": "NOT_COMPARABLE_UNCONSTRAINED"},
 "C3_both_lost": {"determination": "UNCONSTRAINED", "closure": "NO_HISTORY"},
 "C4_navigation_lost_evidence_intact": {"navigation": "NOT_FOUND", "fallback_historical": "ESTABLISHED"},
 "C5_shared_premise_A1_lost": {"determination": "UNDERDETERMINED", "n_admissible": 4, "unresolved_region": []},
 "C6_execution_lost": {"closure": "NOT_ASSESSED", "determination": "NOT_ASSESSED"},
 "C7_contradictory_history_returns": {"closure": "CLOSURE_DISCREPANCY"},
 "C8_incorrect_but_admissible_history_returns": {"closure": "CLOSURE_CONSISTENT", "history_equals_truth": False, "note": "closure cannot detect an incorrect history that lies inside the admissible region"}}
obs = {}
def keep(r, *ks): return {k: r.get(k) for k in ks}
w, p = T.build(); shutil.rmtree(os.path.join(w, ".git")); r = T.investigate(w, p)
obs["C1_history_lost"] = dict(keep(r, "closure", "determination"), true_state_in_region=TRUE in (r["admissible"] or []))
w, p = T.build(); os.remove(os.path.join(w, "anchors/anchor_set.json")); r = T.investigate(w, p); obs["C2_anchors_lost"] = keep(r, "determination", "closure", "historical_continuity")
w, p = T.build(); shutil.rmtree(os.path.join(w, ".git")); os.remove(os.path.join(w, "anchors/anchor_set.json")); r = T.investigate(w, p); obs["C3_both_lost"] = keep(r, "determination", "closure")
w, p = T.build(); shutil.rmtree(os.path.join(w, "anchors", p[:7])); r = T.investigate(w, p); obs["C4_navigation_lost_evidence_intact"] = keep(r, "navigation", "fallback_historical", "historical_continuity")
w, p = T.build(anchor_set=T.ANCHOR_SET[1:]); r = T.investigate(w, p); obs["C5_shared_premise_A1_lost"] = dict(keep(r, "determination", "unresolved_region", "closure"), n_admissible=len(r["admissible"] or []))
w, p = T.build(); r = T.investigate(w, p, capability="source_only"); obs["C6_execution_lost"] = keep(r, "closure", "determination", "evidence_class")
w, p = T.build(history_state={"x": 2, "y": 0, "z": 2}); r = T.investigate(w, p); obs["C7_contradictory_history_returns"] = dict(keep(r, "closure"), both_preserved=bool(r["closure_detail"].get("admissible")) and r["closure_detail"].get("history") == {"x": 2, "y": 0, "z": 2})
w, p = T.build(history_state={"x": 0, "y": 2, "z": 0}); r = T.investigate(w, p); obs["C8_incorrect_but_admissible_history_returns"] = dict(keep(r, "closure"), history_equals_truth=r["history_record"] == TRUE, history=r["history_record"])
res = {}
for k, e in EXP.items():
    o = obs[k]; res[k] = {"expected": e, "observed": o, "fields_mismatched": [f for f in e if f != "note" and o.get(f) != e[f]]}
print(json.dumps(res, indent=1, sort_keys=True))
