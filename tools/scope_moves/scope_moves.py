#!/usr/bin/env python3
"""scope_moves: one rule, valid inside its scope. Five things you can do at the edge, with what each costs.

World   10 switches, on or off. Every setting has a height. The top is the best setting.
Rule    from where you stand, take the best single flip. Stop when no flip goes up.
Scope   the switches don't lean on each other. There, the rule always ends at the top.
Outside each switch's worth depends on 2 others.
A "look" is one height read. Python 3.8 or later, nothing to install. Run: python3 scope_moves.py
"""
import random, statistics as S
N, SIZE, WORLDS = 10, 1 << 10, 200

class World:
    """links[i] = the other switches that switch i leans on"""
    def __init__(self, seed, links):
        r = random.Random(seed)
        self.h = [0.0] * SIZE
        for i, others in enumerate(links):
            table = {}
            for x in range(SIZE):
                key = (x >> i & 1,) + tuple(x >> j & 1 for j in others)
                if key not in table: table[key] = r.random()
                self.h[x] += table[key]
        self.top = max(range(SIZE), key=self.h.__getitem__)
        self.seen = set()
    def look(self, x):
        self.seen.add(x); return self.h[x]

def links_all(k, r): return [r.sample([j for j in range(N) if j != i], k) for i in range(N)]
def links_some(m, r):
    """m single links, dropped one at a time onto random switches"""
    L = [[] for _ in range(N)]
    pairs = r.sample([(i, j) for i in range(N) for j in range(N) if i != j], m)
    for i, j in pairs: L[i].append(j)
    return L

def climb(look, x):
    while True:
        best = max([x] + [x ^ (1 << j) for j in range(N)], key=look)
        if best == x: return x
        x = best

def force(w, r):  return climb(w.look, r.randrange(SIZE))
def adapt(w, r, starts=10): return max((climb(w.look, r.randrange(SIZE)) for _ in range(starts)), key=w.look)
def in_scope(w, r, tries=40):
    """does a flip's worth change when another switch moves? If it ever does, the rule's assumption is broken here"""
    for _ in range(tries):
        x = r.randrange(SIZE); i, j = r.sample(range(N), 2); a, b = 1 << i, 1 << j
        if abs((w.look(x ^ a) - w.look(x)) - (w.look(x ^ a ^ b) - w.look(x ^ b))) > 1e-9: return False
    return True
def stay(w, r):   return force(w, r) if in_scope(w, r) else None
def modify(w, r, samples=64):
    """build a copy where the switches don't lean on each other, climb the copy, then stand in the real one"""
    xs = [r.randrange(SIZE) for _ in range(samples)]; hs = [w.look(x) for x in xs]
    worth = []
    for i in range(N):
        on  = [h for x, h in zip(xs, hs) if x >> i & 1]; off = [h for x, h in zip(xs, hs) if not x >> i & 1]
        worth.append((S.mean(on) if on else 0) - (S.mean(off) if off else 0))
    x = climb(lambda y: sum(worth[i] for i in range(N) if y >> i & 1), r.randrange(SIZE))
    w.look(x); return x

def share(w, x):
    """0 = an average setting, 1 = the top"""
    m = S.mean(w.h); return (w.h[x] - m) / (w.h[w.top] - m)

def table(name, k):
    print(f"\n{name}\n  {'move':8}{'answers':>9}{'top found':>11}{'height':>8}{'worst':>8}{'looks':>7}")
    for move in (stay, force, adapt, modify):
        ans, hit, ht, looks = 0, 0, [], []
        for s in range(WORLDS):
            r = random.Random(f"{name}{s}"); w = World(s, links_all(k, r))
            x = move(w, random.Random(f"{move.__name__}{s}")); looks.append(len(w.seen))
            if x is None: continue
            ans += 1; hit += x == w.top; ht.append(share(w, x))
        f = lambda v: f"{v:.2f}" if ht else "-"
        print(f"  {move.__name__:8}{ans:>5}/{WORLDS}{(str(hit)+'/'+str(ans)) if ans else '-':>11}"
              f"{f(S.mean(ht)) if ht else '-':>8}{f(min(ht)) if ht else '-':>8}{S.mean(looks):>7.0f}")

def edges():
    print("\nedges: add links one at a time and watch the rule\n  links   top found")
    for m in (0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20):
        hit = 0
        for s in range(WORLDS):
            r = random.Random(f"edge{m}-{s}"); w = World(s, links_some(m, r)); hit += force(w, r) == w.top
        print(f"  {m:>5}   {hit}/{WORLDS}  {'#' * round(40 * hit / WORLDS)}")

if __name__ == "__main__":
    table("inside the scope: no switch leans on another", 0)
    table("outside it: each switch leans on 2 others", 2)
    edges()
