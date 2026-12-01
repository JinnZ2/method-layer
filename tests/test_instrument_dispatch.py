"""Runs experimental/instrument-dispatch/selftest.py. Simulators-backed checks
are skipped (and counted) when the sibling repository is absent."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SELF = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "selftest.py")
BASE = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "baseline_check.py")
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
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        last = p.stdout.strip().splitlines()[-1]
        self.assertTrue("not demonstrated: 0" in last or "BASELINE_NOT_REACHABLE" in last, last)


class TestContractRegister(unittest.TestCase):
    def test_register_gate(self):
        p = subprocess.run([sys.executable, REGI], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main()
