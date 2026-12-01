#!/usr/bin/env python3
"""
probe_foundations -- checks of the derivations and fixtures in ChatGPT's
AUDIT_PROTOCOL_SCIENTIFIC_FOUNDATIONS.md v0.1 against experimental/anchor-provenance/reconstruct.py.
Perplexity, 2026-12-01. CC0. Stdlib only, no network. Expected values are the document's own
(section 7.4), or follow from its stated definitions; each is printed beside the observation.
"""
import itertools, os, sys, random
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else "experimental/anchor-provenance")
import reconstruct as R
bad = 0
def show(name, exp, obs):
    global bad; ok = exp == obs; bad += not ok
    print("%-62s expected %-28s observed %-28s %s" % (name, exp, obs, "ok" if ok else "DIFFERS"))
D = {"x": (0, 1, 2), "y": (0, 1, 2)}
A1 = ("A1", ["x", "y"], lambda s: s["x"] + s["y"] == 2)
A2 = ("A2", ["x", "y"], lambda s: s["x"] == s["y"])
n = lambda r: None if r["admissible"] is None else len(r["admissible"])
print("F1 section 7.4 known-answer fixture, D={0,1,2}^2")
show("both anchors |R(A)|", 1, n(R.reconstruct(D, [A1, A2])))
show("both anchors state", [{"x": 1, "y": 1}], R.reconstruct(D, [A1, A2])["admissible"])
show("A2 removed |R(A')|", 3, n(R.reconstruct(D, [A1])))
show("both removed |R(empty)| (document: = D, 9)", 9, n(R.reconstruct(D, [])))
show("both removed determination (document: UNCONSTRAINED)", "UNCONSTRAINED", R.reconstruct(D, [])["determination"])
show("A2 restored |R(A)|", 1, n(R.reconstruct(D, [A1, A2])))
print("F2 section 7.3 monotonicity R(A) subset R(A'), exhaustive over random constraint sets")
random.seed(0); viol = 0; trials = 0
pts = list(itertools.product(range(3), range(3)))
for _ in range(300):
    cons = []
    for k in range(random.randint(1, 4)):
        allowed = set(random.sample(pts, random.randint(0, 9)))
        cons.append(("C%d" % k, ["x", "y"], (lambda al: lambda s: (s["x"], s["y"]) in al)(allowed)))
    full = R.reconstruct(D, cons)
    for m in range(len(cons) + 1):
        for sub in itertools.combinations(cons, m):
            part = R.reconstruct(D, list(sub)); trials += 1
            fa = [tuple(sorted(s.items())) for s in full["admissible"]]
            pa = pts if part["admissible"] is None else [ (s["x"], s["y"]) for s in part["admissible"]]
            if not all((dict(f)["x"], dict(f)["y"]) in pa for f in fa): viol += 1
show("subset violations", 0, viol); print("  subsets checked:", trials)
print("F3 section 6 metamorphic relations on reconstruct()")
base = R.reconstruct(D, [A1, A2])
show("constraint reordering: same admissible set", base["admissible"], R.reconstruct(D, [A2, A1])["admissible"])
D2 = {"u": (0, 1, 2), "v": (0, 1, 2)}
B1 = ("A1", ["u", "v"], lambda s: s["u"] + s["v"] == 2); B2 = ("A2", ["u", "v"], lambda s: s["u"] == s["v"])
show("variable renaming x->u, y->v: same cardinality", n(base), n(R.reconstruct(D2, [B1, B2])))
show("redundant duplicate constraint: same admissible set", base["admissible"], R.reconstruct(D, [A1, A2, A1])["admissible"])
print("F4 classification boundaries (section 7.2 definitions vs reconstruct.py)")
taut = ("T", ["x", "y"], lambda s: True)
show("tautological anchor only (doc: UNCONSTRAINED, no effective restriction)", "UNCONSTRAINED", R.reconstruct(D, [taut])["determination"])
D3 = {"x": (0, 1, 2), "y": (0, 1, 2), "z": (0, 1)}
r = R.reconstruct(D3, [A1, A2])
show("x,y fixed, z unread (doc: PARTIALLY_CONSTRAINED)", "PARTIALLY_CONSTRAINED", r["determination"])
print("  reconstruct.py reports instead: determination %s, unresolved_region %s" % (r["determination"], r["unresolved_region"]))
C5 = ("B", ["x", "y"], lambda s: s["x"] + s["y"] == 5)
r = R.reconstruct(D, [A1, C5])
show("contradictory anchors: INCONSISTENT", "INCONSISTENT", r["determination"])
show("closure on empty region (doc 9.2: report inconsistency separately)", "reported separately", "reported separately" if R.closure(r, {"x": 1, "y": 1})["closure"] not in ("CLOSURE_DISCREPANCY",) else "CLOSURE_DISCREPANCY")
show("closure, no anchors, record in D (doc 9.2: x_H in R(empty)=D)", "CLOSURE_CONSISTENT", R.closure(R.reconstruct(D, []), {"x": 1, "y": 1})["closure"])
print("F5 arithmetic")
show("section 13.1 residual 729-(4+0+717)", 8, 729 - (4 + 0 + 717))
e = [[1,1,0,0,1,0],[1,1,0,0,0,0]]; nn = 6
pi = sum(e[0]) / nn; pj = sum(e[1]) / nn; pij = sum(a*b for a, b in zip(*e)) / nn
show("section 4.4 residual on a hand fixture: 2/6 - (3/6)(2/6) = 1/6", round(1/6, 9), round(pij - pi*pj, 9))
print("differences from the document's expectations: %d" % bad)
