# SPDX-License-Identifier: CC0-1.0
"""K2-F-01 regression: provenance.py CLI exit status.

Added 2026-12-02 (Perplexity). Synthetic git fixture only. Checks that the CLI
exits 1 when historical_continuity is CONTRADICTED and 0 for ESTABLISHED and for
non-contradiction states (NO_EXTERNAL_PIN, INCOMPLETE). Exit 0 is not a pass.
"""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "experimental" / "anchor-provenance" / "provenance.py"


def git(d, *a):
    subprocess.run(["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@t", *a],
                   check=True, capture_output=True)


class ProvenanceExitStatus(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.repo = Path(self.d) / "repo"
        self.repo.mkdir()
        git(str(self.repo), "init", "-q")
        (self.repo / "a.txt").write_bytes(b"alpha\n")
        git(str(self.repo), "add", "a.txt")
        git(str(self.repo), "commit", "-qm", "pin")
        self.pin = subprocess.run(["git", "-C", str(self.repo), "rev-parse", "HEAD"],
                                  check=True, capture_output=True, text=True).stdout.strip()
        self.copies = Path(self.d) / "copies"
        self.copies.mkdir()
        (self.copies / "a.txt").write_bytes(b"alpha\n")
        self.write_manifest({"a.txt": hashlib.sha256(b"alpha\n").hexdigest()})

    def tearDown(self):
        shutil.rmtree(self.d)

    def write_manifest(self, files):
        (self.repo / "MANIFEST.json").write_text(json.dumps({"files": files}))

    def run_cli(self, pin=True):
        cmd = [sys.executable, str(TOOL), "--repo", str(self.repo), "--files-root", str(self.copies),
               "--manifest", "MANIFEST.json"]
        if pin:
            cmd += ["--pin", self.pin]
        r = subprocess.run(cmd, capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def test_established_exits_0(self):
        rc, out = self.run_cli()
        self.assertEqual(out["historical_continuity"], "ESTABLISHED")
        self.assertEqual(rc, 0)

    def test_contradicted_exits_1(self):
        (self.copies / "a.txt").write_bytes(b"tampered\n")
        self.write_manifest({"a.txt": hashlib.sha256(b"tampered\n").hexdigest()})
        rc, out = self.run_cli()
        self.assertEqual(out["local_agreement"], "AGREE")
        self.assertEqual(out["historical_continuity"], "CONTRADICTED")
        self.assertEqual(rc, 1)

    def test_no_external_pin_exits_0(self):
        rc, out = self.run_cli(pin=False)
        self.assertEqual(out["historical_continuity"], "NO_EXTERNAL_PIN")
        self.assertEqual(rc, 0)

    def test_incomplete_exits_0(self):
        (self.copies / "a.txt").unlink()
        rc, out = self.run_cli()
        self.assertEqual(out["historical_continuity"], "INCOMPLETE")
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
