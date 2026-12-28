#!/usr/bin/env python3
"""
selftest_trace -- the C-01 tracer shown able to recover, to refuse, and to
reject a wrong-bytes match. Every arm runs in a temporary copy WITHOUT .git, so
GIT_LOCAL and GIT_FETCH cannot be the source. CC0. Stdlib only.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import trace_baseline as T  # noqa: E402

n = [0, 0]


def ok(label, cond, extra=""):
    n[0] += 1
    n[1] += not cond
    print("%s  %s %s" % ("ok  " if cond else "FAIL", label, extra))


def gitless_copy(with_anchors=True, keep_manifest=False):
    tmp = tempfile.mkdtemp(prefix="trace-")
    dst = os.path.join(tmp, "experimental", "instrument-dispatch")
    ign = shutil.ignore_patterns("__pycache__", "review") if with_anchors else \
        shutil.ignore_patterns("__pycache__", "review", "anchors")
    shutil.copytree(HERE, dst, ignore=ign)
    if not with_anchors and keep_manifest:
        md = os.path.join(dst, "anchors", "9bdf54c")
        os.makedirs(md)
        shutil.copy(T.MANIFEST, md)
    os.makedirs(os.path.join(tmp, "premise-traceability"))
    shutil.copy(os.path.join(REPO, "premise-traceability", "register_map.py"),
                os.path.join(tmp, "premise-traceability"))
    return tmp, dst


want = T.manifest()

# 1 recover from archive only
tmp, dst = gitless_copy(True)
r = T.trace(repo=tmp, roots=[os.path.join(dst, "anchors")], try_fetch=False)
ok("git-less copy with anchors -> RECOVERED", r["status"] == T.RECOVERED)
ok("every file sourced from ARCHIVE", all(v.startswith("ARCHIVE") for v in r["sources"].values()))
ok("recovered bytes hash-match manifest",
   all(T._sha(b) == want[p] for p, b in r["_bytes"].items()) and len(r["_bytes"]) == len(want))

# 2 names are not trusted: rename one archived file, still recovered by hash
f = os.path.join(dst, "anchors", "9bdf54c", "files", "experimental", "instrument-dispatch",
                 "dispatcher.py.anchor")
os.rename(f, f + ".renamed")
r = T.trace(repo=tmp, roots=[os.path.join(dst, "anchors")], try_fetch=False)
ok("renamed archive file still recovered by hash", r["status"] == T.RECOVERED)

# 3 wrong bytes under the right name are rejected
with open(f + ".renamed", "ab") as fh:
    fh.write(b"\n# tampered\n")
r = T.trace(repo=tmp, roots=[os.path.join(dst, "anchors")], try_fetch=False)
ok("tampered archive file rejected -> UNRESOLVED",
   r["status"] == T.UNRESOLVED and r["missing"] == ["experimental/instrument-dispatch/dispatcher.py"],
   str(r["missing"]))
shutil.rmtree(tmp)

# 4 nothing to recover from
tmp, dst = gitless_copy(False)
r = T.trace(repo=tmp, roots=[], try_fetch=False)
ok("no git, no archive -> UNRESOLVED with all files missing",
   r["status"] == T.UNRESOLVED and len(r["missing"]) == len(want))

# 5 end to end, manifest gone (no tether): exits 3, never 0 or 1
env = dict(os.environ, BASELINE_ARCHIVE="")
p = subprocess.run([sys.executable, os.path.join(dst, "baseline_check.py")],
                   capture_output=True, text=True, env=env, cwd=tmp)
ok("no manifest -> baseline_check exits 3", p.returncode == 3, "rc=%d" % p.returncode)
ok("and names the missing manifest", "anchor manifest" in p.stdout)
shutil.rmtree(tmp)

# 5b end to end, manifest present but no bytes anywhere: exits 3
tmp, dst = gitless_copy(False, keep_manifest=True)
p = subprocess.run([sys.executable, os.path.join(dst, "baseline_check.py")],
                   capture_output=True, text=True, env=env, cwd=tmp)
ok("manifest but no bytes -> baseline_check exits 3", p.returncode == 3, "rc=%d" % p.returncode)
ok("and says failure to reproduce, not a pass", "BASELINE_UNRESOLVED" in p.stdout
   and "MISSING" in p.stdout)
shutil.rmtree(tmp)

# 6 end to end: with anchors in a git-less copy, the comparison runs on archived bytes
tmp, dst = gitless_copy(True)
p = subprocess.run([sys.executable, os.path.join(dst, "baseline_check.py")],
                   capture_output=True, text=True, cwd=tmp)
ok("baseline_check on archive-recovered baseline runs", "baseline source: ARCHIVE" in p.stdout,
   p.stdout.splitlines()[3] if len(p.stdout.splitlines()) > 3 else p.stdout[-200:])
ok("and every case is CORRECTED or NOT_EXECUTED (none silently passed)",
   p.returncode in (0, 4) and "not demonstrated: 0" in p.stdout and "cases:" in p.stdout, "rc=%d" % p.returncode)
shutil.rmtree(tmp)

print("checks: %d   failed: %d" % tuple(n))
sys.exit(1 if n[1] else 0)
