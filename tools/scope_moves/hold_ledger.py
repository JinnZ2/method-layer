#!/usr/bin/env python3
"""hold_ledger: the bill for holding a spot where the ground pulls away from it. Now with time.

200 new worlds, drawn the way scope_moves.py draws them, not the 200 of its tables. Each switch leans on 2 others.
Spot    where the copy without the leaning (modify in scope_moves.py) says is best. Kept only where it is not a peak,
        so the ground pulls away from it. A peak holds itself.
Pull    each round, one switch flips to wherever goes up most. This is written in, not found
force   stand on the spot. Every round the ground moves a switch, and force pays to flip it back
adapt   give the spot up: let the ground carry you from it to a peak, and stand there. The ground makes those flips, so they are nobody's bill
modify  change the model or the ground until the two fit, and say which. Here the ground: raise it under the spot, once
All three run through the same loop: stand somewhere, pay for every flip back, then stop paying and see where you end up.
Zero    the ground. Going where it pulls is free, a flip against it costs 1. The walk to the spot is counted the same for all three.
        Until version 7 adapt was billed for being carried, as if staying put were free. That put zero at yesterday's spot
Prices  a flip costs 1. Raising past one neighbor that stands higher costs 1, or what you type after the name.
Python 3.8 or later. Run: python3 hold_ledger.py       or: python3 hold_ledger.py 10
"""
import random, sys
from scope_moves import World, links_all, modify as copy_pick, mean, N, WORLDS
ROUNDS, SHOW = 100, (0, 1, 2, 5, 10, 30, 100)
NAMES = ("force", "adapt", "modify")
def pull(ground, x): return max([x] + [x ^ (1 << j) for j in range(N)], key=ground.__getitem__)
def settle(ground, x):
    """let the ground move you until no flip goes up, however many rounds that takes. Every flip goes up, so it always ends"""
    steps = 0
    while pull(ground, x) != x: x = pull(ground, x); steps += 1
    return x, steps
def flips(a, b): return bin(a ^ b).count("1")

def one_world(s, raise_price=1):
    """None if the spot holds itself, else ({move: (bill after each round, where it stands after paying stops, its ground)}, spot, flips the
    ground makes to carry adapt)"""
    r = random.Random(f"hold{s}"); w = World(s, links_all(2, r)); h = w.h
    start = r.randrange(1 << N); spot = copy_pick(w, r)[0]
    if pull(h, spot) == spot: return None
    walk = flips(start, spot)
    carried, steps = settle(h, spot)
    higher = [h[spot ^ (1 << j)] for j in range(N) if h[spot ^ (1 << j)] > h[spot]]
    raised = list(h); raised[spot] = max(higher) + 0.01
    out = {}
    for name, ground, stand, bill in (("force", h, spot, walk), ("adapt", h, carried, walk),
                                      ("modify", raised, spot, walk + raise_price * len(higher))):
        bills = [bill]
        for _ in range(ROUNDS): bill += flips(pull(ground, stand), stand); bills.append(bill)
        out[name] = (bills, settle(ground, stand)[0], ground)
    return out, spot, steps

def run(raise_price=1):
    got = [g for g in (one_world(s, raise_price) for s in range(WORLDS)) if g]
    n = len(got); bill = {m: [mean([o[m][0][d] for o, _, _ in got]) for d in range(ROUNDS + 1)] for m in NAMES}
    print(f"{n} of {WORLDS} worlds: the ground pulls away from the spot. Mean bill, with raising at {raise_price:g} a neighbor\n")
    print("  round " + "".join(f"{d:>7}" for d in SHOW) + "    after paying stops:\n" + " " * 59 + "on the spot  ground holds it")
    for m in NAMES:
        on = sum(o[m][1] == spot for o, spot, _ in got); held = sum(pull(o[m][2], o[m][1]) == o[m][1] for o, _, _ in got)
        print(f"  {m:6}" + "".join(f"{bill[m][d]:>7.1f}" for d in SHOW) + f"{f'{on}/{n}':>13}{f'{held}/{n}':>17}")
    for m in NAMES[1:]:
        d = next((d for d in range(ROUNDS + 1) if bill["force"][d] > bill[m][d]), None)
        print(f"  force has cost more than {m} " + (f"from round {d}" if d is not None else f"in none of the {ROUNDS} rounds"))
    same = sum(o["force"][1] == o["adapt"][1] for o, _, _ in got)
    print(f"  when force stops paying it slides to the peak adapt stood on from the start: {same}/{n}")
    def nearer(ground, spot, end): return any(flips(spot, p) < flips(spot, end) and pull(ground, p) == p for p in range(1 << N))
    near = sum(nearer(o["adapt"][2], spot, o["adapt"][1]) for o, spot, _ in got)
    print(f"  that peak is not always the nearest one: another was nearer in {near}/{n}")
    seen = {"force": bill["force"][0], "adapt": bill["adapt"][0] + mean([steps for _, _, steps in got])}
    print(f"  the other zero, yesterday's spot, sees only who left it: force {seen['force']:.1f} in every round, adapt {seen['adapt']:.1f}")
if __name__ == "__main__": run(float(sys.argv[1]) if len(sys.argv) > 1 else 1)
