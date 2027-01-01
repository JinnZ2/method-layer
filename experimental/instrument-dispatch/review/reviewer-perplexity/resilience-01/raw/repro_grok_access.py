#!/usr/bin/env python3
"""RESILIENCE-01 / G-series: reproduce the acquisition paths Grok declared (DECL-4) for
PR #50 @ 5fca36d, in throwaway directories under /tmp. Needs network and git; stdlib only.
Writes nothing to any repository. Prints one line per probe; raw tails are printed verbatim.
    python3 repro_grok_access.py
"""
import json, os, shutil, subprocess, sys, tempfile, time, urllib.request, urllib.error
OWNER = "JinnZ2"; ML = "method-layer"; SIMR = "Simulators"
T_SHORT, T_FULL = "5fca36d", "5fca36de2c183586cbf20fd22c1accb243f15cfe"
SIM_FULL = "b40dfdee8ee70310c62b712d8c2dc5c172c3f30e"
BR = "claude/instrument-dispatch"; D = "experimental/instrument-dispatch"
GROK16 = ["WORK_ORDER.md", "README.md", "dispatcher.py", "envelope.py", "revalidation.py", "registry.py",
          "locate.py", "correspondence.py", "find.py", "fixtures.py", "baseline_check.py", "selftest.py",
          "selftest_trace.py", "trace_baseline.py", "corrective_cases.py", "activation_index.json"]

def get(url, headers=None):
    req = urllib.request.Request(url, headers=dict({"User-Agent": "res01-probe"}, **(headers or {})))
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()
def sh(c, cwd=None, env=None, t=600):
    t0 = time.time()
    try:
        r = subprocess.run(c, cwd=cwd, env=env, capture_output=True, text=True, timeout=t)
        return r.returncode, r.stdout, r.stderr, time.time() - t0
    except subprocess.TimeoutExpired:
        return "TIMEOUT", "", "", time.time() - t0
def tail(s, n=3): return " / ".join(x.strip() for x in s.strip().splitlines()[-n:]) if s.strip() else "(empty)"
def raw(ref, path): return "https://raw.githubusercontent.com/%s/%s/%s/%s" % (OWNER, ML, ref, path)

print("RESILIENCE-01 G-series, %s UTC, python %s" % (time.strftime("%Y-%m-%d %H:%M", time.gmtime()), sys.version.split()[0]))
# G1 raw file by ref form
for ref in (T_SHORT, T_FULL, BR):
    s, _, b = get(raw(ref, D + "/WORK_ORDER.md")); print("G1 raw WORK_ORDER.md ref=%-42s -> HTTP %s, %d bytes" % (ref, s, len(b)))
# G2 contents API with short ref (unauthenticated, as a curl without token would be)
s, h, b = get("https://api.github.com/repos/%s/%s/contents/%s?ref=%s" % (OWNER, ML, D, T_SHORT))
print("G2 contents API ref=short -> HTTP %s, entries %s" % (s, len(json.loads(b)) if s == 200 else tail(b.decode(errors="replace"), 1)))
# G3 tree listing truncation
s, h, b = get("https://api.github.com/repos/%s/%s/git/trees/%s?recursive=1" % (OWNER, ML, T_FULL))
if s == 200:
    j = json.loads(b); sub = [t["path"] for t in j["tree"] if t["path"].startswith(D + "/")]
    print("G3 recursive tree @5fca36d -> truncated=%s, total %d, under %s: %d, anchors entries: %d, contracts entries: %d"
          % (j.get("truncated"), len(j["tree"]), D, len(sub), sum("/anchors/" in p for p in sub), sum("/contracts/" in p for p in sub)))
else: print("G3 tree -> HTTP %s" % s)
# G4 unauthenticated rate limit
s, h, b = get("https://api.github.com/rate_limit")
hl = {k.lower(): v for k, v in h.items()}
print("G4 unauthenticated core rate limit -> limit %s, remaining %s" % (json.loads(b)["resources"]["core"]["limit"] if s == 200 else "?", hl.get("x-ratelimit-remaining")))
# G5 shallow clone then revision-specific checkout / fetch
tmp = tempfile.mkdtemp(prefix="res01-g5-")
rc, o, e, dt = sh(["git", "clone", "-q", "--depth", "1", "--branch", BR, "https://github.com/%s/%s" % (OWNER, ML), tmp])
print("G5a shallow clone --depth 1 --branch %s -> rc %s (%.0fs)" % (BR, rc, dt))
rc, o, e, _ = sh(["git", "checkout", "-q", T_SHORT], cwd=tmp); print("G5b checkout %s in shallow clone -> rc %s | %s" % (T_SHORT, rc, tail(e, 1)))
rc, o, e, _ = sh(["git", "fetch", "-q", "--depth", "1", "origin", T_SHORT], cwd=tmp); print("G5c fetch short sha -> rc %s | %s" % (rc, tail(e, 1)))
rc, o, e, _ = sh(["git", "fetch", "-q", "--depth", "1", "origin", T_FULL], cwd=tmp); print("G5d fetch full sha -> rc %s" % rc)
rc, o, e, _ = sh(["git", "checkout", "-q", T_FULL], cwd=tmp); print("G5e checkout full sha after fetch -> rc %s" % rc)
rc, o, e, _ = sh(["git", "rev-parse", "--verify", "-q", "9bdf54c6bdf63141eb0d1882ddd0742242f4e6af^{commit}"], cwd=tmp); print("G5f anchor commit 9bdf54c present in shallow clone -> %s" % ("yes" if rc == 0 else "no"))
g5 = tmp
# G6 Grok-style flat download of the 16 files, then run
def runset(d, label, sim=None):
    env = {k: v for k, v in os.environ.items() if k != "SIMULATORS_PATH"}
    if sim: env["SIMULATORS_PATH"] = sim
    for f in ("selftest.py", "baseline_check.py"):
        rc, o, e, _ = sh([sys.executable, f], cwd=d, env=env, t=900)
        print("%s %s (SIMULATORS_PATH %s) -> rc %s | %s" % (label, f, "set" if sim else "unset", rc, tail(o + e, 2)))
flat = tempfile.mkdtemp(prefix="res01-g6-")
miss = []
for f in GROK16:
    s, _, b = get(raw(T_FULL, D + "/" + f))
    if s == 200: open(os.path.join(flat, f), "wb").write(b)
    else: miss.append((f, s))
print("G6 flat download of Grok's 16 files @5fca36d -> %d/16 obtained%s" % (16 - len(miss), (" missing " + str(miss)) if miss else ""))
runset(flat, "G6")
# G7 repo-relative layout, same 16 files, no anchors, no other repo dirs
rel = tempfile.mkdtemp(prefix="res01-g7-"); dd = os.path.join(rel, "method-layer", D); os.makedirs(dd)
for f in GROK16: shutil.copy(os.path.join(flat, f), dd)
runset(dd, "G7")
# G8 add the anchor archive by raw URLs listed in the manifest, keep no git
s, _, b = get(raw(T_FULL, D + "/anchors/9bdf54c/MANIFEST.json"))
man = json.loads(b); ad = os.path.join(dd, "anchors", "9bdf54c"); os.makedirs(os.path.join(ad, "files"), exist_ok=True)
open(os.path.join(ad, "MANIFEST.json"), "wb").write(b); got = 0
for p in man["files"]:
    s2, _, b2 = get(raw(T_FULL, D + "/anchors/9bdf54c/files/" + p + ".anchor"))
    if s2 == 200:
        q = os.path.join(ad, "files", p + ".anchor"); os.makedirs(os.path.dirname(q), exist_ok=True); open(q, "wb").write(b2); got += 1
print("G8 anchor archive via raw (manifest HTTP %s) -> %d/%d anchor files" % (s, got, len(man["files"])))
runset(dd, "G8")
# G9 Simulators acquisition at the pinned commit, shallow
sim = tempfile.mkdtemp(prefix="res01-g9-")
sh(["git", "init", "-q"], cwd=sim); sh(["git", "remote", "add", "origin", "https://github.com/%s/%s" % (OWNER, SIMR)], cwd=sim)
rc, o, e, dt = sh(["git", "fetch", "-q", "--depth", "1", "origin", SIM_FULL], cwd=sim, t=900)
rc2 = sh(["git", "checkout", "-q", "FETCH_HEAD"], cwd=sim)[0]
du = sh(["du", "-sm", sim])[1].split()[0] if rc == 0 else "?"
print("G9 Simulators shallow fetch @b40dfde -> rc %s/%s (%.0fs, %s MB on disk), TOOL_FINDER/finder.json present: %s" % (rc, rc2, dt, du, os.path.isfile(os.path.join(sim, "TOOL_FINDER", "finder.json"))))
runset(dd, "G10", sim=sim)
# G11 shallow clone (G5, now at 5fca36d) with Simulators: does the tracer reach the anchor commit?
env = dict(os.environ, SIMULATORS_PATH=sim)
rc, o, e, _ = sh([sys.executable, "baseline_check.py"], cwd=os.path.join(g5, D), env=env, t=900)
print("G11 shallow clone @5fca36d + Simulators: baseline_check -> rc %s | %s" % (rc, tail(o, 2)))
src = [l for l in o.splitlines() if l.startswith("baseline source")]; print("     %s" % (src[0] if src else "(no baseline source line)"))
for t in (g5, flat, rel, sim): shutil.rmtree(t, ignore_errors=True)
