#!/usr/bin/env python3
"""deps_probes -- PPX-08 graphs for deps.py. Expectations in EXP were written before the first run."""
import json, os, sys
sys.path.insert(0, os.environ["AP_DIR"]); import deps as D
N = lambda **k: {"nodes": k}
G = {
 "DG01_direct_cycle": (N(X={"type":"ANCHOR","requires":["X"]}), "X", {"footing":"CIRCULAR"}),
 "DG02_indirect_cycle_not_through_start": (N(X={"type":"ANCHOR","requires":["A"]},A={"type":"DERIVATION","requires":["B"]},B={"type":"DERIVATION","requires":["A","O"]},O={"type":"OBSERVATION"}), "X", {"footing":"CIRCULAR"}),
 "DG03_missing_node": (N(X={"type":"ANCHOR","requires":["GHOST"]}), "X", {"footing":"UNRESOLVED","unresolved":["GHOST"]}),
 "DG04_subject_with_requires": (N(X={"type":"ANCHOR","requires":["S"]},S={"type":"SUBJECT","requires":["O"]},O={"type":"OBSERVATION"}), "X", {"ideal_footing":"DEPENDS_ON_SUBJECT","predicted_footing":"GROUNDED"}),
 "DG05_assumption_with_requires": (N(X={"type":"ANCHOR","requires":["Q"]},Q={"type":"ASSUMPTION","requires":["AX"]},AX={"type":"AXIOM"}), "X", {"ideal_footing":"UNRESOLVED","predicted_footing":"GROUNDED"}),
 "DG06_open_contract_with_requires": (N(X={"type":"ANCHOR","requires":["C"]},C={"type":"CONTRACT","contract_status":"OPEN","requires":["AX"]},AX={"type":"AXIOM"}), "X", {"ideal_footing":"UNRESOLVED","predicted_footing":"GROUNDED"}),
 "DG07_duplicate_premise_two_ids": (N(X={"type":"ANCHOR","support_paths":[["P1"],["P2"]]},P1={"type":"DERIVATION","requires":["Q1"]},P2={"type":"DERIVATION","requires":["Q1dup"]},
        Q1={"type":"OBSERVATION","statement":"meter M read 5"},Q1dup={"type":"OBSERVATION","statement":"meter M read 5"}), "X", {"predicted_independent_paths":2,"ideal":"1 (same source under two ids); tool reads ids, not statements"}),
 "DG08_shared_axiom_only": (N(X={"type":"ANCHOR","support_paths":[["P1"],["P2"]]},P1={"type":"DERIVATION","requires":["LOGIC"]},P2={"type":"DERIVATION","requires":["LOGIC"]},LOGIC={"type":"AXIOM"}), "X", {"predicted_independent_paths":2,"note":"PROPOSED rule: shared AXIOM does not merge"}),
 "DG09_axiom_relabelled_as_derivation": (N(X={"type":"ANCHOR","support_paths":[["P1"],["P2"]]},P1={"type":"DERIVATION","requires":["LOGIC"]},P2={"type":"DERIVATION","requires":["LOGIC"]},LOGIC={"type":"DERIVATION"}), "X", {"predicted_independent_paths":1,"note":"same evidentiary relation as DG08; only the type label changed"}),
 "DG10_mixed_or_paths": (N(X={"type":"ANCHOR","support_paths":[["G"],["U"]]},G={"type":"OBSERVATION"},U={"type":"ASSUMPTION"}), "X", {"predicted_footing":"UNRESOLVED","note":"OR semantics: one grounded alternative exists; tool unions all paths (conservative)"}),
 "DG11_cycle_in_alternative_path": (N(X={"type":"ANCHOR","support_paths":[["G"],["Y"]]},G={"type":"OBSERVATION"},Y={"type":"ANCHOR","requires":["X"]}), "X", {"predicted_footing":"CIRCULAR"}),
 "DG12_disconnected_component": (N(X={"type":"ANCHOR","requires":["O"]},O={"type":"OBSERVATION"},Y={"type":"ANCHOR","requires":["Q"]},Q={"type":"ASSUMPTION"}), "X", {"footing":"GROUNDED"}),
 "DG13_anchor_missing": (N(X={"type":"ANCHOR","requires":["O"]},O={"type":"OBSERVATION"}), "NOPE", {"predicted":"KeyError"}),
 "DG14_path_split_into_nested_ids": (N(X={"type":"ANCHOR","support_paths":[["P1"],["P2"],["P3"]]},P1={"type":"DERIVATION","requires":["S"]},P2={"type":"DERIVATION","requires":["S"]},P3={"type":"DERIVATION","requires":["O3"]},S={"type":"OBSERVATION"},O3={"type":"OBSERVATION"}), "X", {"predicted_independent_paths":2}),
 "DG15_reviewer_dependency_unmodelled": (N(X={"type":"ANCHOR","requires":["DER"]},DER={"type":"DERIVATION","statement":"derived by the same author who wrote the subject's review"}), "X", {"predicted_footing":"GROUNDED","note":"reviewer/author dependence has no node type"}),
}
out = {}
for k, (g, a, exp) in G.items():
    try: t = D.trace(g, a); out[k] = {"expected": exp, "footing": t["footing"], "independent_paths": t["independent_paths"], "unresolved": t["unresolved"], "cycle": t["cycle"], "reaches_subject": t["reaches_subject"]}
    except Exception as e: out[k] = {"expected": exp, "exception": type(e).__name__}
# real dependency_map: support_paths present anywhere?
g = json.load(open(os.path.join(os.environ["AP_DIR"], "dependency_map.json")))
out["real_map"] = {"nodes": len(g["nodes"]), "nodes_with_support_paths": [n for n,d in g["nodes"].items() if d.get("support_paths")],
   "non_terminal_typed_nodes": {n: d["type"] for n,d in g["nodes"].items() if d.get("requires") and d["type"] in ("SUBJECT","ASSUMPTION","CONTRACT")},
   "types": sorted({d["type"] for d in g["nodes"].values()})}
print(json.dumps(out, indent=1, sort_keys=True))
