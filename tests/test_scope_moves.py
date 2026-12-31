# SPDX-License-Identifier: CC0-1.0
"""tools/scope_moves: does the page say what the programs printed, and do the programs do what the page says?
Written by Claude, 2026-12-31, fourth version, after three outside reviews.

hold_ledger.py is rerun whole. scope_moves.py takes 7 to 15 seconds, so here it runs on a few worlds and its recorded
output is compared with the page. Rerun it whole with
    python3 tools/scope_moves/scope_moves.py | diff - tools/scope_moves/printed.txt
Passing says the copying and the mechanics are right. It says nothing about what the numbers mean outside the toy.
"""
import contextlib
import io
from pathlib import Path
import random
import re
import sys
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parents[1] / "tools" / "scope_moves"
sys.path.insert(0, str(HERE))
try:
    import hold_ledger as hl
    import scope_moves as sm
finally:
    sys.path.remove(str(HERE))

PAGE = (HERE / "SCOPE-MOVES_for-AIs.txt").read_text(encoding="utf-8")
PRINTED = (HERE / "printed.txt").read_text(encoding="utf-8")
LEDGER = (HERE / "printed_ledger.txt").read_text(encoding="utf-8")


def rows(text, names, width):
    """{name: its first `width` cells, denominators kept, the page's * taken off}"""
    out = {}
    for line in text.splitlines():
        cells = line.replace("*", "").split()
        if len(cells) > width and cells[0] in names and re.match(r"\d", cells[1]):
            out[cells[0]] = cells[1:width + 1]
    return out


class PageMatchesTheRecordedRun(unittest.TestCase):
    def test_first_table(self):
        names = ("stay", "unsaid", "adapt", "modify")
        recorded = rows(PRINTED.split("outside it:")[1].split("stay's check")[0], names, 5)
        self.assertEqual(set(recorded), set(names))
        self.assertEqual(recorded["unsaid"][:2], ["200/200", "69/200"])
        self.assertEqual(rows(PAGE.split("200 made-up worlds:")[1].split("height: 0")[0], names, 5), recorded)

    def test_edges_and_first_miss(self):
        part = PRINTED.split("edges:")[1]
        recorded = dict(re.findall(r"^ +(\d+) +(\d+/200)", part, re.M))
        text = PAGE.split("edges, one more link")[1].split("What to see")[0]
        page = dict(re.findall(r"(\d+) links? (\d+/200)", text))
        self.assertEqual(len(page), 7)
        self.assertEqual(page, {k: recorded[k] for k in page})
        self.assertEqual(re.search(r"By link (\d+), half", text).group(1), re.search(r"once by link (\d+)", part).group(1))

    def test_what_stay_let_through(self):
        recorded = re.findall(r"^ +([1-4]) +(\d+)/1000 +(\d+)/(\d+)", PRINTED.split("stay's check")[1].split("edges:")[0], re.M)
        self.assertTrue(all(through == whole for _, through, _, whole in recorded))
        text = PAGE.split("Of 1000 grounds with one link")[1].split("THE BILL")[0]
        page = [("1",) + re.search(r"let (\d+) through, and (\d+) of", text).groups()]
        page += re.findall(r"(\d) links (\d+) and (\d+)", text)
        self.assertEqual(page, [r[:3] for r in recorded])

    def test_what_the_copy_promised(self):
        promised = re.findall(r"copy promised ([\d.]+)", PRINTED)[1]
        self.assertIn(f"promised a height of {promised}, on the real place's scale. The real place gave 0.475.", PAGE)

    def test_ledger_reruns_and_matches(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            hl.run()
        self.assertEqual(out.getvalue(), LEDGER)
        recorded = rows(LEDGER, hl.NAMES, 9)
        self.assertEqual(set(recorded), set(hl.NAMES))
        self.assertEqual(rows(PAGE.split("after paying stops")[1], hl.NAMES, 9), recorded)

    def test_the_other_zero(self):
        force, adapt = re.search(r"yesterday's spot, sees only who left it: force ([\d.]+) in every round, adapt ([\d.]+)", LEDGER).groups()
        carried = f"{float(adapt) - float(rows(LEDGER, hl.NAMES, 9)['adapt'][0]):.1f}"
        page = " ".join(PAGE.split())
        self.assertIn(f"force would show {force} in every round, because it never leaves*, and adapt {adapt}.", page)
        self.assertIn(f"adapt was billed {carried} flips for being carried", page)

    def test_every_move_has_its_line(self):
        part = PAGE.split("THEN PICK ONE")[1].split("Say which one you made")[0]
        self.assertEqual(re.findall(r"^  ([a-z]+) ", part, re.M), ["stay", "force", "adapt", "prepare", "modify", "edges"])

    def test_dearer_raising_moves_the_crossing(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            hl.run(10)
        cheap, dear = (re.search(r"more than modify from round (\d+)", t).group(1) for t in (LEDGER, out.getvalue()))
        self.assertIn(f"from round {cheap}, or from round {dear} if raising costs 10 a neighbor", " ".join(PAGE.split()))


class ProgramsDoWhatThePageSays(unittest.TestCase):
    def test_inside_the_scope_the_rule_holds(self):
        for s in range(10):
            r = random.Random(f"in{s}"); w = sm.World(s, sm.links_all(0, r))
            for move in (sm.stay, sm.unsaid, sm.adapt): self.assertEqual(move(w, r), w.top)

    def test_outside_every_answer_of_the_rule_holds_itself(self):
        for s in range(20):
            r = random.Random(f"out{s}"); w = sm.World(s, sm.links_all(2, r))
            for move in (sm.unsaid, sm.adapt):
                x = move(w, r); self.assertEqual(hl.pull(w.h, x), x)

    def test_adapt_is_ten_starts_of_the_same_rule(self):
        for s in range(10):
            w = sm.World(s, sm.links_all(2, random.Random(s)))
            a, b = random.Random(f"a{s}"), random.Random(f"a{s}")
            self.assertEqual(w.h[sm.adapt(w, a)], max(w.h[sm.unsaid(w, b)] for _ in range(10)))

    def test_modify_reports_a_promise_and_the_real_place_differs(self):
        gaps = []
        for s in range(20):
            r = random.Random(f"mod{s}"); w = sm.World(s, sm.links_all(2, r))
            x, promised, real = sm.modify(w, r)
            self.assertIn(x, w.seen); self.assertEqual(real, w.h[x]); gaps.append(abs(promised - real))
        self.assertGreater(min(gaps), 0)

    def test_stay_with_one_link_refuses_some_and_lets_some_through(self):
        got = []
        for s in range(60):
            for m, w in sm.growing(s, 1):
                x = sm.stay(w, random.Random(f"one{m}-{s}"))
                if m == 0: self.assertEqual(x, w.top)
                else: got.append(x is None)
        self.assertTrue(any(got)); self.assertFalse(all(got))

    def test_a_new_link_keeps_every_worth_while_the_other_switch_is_off(self):
        w = sm.World(1, [[] for _ in range(sm.N)]); before = [list(c) for c in w.worth]
        w.add_link(3, 7); w.add_link(3, 5)
        for x in range(sm.SIZE):
            for i in range(sm.N):
                if i != 3 or not (x >> 7 & 1 or x >> 5 & 1): self.assertEqual(w.worth[i][x], before[i][x])
        self.assertEqual(len(set(w.worth[3])), 8)

    def test_ledger_mechanics(self):
        seen = 0
        for s in range(30):
            got = hl.one_world(s)
            if got is None: continue
            seen += 1; out, spot, carried_flips = got
            self.assertEqual(out["adapt"][0], [out["force"][0][0]] * (hl.ROUNDS + 1))
            self.assertGreaterEqual(carried_flips, 1)
            bills, end, ground = out["force"]
            self.assertEqual({b - a for a, b in zip(bills, bills[1:])}, {1})
            self.assertNotEqual(end, spot); self.assertEqual(end, out["adapt"][1])
            bills, end, raised = out["modify"]
            self.assertEqual((end, len(set(bills))), (spot, 1))
            self.assertEqual([x for x in range(sm.SIZE) if raised[x] != ground[x]], [spot])
        self.assertGreater(seen, 20)

    def test_force_slides_all_the_way_however_long_the_climb(self):
        """a hand-made ground with one long climb. A cutoff in the slide, like version 6's 20 rounds, fails here"""
        path = [0]
        while True:  # one flip at a time, never next to an earlier setting, so there is no short cut
            free = [y for y in (path[-1] ^ (1 << j) for j in range(sm.N))
                    if y not in path and sum(hl.flips(y, p) == 1 for p in path) == 1]
            if not free: break
            path.append(free[0])
        self.assertGreater(len(path), 100)
        ground = mock.Mock(h=[0.0] * sm.SIZE)
        for height, x in enumerate(path, 1): ground.h[x] = float(height)
        with mock.patch.object(hl, "World", return_value=ground), mock.patch.object(hl, "copy_pick", return_value=(path[0],)):
            out, spot, carried_flips = hl.one_world(0)
        self.assertEqual((spot, carried_flips), (path[0], len(path) - 1))
        self.assertEqual({name: out[name][1] for name in hl.NAMES}, {"force": path[-1], "adapt": path[-1], "modify": spot})
        for _, end, held_by in out.values(): self.assertEqual(hl.pull(held_by, end), end)


if __name__ == "__main__":
    unittest.main()
