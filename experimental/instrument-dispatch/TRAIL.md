# TRAIL -- anchor, branches, returns (glacier method)

Anchor: frozen commit, suite closes. Rope: one commit per step, so any step
reverts exactly (`git revert <step>`) and the anchor is always reachable.
Branch: change ONE component per step. Return: after every step rerun
selftest.py, baseline_check.py, contracts/selftest_register.py and
review/reconciliation-01/reproduce.py; report the diff against the anchor.
Designations and splits (status names, classes, groupings) are revisable:
each lives in one place (registry entry, register.json, classify()), so a
re-split is one edit plus a rerun, not a rewrite.

```
step  commit   branch (one component)                  return
A0    4d62424  ANCHOR: reviewed by 3 + reconciled        selftest 92/0; baseline 9/9; reproduce 18/18 REPRODUCED
S1    a09e190  PX-1 per-side outcome classes (F05)      selftest 92/0; baseline 9/9 CORRECTED under new
                                                          classes, 0 dropped; controls (a)(b)(c) OK
S2    (this)   PX-2 contract register skeleton          16 entries OPEN; register gate 11/0; code untouched; reproduce 18/18 still REPRODUCED (no fix yet)
next  --       PX-2 fill: quote obligation, readings,
               discriminating fixture per entry (C-01 first)
next  --       PX-3 fixtures per mechanism, hashed before fix code
```

Out of bounds this round: routing decompose / loop-weight / tax_step.
