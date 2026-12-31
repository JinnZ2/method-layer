# SPDX-License-Identifier: CC0-1.0
"""tools/scope_moves: do the page's tables say what the programs printed? Written by Claude, 2026-12-31.

hold_ledger.py is rerun whole (about 2 seconds). scope_moves.py takes about 40 seconds, so here its
rule is run on 20 small worlds only, and its recorded output is compared with the page. Rerun it whole with
    python3 tools/scope_moves/scope_moves.py | diff - tools/scope_moves/printed.txt
These checks say the numbers were copied right. They say nothing about what the numbers mean.
"""
import contextlib
import io
from pathlib import Path
import random
import re
import sys
import unittest

HERE = Path(__file__).resolve().parents[1] / "tools" / "scope_moves"
sys.path.insert(0, str(HERE))
try:
    import hold_ledger
    import scope_moves as sm
finally:
    sys.path.remove(str(HERE))

PAGE = (HERE / "SCOPE-MOVES_for-AIs.txt").read_text(encoding="utf-8")
PRINTED = (HERE / "printed.txt").read_text(encoding="utf-8")
LEDGER = (HERE / "printed_ledger.txt").read_text(encoding="utf-8")
MOVES = ("stay", "force", "adapt", "modify")


def rows(text, names, width):
    """{name: its first `width` cells} for lines that start with a name and then a number"""
    out = {}
    for line in text.splitlines():
        cells = line.split()
        if len(cells) > width and cells[0] in names and re.match(r"-?\d", cells[1]):
            out[cells[0]] = [c.split("/")[0] for c in cells[1:width + 1]]
    return out


class ScopeMovesPage(unittest.TestCase):
    def test_first_table_matches_the_recorded_run(self):
        outside = PRINTED.split("outside it:")[1].split("edges:")[0]
        page = PAGE.split("200 made-up worlds:")[1].split("edges, links")[0]
        recorded = rows(outside, MOVES, 5)
        self.assertEqual(set(recorded), set(MOVES))
        self.assertEqual(rows(page, MOVES, 5), recorded)

    def test_edges_line_matches_the_recorded_run(self):
        recorded = dict(re.findall(r"^ +(\d+) +(\d+)/200", PRINTED.split("edges:")[1], re.M))
        line = next(l for l in PAGE.splitlines() if "edges, links added" in l)
        page = dict(re.findall(r"(\d+) links? (\d+)", line))
        self.assertEqual(len(page), 7)
        self.assertEqual(page, {k: recorded[k] for k in page})

    def test_ledger_reruns_to_the_recorded_output_and_the_page(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            hold_ledger.run()
        self.assertEqual(out.getvalue(), LEDGER)
        page = PAGE.split("THE BILL THAT STAYS OPEN")[1]
        recorded = rows(LEDGER, MOVES, 8)
        self.assertEqual(set(recorded), {"force", "adapt", "modify"})
        self.assertEqual(rows(page, MOVES, 8), recorded)

    def test_20_worlds_inside_and_outside_the_scope(self):
        for s in range(20):
            r = random.Random(f"test{s}")
            inside = sm.World(s, sm.links_all(0, r))
            self.assertEqual(sm.stay(inside, r), inside.top)
            self.assertEqual(sm.force(inside, r), inside.top)
            self.assertIsNone(sm.stay(sm.World(s, sm.links_all(2, r)), r))


if __name__ == "__main__":
    unittest.main()
