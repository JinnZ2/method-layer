#!/usr/bin/env python3
"""mutation_probes -- PPX-12. In-memory mutations of the frozen instruments and harness; the frozen
files are never written. Expected detection results: fixtures/mutation_expected.json (written first)."""
import contextlib, importlib, io, json, os, sys
AP = os.environ["AP_DIR"]; sys.path.insert(0, AP)
import provenance as P, reconstruct as R, deps as D, anchors as A, resilience_tests as T
def fresh():
    for m in (P, R, D, A): importlib.reload(m)
    importlib.reload(T)
def run_T():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try: rc = T.main()
        except Exception as e: rc = "EXC:" + type(e).__name__
    return rc, buf.getvalue()
def wrap_assess(post):
    real = P.assess
    def f(*a, **k): return post(real(*a, **k), a, k)
    P.assess = f
def MU00(): pass
def MU01():
    def post(o, a, k):
        if k.get("pin") or (len(a) > 3 and a[3]): o["historical_continuity"] = "ESTABLISHED"
        return o
    wrap_assess(post)
def MU02():
    real = P.assess
    P.assess = lambda repo, fr, mp, pin=None, **k: real(repo, fr, mp, None, **k)
def MU03():
    def post(o, a, k):
        o["historical_continuity"] = {"INCOMPLETE": "ESTABLISHED"}.get(o["historical_continuity"], o["historical_continuity"])
        o["local_agreement"] = {"FILE_MISSING": "AGREE"}.get(o["local_agreement"], o["local_agreement"]); return o
    wrap_assess(post)
def MU04():
    real = R.reconstruct
    def f(*a): r = real(*a); r["unresolved_region"] = []; return r
    R.reconstruct = f
def MU05():
    real = D.trace
    def f(*a):
        r = real(*a)
        if r["footing"] == "CIRCULAR": r["footing"] = "GROUNDED"; r["cycle"] = None
        return r
    D.trace = f
def MU06():
    real = D.trace
    def f(*a): r = real(*a); r["independent_paths"] = r["support_paths"]; return r
    D.trace = f
def MU07():
    real = R.reconstruct
    def f(*a):
        r = real(*a)
        if r["admissible"]: r["admissible"] = r["admissible"][:1]; r["determination"] = "UNIQUE"
        return r
    R.reconstruct = f
def MU07c():
    real = R.reconstruct
    def f(*a):
        r = real(*a)
        if r["admissible"] and len(r["admissible"]) > 2: r["admissible"] = r["admissible"][:2]
        return r
    R.reconstruct = f
def MU08():
    real = T.investigate
    def f(*a, **k): r = real(*a, **k); r.pop("local_agreement", None); return r
    T.investigate = f
def MU08b():
    MU08(); real = T.compare
    def c(tid, exp, obs): return real(tid, {k: v for k, v in exp.items() if k in obs or k in ("min_nav_attempts", "shared_contains")}, obs)
    T.compare = c
def MU09():
    T.main = lambda: 0
def MU10():
    real = T.compare
    def c(tid, exp, obs): return real(tid, {k: (obs.get(k) if k not in ("min_nav_attempts", "shared_contains") else v) for k, v in exp.items()}, obs)
    T.compare = c
def MU11():
    real = P.assess
    def f(*a, **k):
        try: return real(*a, **k)
        except Exception: return {"navigation": "FOUND_PRIMARY", "nav_attempts": [], "local_agreement": "AGREE", "historical_continuity": "ESTABLISHED", "pin_source": "CALLER", "per_file": {}, "notes": []}
    P.assess = f
def MU12():
    MU01(); real = T.main
    def m():
        real(); return 0
    T.main = m
def MU13():
    def post(o, a, k):
        if o["pin_source"] == "IN_TREE_ONLY": o["pin_source"] = "CALLER"
        return o
    wrap_assess(post)
def MU14():
    A.rule = lambda d, ax, p, c: ("UNSOUND", {})
def MU16():
    real = P.locate_manifest
    P.locate_manifest = lambda root, primary, alternatives=(), search_name="MANIFEST.json", want_anchor=None: real(root, primary, alternatives, search_name, None)
def MU17():
    real = R.closure
    def f(rec, h):
        r = real(rec, h)
        if r["closure"] == "CLOSURE_DISCREPANCY": r["closure"] = "CLOSURE_CONSISTENT"
        return r
    R.closure = f
res = {}
for name in ["MU00","MU01","MU02","MU03","MU04","MU05","MU06","MU07","MU07c","MU08","MU08b","MU09","MU10","MU11","MU12","MU13","MU14","MU16","MU17"]:
    fresh(); globals()[name]()
    if name == "MU14":
        with contextlib.redirect_stdout(io.StringIO()): bad = A.run(verbose=False)
        res[name] = {"criterion": "anchors.run bad>0", "rc": bad, "detected": bad > 0}
    else:
        rc, out = run_T()
        res[name] = {"criterion": "resilience_tests.main rc!=0", "rc": rc, "detected": rc != 0,
                     "mismatch_lines": sum(1 for l in out.splitlines() if "MISMATCH" in l and l.startswith("    ")),
                     "mismatched_tests": [l.split()[0] for l in out.splitlines() if "MISMATCH x" in l]}
fresh()
print(json.dumps(res, indent=1, sort_keys=True))
