## 8a. Independent review and corrections (2026-11-30)

Record: `review/` (order, Phase 1, Phase 2, reviewer tests), landed verbatim; Phase 1 sha256 6ee299a7...85e2 recorded in Phase 2 before the README was opened. Tally: 12 agree, 11 differ, 7 untested.

Corrected, each case DEFECT on 9bdf54c then CLEAN (`python3 baseline_check.py`):

```
P1-03  ri01 grouped any non-empty node lists together (lab-K + lab-Z = one origin)  -> union-find on node names
P1-04  ri01 returned ESTABLISHED_ABSENT while its own limit says undeclared nodes are invisible -> EXCLUDED
P1-12  a malformed activation clause raised out of dispatch() and lost every record  -> ROUTING_FAILED, others run
P1-13  adapters shared the payload by reference; a write reached the next adapter and the caller -> deep copy per adapter
P1-15  evidence_basis defaulted to UNMEASURED on every envelope, including measured layers -> NOT_DECLARED default; ri06 fills the grade
P1-16  ri06 asserted="maybe" returned a clean ESTABLISHED_ABSENT -> refused (EXECUTION_FAILED, no finding)
P1-18a crossed measured evidence dated before the last verification invalidated -> REQUIRES_REVALIDATION
P1-18b evidence dated after as_of invalidated -> refused (UNRESOLVED)
P1-21  README said the verdict->state mappings were printed in the procedure; they were not -> state_map per entry, printed
```

Generalised from P1-04 (methodological, not only software): every registry entry declares `absence_observable` with a reason, and the dispatcher downgrades ESTABLISHED_ABSENT to EXCLUDED for an instrument that cannot observe what it would report absent, writing OBSERVABILITY_GUARD into `unresolved_conditions`. Declared False: ri01 (coder-declared nodes), ri04 (reader-declared answers). Selftest section 14 shows the guard firing and not firing.

Reviewer independence, by dimension (GPT requirement 3) -- separate variables, not one score:

```
dimension             this review                                    a differently built model would change it?
session/context       fresh, no access to the build conversation      no (already separate)
model architecture    SAME family and builder                         yes
evidence access       frozen worktrees + work order; README withheld   no, unless given different evidence
                      in Phase 1, but correspondence.py code carried
                      the implementer's positions on gaps 2-4
fixture selection     own tests; gap list chosen by the implementer   only if it also picks its own targets
prior exposure        none to this repo                               depends on its training corpus
fix authorship        corrections written by the implementer, after   no; a second review must re-run baseline_check
                      reading the review                              and its own cases against the fix
```

