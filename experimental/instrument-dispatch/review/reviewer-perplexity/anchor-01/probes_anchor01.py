#!/usr/bin/env python3
"""ANCHOR-01 probes: test two of the five proposed anchor types against the CHECK-02 T4 gap
(in-tree MANIFEST + anchor bytes edited together read 9/9 CORRECTED).
Works in /tmp shallow clones of claude/instrument-dispatch; writes nothing to the repository.
    SIMULATORS_PATH=<Simulators@b40dfde> python3 probes_anchor01.py
Needs network for E1 (GitHub API) and the gh CLI.
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
SIM = os.environ.get("SIMULATORS_PATH"); BR = "claude/instrument-dispatch"
URL = "https://github.com/JinnZ2/method-layer"; ANC = "9bdf54c6bdf63141eb0d1882ddd0742242f4e6af"
F = "experimental/instrument-dispatch"; AF = F + "/anchors/9bdf54c/files/"

def sh(c, cwd=None, env=None):
    r = subprocess.run(c, cwd=cwd, env=env, capture_output=True, text=True); return r.returncode, r.stdout, r.stderr
def gitblob(b): return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
def clone():
    d = tempfile.mkdtemp(prefix="anc01-"); sh(["git", "clone", "-q", "--depth", "1", "--branch", BR, URL, d])
    sh(["git", "remote", "set-url", "origin", "https://invalid.example/x.git"], cwd=d); return d
def bc(d):
    env = dict(os.environ); env["SIMULATORS_PATH"] = SIM
    rc, out, err = sh([sys.executable, "baseline_check.py"], cwd=os.path.join(d, F), env=env)
    if not out.strip(): return rc, ["(no stdout) stderr tail: " + err.strip().splitlines()[-1] if err.strip() else "(no output)"]
    rows = [l for l in out.splitlines() if l.startswith("P1-") or l.startswith("cases:") or l.startswith("baseline source")]
    return rc, rows
def retamper(d, rel, old, new):
    p = os.path.join(d, AF, rel + ".anchor"); b = open(p, "rb").read(); assert old in b, (rel, old)
    open(p, "wb").write(b.replace(old, new, 1))
    m = os.path.join(d, F, "anchors/9bdf54c/MANIFEST.json"); j = json.load(open(m))
    j["files"][rel] = hashlib.sha256(open(p, "rb").read()).hexdigest(); json.dump(j, open(m, "w"), indent=1)
def external(d):
    rc, out, err = sh(["gh", "api", "repos/JinnZ2/method-layer/git/trees/%s?recursive=1" % ANC])
    tree = {t["path"]: t["sha"] for t in json.loads(out)["tree"]}
    m = json.load(open(os.path.join(d, F, "anchors/9bdf54c/MANIFEST.json")))["files"]
    res = []
    for rel in sorted(m):
        b = open(os.path.join(d, AF, rel + ".anchor"), "rb").read()
        res.append((rel, gitblob(b) == tree.get(rel)))
    return res

print("ANCHOR-01 probes; SIMULATORS_PATH=%s" % SIM)
d = clone(); print("head", sh(["git", "rev-parse", "--short", "HEAD"], cwd=d)[1].strip())
r = external(d); print("E1a external anchor (GitHub tree @9bdf54c, git blob sha1) vs untouched anchor bytes: %d/%d match" % (sum(x for _, x in r), len(r)))
retamper(d, F + "/dispatcher.py", b"\n", b"\n# behaviour-neutral tamper\n")
rc, rows = bc(d); print("T4  repeat: neutral tamper of anchor+manifest -> rc %d | %s | %s" % (rc, rows[0], rows[-1]))
r = external(d); bad = [p for p, ok in r if not ok]
print("E1b external anchor after the same tamper: %d/%d match; mismatched: %s  -> %s" % (len(r) - len(bad), len(r), bad, "DETECTED" if bad else "MISSED"))
shutil.rmtree(d, ignore_errors=True)
d = clone()
retamper(d, F + "/envelope.py", b"evidence_basis=UNMEASURED", b"evidence_basis=\"MEASURED_ABSENT\"")
rc, rows = bc(d); p115 = [x for x in rows if x.startswith("P1-15")]
print("E2  operational anchor: behaviour-changing tamper (baseline default evidence_basis) with manifest updated -> rc %d | %s | %s" % (rc, p115[0] if p115 else "?", rows[-1]))
print("    -> %s" % ("DETECTED (P1-15 no longer CORRECTED)" if (not p115) or ("CORRECTED" not in p115[0]) or ("NOT_DEMONSTRATED" in p115[0]) else "MISSED"))
print("    full P1 rows:"); [print("     ", x) for x in rows]
r = external(d); bad = [p for p, ok in r if not ok]; print("E2b external anchor on the same tamper: mismatched %s" % bad)
shutil.rmtree(d, ignore_errors=True)
