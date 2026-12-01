#!/usr/bin/env python3
"""anchor_probes -- PPX-06. (1) own evaluator over anchors.py data: which fixtures hold with NO axioms,
which are restatements of one axiom; (2) alternative representations with explicit objects for CA-02,
CA-05, CA-01, CA-03 written without anchors.py functions; (3) new counterexamples and must-accept controls.
Uses finite enumeration: shares the LOGIC-FMC foundation with anchors.py (NOT an independent foundation)."""
import itertools, json, os, sys
sys.path.insert(0, os.environ["AP_DIR"]); import anchors as A
def ws(dom, axs):
    ks = list(dom)
    for vals in itertools.product(*(dom[k] for k in ks)):
        w = dict(zip(ks, vals))
        if all(f(w) for f in axs): yield w
def sound(dom, axs, p, c): return all(c(w) for w in ws(dom, axs) if p(w))
out = {"fixture_dependence": {}}
for a in A.ANCHORS:
    rows = []
    for name, p, c, exp in a["fixtures"]:
        if exp not in ("SOUND", "UNSOUND"): continue
        axf = [f for _, f in a["axioms"]]
        r = {"fixture": name, "expected": exp, "with_axioms": "SOUND" if sound(a["domains"], axf, p, c) else "UNSOUND",
             "no_axioms": "SOUND" if sound(a["domains"], [], p, c) else "UNSOUND"}
        r["single_axiom_suffices"] = [n for n, f in a["axioms"] if sound(a["domains"], [f], p, c)]
        r["kind"] = ("TAUTOLOGY" if r["no_axioms"] == "SOUND" else ("AXIOM_RESTATEMENT_OR_CONSEQUENCE" if r["with_axioms"] == "SOUND" else "COUNTERMODEL"))
        rows.append(r)
    out["fixture_dependence"][a["id"]] = rows
# alternative representations
alt = {}
# CA-02 explicit: two records, each with label in {L1,L2} and origin in {O1,O2}
recs = [dict(la=la, lb=lb, oa=oa, ob=ob) for la, lb, oa, ob in itertools.product(("L1","L2"), ("L1","L2"), ("O1","O2"), ("O1","O2"))]
alt["CA-02_explicit_records"] = {"same_label_implies_same_origin": all(r["oa"] == r["ob"] for r in recs if r["la"] == r["lb"]),
    "control_same_label_same_origin_admissible": any(r["la"] == r["lb"] and r["oa"] == r["ob"] for r in recs),
    "with_injective_registry_label_fn_of_origin": all(r["oa"] == r["ob"] for r in recs if r["la"] == r["lb"] and (r["la"] == r["lb"]) == (r["oa"] == r["ob"]))}
# CA-05 as an output STRING compared to expected/bad strings, with whitespace variants
outs = ["ERR", "OK", "OK ", "", None, "ok"]
alt["CA-05_strings"] = {"not_bad_implies_expected": all(o == "OK" for o in outs if o != "ERR"),
    "counterexamples": [o for o in outs if o != "ERR" and o != "OK"],
    "binary_space_invalidation": all(o == "OK" for o in ["ERR","OK"] if o != "ERR")}
# CA-01 as a list of runs (performed run = tuple(sensitivity, result)); target present/absent
cases = []
for present in (False, True):
    for runs in ([], [("insensitive","neg")], [("sensitive","neg")], [("sensitive","pos")], [("insensitive","pos")]):
        ok = all(not (s == "sensitive" and present and r == "neg") for s, r in runs) and all(not (not present and r == "pos") for s, r in runs)
        if ok: cases.append((present, runs))
alt["CA-01_run_lists"] = {"no_runs_implies_absent": all(not p for p, runs in cases if not runs),
    "any_negative_implies_absent": all(not p for p, runs in cases if any(r == "neg" for _, r in runs)),
    "sensitive_negative_implies_absent": all(not p for p, runs in cases if ("sensitive","neg") in runs),
    "note": "added axiom 'no false positives' (not in anchors.py CA-01); conclusion unchanged"}
# CA-03 with ISO date strings at day resolution (contract C-08 boundary)
days = ["2026-11-30", "2026-12-01", "2026-12-02"]
pairs = [(v, a) for v in days for a in days]
alt["CA-03_dates"] = {"same_day_admitted_by_<=": ("2026-12-01","2026-12-01") in [(v,a) for v,a in pairs if v <= a],
    "excluded_v_after_a": [(v,a) for v,a in pairs if v > a][:2],
    "note": "same-day equality cannot order a 23:59 verification after a 00:01 assessment; C-08 stays open"}
# new counterexample: CA-06 with 'retrieved' but hash of a different file (scope mismatch hidden in retrieval)
dom = dict(declared=(0,1), exists=(0,1), retrieved=(0,1), hash_of_intended=(0,1))
axs = [lambda w: (not w["retrieved"]) or w["exists"]]
alt["CA-06_retrieved_wrong_object"] = {"retrieved_implies_intended_object": sound(dom, axs, lambda w: w["retrieved"], lambda w: w["hash_of_intended"]),
    "note": "anchors.py axiom 'retrieved and hash-verified => exists' does not say exists WHAT; identity of the retrieved object is a CA-02 relation folded into CA-06"}
out["alternative_representations"] = alt
print(json.dumps(out, indent=1, sort_keys=True))
