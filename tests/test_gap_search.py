"""Runs the experimental gap-search loop's offline selftest (fixtures, no network) in the main suite."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "..", "experimental", "gap-organization", "gap_search.py")


class TestGapSearch(unittest.TestCase):
    def test_selftest(self):
        out = subprocess.run([sys.executable, TOOL, "selftest"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn(" 0 failed", out.stdout)


if __name__ == "__main__":
    unittest.main()
