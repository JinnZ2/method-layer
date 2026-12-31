#!/usr/bin/env python3
"""scope_moves: one rule, valid inside its scope, and what happens when it is carried past the edge.

World   10 switches, on or off. Every setting has a height. The top is the best setting.
Rule    from where you stand, take the best single flip. Stop when no flip goes up.
Scope   the switches don't lean on each other. There, the rule always ends at the top.
Outside each switch's worth depends on others. A "link" is one switch leaning on one other.

stay    run 40 checks for leaning. If one finds it, don't answer. If none does, use the rule
unsaid  use the rule and say nothing. Not one of the six moves: it is what happens when none is named
adapt   change how you work. Here only this: the same rule from ten starts, keep the best
modify  change the model or the ground until the two fit, and say which. Here the model: a copy without the leaning
edges   add one link at a time to the same ground and watch where the rule first misses
force   is not here, because nothing here pulls back. It is in hold_ledger.py
prepare is not here, because this ground doesn't move

A "look" is one height read. Python 3.8 or later, nothing to install, 7 to 15 seconds. Run: python3 scope_moves.py
"""
import random
from math import fsum
from operator import add
N, SIZE, WORLDS = 10, 1 << 10, 200
CHECKS, STAY_WORLDS = 40, 1000
SHOW = (0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20)
def mean(v): return fsum(v) / len(v)

class World:
    """links[i] = the other switches that switch i leans on. worth[i][x] = what switch i adds to the height of setting x"""
    def __init__(self, seed, links):
        self.r, self.worth = random.Random(seed), []
        for i, others in enumerate(links):
            table, column = {}, []
            for x in range(SIZE):
                key = (x >> i & 1,) + tuple([x >> j & 1 for j in others])
                if key not in table: table[key] = self.r.random()
                column.append(table[key])
            self.worth.append(column)
        self.measure()
    def measure(self):
        self.h = [0.0] * SIZE
        for column in self.worth: self.h = list(map(add, self.h, column))
        self.top = max(range(SIZE), key=self.h.__getitem__)
        self.seen = set()
    def add_link(self, i, j):
        """switch i starts to lean on j. While j is off, every worth stays as it was. While j is on, each old worth of i gets a new one"""
        old = self.worth[i]; new = {v: self.r.random() for v in sorted(set(old))}
        self.worth[i] = [new[v] if x >> j & 1 else v for x, v in enumerate(old)]
        self.measure()
    def look(self, x):
        self.seen.add(x); return self.h[x]
    def share(self, height):
        """0 = an average setting of the real place, 1 = its top. A copy's promise is put on this scale too, so it can pass 1"""
        m = mean(self.h); return (height - m) / (self.h[self.top] - m)

def links_all(k, r): return [r.sample([j for j in range(N) if j != i], k) for i in range(N)]
def growing(s, most):
    """the same ground again and again, one more link each time: yields (links so far, world)"""
    w = World(s, [[] for _ in range(N)])
    order = random.Random(f"links{s}").sample([(i, j) for i in range(N) for j in range(N) if i != j], most)
    yield 0, w
    for m, (i, j) in enumerate(order, 1):
        w.add_link(i, j); yield m, w

def climb(look, x):
    while True:
        best = max([x] + [x ^ (1 << j) for j in range(N)], key=look)
        if best == x: return x
        x = best

def unsaid(w, r): return climb(w.look, r.randrange(SIZE))
def adapt(w, r, starts=10): return max((climb(w.look, r.randrange(SIZE)) for _ in range(starts)), key=w.look)
def seems_in_scope(w, r):
    """does a flip's worth change when another switch moves? One yes settles it. Forty noes don't"""
    for _ in range(CHECKS):
        x = r.randrange(SIZE); i, j = r.sample(range(N), 2); a, b = 1 << i, 1 << j
        if abs((w.look(x ^ a) - w.look(x)) - (w.look(x ^ a ^ b) - w.look(x ^ b))) > 1e-9: return False
    return True
def stay(w, r): return unsaid(w, r) if seems_in_scope(w, r) else None
def modify(w, r, samples=64):
    """climb a copy without the leaning, then stand in the real place. Returns the setting, the height the copy promised, the real height"""
    xs = [r.randrange(SIZE) for _ in range(samples)]; hs = [w.look(x) for x in xs]
    worth = []
    for i in range(N):
        on  = [h for x, h in zip(xs, hs) if x >> i & 1]; off = [h for x, h in zip(xs, hs) if not x >> i & 1]
        worth.append((mean(on) if on else 0) - (mean(off) if off else 0))
    middle = mean(hs)
    copy = lambda y: middle + fsum(worth[i] / 2 if y >> i & 1 else -worth[i] / 2 for i in range(N))
    x = climb(copy, r.randrange(SIZE))
    return x, copy(x), w.look(x)

def table(name, k):
    print(f"\n{name}\n  {'move':8}{'answers':>9}{'top found':>11}{'height':>8}{'lowest':>8}{'looks':>7}")
    worlds = [World(s, links_all(k, random.Random(f"{name}{s}"))) for s in range(WORLDS)]
    # the second word keeps version 5's draws, where unsaid was called force
    for move, tag in ((stay, "stay"), (unsaid, "force"), (adapt, "adapt"), (modify, "modify")):
        hit, ht, looks, promised = 0, [], [], []
        for s, w in enumerate(worlds):
            w.seen.clear()
            x = move(w, random.Random(f"{tag}{s}")); looks.append(len(w.seen))
            if x is None: continue
            if move is modify: x, p, real = x; promised.append(w.share(p))
            else: real = w.h[x]
            hit += x == w.top; ht.append(w.share(real))
        n = len(ht); f = lambda v: f"{v:.2f}" if n else "-"
        print(f"  {tag if move is not unsaid else 'unsaid':8}{f'{n}/{WORLDS}':>9}{f'{hit}/{n}' if n else '-':>11}"
              f"{f'{mean(ht):.3f}' if n else '-':>8}{f(min(ht)) if n else '-':>8}{mean(looks):>7.0f}"
              + (f"   the copy promised {mean(promised):.3f}" if promised else ""))

def stay_check():
    print(f"\nstay's check can miss: {STAY_WORLDS} grounds that are all outside the scope\n  links   let through   wrong among those")
    got = {m: [0, 0] for m in range(1, 5)}
    for s in range(STAY_WORLDS):
        for m, w in growing(1000 + s, 4):
            if m == 0: continue
            x = stay(w, random.Random(f"stay{m}-{s}"))
            if x is not None: got[m][0] += 1; got[m][1] += x != w.top
    for m, (through, wrong) in got.items(): print(f"  {m:>5}{f'{through}/{STAY_WORLDS}':>14}{f'{wrong}/{through}':>20}")

def edges():
    print("\nedges: the same ground, one link more each time\n  links   top found")
    hit, first = [0] * (SHOW[-1] + 1), []
    for s in range(WORLDS):
        start = random.Random(f"edge{s}").randrange(SIZE); miss = None
        for m, w in growing(s, SHOW[-1]):
            ok = climb(w.look, start) == w.top; hit[m] += ok
            if not ok and miss is None: miss = m
        first.append(miss if miss is not None else SHOW[-1] + 1)
    for m in SHOW: print(f"  {m:>5}{f'{hit[m]}/{WORLDS}':>12}  {'#' * round(40 * hit[m] / WORLDS)}")
    half = sorted(first)[WORLDS // 2 - 1]
    print(f"  half of the grounds have missed at least once by link {half}. Earliest first miss: link {min(first)}")

if __name__ == "__main__":
    table("inside the scope: no switch leans on another", 0)
    table("outside it: each switch leans on 2 others", 2)
    stay_check()
    edges()
