"""Runs experimental/instrument-dispatch/selftest.py. Simulators-backed checks
are skipped (and counted) when the sibling repository is absent."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SELF = os.path.join(HERE, "..", "experimental", "instrument-dispatch", "selftest.py")


class TestInstrumentDispatch(unittest.TestCase):
    def test_selftest(self):
        p = subprocess.run([sys.executable, SELF], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("failed: 0", p.stdout.splitlines()[-1])


if __name__ == "__main__":
    unittest.main()
