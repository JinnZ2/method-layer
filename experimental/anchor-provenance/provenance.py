#!/usr/bin/env python3
"""
provenance -- historical provenance (function A), kept apart from anchors (B) and navigation (C).

Status: PROPOSED, experimental, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib + git CLI.
No network: history is read only from git objects already in the given clone.

Question answered: is the material at <files_root> continuous with the commit the caller pinned?

Four fields are reported separately and never merged into one verdict:

  navigation             FOUND_PRIMARY | FOUND_ALTERNATIVE | FOUND_BY_SEARCH | NOT_FOUND
                         (NOT_FOUND is a navigation result; it does not establish absence)
  local_agreement        AGREE | DISAGREE | FILE_MISSING | MANIFEST_UNREADABLE | NOT_ASSESSED
                         (bytes vs a manifest that may sit inside the same modification boundary)
  historical_continuity  ESTABLISHED | CONTRADICTED | INCOMPLETE | HISTORY_UNAVAILABLE |
                         NO_EXTERNAL_PIN | NOT_ASSESSED_NO_MANIFEST
                         (bytes vs git objects of a commit pinned OUTSIDE the tree, by the caller)
  pin_source             CALLER | IN_TREE_ONLY | NONE

Note 2026-12-01 (correction, same day): the first version turned a missing manifest into
CONTRADICTED (every copy read COPY_MISSING) and, when only the manifest was renamed, silently
fell back to the commit tree. Both converted a navigation result into an integrity verdict.
Now: no manifest -> NOT_ASSESSED_NO_MANIFEST unless the caller asks for fallback_tree=True;
a missing copy -> INCOMPLETE, never CONTRADICTED by itself. Found by pr50_probes.py AR-01.

Note 2026-12-02 (correction, K2-F-01 from Kimi RESILIENCE-02, reproduced in Perplexity's
reconciliation): the command line exited 0 for every verdict, including CONTRADICTED, so a
caller reading only the exit status could not tell a contradiction from agreement. Now the
CLI exits 1 when historical_continuity is CONTRADICTED and 0 otherwise; the JSON on stdout is
unchanged. Exit 0 is not a pass: INCOMPLETE, HISTORY_UNAVAILABLE, NO_EXTERNAL_PIN,
NOT_ASSESSED_NO_MANIFEST and every local_agreement value still exit 0, and the four fields are
still reported separately. assess() is unchanged. Usage errors stay at argparse's exit 2.

Note 2026-12-02 (second change, same day; exit map from Claude's work order, pasted by the
user): the exit status above left every non-contradiction at 0. Now, from the two fields:
  0  historical_continuity ESTABLISHED and local_agreement AGREE
  1  historical_continuity CONTRADICTED, or local_agreement DISAGREE or FILE_MISSING
  3  anything else: INCOMPLETE, HISTORY_UNAVAILABLE, NO_EXTERNAL_PIN, NOT_ASSESSED_NO_MANIFEST,
     MANIFEST_UNREADABLE, and local NOT_ASSESSED (fallback_tree) -- the absence is the result
  2  argparse usage error, unchanged
1 is checked before 3, so a missing copy (FILE_MISSING with INCOMPLETE) exits 1. Basis: repo
convention (gap_search exits 3 on NOT_RUN; decision-aperture 3 = absence is the result) and
"Exit 0 is not a pass" above. stdout JSON and assess() unchanged.

Rule (from CHECK-02 T4 / ANCHOR-01): local agreement never upgrades historical continuity.
An in-tree pin can be edited together with the bytes it vouches for, so a pin read from the
tree yields NO_EXTERNAL_PIN, never ESTABLISHED.
"""
import hashlib
import json
import os
import subprocess
import sys

def sha256(b): return hashlib.sha256(b).hexdigest()
def gitblob(b): return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()

def _git(repo, *a):
    try:
        r = subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return 127, ""

def locate_manifest(root, primary, alternatives=(), search_name="MANIFEST.json", want_anchor=None):
    """Navigation only. Returns (status, path or None, attempts)."""
    attempts = []
    for status, cands in (("FOUND_PRIMARY", [primary]), ("FOUND_ALTERNATIVE", list(alternatives))):
        for c in cands:
            p = os.path.join(root, c); attempts.append(c)
            if os.path.isfile(p):
                return status, p, attempts
    attempts.append("search:%s" % search_name)
    for dp, dns, fs in os.walk(root):
        dns[:] = [d for d in dns if d != ".git"]
        if search_name in fs:
            p = os.path.join(dp, search_name)
            try:
                j = json.load(open(p, encoding="utf-8")); a = j.get("anchor") or j.get("anchor_commit") or ""
            except (ValueError, OSError):
                a = ""
            if want_anchor is None or (a and a[:7] == want_anchor[:7]):
                return "FOUND_BY_SEARCH", p, attempts
    return "NOT_FOUND", None, attempts

def assess(repo, files_root, manifest_primary, pin=None, alternatives=(), suffix="", path_prefix="", fallback_tree=False):
    """repo: git clone (may lack history). files_root: dir holding the anchored copies.
    pin: full commit id supplied by the caller from a record outside the tree, or None.
    suffix: appended to each manifest path to name its copy (".anchor" in PR #50).
    path_prefix: prefix inside the commit for each manifest path ("" if paths are repo-relative)."""
    out = {"navigation": None, "nav_attempts": [], "local_agreement": "NOT_ASSESSED",
           "historical_continuity": None, "pin_source": "CALLER" if pin else "NONE",
           "per_file": {}, "notes": []}
    nav, mpath, att = locate_manifest(repo, manifest_primary, alternatives, want_anchor=pin)
    out["navigation"], out["nav_attempts"] = nav, att
    files = None
    if mpath:
        try:
            m = json.load(open(mpath, encoding="utf-8")); files = m["files"]
            if not pin and (m.get("anchor") or m.get("anchor_commit")):
                out["pin_source"] = "IN_TREE_ONLY"; out["notes"].append("pin read from the tree: not external")
        except (ValueError, KeyError, OSError):
            out["local_agreement"] = "MANIFEST_UNREADABLE"
    if files is not None:
        la = "AGREE"
        for rel, h in sorted(files.items()):
            p = os.path.join(files_root, rel + suffix)
            if not os.path.isfile(p):
                out["per_file"][rel] = {"local": "FILE_MISSING"}; la = "FILE_MISSING" if la == "AGREE" else la; continue
            ok = sha256(open(p, "rb").read()) == h
            out["per_file"][rel] = {"local": "AGREE" if ok else "DISAGREE"}
            if not ok: la = "DISAGREE"
        out["local_agreement"] = la
    if not pin:
        out["historical_continuity"] = "NO_EXTERNAL_PIN"; return out
    rc, _ = _git(repo, "cat-file", "-e", pin + "^{commit}")
    if rc != 0:
        out["historical_continuity"] = "HISTORY_UNAVAILABLE"
        out["notes"].append("pinned commit not in local objects (no network fetch by design)"); return out
    out["pinned_commit_available"] = True
    rels = sorted(files) if files is not None else []
    if files is None and not fallback_tree:
        out["historical_continuity"] = "NOT_ASSESSED_NO_MANIFEST"
        out["notes"].append("no manifest found; the pinned commit is available, so an explicit fallback_tree check is possible")
        return out
    if files is None:   # explicit fallback: the commit's own tree under path_prefix
        out["notes"].append("fallback_tree: historical check limited to paths given by the commit tree")
        rc, ls = _git(repo, "ls-tree", "-r", "--name-only", pin)
        rels = [l[len(path_prefix):] for l in ls.splitlines() if l.startswith(path_prefix)] if rc == 0 else []
    hist = "ESTABLISHED" if rels else "HISTORY_UNAVAILABLE"
    for rel in rels:
        rc, want = _git(repo, "rev-parse", "%s:%s%s" % (pin, path_prefix, rel))
        p = os.path.join(files_root, rel + suffix)
        rec = out["per_file"].setdefault(rel, {})
        if rc != 0:
            rec["history"] = "PATH_NOT_IN_COMMIT"; hist = "CONTRADICTED"; continue
        if not os.path.isfile(p):
            rec["history"] = "COPY_MISSING"; hist = "INCOMPLETE" if hist == "ESTABLISHED" else hist; continue
        ok = gitblob(open(p, "rb").read()) == want
        rec["history"] = "MATCH" if ok else "MISMATCH"
        if not ok: hist = "CONTRADICTED"
    out["historical_continuity"] = hist
    return out

def exit_status(res):
    """CLI exit map (dated note 2026-12-02, second change). Reads two fields; never merges them."""
    hist, local = res["historical_continuity"], res["local_agreement"]
    if hist == "CONTRADICTED" or local in ("DISAGREE", "FILE_MISSING"):
        return 1
    if hist == "ESTABLISHED" and local == "AGREE":
        return 0
    return 3

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--repo", required=True); ap.add_argument("--files-root", required=True)
    ap.add_argument("--manifest", required=True, help="repo-relative primary manifest path")
    ap.add_argument("--pin", help="full commit id, taken from a record outside the tree")
    ap.add_argument("--suffix", default=""); ap.add_argument("--path-prefix", default="")
    ap.add_argument("--fallback-tree", action="store_true", help="with no manifest, check files against the pinned commit tree")
    a = ap.parse_args()
    res = assess(a.repo, a.files_root, a.manifest, a.pin, suffix=a.suffix, path_prefix=a.path_prefix,
                 fallback_tree=a.fallback_tree)
    print(json.dumps(res, indent=1, sort_keys=True))
    sys.exit(exit_status(res))
