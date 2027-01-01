"""Runs experimental/instrument-dispatch/selftest.py. Simulators-backed checks
are skipped (and counted) when the sibling repository is absent."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SELF = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "selftest.py")
BASE = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "baseline_check.py")
TRACE = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "selftest_trace.py")
REC = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "rec_cases.py")
REGI = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "contracts", "selftest_register.py")


class TestInstrumentDispatch(unittest.TestCase):
    def test_selftest(self):
        p = subprocess.run([sys.executable, SELF], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("failed: 0", p.stdout.splitlines()[-1])

    def test_corrections_fail_on_baseline_first(self):
        """Every corrective case reads DEFECT on 9bdf54c and CLEAN now.
        BASELINE_NOT_REACHABLE (shallow clone) passes and says so."""
        p = subprocess.run([sys.executable, BASE], capture_output=True, text=True)
        last = p.stdout.strip().splitlines()[-1]
        # register C-02 (2026-12-28): cases not executed (no Simulators) exit 4, never 0
        want = 0 if "not executed: 0" in last else 4
        self.assertEqual(p.returncode, want, p.stdout + p.stderr)
        self.assertIn("not demonstrated: 0", last)

    def test_reproduced_findings(self):
        """REC-02..REC-18 and the contract fixtures: defect on d3f3d9a, expected output
        now, controls on both. 3 = d3f3d9a not in this clone, 4 = Simulators absent;
        the current side is judged in every case."""
        p = subprocess.run([sys.executable, REC], capture_output=True, text=True)
        self.assertIn(p.returncode, (0, 3, 4), p.stdout + p.stderr)
        self.assertNotIn("NOT_DEMONSTRATED", p.stdout)

    def test_baseline_tracer(self):
        """C-01: an unrecoverable baseline exits 3; archived anchor bytes recover it."""
        p = subprocess.run([sys.executable, TRACE], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)


class TestContractRegister(unittest.TestCase):
    def test_register_gate(self):
        p = subprocess.run([sys.executable, REGI], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main()
