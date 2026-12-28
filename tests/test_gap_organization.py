"""Runs the experimental gap-organization selftest inside the main suite."""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "..", "experimental", "gap-organization", "gaps.py")
PULL = os.path.join(HERE, "..", "experimental", "gap-organization", "pull.py")
REUSE = os.path.join(HERE, "..", "experimental", "gap-organization", "reuse.py")
LIBRARY = os.path.join(HERE, "..", "experimental", "gap-organization", "library", "library.py")
REGISTRY = os.path.join(HERE, "..", "experimental", "gap-organization", "registry", "registry.py")


class TestGapOrganization(unittest.TestCase):
    def test_selftest(self):
        out = subprocess.run([sys.executable, TOOL, "selftest"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("0 failed", out.stdout)

    def test_pull_selftest(self):
        out = subprocess.run([sys.executable, PULL, "selftest"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("0 failed", out.stdout)

    def test_registry_selftest(self):
        out = subprocess.run([sys.executable, REGISTRY, "selftest"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("0 failed", out.stdout)

    def test_library_selftest(self):
        out = subprocess.run([sys.executable, LIBRARY, "selftest"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("0 failed", out.stdout)

    def test_reuse_selftest(self):
        out = subprocess.run([sys.executable, REUSE, "selftest"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("0 failed", out.stdout)


if __name__ == "__main__":
    unittest.main()
