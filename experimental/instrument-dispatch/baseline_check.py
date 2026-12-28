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
  Baseline bytes come from trace_baseline.py (register C-01): local git, then a
  fetch, then hash-matched archive copies, each file verified against the anchor
  manifest. Every file's source is printed. If any file cannot be recovered:
  BASELINE_UNRESOLVED, exit 3 -- never a pass (REVIEW_ORDER_2: an unreachable
  baseline is a failure to reproduce).

    python3 baseline_check.py          print the table; exit 0 every case CORRECTED,
                                       1 some case not demonstrated, 3 baseline unresolved,
                                       4 nothing failed but some case was not executed
                                       (register C-02)
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import locate as L           # noqa: E402
import trace_baseline as T   # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BASELINE = T.ANCHOR
FOLDER = "experimental/instrument-dispatch"


def _cases(script_dir):
    # REC-02: the baseline runs from a temporary directory with no sibling
    # checkout, so both sides are told which Simulators this copy found.
    env, sim = dict(os.environ), L.simulators_root()
    if sim:
        env["SIMULATORS_PATH"] = os.path.abspath(sim)
    r = subprocess.run([sys.executable, os.path.join(script_dir, "corrective_cases.py"),
                        "--root", script_dir], capture_output=True, cwd=script_dir, env=env)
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


def compare(trace_result=None):
    tr = trace_result or T.trace(REPO)
    if tr["status"] != T.RECOVERED:
        return None, tr
    tmp = tempfile.mkdtemp(prefix="pr50-baseline-")
    try:
        T.materialize(tr, tmp)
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
    return rows, tr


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
    rows, tr = compare()
    srcs = sorted(set(v.split(" ")[0] for v in tr["sources"].values()))
    print("baseline source: %s  (%d/%d files verified against anchor manifest)"
          % ("+".join(srcs) or "none", len(tr["sources"]), len(tr["sources"]) + len(tr["missing"])))
    if rows is None:
        print(T.render(tr))
        print("BASELINE_UNRESOLVED: %d file(s) not recoverable; failure to reproduce, not a pass"
              % len(tr["missing"]))
        return 3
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
    return 1 if bad else 4 if ne else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
