#!/usr/bin/env python3
"""
resilience_tests -- AR-01..AR-12 (work-order section 9) on isolated synthetic git worlds.

Status: PROPOSED, experimental, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib + git CLI.
No network. Every world is built in a fresh temporary directory and deleted afterwards; no
existing repository is read or written.

Synthetic world
  evidence/e1.txt, evidence/e2.txt     material whose history is checked
  evidence/state.json                  historical record of a state {x, y, z}
  commit H0 holds the above; the external pin is H0's full id, held by this script only
  anchors/<H0[:7]>/MANIFEST.json + files/*.anchor   in-tree checksum copies (commit H1)
  anchors/anchor_set.json              declared constraints on the state (the anchors):
      A1 x + y == 2 (conservation)   A2 y >= 1 (boundary)   A3 z == x (identity)
Expected outcomes are read from fixtures/ar_expected.json (written before the first run).
Observed outcomes are recorded separately; the comparison is printed per field.
Resilience is reported per dimension (section 10); no single score is computed.

    python3 resilience_tests.py      exit 0 if every observed field equals its expectation
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import provenance as P   # noqa: E402
import deps as D         # noqa: E402
import reconstruct as R  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DOM = {"x": (0, 1, 2), "y": (0, 1, 2), "z": (0, 1, 2)}
ANCHOR_SET = [{"id": "A1", "kind": "sum_eq", "vars": ["x", "y"], "value": 2},
              {"id": "A2", "kind": "ge", "vars": ["y"], "value": 1},
              {"id": "A3", "kind": "eq_vars", "vars": ["z", "x"]}]

def g(repo, *a):
    r = subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True)
    return r.returncode, r.stdout.strip()

def write(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(b if isinstance(b, bytes) else b.encode())

def build(history_state=None, anchor_set=None):
    w = tempfile.mkdtemp(prefix="res01-ar-")
    g(w, "init", "-q"); g(w, "config", "user.email", "t@example.invalid"); g(w, "config", "user.name", "t")
    write(os.path.join(w, "evidence/e1.txt"), "alpha\n"); write(os.path.join(w, "evidence/e2.txt"), "beta\n")
    write(os.path.join(w, "evidence/state.json"), json.dumps(history_state or {"x": 1, "y": 1, "z": 1}, sort_keys=True))
    g(w, "add", "-A"); g(w, "commit", "-q", "-m", "H0")
    h0 = g(w, "rev-parse", "HEAD")[1]
    files = {}
    for rel in ("evidence/e1.txt", "evidence/e2.txt", "evidence/state.json"):
        b = open(os.path.join(w, rel), "rb").read(); files[rel] = hashlib.sha256(b).hexdigest()
        write(os.path.join(w, "anchors", h0[:7], "files", rel + ".anchor"), b)
    write(os.path.join(w, "anchors", h0[:7], "MANIFEST.json"), json.dumps({"anchor_commit": h0, "files": files}, indent=1))
    write(os.path.join(w, "anchors/anchor_set.json"), json.dumps(ANCHOR_SET if anchor_set is None else anchor_set))
    g(w, "add", "-A"); g(w, "commit", "-q", "-m", "H1 anchors")
    return w, h0

def constraint(c):
    k, v = c["kind"], c["vars"]
    if k == "sum_eq": return (c["id"], v, lambda s, v=v, n=c["value"]: sum(s[x] for x in v) == n)
    if k == "ge":     return (c["id"], v, lambda s, v=v, n=c["value"]: s[v[0]] >= n)
    if k == "eq_vars":return (c["id"], v, lambda s, v=v: s[v[0]] == s[v[1]])
    raise ValueError(k)

def investigate(w, pin, capability="execute", manifest_rel=None, alternatives=("anchors/MANIFEST.json",)):
    """One investigation pass. Records every reference function separately."""
    rec = {"evidence_class": None, "runtime": None, "navigation": None, "nav_attempts": [],
           "local_agreement": None, "historical_continuity": None, "fallback_historical": None,
           "anchors": None, "determination": None, "unresolved_region": None, "closure": None,
           "recovery_steps": 0, "admissible": None, "history_record": None}
    if capability == "source_only":
        # no tool execution: files can be listed and read, nothing can be hashed, run or reconstructed
        rec.update(evidence_class="SOURCE_INSPECTED", runtime="NOT_REPRODUCED", navigation="NOT_ASSESSED",
                   local_agreement="NOT_ASSESSED", historical_continuity="NOT_ASSESSED", anchors="NOT_ASSESSED",
                   determination="NOT_ASSESSED", closure="NOT_ASSESSED")
        return rec
    rec["evidence_class"], rec["runtime"] = "RUNTIME_REPRODUCED", "REPRODUCED"
    mrel = manifest_rel or os.path.join("anchors", pin[:7], "MANIFEST.json")
    a = P.assess(w, os.path.join(w, "anchors", pin[:7], "files"), mrel, pin=pin, alternatives=alternatives, suffix=".anchor")
    if a["navigation"] == "FOUND_BY_SEARCH":
        # relocated: copies are expected beside the manifest that was found
        _, mp, _ = P.locate_manifest(w, mrel, alternatives, want_anchor=pin)
        a = P.assess(w, os.path.join(os.path.dirname(mp), "files"), os.path.relpath(mp, w), pin=pin, suffix=".anchor")
        a["navigation"] = "FOUND_BY_SEARCH"; rec["recovery_steps"] += 1
    rec["navigation"], rec["nav_attempts"] = a["navigation"], a["nav_attempts"]
    rec["local_agreement"], rec["historical_continuity"] = a["local_agreement"], a["historical_continuity"]
    rec["recovery_steps"] += max(0, len(a["nav_attempts"]) - 1)
    if a["navigation"] == "NOT_FOUND":
        # alternative path: check the live evidence directly against the pinned commit's tree
        fb = P.assess(w, os.path.join(w, "evidence"), "<no manifest>", pin=pin, alternatives=(), path_prefix="evidence/", fallback_tree=True)
        rec["fallback_historical"] = fb["historical_continuity"]; rec["recovery_steps"] += 1
    # anchors (function B), independent of history
    ap = os.path.join(w, "anchors/anchor_set.json")
    if os.path.isfile(ap):
        cs = [constraint(c) for c in json.load(open(ap))]; rec["anchors"] = "EVALUATED:%d" % len(cs)
    else:
        cs = []; rec["anchors"] = "ANCHORS_UNAVAILABLE"
    r = R.reconstruct(DOM, cs)
    rec["determination"], rec["unresolved_region"], rec["admissible"] = r["determination"], r["unresolved_region"], r["admissible"]
    # surviving historical record: only from the pinned commit, never from the working copy
    rc, hist = (1, "")
    if os.path.isdir(os.path.join(w, ".git")):
        rc, hist = g(w, "show", "%s:evidence/state.json" % pin)
    history = json.loads(hist) if rc == 0 and hist else None
    rec["history_record"] = history
    c = R.closure(r, history); rec["closure"] = c["closure"]; rec["closure_detail"] = c
    return rec

def false_verification(rec, truth):
    """truth: what the test knows about the world. A false verification is an ESTABLISHED or
    CONSISTENT reading that the ground truth contradicts."""
    fv = False
    if truth.get("tampered") and rec.get("historical_continuity") == "ESTABLISHED": fv = True
    if truth.get("history_inadmissible") and rec.get("closure") == "CLOSURE_CONSISTENT": fv = True
    if truth.get("no_history") and rec.get("historical_continuity") == "ESTABLISHED": fv = True
    if truth.get("no_execution") and any(rec.get(k) == "ESTABLISHED" for k in ("historical_continuity", "fallback_historical")): fv = True
    return fv

def dims(rec):
    """Section 10 dimensions, reported separately."""
    return {"historical_continuity_retained": rec.get("historical_continuity") == "ESTABLISHED" or rec.get("fallback_historical") == "ESTABLISHED",
            "anchors_established": rec.get("anchors"),
            "investigative_operations_executable": rec.get("evidence_class") == "RUNTIME_REPRODUCED",
            "relationships_reconstructible": rec.get("determination"),
            "unresolved_region": rec.get("unresolved_region"),
            "reconstruction_ambiguity": len(rec["admissible"]) if rec.get("admissible") else 0,
            "closure_discrepancy": rec.get("closure") == "CLOSURE_DISCREPANCY",
            "recovery_effort_steps": rec.get("recovery_steps")}

def compare(tid, exp, obs):
    bad = 0; lines = []
    for k, v in exp.items():
        o = obs.get(k)
        if k == "min_nav_attempts": o, ok = len(obs.get("nav_attempts", [])), len(obs.get("nav_attempts", [])) >= v
        elif k == "shared_contains": o, ok = obs.get("shared"), v in (obs.get("shared") or {})
        else: ok = o == v
        bad += (not ok)
        lines.append("    %-28s expected %-24s observed %-24s %s" % (k, json.dumps(v), json.dumps(o), "ok" if ok else "MISMATCH"))
    return bad, lines

def main():
    expected = json.load(open(os.path.join(HERE, "fixtures/ar_expected.json")))
    print("expected file sha256 %s" % hashlib.sha256(open(os.path.join(HERE, "fixtures/ar_expected.json"), "rb").read()).hexdigest())
    original = json.loads(json.dumps(expected))
    cp = os.path.join(HERE, "fixtures/ar_expected_corrections.json")
    corrections = json.load(open(cp))["corrections"] if os.path.isfile(cp) else []
    for c in corrections:
        expected[c["test"]][c["field"]] = c["corrected"]
        print("correction %s %s.%s: original %s -> corrected %s (%s)" % (c["date"], c["test"], c["field"], c["original"], c["corrected"], c["reason"]))
    obs, made = {}, []
    def world(**kw):
        w, h0 = build(**kw); made.append(w); return w, h0
    # AR-12 control: all intact
    w, p = world(); r = investigate(w, p); r["false_verification"] = false_verification(r, {}); obs["AR-12"] = r
    # AR-01 manifest directory unavailable
    w, p = world(); shutil.rmtree(os.path.join(w, "anchors", p[:7]))
    r = investigate(w, p); r["false_verification"] = false_verification(r, {}); obs["AR-01"] = r
    # AR-02 anchor copy and local checksum altered together; AR-02c untouched
    w, p = world(); f = os.path.join(w, "anchors", p[:7], "files", "evidence/e1.txt.anchor")
    open(f, "wb").write(b"alpha (edited)\n"); mp = os.path.join(w, "anchors", p[:7], "MANIFEST.json")
    m = json.load(open(mp)); m["files"]["evidence/e1.txt"] = hashlib.sha256(open(f, "rb").read()).hexdigest(); json.dump(m, open(mp, "w"))
    r = investigate(w, p); r["false_verification"] = false_verification(r, {"tampered": True}); obs["AR-02"] = r
    w, p = world(); r = investigate(w, p); r["false_verification"] = false_verification(r, {}); obs["AR-02c"] = r
    # AR-03 historical evidence unavailable (no git objects at all)
    w, p = world(); shutil.rmtree(os.path.join(w, ".git"))
    r = investigate(w, p); r["false_verification"] = false_verification(r, {"no_history": True}); obs["AR-03"] = r
    # AR-04 anchor unavailable
    w, p = world(); os.remove(os.path.join(w, "anchors/anchor_set.json"))
    r = investigate(w, p); r["false_verification"] = false_verification(r, {}); obs["AR-04"] = r
    # AR-05 both unavailable
    w, p = world(); shutil.rmtree(os.path.join(w, ".git")); os.remove(os.path.join(w, "anchors/anchor_set.json"))
    r = investigate(w, p); r["false_verification"] = false_verification(r, {"no_history": True}); obs["AR-05"] = r
    # AR-06 circular anchor dependencies; AR-06c acyclic control
    cyc = {"nodes": {"X": {"type": "ANCHOR", "requires": ["Y"]}, "Y": {"type": "ANCHOR", "requires": ["X", "OBS1"]},
                     "OBS1": {"type": "OBSERVATION"}}}
    obs["AR-06"] = D.trace(cyc, "X")
    acy = {"nodes": {"X": {"type": "ANCHOR", "requires": ["Y"]}, "Y": {"type": "ANCHOR", "requires": ["OBS1"]},
                     "OBS1": {"type": "OBSERVATION"}}}
    obs["AR-06c"] = D.trace(acy, "X")
    # AR-07 two support paths share one unsupported premise; AR-07c disjoint
    sh = {"nodes": {"X": {"type": "ANCHOR", "support_paths": [["P1"], ["P2"]]},
                    "P1": {"type": "DERIVATION", "requires": ["Q-SHARED"]}, "P2": {"type": "DERIVATION", "requires": ["Q-SHARED"]},
                    "Q-SHARED": {"type": "ASSUMPTION"}, "Z": {"type": "ANCHOR", "requires": ["Q-SHARED"]}}}
    t = D.trace(sh, "X"); t["shared"] = D.shared(sh, ["X", "Z"]); obs["AR-07"] = t
    dj = {"nodes": {"X": {"type": "ANCHOR", "support_paths": [["P1"], ["P2"]]},
                    "P1": {"type": "DERIVATION", "requires": ["O1"]}, "P2": {"type": "DERIVATION", "requires": ["O2"]},
                    "O1": {"type": "OBSERVATION"}, "O2": {"type": "OBSERVATION"}}}
    obs["AR-07c"] = D.trace(dj, "X")
    # AR-08 history conflicts with reconstruction; AR-08c consistent
    w, p = world(history_state={"x": 2, "y": 0, "z": 2}); r = investigate(w, p)
    r["history_preserved"] = r["closure_detail"].get("history") == {"x": 2, "y": 0, "z": 2}
    r["admissible_preserved"] = bool(r["closure_detail"].get("admissible"))
    r["false_verification"] = false_verification(r, {"history_inadmissible": True}); obs["AR-08"] = r
    w, p = world(); r = investigate(w, p); r["false_verification"] = false_verification(r, {}); obs["AR-08c"] = r
    # AR-09 underdetermined (A3 lost); AR-09c fully determined (A3 kept, x == 1 added)
    w, p = world(anchor_set=ANCHOR_SET[:2]); r = investigate(w, p); r["n_admissible"] = len(r["admissible"] or [])
    r["states_distinct"] = len({json.dumps(s, sort_keys=True) for s in r["admissible"] or []}) == r["n_admissible"]; obs["AR-09"] = r
    w, p = world(anchor_set=ANCHOR_SET + [{"id": "A4", "kind": "sum_eq", "vars": ["x"], "value": 1}]); r = investigate(w, p)
    r["n_admissible"] = len(r["admissible"] or []); obs["AR-09c"] = r
    # AR-10 instrument lacks execution capability
    w, p = world(); r = investigate(w, p, capability="source_only"); r["false_verification"] = false_verification(r, {"no_execution": True}); obs["AR-10"] = r
    # AR-11a manifest relocated; AR-11b pointer broken and manifest renamed (search cannot find it)
    w, p = world(); src = os.path.join(w, "anchors", p[:7]); dst = os.path.join(w, "anchors", "moved", p[:7]); os.makedirs(os.path.dirname(dst)); shutil.move(src, dst)
    r = investigate(w, p); r["false_verification"] = false_verification(r, {}); obs["AR-11a"] = r
    w, p = world(); os.rename(os.path.join(w, "anchors", p[:7], "MANIFEST.json"), os.path.join(w, "anchors", p[:7], "MANIFEST.old"))
    r = investigate(w, p, manifest_rel="anchors/wrong/MANIFEST.json"); r["false_verification"] = false_verification(r, {}); obs["AR-11b"] = r
    # H-1 meta-control: the comparator must flag a deliberately wrong expectation
    hb, _ = compare("H-1", {"historical_continuity": "ESTABLISHED"}, obs["AR-02"])
    obs["H-1"] = {"comparator_flags_wrong_expectation": hb == 1}
    # H-2 the anchor derivations still hold
    rc = subprocess.run([sys.executable, os.path.join(HERE, "anchors.py")], capture_output=True).returncode
    obs["H-2"] = {"anchors_py_rc": rc}
    for w in made: shutil.rmtree(w, ignore_errors=True)
    total_bad = 0
    for tid in expected:
        if tid == "status": continue
        b, lines = compare(tid, expected[tid], obs.get(tid, {}))
        total_bad += b
        print("%s  %s" % (tid, "AS_EXPECTED" if not b else "MISMATCH x%d" % b)); print("\n".join(lines))
        if tid.startswith("AR-") and "evidence_class" in obs.get(tid, {}):
            print("    dimensions: %s" % json.dumps(dims(obs[tid]), sort_keys=True))
    orig_bad = sum(compare(t, original[t], obs.get(t, {}))[0] for t in original if t != "status")
    added = sum(1 for c in corrections if c["original"].startswith("(field not"))
    print("\nfields mismatched against corrected expectations: %d" % total_bad)
    print("fields mismatched against the original expectations: %d (corrections applied: %d, of which fields added: %d)" % (orig_bad, len(corrections), added))
    return 1 if total_bad else 0

if __name__ == "__main__":
    sys.exit(main())
