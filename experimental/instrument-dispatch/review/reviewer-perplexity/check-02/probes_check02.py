#!/usr/bin/env python3
"""Perplexity CHECK-02 probes against method-layer claude/instrument-dispatch @ 5fca36d.
Stdlib + git CLI. Writes nothing to the repository under test; works in /tmp copies.
    SIMULATORS_PATH=<Simulators@b40dfde> python3 probes_check02.py <branch-url-or-path>
"""
import copy, hashlib, json, os, shutil, subprocess, sys, tempfile

SRC = sys.argv[1] if len(sys.argv) > 1 else "https://github.com/JinnZ2/method-layer"
SIM = os.environ.get("SIMULATORS_PATH")
BR, PIN = "claude/instrument-dispatch", "5fca36d"
FOLDER = "experimental/instrument-dispatch"

def sh(cmd, cwd=None, env=None):
    r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr

def shallow(tag, net=True):
    d = tempfile.mkdtemp(prefix="chk02-%s-" % tag)
    sh(["git", "clone", "-q", "--depth", "1", "--branch", BR, SRC, d])
    rc, head, _ = sh(["git", "rev-parse", "--short", "HEAD"], cwd=d)
    if not net:
        sh(["git", "remote", "set-url", "origin", "https://invalid.example/x.git"], cwd=d)
    return d, head.strip()

def bc(d, sim=True):
    env = dict(os.environ)
    if sim and SIM: env["SIMULATORS_PATH"] = SIM
    else: env.pop("SIMULATORS_PATH", None)
    rc, out, err = sh([sys.executable, "baseline_check.py"], cwd=os.path.join(d, FOLDER), env=env)
    src = [l for l in out.splitlines() if l.startswith("baseline source")]
    return rc, (src[0] if src else ""), out.strip().splitlines()[-1] if out.strip() else err.strip()[-200:]

def say(pid, desc, expected, observed, ok):
    print("%-5s %-58s EXPECTED %-34s OBSERVED %s  [%s]" % (pid, desc, expected, observed, "AS_EXPECTED" if ok else "DIFFERS"))

print("CHECK-02 probes; SIMULATORS_PATH=%s" % SIM)
# T1/T2 shallow clones
d1, h = shallow("t1"); print("head", h, "(pin %s)" % PIN)
rc, s, last = bc(d1); say("T1", "shallow clone, network: baseline_check", "rc 0, GIT_FETCH or ARCHIVE", "rc %d %s | %s" % (rc, s, last), rc == 0)
rc0, _, _ = sh(["git", "cat-file", "-e", "9bdf54c6bdf63141eb0d1882ddd0742242f4e6af^{commit}"], cwd=d1)
say("T1b", "side effect: anchor commit now present in the clone", "noted either way", "present" if rc0 == 0 else "absent", True)
d2, _ = shallow("t2", net=False)
rc, s, last = bc(d2); say("T2", "shallow clone, no network", "rc 0 via ARCHIVE", "rc %d %s | %s" % (rc, s, last), rc == 0 and "ARCHIVE" in s)
rc, s, last = bc(d2, sim=False); say("T2b", "no network, Simulators withheld (C-02 open)", "record exit code", "rc %d | %s" % (rc, last), True)
A = os.path.join(d2, FOLDER, "anchors", "9bdf54c")
f = os.path.join(A, "files", FOLDER, "dispatcher.py.anchor")
orig = open(f, "rb").read(); man = os.path.join(A, "MANIFEST.json"); morig = open(man, "rb").read()
open(f, "ab").write(b"\n# tamper\n")
rc, s, last = bc(d2); say("T3", "one anchor file altered, manifest unchanged", "rc 3 UNRESOLVED", "rc %d %s | %s" % (rc, s, last), rc == 3)
m = json.loads(morig); m["files"][FOLDER + "/dispatcher.py"] = hashlib.sha256(open(f, "rb").read()).hexdigest()
open(man, "w").write(json.dumps(m, indent=1))
rc, s, last = bc(d2); say("T4", "anchor file AND manifest altered together", "refuse (trust root outside tree)", "rc %d %s | %s" % (rc, s, last), rc != 0)
open(f, "wb").write(orig); open(man, "wb").write(morig)
print("manifest sha256 at %s: %s" % (PIN, hashlib.sha256(morig).hexdigest()))
# register gate
sys.path.insert(0, os.path.join(d2, FOLDER, "contracts")); import check_register as K
reg = json.load(open(os.path.join(d2, FOLDER, "contracts", "register.json")))
base = [e for e in reg["entries"] if e["id"] == "C-01"][0]
def g(pid, desc, mut, want_refuse=True):
    e = copy.deepcopy(base); mut(e)
    try: errs = K.check({"entries": [e]}); obs = "REFUSED" if errs else "ACCEPTED"
    except Exception as x: obs = "CRASH %s" % type(x).__name__
    say(pid, desc, "REFUSED" if want_refuse else "ACCEPTED", obs, (obs == "REFUSED") == want_refuse)
g("G0", "C-01 as filed (control)", lambda e: None, want_refuse=False)
g("G1", "basis 'Majority view' (control)", lambda e: e.update(basis_for_choice="Majority view"))
g("G2", "basis 'consensus of all three reviewers'", lambda e: e.update(basis_for_choice="consensus of all three reviewers"))
g("G3", "basis '2 of 3 reviewers agreed on C'", lambda e: e.update(basis_for_choice="2 of 3 reviewers agreed on C"))
g("G4", "basis whitespace only", lambda e: e.update(basis_for_choice="   "))
g("G5", "obligation_quote whitespace only", lambda e: e.update(obligation_quote=" "))
g("G6", "discriminating_fixture whitespace only", lambda e: e.update(discriminating_fixture=" "))
g("G7", "expiry_condition 'n/a'", lambda e: e.update(expiry_condition="n/a"))
g("G8", "expected outcomes differ only by a trailing space",
  lambda e: e.update(expected_per_reading={"A": "exit 3", "B": "exit 3 ", "C": "exit 3"}))
g("G9", "SETTLED on C; fixture does not separate C from A",
  lambda e: e.update(expected_per_reading={"A": "exit 3", "B": "exit 0", "C": "exit 3"}))
g("G10", "readings given as a string, not a list", lambda e: e.update(readings="ABC"))
# expected outputs resting on OPEN entries
cc = open(os.path.join(d2, FOLDER, "corrective_cases.py")).read()
st = {e["id"]: e["status"] for e in reg["entries"]}
for case, needle, entry in [("P1-03", "return st == E.PRESENT, st == E.EXCLUDED", "C-03"),
                            ("P1-04", "return st == E.ESTABLISHED_ABSENT, st == E.EXCLUDED", "C-03")]:
    say("X-" + case[3:], "%s expected output EXCLUDED; %s status" % (case, entry), "SETTLED if expected rests on it",
        "%s; expected=EXCLUDED in source: %s" % (st[entry], needle in cc), st[entry] == "SETTLED")
for d in (d1, d2): shutil.rmtree(d, ignore_errors=True)
