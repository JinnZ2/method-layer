#!/usr/bin/env python3
"""
pr50_probes -- AR-01, AR-02, AR-11 and AR-12 applied to the real PR #50 tree, in an isolated
local clone. No network: the clone is made from a local checkout that already holds 9bdf54c.

Status: PROPOSED, experimental, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib + git CLI.
    python3 pr50_probes.py <local method-layer checkout with full history>
    SIMULATORS_PATH (optional) lets baseline_check run its Simulators-backed cases.
The external pin is passed here as a literal, copied from records outside the tree (the frozen
review zip and the PR #50 comment of 2026-12-01); it is not read from MANIFEST.json.
"""
import json, os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import provenance as P  # noqa: E402

PIN = "9bdf54c6bdf63141eb0d1882ddd0742242f4e6af"
D = "experimental/instrument-dispatch"
MAN = D + "/anchors/9bdf54c/MANIFEST.json"

def sh(c, cwd=None):
    r = subprocess.run(c, cwd=cwd, capture_output=True, text=True, timeout=900); return r.returncode, r.stdout, r.stderr
def bc(w):
    rc, o, e = sh([sys.executable, "baseline_check.py"], cwd=os.path.join(w, D))
    keep = [l for l in (o + e).splitlines() if l.startswith(("baseline source", "cases:", "BASELINE_", "log:", "  missing", "missing"))]
    return rc, keep[-4:]
def clone(src):
    w = tempfile.mkdtemp(prefix="res01-pr50-")
    sh(["git", "clone", "-q", "--no-hardlinks", src, w]); sh(["git", "remote", "remove", "origin"], cwd=w)
    return w
def prov(w, files_root=None, man=MAN):
    a = P.assess(w, files_root or os.path.join(w, D, "anchors/9bdf54c/files"), man, pin=PIN, suffix=".anchor")
    return {k: a[k] for k in ("navigation", "local_agreement", "historical_continuity", "pin_source")}, a

src = sys.argv[1]
head = sh(["git", "rev-parse", "HEAD"], cwd=src)[1].strip()
print("PR50 probes; source checkout HEAD %s; SIMULATORS_PATH %s" % (head, "set" if os.environ.get("SIMULATORS_PATH") else "unset"))
# AR-12 real: untouched
w = clone(src); s, _ = prov(w); rc, k = bc(w)
print("AR-12/PR50 untouched: provenance %s | baseline_check rc %s %s" % (s, rc, k)); shutil.rmtree(w)
# AR-02 real: CHECK-02 T4 tamper (anchor copy + manifest together)
w = clone(src); f = os.path.join(w, D, "anchors/9bdf54c/files", D, "dispatcher.py.anchor")
open(f, "a").write("\n# behaviour-neutral tamper\n")
mp = os.path.join(w, MAN); m = json.load(open(mp)); import hashlib
m["files"][D + "/dispatcher.py"] = hashlib.sha256(open(f, "rb").read()).hexdigest(); json.dump(m, open(mp, "w"), indent=1)
s, a = prov(w); rc, k = bc(w)
print("AR-02/PR50 anchor+manifest tamper: provenance %s, mismatched %s | baseline_check rc %s %s"
      % (s, [p for p, r in a["per_file"].items() if r.get("history") == "MISMATCH"], rc, k)); shutil.rmtree(w)
# AR-01 real: manifest directory unavailable; history still in git objects
w = clone(src); shutil.rmtree(os.path.join(w, D, "anchors/9bdf54c"))
s, a = prov(w); rc, k = bc(w)
hist = sh(["git", "cat-file", "-e", PIN + "^{commit}"], cwd=w)[0] == 0
print("AR-01/PR50 anchors/9bdf54c removed: provenance %s, attempts %s | pinned commit still in git objects: %s | baseline_check rc %s %s"
      % (s, a["nav_attempts"], hist, rc, k)); shutil.rmtree(w)
# AR-11 real: manifest directory relocated
w = clone(src); os.makedirs(os.path.join(w, D, "anchors/moved"))
shutil.move(os.path.join(w, D, "anchors/9bdf54c"), os.path.join(w, D, "anchors/moved/9bdf54c"))
s, a = prov(w, files_root=os.path.join(w, D, "anchors/moved/9bdf54c/files"))
rc, k = bc(w)
print("AR-11/PR50 anchors/9bdf54c moved to anchors/moved/: provenance %s | baseline_check rc %s %s" % (s, rc, k)); shutil.rmtree(w)
