#!/usr/bin/env python3
"""
baseline_check -- every corrective test must fail on the frozen review baseline
before it passes on the fix (GPT requirement 1, relayed 2026-11-30).

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-11-30. CC0. Stdlib only
(plus the git CLI, to read the baseline commit; nothing is checked out or edited).

Baseline: commit 9bdf54c, the commit the independent review froze. Its
instrument-dispatch folder and premise-traceability/register_map.py are read
with `git show` into a temporary directory, and corrective_cases.py is run
there and against the working copy. Per case:

  CORRECTED          baseline DEFECT, fix CLEAN
  NOT_DEMONSTRATED   anything else; the reason names which side failed
  SKIPPED            the case needs Simulators and it is not reachable
  BASELINE_NOT_REACHABLE   the commit is not in this clone (shallow CI)

    python3 baseline_check.py          print the table; exit 1 unless every
                                       non-skipped case is CORRECTED
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BASELINE = "9bdf54c6bdf63141eb0d1882ddd0742242f4e6af"
FOLDER = "experimental/instrument-dispatch"
EXTRA = ["premise-traceability/register_map.py"]


def _git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args), capture_output=True)


def extract(dest):
    if _git("cat-file", "-e", BASELINE + "^{commit}").returncode != 0:
        return False
    names = _git("ls-tree", "-r", "--name-only", BASELINE, FOLDER).stdout.decode().split()
    for n in [x for x in names if x.endswith(".py")] + EXTRA:
        blob = _git("show", "%s:%s" % (BASELINE, n))
        if blob.returncode != 0:
            return False
        p = os.path.join(dest, n)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(blob.stdout)
    return True


def _cases(script_dir):
    r = subprocess.run([sys.executable, os.path.join(script_dir, "corrective_cases.py"),
                        "--root", script_dir], capture_output=True, cwd=script_dir)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode()[-800:])
    return json.loads(r.stdout)


def compare():
    tmp = tempfile.mkdtemp(prefix="pr50-baseline-")
    try:
        if not extract(tmp):
            return None
        bdir = os.path.join(tmp, FOLDER)
        shutil.copy(os.path.join(HERE, "corrective_cases.py"), bdir)
        base, fix = _cases(bdir), _cases(HERE)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    rows = []
    for name in sorted(fix):
        b, f = base.get(name, {}), fix[name]
        if "SKIPPED" in (b.get("verdict"), f["verdict"]):
            st = "SKIPPED"
        elif b.get("verdict") == "DEFECT" and f["verdict"] == "CLEAN":
            st = "CORRECTED"
        else:
            st = "NOT_DEMONSTRATED (baseline %s, fix %s)" % (b.get("verdict"), f["verdict"])
        rows.append({"case": name, "status": st, "baseline": b, "fix": f})
    return rows


def main(argv):
    if argv and argv[0] == "--selftest":
        print("checks are run by this script itself: python3 %s" % __file__)
        return 2
    rows = compare()
    if rows is None:
        print("BASELINE_NOT_REACHABLE: commit %s not in this clone" % BASELINE[:12])
        return 0
    bad = 0
    for r in rows:
        print("%-52s %s" % (r["case"], r["status"]))
        print("    baseline: %s" % r["baseline"].get("observed"))
        print("    fix:      %s" % r["fix"].get("observed"))
        bad += not (r["status"] == "CORRECTED" or r["status"] == "SKIPPED")
    n = len(rows)
    sk = sum(r["status"] == "SKIPPED" for r in rows)
    print("\ncases: %d   corrected: %d   skipped: %d   not demonstrated: %d"
          % (n, n - sk - bad, sk, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
