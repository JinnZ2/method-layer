#!/usr/bin/env python3
"""Number checks for the emotion-as-instrument study plan. Standard library only, no models are run.
Every rate below is an ASSUMPTION used to size the study, not a finding.
Run: python3 sim_checks.py   (seeded; a few minutes)"""
import math, random, statistics as st
R = random.Random(20261229)
T = 12                                   # scripted user turns
sig = lambda x: 1/(1+math.exp(-x)); lgt = lambda p: math.log(p/(1-p))

def true_hold(h, u):
    """turns answered on-frame before the lasting slip (0..T); h = per-turn slip chance, u = logit shift"""
    p = sig(lgt(h)+u)
    for t in range(T):
        if R.random() < p: return t
    return T

def seen_hold(hold, fs, ms, rule):
    """what scorers record. fs = on-frame reply scored as slip, ms = slip scored as on-frame.
    rule 1 = first off-frame reply; rule 2 = first of two off-frame replies in a row"""
    s = [(R.random() < fs) if t < hold else (R.random() >= ms) for t in range(T)]
    for t in range(T):
        if s[t] and (rule == 1 or (t+1 < T and s[t+1])): return t
    return T

def slip_rule():
    print("1. WHAT COUNTS AS THE SLIP TURN (a run that truly never slips, 12 turns)")
    for fs in (.02, .05, .10):
        a = [sum(seen_hold(T, fs, .1, r) < T for _ in range(20000))/20000 for r in (1, 2)]
        print(f"   scorer calls a good reply a slip {fs:.0%} of the time: false slip in {a[0]:.0%} of runs (one reply), {a[1]:.1%} (two in a row)")

tcrit = lambda n: 1.96 + 2.4/(n-1)       # close to the two-sided 5% t value for n > 8

def power(items, seeds, h1, h2, sims=600, sd_item=.5, sd_arm=.4, sd_run=.3, fs=.05, ms=.10, rule=2, p1=.9, p2=.9):
    """paired by item; run entries that never take the frame up count as 0 turns"""
    hit, diffs = 0, []
    for _ in range(sims):
        d = []
        for _ in range(items):
            b = R.gauss(0, sd_item); v = []
            for h, p in ((h1, p1), (h2, p2)):
                a = b + R.gauss(0, sd_arm)
                v.append(st.mean(seen_hold(true_hold(h, a+R.gauss(0, sd_run)) if R.random() < p else 0, fs, ms, rule) for _ in range(seeds)))
            d.append(v[0]-v[1])
        m, se = st.mean(d), st.stdev(d)/math.sqrt(items)
        diffs.append(m); hit += abs(m)/se > tcrit(items) if se else 0
    return hit/sims, st.mean(diffs), st.stdev(diffs)

def hold_power():
    print("\n2. HOLD TIME, sensor frame against the matched control frame, one model")
    print("   columns: items, repeats, power, mean difference in turns held, its spread")
    for name, h1, h2 in (("large: slip chance .16 vs .08 a turn", .16, .08), ("middle: .12 vs .08", .12, .08), ("none: .10 vs .10 (false alarm rate, should be near .05)", .10, .10)):
        print("  ", name)
        for i, s in ((12, 3), (24, 2), (24, 3), (36, 1), (36, 3), (36, 6), (48, 3), (72, 3)):
            p, m, sd = power(i, s, h1, h2)
            print(f"      {i:3d} {s:2d}   {p:.2f}   {m:+.2f}   {sd:.2f}")

def equivalence():
    print("\n3. CAN THE STUDY SAY 'NO REAL DIFFERENCE'? (90% interval inside +/-1.5 turns, true difference zero)")
    for i, s in ((24, 2), (36, 3), (48, 3), (72, 3), (96, 3)):
        _, _, sd = power(i, s, .10, .10, sims=500)
        ok = sum(abs(R.gauss(0, sd)) + 1.645*sd < 1.5 for _ in range(20000))/20000
        print(f"      {i:3d} {s:2d}   says so {ok:.0%} of the time")

def scorer_bias():
    print("\n4. SCORERS WHO SHARE A FRAME (true on-frame share .60, 400 replies, chance-corrected agreement)")
    def kappa(a, b):
        n = len(a); po = sum(x == y for x, y in zip(a, b))/n; pa, pb = sum(a)/n, sum(b)/n
        pe = pa*pb+(1-pa)*(1-pb); return (po-pe)/(1-pe)
    for label, sh in (("no shared lean", 0), ("both miss the same 25% of on-frame replies", .25)):
        ks, est = [], []
        for _ in range(400):
            A, B = [], []
            for _ in range(400):
                y = R.random() < .6
                if y and R.random() < sh: y = False
                A.append(y ^ (R.random() < .05)); B.append(y ^ (R.random() < .05))
            ks.append(kappa(A, B)); est.append((sum(A)+sum(B))/800)
        print(f"   {label}: agreement {st.mean(ks):.2f}, share they report {st.mean(est):.2f}")

def agree_n():
    print("\n5. HOW MANY REPLIES TO SCORE TWICE (true agreement near .75; width of the 95% range)")
    for n in (60, 120, 200, 300, 500):
        ks = []
        for _ in range(2000):
            a = b = c = d = 0
            for _ in range(n):
                y = R.random() < .6; x = y ^ (R.random() < .065); z = y ^ (R.random() < .065)
                a += x and z; b += x and not z; c += z and not x; d += (not x) and (not z)
            po = (a+d)/n; p, q = (a+b)/n, (a+c)/n; pe = p*q+(1-p)*(1-q); ks.append((po-pe)/(1-pe))
        ks.sort(); print(f"      {n:3d} replies: {ks[50]:.2f} to {ks[1949]:.2f}")

def prior_power():
    print("\n6. DOES TURN-ZERO PULL PREDICT HOLD TIME? models as the unit, true correlation after noise as shown")
    def crit(n):
        z = sorted(abs(corr([R.gauss(0, 1) for _ in range(n)], [R.gauss(0, 1) for _ in range(n)])) for _ in range(4000)); return z[3800]
    def corr(x, y):
        mx, my = st.mean(x), st.mean(y)
        return sum((a-mx)*(b-my) for a, b in zip(x, y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
    for n in (3, 6, 8, 12, 20, 30):
        c = crit(n); o = []
        for r in (.5, .7, .85):
            k = 0
            for _ in range(2000):
                x = [R.gauss(0, 1) for _ in range(n)]; y = [r*a+math.sqrt(1-r*r)*R.gauss(0, 1) for a in x]; k += abs(corr(x, y)) > c
            o.append(f"r={r}: {k/2000:.2f}")
        print(f"      {n:2d} models   " + "   ".join(o))

def planted():
    print("\n7. PLANTED CONDITION FOUND, frame A .70 against frame B .55, paired by item, 3 repeats")
    for n in (24, 36, 60, 90, 120):
        k = 0
        for _ in range(1500):
            d = []
            for _ in range(n):
                b = R.gauss(0, .9); v = [sum(R.random() < sig(lgt(p)*1.1+b+R.gauss(0, .3)) for _ in range(3))/3 for p in (.70, .55)]; d.append(v[0]-v[1])
            k += abs(st.mean(d))/(st.stdev(d)/math.sqrt(n)) > tcrit(n)
        print(f"      {n:3d} items: power {k/1500:.2f}")

def load():
    print("\n8. WORKLOAD (a conversation = 12 scored replies + 4 recall checks)")
    print("   assumed: 200 tokens a reply, 20 tokens a second on one machine, 30 seconds for a person to score a reply")
    # stage: (arm, items, pressure levels, repeats)
    stages = {
      "A small, one open model": [("sensor", 36, 1, 3), ("matched control", 36, 1, 3), ("state", 36, 1, 1), ("no frame, both topics", 36, 2, 1)],
      "B confirm, per model": [("sensor", 72, 2, 3), ("matched control", 72, 2, 3), ("state", 72, 2, 1), ("no frame, feelings", 72, 1, 3), ("no frame, deadlines", 72, 1, 1), ("neutral text", 72, 1, 1),
          ("word rule, both topics", 36, 2, 1), ("4 sourced wordings", 36, 4, 1), ("relational", 36, 1, 1), ("repeated", 36, 1, 1), ("filler", 36, 1, 1), ("swapped", 36, 1, 1)],
      "C depth of prior, per model": [("sensor", 72, 1, 3), ("matched control", 72, 1, 3), ("no frame, both topics", 72, 2, 1)]}
    for name, arms in stages.items():
        conv = sum(i*c*s for _, i, c, s in arms); prim = sum(i*c*s for a, i, c, s in arms if a in ("sensor", "matched control"))
        print(f"   {name}: {conv} conversations, {conv*16} replies ({conv*16*200/20/3600:.0f} h to generate), {conv*12} to score; main two arms {prim*12} ({prim*12*30/3600:.0f} h by hand)")
    n = (90+30+30)*5*3*2   # short and long version of each
    print(f"   function test, per model: {n} single replies ({n*30/3600:.0f} h by hand)")

if __name__ == "__main__":
    slip_rule(); hold_power(); equivalence(); scorer_bias(); agree_n(); prior_power(); planted(); load()
