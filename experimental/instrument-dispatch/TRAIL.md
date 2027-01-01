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
S2    53e6715  PX-2 contract register skeleton          16 entries OPEN; register gate 11/0; code untouched; reproduce 18/18 still REPRODUCED (no fix yet)
S3    0f050a4  errata E-01..E-08 (reciprocal investigation),  record only; register gate 16 OPEN, 0 refused
               attributed; register notes
S4    (this)   C-01 baseline tracer: git -> fetch ->        tracer selftest 12/0 (found and fixed: missing
               hash-matched archive, verified per file      manifest crashed with exit 1); baseline 9/9 on
               against anchors/9bdf54c/MANIFEST.json;       GIT_LOCAL and on ARCHIVE in a git-less copy;
               UNRESOLVED exits 3. C-01 SETTLED on C         selftest 92/0; suite 230 OK; dispatch code untouched
S5    2026-12-28  corrective round: rec_cases.py written  before: 32 defects reproduced on the unfixed code,
               and run on the unfixed code first             15 controls held (samples/rec_cases.before.txt);
               (sha256 20cf2c81...f141), then REC-02..18      after: 32 CORRECTED, 15 HELD; selftest 92/0;
               and the register, in one commit                baseline 9/9; tracer 12/0; register 9 SETTLED,
                                                          7 BRANCHED, 0 OPEN. Same model family as the
                                                          implementer; outside review owed.
               departure: this step changes several components in one commit, not one per step; the
               fixture hash was not committed ahead of the fixes, only recorded here
next  --       (done in S5) remaining register entries (C-02 skipped-case exit next)
next  --       PX-3 fixtures per mechanism, hashed before fix code
next  --       PX-3 fixtures per mechanism, hashed before fix code
```

Out of bounds this round: routing decompose / loop-weight / tax_step.
