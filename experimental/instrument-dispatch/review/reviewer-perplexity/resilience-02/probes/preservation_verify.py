#!/usr/bin/env python3
"""preservation_verify -- PPX-02, method distinct from resilience-01/raw/preservation_check.py:
bytes are read from git objects (git cat-file blob <commit>:<path>), not from a working tree, and the
registered set is compared with every candidate scope enumerated from git ls-tree at 79e775c."""
import hashlib, json, subprocess, sys
repo, reg, base, target = sys.argv[1:5]
def blob(c, p):
    r = subprocess.run(["git", "-C", repo, "cat-file", "blob", "%s:%s" % (c, p)], capture_output=True); return r.stdout if r.returncode == 0 else None
lines = [l.split(None, 1) for l in open(reg).read().splitlines() if l.strip()]
res = {"registered": len(lines), "match_at_base": 0, "match_at_target": 0, "mismatch": [], "missing_at_target": [], "dup_paths": 0}
paths = [p.strip().lstrip("*") for _, p in lines]; res["dup_paths"] = len(paths) - len(set(paths))
for (h, _), p in zip(lines, paths):
    b0, b1 = blob(base, p), blob(target, p)
    if b0 is not None and hashlib.sha256(b0).hexdigest() == h: res["match_at_base"] += 1
    else: res["mismatch"].append(("base", p))
    if b1 is None: res["missing_at_target"].append(p)
    elif hashlib.sha256(b1).hexdigest() == h: res["match_at_target"] += 1
    else: res["mismatch"].append(("target", p))
ls = lambda c: subprocess.run(["git", "-C", repo, "ls-tree", "-r", "--name-only", c], capture_output=True, text=True).stdout.split()
allb = ls(base); reg_s = set(paths)
scopes = {"experimental/instrument-dispatch/": None, "experimental/instrument-dispatch/review/": None, "experimental/": None, "": None}
for s in scopes:
    inscope = {p for p in allb if p.startswith(s)}
    scopes[s] = {"files_in_scope_at_base": len(inscope), "registered_in_scope": len(inscope & reg_s), "unregistered_in_scope": len(inscope - reg_s), "registered_outside_scope": len(reg_s - inscope)}
res["scopes"] = scopes
# changed between base and target within each scope (prefix preservation)
ch = subprocess.run(["git", "-C", repo, "diff", "--name-status", base, target], capture_output=True, text=True).stdout.splitlines()
res["changed_base_to_target"] = {"total": len(ch), "modified_registered": [l for l in ch if l.startswith("M") and l.split("\t")[1] in reg_s], "modified_unregistered": [l for l in ch if l.startswith("M") and l.split("\t")[1] not in reg_s], "deleted": [l for l in ch if l.startswith("D")]}
print(json.dumps(res, indent=1))
