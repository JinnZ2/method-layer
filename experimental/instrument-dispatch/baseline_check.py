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

  Each side is reported in its own class (PX-1, Perplexity PROPOSAL-01, after
  review finding P:F05 -- a disappeared defect is not an established output):

  baseline   BASELINE_DEFECT_REPRODUCED | ORIGINAL_DEFECT_NOT_REPRODUCED | NOT_EXECUTED
  fix        EXPECTED_OUTPUT_ESTABLISHED | EXPECTED_OUTPUT_NOT_ESTABLISHED | NOT_EXECUTED

  CORRECTED          baseline BASELINE_DEFECT_REPRODUCED AND fix EXPECTED_OUTPUT_ESTABLISHED
  NOT_DEMONSTRATED   anything else, with both side classes printed
  BASELINE_NOT_REACHABLE   the commit is not in this clone (shallow CI); its exit
                     status is an open contract question (P:F02 / REC-01), unchanged here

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


BASE_REPRO = "BASELINE_DEFECT_REPRODUCED"
BASE_NOT = "ORIGINAL_DEFECT_NOT_REPRODUCED"
FIX_OK = "EXPECTED_OUTPUT_ESTABLISHED"
FIX_NOT = "EXPECTED_OUTPUT_NOT_ESTABLISHED"
NOT_EXECUTED = "NOT_EXECUTED"


def side_class(r, side):
    """One side's class. Skipped, errored or missing -> NOT_EXECUTED."""
    if not r or r.get("verdict") in ("SKIPPED", "ERROR") or "defect" not in r:
        return NOT_EXECUTED
    if side == "baseline":
        return BASE_REPRO if r["defect"] else BASE_NOT
    return FIX_OK if (not r["defect"] and r["expected_established"]) else FIX_NOT


def classify(base, fix):
    b, f = side_class(base, "baseline"), side_class(fix, "fix")
    return ("CORRECTED" if (b == BASE_REPRO and f == FIX_OK) else "NOT_DEMONSTRATED"), b, f


def controls():
    """PX-1 acceptance: three constructed controls, run before any real case."""
    defect = {"verdict": "DEFECT", "defect": True, "expected_established": False}
    gone_wrong = {"verdict": "CLEAN", "defect": False, "expected_established": False}
    right = {"verdict": "CLEAN", "defect": False, "expected_established": True}
    skipped = {"verdict": "SKIPPED"}
    return [("(a) defect gone, output still wrong", classify(defect, gone_wrong)[0] != "CORRECTED"),
            ("(b) skipped case", classify(skipped, right)[0] != "CORRECTED"
             and classify(defect, skipped)[0] != "CORRECTED"),
            ("(c) genuine correction", classify(defect, right)[0] == "CORRECTED")]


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
        st, bc, fc = classify(b, f)
        rows.append({"case": name, "status": st, "baseline_class": bc, "fix_class": fc,
                     "baseline": b, "fix": f})
    return rows


def main(argv):
    if argv and argv[0] == "--selftest":
        print("checks are run by this script itself: python3 %s" % __file__)
        return 2
    ctl = controls()
    for label, ok in ctl:
        print("control %-40s %s" % (label, "OK" if ok else "FAILED"))
    if not all(ok for _, ok in ctl):
        print("controls failed; real cases not reported")
        return 1
    rows = compare()
    if rows is None:
        print("BASELINE_NOT_REACHABLE: commit %s not in this clone" % BASELINE[:12])
        return 0
    bad = 0
    for r in rows:
        print("%-52s %s  [baseline %s | fix %s]" % (r["case"], r["status"],
                                                     r["baseline_class"], r["fix_class"]))
        print("    baseline: %s" % r["baseline"].get("observed"))
        print("    fix:      %s" % r["fix"].get("observed"))
    n = len(rows)
    ne = sum(NOT_EXECUTED in (r["baseline_class"], r["fix_class"]) for r in rows)
    corr = sum(r["status"] == "CORRECTED" for r in rows)
    bad = n - corr - ne
    print("\ncases: %d   corrected: %d   not executed: %d   not demonstrated: %d"
          % (n, corr, ne, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
