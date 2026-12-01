#!/usr/bin/env python3
"""k2_reconcile_probes -- Perplexity's own probes for the priority findings in Kimi's RESILIENCE-02
(K2-F-01, F-03, F-04, F-10, F-15, F-19, F-21). Written without running or copying Kimi's probe code;
Kimi's finding text (claim, location) was read first. Stdlib + git CLI. No network.
argv[1] = path to a git checkout whose HEAD is the frozen target d7009ef.
Expectations are in EXP and were hashed before the first run (raw/k2_expectations.sha256)."""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile
SRC = os.path.abspath(sys.argv[1])
AP = os.path.join(SRC, "experimental/anchor-provenance")
sys.path.insert(0, AP)
import provenance as P, deps as D

EXP = {
 "X01_manifest_relative_traversal": "AGREE",
 "X02_manifest_absolute_path": "AGREE",
 "X03_symlink_to_outside": "AGREE",
 "X04a_duplicate_key_wrong_then_right": "AGREE",
 "X04b_duplicate_key_right_then_wrong": "DISAGREE",
 "X05_duplicate_test_key_in_expectations_rc": 0,
 "X06_empty_support_path_independent_paths": 2,
 "X07_cli_rc_on_CONTRADICTED": 0,
 "X08_check_entry_self_vouching_rc": 0,
 "X09_legit_later_change_vs_tamper_same_verdict": True,
 "X10a_matched_impl_and_expectation_change_harness_rc": 0,
 "X10b_H1_still_true": True,
 "X10c_check_entry_rc": 0,
 "X10d_git_diff_against_pin_detects": True,
}
def sha(b): return hashlib.sha256(b).hexdigest()
def run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=600); return r.returncode, r.stdout + r.stderr
def g(repo, *a): return run(["git", "-C", repo] + list(a))
obs = {}

def world():
    w = tempfile.mkdtemp(prefix="k2x_")
    os.makedirs(os.path.join(w, "ev")); open(os.path.join(w, "ev/a.txt"), "wb").write(b"a\n")
    open(os.path.join(w, "outside.txt"), "wb").write(b"outside\n")
    g(w, "init", "-q"); g(w, "-c", "user.name=x", "-c", "user.email=x@x", "add", "-A")
    g(w, "-c", "user.name=x", "-c", "user.email=x@x", "commit", "-qm", "h0")
    return w, g(w, "rev-parse", "HEAD")[1].strip()
def manifest(w, text):
    os.makedirs(os.path.join(w, "anchors/H0"), exist_ok=True)
    open(os.path.join(w, "anchors/H0/MANIFEST.json"), "w").write(text)
    return "anchors/H0/MANIFEST.json"

# X01..X03 boundary
w, p = world(); m = manifest(w, json.dumps({"anchor": p, "files": {"../outside.txt": sha(b"outside\n")}}))
obs["X01_manifest_relative_traversal"] = P.assess(w, os.path.join(w, "ev"), m)["local_agreement"]
outside_abs = os.path.join(w, "outside.txt")
m = manifest(w, json.dumps({"anchor": p, "files": {outside_abs: sha(b"outside\n")}}))
obs["X02_manifest_absolute_path"] = P.assess(w, os.path.join(w, "ev"), m)["local_agreement"]
os.symlink(outside_abs, os.path.join(w, "ev/link.txt"))
m = manifest(w, json.dumps({"anchor": p, "files": {"link.txt": sha(b"outside\n")}}))
obs["X03_symlink_to_outside"] = P.assess(w, os.path.join(w, "ev"), m)["local_agreement"]

# X04 duplicate keys in a manifest
good, bad = sha(b"a\n"), "0" * 64
m = manifest(w, '{"anchor": "%s", "files": {"a.txt": "%s", "a.txt": "%s"}}' % (p, bad, good))
obs["X04a_duplicate_key_wrong_then_right"] = P.assess(w, os.path.join(w, "ev"), m)["local_agreement"]
m = manifest(w, '{"anchor": "%s", "files": {"a.txt": "%s", "a.txt": "%s"}}' % (p, good, bad))
obs["X04b_duplicate_key_right_then_wrong"] = P.assess(w, os.path.join(w, "ev"), m)["local_agreement"]

# X06 empty support path
gmap = {"nodes": {"A": {"type": "ANCHOR", "support_paths": [[], ["O1"]]}, "O1": {"type": "OBSERVATION"}}}
obs["X06_empty_support_path_independent_paths"] = D.trace(gmap, "A")["independent_paths"]

# X07 CLI exit code on CONTRADICTED (history: copy differs from pinned blob)
os.makedirs(os.path.join(w, "copies"), exist_ok=True); open(os.path.join(w, "copies/a.txt"), "wb").write(b"tampered\n")
m = manifest(w, json.dumps({"anchor": p, "files": {"a.txt": sha(b"tampered\n")}}))
rc, out = run([sys.executable, os.path.join(AP, "provenance.py"), "--repo", w, "--files-root", os.path.join(w, "copies"),
               "--manifest", m, "--pin", p, "--path-prefix", "ev/"])
obs["X07_cli_rc_on_CONTRADICTED"] = rc; obs["X07_text_verdict"] = json.loads(out)["historical_continuity"]

# X09 legitimate later change vs tamper, assessed against the old pin
open(os.path.join(w, "ev/a.txt"), "wb").write(b"a v2\n")
g(w, "-c", "user.name=x", "-c", "user.email=x@x", "commit", "-qam", "legit v2")
m = manifest(w, json.dumps({"anchor": p, "files": {"a.txt": sha(b"a v2\n")}}))
legit = P.assess(w, os.path.join(w, "ev"), m, pin=p, path_prefix="ev/")
g(w, "reset", "-q", "--hard", p); open(os.path.join(w, "ev/a.txt"), "wb").write(b"a v2\n")
tamper = P.assess(w, os.path.join(w, "ev"), m, pin=p, path_prefix="ev/")
keys = ("local_agreement", "historical_continuity", "pin_source", "navigation")
obs["X09_legit"] = {k: legit[k] for k in keys}; obs["X09_tamper"] = {k: tamper[k] for k in keys}
obs["X09_legit_later_change_vs_tamper_same_verdict"] = obs["X09_legit"] == obs["X09_tamper"]
shutil.rmtree(w, ignore_errors=True)

# X05, X08, X10 on a local clone of the checkout at its HEAD
c = tempfile.mkdtemp(prefix="k2c_"); run(["git", "clone", "-q", SRC, c]); head = g(c, "rev-parse", "HEAD")[1].strip()
obs["clone_head"] = head
cap = os.path.join(c, "experimental/anchor-provenance")
# X05 duplicate test key in ar_expected.json: a wrong AR-12 block placed first, the original after it
ef = os.path.join(cap, "fixtures/ar_expected.json"); txt = open(ef).read()
blk = re.search(r'\n "AR-12":\s*\{[^}]*\}', txt).group(0)
wrong = blk.replace('"AR-12":', '"AR-12":', 1).replace("CLOSURE_CONSISTENT", "CLOSURE_DISCREPANCY")
txt2 = txt.replace('\n "AR-01":', wrong + ',\n "AR-01":', 1)
open(ef, "w").write(txt2)
obs["X05_duplicate_key_count"] = txt2.count('"AR-12":')
obs["X05_duplicate_test_key_in_expectations_rc"] = run([sys.executable, os.path.join(cap, "resilience_tests.py")])[0]
g(c, "checkout", "-q", "--", "experimental/anchor-provenance/fixtures/ar_expected.json")
# X08 self-vouching: alter a checksummed file and update ai_entry.json to match
ae = os.path.join(c, "experimental/instrument-dispatch/ai_entry.json"); j = json.load(open(ae))
tgt = "experimental/instrument-dispatch/fixtures.py"; fp = os.path.join(c, tgt)
open(fp, "ab").write(b"\n# tampered\n"); j["expected_checksums_at_draft"][tgt] = sha(open(fp, "rb").read())
json.dump(j, open(ae, "w"), indent=1)
rc, out = run([sys.executable, os.path.join(cap, "check_entry.py"), c]); obs["X08_check_entry_self_vouching_rc"] = rc
obs["X08_tail"] = out.strip().splitlines()[-1]
g(c, "checkout", "-q", "--", tgt, "experimental/instrument-dispatch/ai_entry.json")
# X10 matched implementation + expectation change
rf = os.path.join(cap, "reconstruct.py"); s = open(rf).read()
s2 = s.replace('    det = "INCONSISTENT" if not adm else', '    adm = adm[:1]\n    det = "INCONSISTENT" if not adm else', 1)
assert s2 != s; open(rf, "w").write(s2)
rc1, out1 = run([sys.executable, os.path.join(cap, "resilience_tests.py")])
mism, tid = [], None
for line in out1.splitlines():
    mt = re.match(r"^(\S+)\s+(AS_EXPECTED|MISMATCH)", line)
    if mt: tid = mt.group(1); continue
    mf = re.match(r"^\s{4}(\S+)\s+expected (.+?)\s+observed (.+?)\s+MISMATCH$", line)
    if mf and tid: mism.append((tid, mf.group(1), mf.group(2).strip(), json.loads(mf.group(3).strip())))
obs["X10_mutated_rc_before_matching"] = rc1; obs["X10_mismatches_before_matching"] = [[a, b, cc, d] for a, b, cc, d in mism]
cp = os.path.join(cap, "fixtures/ar_expected_corrections.json"); cj = json.load(open(cp))
for t, f, e, o in mism:
    cj["corrections"].append({"date": "2026-12-01", "test": t, "field": f, "original": e, "corrected": o, "reason": "matched change (probe X10)"})
json.dump(cj, open(cp, "w"), indent=1)
rc2, out2 = run([sys.executable, os.path.join(cap, "resilience_tests.py")])
obs["X10a_matched_impl_and_expectation_change_harness_rc"] = rc2
obs["X10_summary"] = [l for l in out2.splitlines() if l.startswith("fields mismatched")]
h1 = re.search(r"comparator_flags_wrong_expectation\s+expected (\S+)\s+observed (\S+)", out2)
obs["X10b_H1_still_true"] = bool(h1) and h1.group(2) == "true"
obs["X10c_check_entry_rc"] = run([sys.executable, os.path.join(cap, "check_entry.py"), c])[0]
obs["X10d_git_diff_against_pin_detects"] = g(c, "diff", "--quiet", head, "--", "experimental/anchor-provenance")[0] == 1
obs["X10_mutation_check_rc"] = run([sys.executable, os.path.join(cap, "mutation_check.py")])[0]
shutil.rmtree(c, ignore_errors=True)

res = {k: {"expected": v, "observed": obs.get(k), "verdict": "MATCH" if obs.get(k) == v else "MISMATCH"} for k, v in EXP.items()}
print(json.dumps({"results": res, "context": {k: v for k, v in obs.items() if k not in EXP},
                  "summary": {"cases": len(EXP), "mismatches": sum(r["verdict"] == "MISMATCH" for r in res.values())}}, indent=1, sort_keys=True))
