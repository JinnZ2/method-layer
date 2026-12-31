#!/usr/bin/env python3
"""hold_ledger: the bill for force stays open. Same worlds as scope_moves.py, now with time.

The ground pulls: each round, one switch flips to wherever goes up most. A place holds itself only if it is a peak.
Target  the spot the copied rule (the one that fits only inside the scope) says is best. In these worlds it is seldom a peak.
force   go there, and flip back every switch the ground moves, every round
adapt   let the ground carry you to the nearest peak it holds up by itself, and work from there
modify  raise the ground under the target until it is a peak, once. Price: 1 for each neighbor that had stood higher, plus the flips
Unit: one flip, or one neighbor out-raised, = 1. That price is made up. Change it and the crossing moves.
"""
import random, statistics as S
from scope_moves import World, links_all, modify as copy_top, N, WORLDS
def pull(h, x): return max([x] + [x ^ (1 << j) for j in range(N)], key=h.__getitem__)
def flips(a, b): return bin(a ^ b).count("1")
def run(rounds=100, after=20):
    out = {m: dict(cost=[], day=[[] for _ in range(rounds + 1)], left=[]) for m in ("force", "adapt", "modify")}
    used = 0
    for s in range(WORLDS):
        r = random.Random(f"hold{s}"); w = World(s, links_all(2, r)); start = r.randrange(1 << N); t = copy_top(w, r)
        if pull(w.h, t) == t: continue                  # already a peak: nothing to hold
        used += 1
        c = flips(start, t); out["force"]["day"][0].append(c); x = t
        for d in range(1, rounds + 1):
            y = pull(w.h, x); c += flips(y, t); out["force"]["day"][d].append(c)
        x = t
        for _ in range(after): x = pull(w.h, x)
        out["force"]["left"].append(x == t)
        c, x = flips(start, t), t
        while pull(w.h, x) != x: x = pull(w.h, x); c += 1
        for d in range(rounds + 1): out["adapt"]["day"][d].append(c)
        out["adapt"]["left"].append(pull(w.h, x) == x)
        higher = sum(w.h[t ^ (1 << j)] > w.h[t] for j in range(N))
        for d in range(rounds + 1): out["modify"]["day"][d].append(flips(start, t) + higher)
        out["modify"]["left"].append(True)
    print(f"{used} of {WORLDS} worlds: the target is not a peak, so it has to be held\n")
    print("  round " + "".join(f"{d:>7}" for d in (0, 1, 2, 5, 10, 30, 100)) + "   still there after paying stops")
    for m, o in out.items():
        print(f"  {m:6}" + "".join(f"{S.mean(o['day'][d]):>7.1f}" for d in (0, 1, 2, 5, 10, 30, 100)) + f"   {sum(o['left'])}/{used}")
if __name__ == "__main__": run()
