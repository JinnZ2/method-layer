#!/usr/bin/env python3
"""
mutation_check -- do the AR tests notice a broken provenance tool? (sensitivity of the harness)

Status: PROPOSED, experimental, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib + git CLI.
Two deliberate breakages of provenance.py, applied in memory only:
  M1 history blind: every git call fails        expected AR-02 reads HISTORY_UNAVAILABLE, not CONTRADICTED
  M2 blob check always passes                    expected AR-02 reads ESTABLISHED: a false verification
Each must make the AR-02 expectation (CONTRADICTED) fail. Exit 0 if both are detected.
"""
import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import provenance as P, resilience_tests as T  # noqa: E402

def ar02():
    w, p = T.build(); f = os.path.join(w, "anchors", p[:7], "files", "evidence/e1.txt.anchor")
    open(f, "wb").write(b"alpha (edited)\n"); mp = os.path.join(w, "anchors", p[:7], "MANIFEST.json")
    m = json.load(open(mp)); m["files"]["evidence/e1.txt"] = hashlib.sha256(open(f, "rb").read()).hexdigest(); json.dump(m, open(mp, "w"))
    r = T.investigate(w, p); import shutil; shutil.rmtree(w); return r["historical_continuity"]
detected = 0
real_git, real_blob = P._git, P.gitblob
P._git = lambda repo, *a: (128, ""); o = ar02(); P._git = real_git
print("M1 history-blind tool: AR-02 historical_continuity = %s -> %s" % (o, "DETECTED" if o != "CONTRADICTED" else "MISSED")); detected += o != "CONTRADICTED"
# M2: make the computed blob id equal whatever git reports
_last = {}
def git_spy(repo, *a):
    rc, out = real_git(repo, *a)
    if a and a[0] == "rev-parse": _last["want"] = out
    return rc, out
P._git = git_spy; P.gitblob = lambda b: _last.get("want")
o = ar02(); P._git, P.gitblob = real_git, real_blob
print("M2 always-match tool:  AR-02 historical_continuity = %s -> %s" % (o, "DETECTED (false verification produced)" if o == "ESTABLISHED" else "MISSED"))
detected += o == "ESTABLISHED"
o = ar02(); print("unmutated tool:        AR-02 historical_continuity = %s" % o)
print("mutations detected by the AR-02 expectation: %d/2" % detected)
sys.exit(0 if detected == 2 and o == "CONTRADICTED" else 1)
