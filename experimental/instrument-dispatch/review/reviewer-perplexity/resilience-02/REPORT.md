# RESILIENCE-02 — second-order investigation of the RESILIENCE-01 instruments

Repository: JinnZ2/method-layer. PR #50 (OPEN, HOLD MERGE).
Frozen target: d7009efa285d16213b697de2a996ce2ed1de05ad.
Reviewer: Perplexity.
This report is not an independent confirmation of RESILIENCE-01, because it has the same author (see PROVENANCE.md).
No aggregate pass designation is given. The conditions are neither ranked nor combined.

Machine-readable records: FINDINGS_REGISTER.json (R02-F01..F40), COVERAGE_REGISTER.json, MUTATION_REGISTER.json, ANCHOR_ASSESSMENT.json, DEPENDENCY_ASSESSMENT.json, ACQUISITION_REGISTER.json, CONDITION_COMPARISON.json, HISTORICAL_CLOSURE.json, HISTORICAL_PRECEDENCE.json, UNRESOLVED_CONTINUITY.json, MEMORY_PROVENANCE.json, EXPECTATIONS_ORIGINAL.json, EXPECTATIONS_CORRECTIONS.json. Raw outputs are in raw/, probes in probes/, and pre-run expectations in fixtures/.

Nothing outside this directory was modified. No defect was repaired.

## What reproduced

- anchors.py: 6/6.
- resilience_tests: 0 mismatches against the corrected expectations and 2 against the originals, with rc 0.
- mutation_check: 2/2.
- check_entry: 0 problems.
- Preservation: 178/178 at the base, and at the target 177 identical plus the append-only REVIEW_ORDER_2.md (R02-F37).
- ChatGPT's diff (R02-F39).
- U-03, U-04, U-05, U-06, U-08 and U-09 at the target.
- The AR-03/AR-12 UNDERDETERMINED correction. I derived it before reading the correction.
- The closure empty-differences issue from my earlier CHECK (R02-F17).

## New findings

Provenance:
- R02-F01: the fallback can be hijacked by a manifest found elsewhere, which turns authentic bytes into CONTRADICTED. A navigation event becomes an integrity verdict.
- F02: the search accepts a 7-character prefix as identity.
- F03: a conflict between pins is silent.
- F04: "HEAD" and short pins are accepted.
- F05: an empty registration reads AGREE plus HISTORY_UNAVAILABLE while history is present.
- F06: an AttributeError crash.
- F07: "unreadable" and "absent" are merged in the notes.
- F08: when several manifests exist, the choice is silent.
- F09: "no git" is merged with "no history".
- F10: an enclosing repository leaks in.
- F11: CRLF conversion gives a false CONTRADICTED.
- F12: verdict scope is not stated.
- F13: a forged package is indistinguishable from a shallow clone. On the real shallow route the tamper is undetected and baseline_check reports rc 0.

Reconstruction and closure:
- F14: determination counts only constrained variables (false UNIQUE, and UNDERDETERMINED for an empty system).
- F15: enumeration bounds are not recorded.
- F16: KeyError on an undeclared variable.
- F17: closure classes merge distinct cases.
- F40: an incorrect but admissible history reads CONSISTENT.

Dependencies:
- F18: false grounding through non-terminal SUBJECT, ASSUMPTION or OPEN CONTRACT nodes. No real anchor is affected.
- F19: independence depends on node ids and type labels.
- F20: OR paths are unioned.
- F21: KeyError on a missing anchor.
- F22: reviewer dependence cannot be represented.
- F23: independence counting was never exercised on the real map.

Anchors:
- F24: the SOUND fixtures are restatements or tautologies, and the UNSOUND countermodels carry the content.
- F25: invalidation is special-cased by id.
- F26: CA-06 folds in object identity.

Harness:
- F27: the H-1 meta-control cannot catch comparator substitution.
- F28: AR-10 tests constants.
- F29: the AR-09 label persists.
- F30: the "dependency paths recoverable" measure is missing. It was found only through history.
- F31: rc follows the corrected expectations only.
- F32: pr50_probes always exits 0.
- F33: check_entry faults.
- F34: 9 of 18 mutations escape.
- F35: baseline_check and provenance disagree on the same tamper.
- F36: an earlier pin-precedence route exists.
- F38: the SIMULATORS_PATH condition is missing from the summary.

## Attestation (section 25)

1. Historical information available. Session 43d44462 (the RESILIENCE-01 order and work), its compactions, the artifact metadata, the repository record at the frozen target, and the PR #50 comments.
2. Retrieved vs recalled. Everything was retrieved. I identified no recalled content without a source. The injected learned-context summary has UNKNOWN origin.
3. Unknown provenance. That summary, and the wiki index entry for method-layer.
4. Inspected. All instrument sources under experimental/anchor-provenance/, ai_entry.json, the register and contracts, RESILIENCE_01.md, the raw logs, and the git history.
5. Executed. The existing tests on 5 acquisition routes, the repo test suite (230 tests), and new probes: provenance (20), reconstruction (13 plus closure), dependencies (15), anchors, entry (6), mutation (18 plus a control), cycles (8), and preservation.
6. Derived. AR-03/AR-12/AR-09/AR-11b expectations by hand, reference enumeration, and the pin-precedence chain.
7. Prior conclusions reproduced. See "What reproduced" above.
8. Contradicted. No prior conclusion was contradicted outright. Two were narrowed. H-1 is true but does not cover substitution (F27). "205 under folder" was not reproduced: I observed 178 files and 207 entries (UC-05).
9. New defects. F01–F38 and F40 as classified. 13 are classified CONFIRMED_IMPLEMENTATION_DEFECT (F01, F02, F04, F05, F06, F07, F09, F14, F16, F17, F18, F21, F33); the rest are coverage gaps, contract questions, implicit conditions, or scope statements.
10. Persisted assumptions. Finite enumeration (LOGIC-FMC) is shared by the instruments and by my checker. The work assumes no enclosing git repository, LF checkouts, and the AR taxonomy as the frame for organising probes.
11. Unresolved items. U-01..U-10 are carried forward with their status (HISTORICAL_CLOSURE.json). None was lost. One requirement from the original order was lost in implementation (F30). One operating condition was partly lost from the summary (F38).
12. Escaped mutations. MU03, MU07c, MU08b, MU09, MU10, MU11, MU12, MU13, MU16.
13. Operations that survived loss of history. Reconstruction, dependency tracing, anchor checks, local agreement, and the fallback tree check when the pin is in local objects. Historical continuity did not survive. It reads HISTORY_UNAVAILABLE on shallow clones and in archives.
14. Underdetermined states. The full anchor set has 2 states. Losing A1 gives 6, and losing A3 gives 2 with z unresolved. Who chose 9bdf54c is unresolved (UC-04).
15. Discrepancies on return. The 7-versus-9 PR50 counts (an operating condition). The 205 vs 207 count. The missing dimension (F30). My expectation error EC-01 (4 vs 6). Both records are preserved.
16. Contribution of continuity. It supplied the original order text (needed for F30), the Simulators condition (F38), and the U-list for closure. It also shaped the probe taxonomy, which I record as a possible inherited frame.
17. Contribution of reconstruction. It produced all of F01–F29 and F31–F35. It reproduced the AR-03/AR-12 correction without reading it.
18. Portable procedures. P-01..P-07 in PROTOCOL_TRANSFER.md. They are observed in this repository only.
19. Conclusions blocked by open contracts. Exit-code meaning (C-02: F31, F32, U-06). Non-measurement classes (C-03: F01, F05, F07, F09). Identity (C-05: F02, F19). Evidence grade (C-12: F18, F24, F26). Routing completeness (C-16: F22, F23). Proposed questions CQ-01..CQ-07 are not settled.
20. Remaining before closure. User decisions on C-02..C-16 and CQ-01..CQ-07; repairs made outside this record; a reviewer with independent inputs (UC-03); Grok raw logs (U-01, U-02); rerunning U-09 at 79e775c; testing other Python versions and platforms.
