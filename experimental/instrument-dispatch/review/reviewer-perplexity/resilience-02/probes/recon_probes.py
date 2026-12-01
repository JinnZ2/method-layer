#!/usr/bin/env python3
"""recon_probes -- PPX-07. Reference systems with analytic solution regions; reconstruct.py compared with
an independent enumerator (recursive backtracking over ALL declared variables, not only constrained ones).
Analytic expectations ('analytic') were written before the first run. Stdlib only."""
import json, os, sys, random
sys.path.insert(0, os.environ["AP_DIR"]); import reconstruct as R
def ref_enum(domains, cons):
    """Independent: backtracking over every declared variable in reverse-alphabetical order."""
    order = sorted(domains, reverse=True); sols = []
    def rec(i, s):
        if i == len(order):
            if all(p(s) for _, _, p in cons): sols.append(dict(s))
            return
        for v in domains[order[i]]:
            s[order[i]] = v; rec(i + 1, s); del s[order[i]]
    rec(0, {}); return sols
def proj(sols, vs): return sorted({json.dumps({v: s[v] for v in vs}, sort_keys=True) for s in sols})
D3 = {"x": (0,1,2), "y": (0,1,2), "z": (0,1,2)}
A1 = ("A1", ["x","y"], lambda s: s["x"] + s["y"] == 2); A2 = ("A2", ["y"], lambda s: s["y"] >= 1); A3 = ("A3", ["z","x"], lambda s: s["z"] == s["x"])
SYS = {
 "RS01_unique":        (D3, [A1, A2, A3, ("A4",["x"],lambda s: s["x"]==1)], {"n_full": 1, "det": "UNIQUE"}),
 "RS02_multiple":      (D3, [A1, A2, A3], {"n_full": 2, "det": "UNDERDETERMINED"}),
 "RS03_none":          (D3, [A1, ("B",["y"],lambda s: s["y"]==0), ("C",["x"],lambda s: s["x"]==0)], {"n_full": 0, "det": "INCONSISTENT"}),
 "RS04_unconstrained": (D3, [], {"n_full": 27, "det": "UNCONSTRAINED"}),
 "RS05_partial_free":  (D3, [("X1",["x"],lambda s: s["x"]==1)], {"n_full": 9, "det_ideal": "UNDERDETERMINED (y,z free)", "det_predicted": "UNIQUE"}),
 "RS06_contradictory": (D3, [("P",["x"],lambda s: s["x"]==1), ("Q",["x"],lambda s: s["x"]==2)], {"n_full": 0, "det": "INCONSISTENT"}),
 "RS07_redundant":     (D3, [A1, A1, ("A1b",["x","y"],lambda s: s["y"]==2-s["x"]), A2, A3], {"n_full": 2, "det": "UNDERDETERMINED"}),
 "RS08_shared_premise":(D3, [("S1",["x","y"],lambda s: s["x"]+s["y"]==2), ("S2",["y","x"],lambda s: 2-s["y"]==s["x"])], {"n_full": 9, "note": "S1,S2 same premise; constrained-only count 3"}),
 "RS09_bounds_narrow": ({"x":(0,1),"y":(0,1),"z":(0,1)}, [A1, A2, A3], {"n_full": 1, "det": "UNIQUE", "note": "same anchors as RS02; uniqueness is an artefact of the bound"}),
 "RS10_bounds_wide":   ({"x":tuple(range(-3,4)),"y":tuple(range(-3,4)),"z":tuple(range(-3,4))}, [A1, A2, A3], {"n_full": 3, "det": "UNDERDETERMINED", "note": "y in {1,2,3} -> x in {1,0,-1}; unbounded integers: infinite"}),
 "RS11_zero_var_true": (D3, [("T",[],lambda s: True)], {"n_full": 27, "det_ideal": "UNCONSTRAINED or UNDERDETERMINED", "det_predicted": "UNIQUE"}),
 "RS12_undeclared_read":(D3, [("U",["x"],lambda s: s["x"]==s["y"])], {"predicted": "KeyError"}),
 "RS13_empty_domain_free":({"x":(0,1,2),"y":(0,1,2),"z":()}, [A1, A2], {"n_full": 0, "det_ideal": "INCONSISTENT (z has no value)", "det_predicted": "UNDERDETERMINED"}),
}
out = {}
for k, (dom, cons, ana) in SYS.items():
    try:
        r = R.reconstruct(dom, cons)
    except Exception as e:
        out[k] = {"analytic": ana, "exception": type(e).__name__}; continue
    try: ref = ref_enum(dom, cons)
    except Exception as e: ref = None
    cv = r["constrained_vars"]
    o = {"analytic": ana, "tool_det": r["determination"], "tool_n": None if r["admissible"] is None else len(r["admissible"]),
         "tool_unresolved": r["unresolved_region"], "ref_n_full": None if ref is None else len(ref)}
    if r["admissible"] is not None and ref is not None:
        o["region_preserved"] = proj(ref, cv) == sorted(json.dumps(s, sort_keys=True) for s in r["admissible"])
    out[k] = o
# invariance: renaming, var order, constraint order, equivalent representation
base = R.reconstruct(D3, [A1, A2, A3])
ren = {"x":"q","y":"r","z":"p"}
rn = R.reconstruct({ren[k]: v for k, v in D3.items()}, [("A1",["q","r"],lambda s: s["q"]+s["r"]==2),("A2",["r"],lambda s: s["r"]>=1),("A3",["p","q"],lambda s: s["p"]==s["q"])])
back = sorted(json.dumps({k: s[ren[k]] for k in "xyz"}, sort_keys=True) for s in rn["admissible"])
inv = {"rename": back == sorted(json.dumps(s, sort_keys=True) for s in base["admissible"])}
random.seed(7); perms = []
for _ in range(20):
    cs = [A1, A2, A3]; random.shuffle(cs); dom = dict(random.sample(list(D3.items()), 3))
    r = R.reconstruct(dom, cs); perms.append(sorted(json.dumps(s, sort_keys=True) for s in r["admissible"]) == sorted(json.dumps(s, sort_keys=True) for s in base["admissible"]))
inv["order_20_shuffles"] = all(perms)
eq = R.reconstruct(D3, [("A1e",["x","y"],lambda s: s["x"]==2-s["y"]), ("A2e",["y"],lambda s: not s["y"]<1), ("A3e",["x","z"],lambda s: s["x"]-s["z"]==0)])
inv["equivalent_representation"] = sorted(json.dumps(s, sort_keys=True) for s in eq["admissible"]) == sorted(json.dumps(s, sort_keys=True) for s in base["admissible"])
# closure distinctions
c = {}
c["history_missing_var"] = R.closure(base, {"x": 1, "y": 1})["closure"]
c["history_out_of_domain_free_var"] = R.closure(R.reconstruct(D3,[A1,A2]), {"x":1,"y":1,"z":99})["closure"]
c["inconsistent_vs_history"] = R.closure(R.reconstruct(D3,[A1,("B",["y"],lambda s: s["y"]==0),("C",["x"],lambda s: s["x"]==0)]), {"x":1,"y":1,"z":1})
out["invariance"] = inv; out["closure"] = c
print(json.dumps(out, indent=1, sort_keys=True, default=str))
