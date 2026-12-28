"""gaps.py pull reads the number-provenance rows (gaps_np.jsonl), and leaves them out when the file is absent."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "experimental", "gap-organization")
TOOL = os.path.join(DIR, "gaps.py")


def pull(*argv, **env):
    out = subprocess.run([sys.executable, TOOL, "pull", "--fmt", "ids", *argv],
                         capture_output=True, text=True, env=dict(os.environ, **env))
    if out.returncode:
        raise AssertionError(out.stderr)
    return out.stdout.split()


class TestGapsNp(unittest.TestCase):
    def test_every_imported_row_is_pulled_once(self):
        with open(os.path.join(DIR, "gaps_np.jsonl"), encoding="utf-8") as f:
            want = [json.loads(line)["id"] for line in f if line.strip()]
        got = pull("--format", "number_provenance_register", "--has-fill")
        self.assertEqual(sorted(got), sorted(want))

    def test_text_search_reaches_one_row_and_a_missing_file_is_not_an_error(self):
        row = {"id": "G-np", "repo": "R", "path": "p", "line": None, "tier": "A", "heading": None,
               "source_format": "number_provenance_register", "statement": "zzfixture ratio = 0.25",
               "fill_condition": "source or VOID", "provenance": {"provenance_mode": "NATIVE"}}
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "np.jsonl")
            with open(p, "w", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")
            self.assertEqual(pull("--text", "zzfixture", GAPS_NP=p), ["G-np"])
            self.assertEqual(pull("--text", "zzfixture", GAPS_NP=os.path.join(d, "absent.jsonl")), [])


if __name__ == "__main__":
    unittest.main()
