# SPDX-License-Identifier: CC0-1.0
"""provenance.py CLI exit map (K2-F-01; second change 2026-12-02).

Synthetic git fixture only. One case per field state:
  0  ESTABLISHED + AGREE
  1  CONTRADICTED; local DISAGREE; local FILE_MISSING
  3  NO_EXTERNAL_PIN; HISTORY_UNAVAILABLE; NOT_ASSESSED_NO_MANIFEST; MANIFEST_UNREADABLE;
     INCOMPLETE (fallback_tree, local NOT_ASSESSED)
  2  argparse usage
Also checks that stdout stays JSON with the four fields.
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
FIELDS = ("navigation", "local_agreement", "historical_continuity", "pin_source")


def git(d, *a):
    subprocess.run(["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@t", *a],
                   check=True, capture_output=True)


class ProvenanceExitMap(unittest.TestCase):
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

    def run_cli(self, pin="default", extra=()):
        cmd = [sys.executable, str(TOOL), "--repo", str(self.repo), "--files-root", str(self.copies),
               "--manifest", "MANIFEST.json", *extra]
        pin = self.pin if pin == "default" else pin
        if pin:
            cmd += ["--pin", pin]
        r = subprocess.run(cmd, capture_output=True, text=True)
        out = json.loads(r.stdout)
        for f in FIELDS:
            self.assertIn(f, out)
        return r.returncode, out

    def check(self, rc, out, hist, local, want):
        self.assertEqual((out["historical_continuity"], out["local_agreement"]), (hist, local))
        self.assertEqual(rc, want)

    # 0
    def test_established_agree_exits_0(self):
        self.check(*self.run_cli(), "ESTABLISHED", "AGREE", 0)

    # 1
    def test_contradicted_exits_1(self):
        (self.copies / "a.txt").write_bytes(b"tampered\n")
        self.write_manifest({"a.txt": hashlib.sha256(b"tampered\n").hexdigest()})
        self.check(*self.run_cli(), "CONTRADICTED", "AGREE", 1)

    def test_local_disagree_exits_1_even_without_pin(self):
        (self.copies / "a.txt").write_bytes(b"tampered\n")
        self.check(*self.run_cli(pin=None), "NO_EXTERNAL_PIN", "DISAGREE", 1)

    def test_file_missing_exits_1(self):
        (self.copies / "a.txt").unlink()
        self.check(*self.run_cli(), "INCOMPLETE", "FILE_MISSING", 1)

    # 3
    def test_no_external_pin_exits_3(self):
        self.check(*self.run_cli(pin=None), "NO_EXTERNAL_PIN", "AGREE", 3)

    def test_history_unavailable_exits_3(self):
        self.check(*self.run_cli(pin="0" * 40), "HISTORY_UNAVAILABLE", "AGREE", 3)

    def test_not_assessed_no_manifest_exits_3(self):
        (self.repo / "MANIFEST.json").unlink()
        self.check(*self.run_cli(), "NOT_ASSESSED_NO_MANIFEST", "NOT_ASSESSED", 3)

    def test_manifest_unreadable_exits_3(self):
        (self.repo / "MANIFEST.json").write_text("{not json")
        self.check(*self.run_cli(), "NOT_ASSESSED_NO_MANIFEST", "MANIFEST_UNREADABLE", 3)

    def test_incomplete_fallback_tree_exits_3(self):
        (self.repo / "MANIFEST.json").unlink()
        (self.copies / "a.txt").unlink()
        self.check(*self.run_cli(extra=("--fallback-tree",)), "INCOMPLETE", "NOT_ASSESSED", 3)

    # 2
    def test_usage_error_exits_2(self):
        r = subprocess.run([sys.executable, str(TOOL)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
