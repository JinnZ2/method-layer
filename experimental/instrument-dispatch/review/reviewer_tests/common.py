"""Reviewer harness. Stdlib only. Imports the frozen worktrees read-only."""
import os, sys, json, traceback
sys.dont_write_bytecode = True
RR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ML = os.path.join(RR, "method-layer-9bdf54c")
SIM = os.path.join(RR, "Simulators-b40dfde")
DISP = os.path.join(ML, "experimental", "instrument-dispatch")
os.environ["SIMULATORS_PATH"] = SIM
sys.path.insert(0, DISP)
import dispatcher as D, registry as R, envelope as E, revalidation as RV, locate as L  # noqa

RESULTS = []
def arm(test, name, fn, expect):
    """Run one arm. exec_ok = ran without exception; detect = observed == expect."""
    try:
        obs = fn(); ex = True
    except Exception as e:
        obs = "%s: %s" % (type(e).__name__, e); ex = False
    det = ex and obs == expect
    RESULTS.append({"test": test, "arm": name, "exec_ok": ex, "observed": obs,
                    "expected": expect, "matches_expectation": det})
    print("%-6s %-44s exec=%-5s match=%-5s obs=%r" % (test, name, ex, det, obs))
    return obs

def load_sim(path, name):
    return L.load_module("Simulators", path, name)
