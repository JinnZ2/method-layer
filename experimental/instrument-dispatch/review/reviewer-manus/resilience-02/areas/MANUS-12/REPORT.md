# MANUS-12 — Runtime compatibility and failure handling

**PHASE1 ONLY — HOLD MERGE.** Frozen target `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`; starting revision `79e775c7d171fa5bf74a34ca64b1299109537074`. No implementation repairs, frozen-source changes, reviewer changes, commits, publishing or Phase2 reconciliation were performed.

## Scope and measurement

The full supplied work order, independence plan and frozen metadata were read. This investigation covers every section16 category across all eight targets, with non-applicable/unavailable regions explicitly registered rather than counted as executed. There are **128 retained case executions**, of which **126 are VALID or CONDITIONAL measurements and two are INVALID initial harness checkpoints**, plus **eight additional direct native CLI controls**. These are executions, not passes. The exact fixtures, outputs, exits, child commands, environment, source hashes and trace evidence are retained under this unique directory.

The original independent expectations were frozen before any implementation import or runtime probe at SHA256 `d13be094c8c18265113c838d8afd6d929077886584585feefd76cdc4170b07e3`. Supplementary expectations and two checkpoint corrections were separately timestamped/hashed before their runs. Original expectations were never overwritten. The initial empty corrections freeze is retained, and an updated freeze covers the actual corrections before retries. No observed subject output was copied into an oracle.

## Main observations

1. **Python3.8 remains NOT_TESTED.** Navigation declares >=3.8, while the README only claims parsing under3.9. Python3.12.3 is the only genuine runtime found. All eight files parsed with 3.8 grammar through the 3.12 AST parser; this proves neither 3.8 import nor runtime compatibility.
2. **Provenance handles selected availability faults explicitly.** Correct synthetic pin/copy controls correspond; missing manifest/copy/Git objects remain unassessed/incomplete/unavailable. Injected Git OSError, TimeoutExpired and rc128 do not yield ESTABLISHED. CLI zero accompanied by HISTORY_UNAVAILABLE is not itself a false historical assertion.
3. **Unhandled failures are common outside those catch boundaries.** Malformed JSON, wrong JSON container types, missing fields, invalid graph references, inaccessible copy reads, unknown constraints and predicate errors produce tracebacks. Earlier printed output can survive; earlier buffered per-file/investigation/admissible state results often do not return at all. Those observations do not settle an undeclared structured-error or partial-persistence contract.
4. **PR50 zero exit does not mean its children succeeded.** Independent baseline dependencies returning23, returning3 with partial output, or raising an exception (child1) all leave parent0. Child codes are printed. Exception traceback details are filtered out of parent output, although this investigator’s child recorder retains them. This is a demonstrated signal-loss/false-success risk for exit-only consumers, not a settled PR50 exit-policy defect. No real frozen baseline execution was claimed.
5. **Empty comparisons are vacuous.** An independently declared missing observed field is detected, but an empty own expectation fixture compares no fields, prints zero original/corrected mismatches and exits0. This says nothing about the official expectation fixture’s completeness or the work-order zero-mismatch claim.
6. **Operational interruption is not recovered.** All eight corrected operational SIGINT cases terminate -2 with KeyboardInterrupt. Prior navigation/mutation/PR50 stdout survives where already printed. Four real sleeping external Git dependencies are externally killed at approximately2s, return-9. Native requested60s/900s timeouts or no timeout are not repaired; native timeout expiry itself remains NOT_TESTED.
7. **An explicit empty history mapping is replaced by a default synthetic state.** The empty-input interpretation is open, so this is registered as an argument-preservation question, not automatically a defect.

No aggregate pass is assigned. This record distinguishes demonstrated behavior, conditional vulnerabilities, open contracts and measurement limitations. **No unconditional confirmed contract-defect designation is made** where the required robustness/completeness/exit policy is not declared.

## Per-target execution register

| Target | Case executions | Valid/conditional | Observed handling classes |
|---|---:|---:|---|
| `anchors.py` | 12 | 12 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; CONTROLLED_NONZERO; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE |
| `check_entry.py` | 12 | 12 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; CONTROLLED_NONZERO; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE |
| `deps.py` | 13 | 13 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE |
| `mutation_check.py` | 18 | 17 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; CONTROLLED_NONZERO; EXTERNALLY_TERMINATED_INCOMPLETE; HARNESS_CHECKPOINT_NOT_REACHED; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE |
| `pr50_probes.py` | 18 | 17 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; EXTERNALLY_TERMINATED_INCOMPLETE; HARNESS_CHECKPOINT_NOT_REACHED; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE; ZERO_EXIT_CHILD_FAILURE_OR_PARTIAL_VISIBLE |
| `provenance.py` | 22 | 22 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; CONTROLLED_NONZERO; CONTROLLED_STATUS_WITH_ZERO_EXIT; EXTERNALLY_TERMINATED_INCOMPLETE; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE |
| `reconstruct.py` | 11 | 11 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE |
| `resilience_tests.py` | 22 | 22 | COMPLETED_OUTPUT_OR_LIBRARY_NOOP; CONTROLLED_NONZERO; EXTERNALLY_TERMINATED_INCOMPLETE; UNHANDLED_EXCEPTION; UNHANDLED_SIGINT_INCOMPLETE; VACUOUS_COMPARISON_ZERO_EXIT |

Detailed cases and exact independent expectations are in `ASSESSMENT.json`. Four targets with no subprocess operation have explicit NOT_TESTED/not-applicable subprocess rows; anchors/reconstruct have no native JSON parser, so malformed JSON is explicitly non-applicable rather than simulated as parser coverage.

## Independence and exposure

This was not blind or statistically independent. The entire work order exposed correction IDs, comparison counts and the zero corrected-mismatch claim. All eight implementation sources were inspected before the expectation freeze; they exposed built-in expected values, case labels, correction narratives and hardcoded pin claims. Permitted implementation documentation/contracts additionally embedded historical summaries/expected readings. Exact files and lines are recorded in `EXPECTATIONS_ORIGINAL.json` and `PROVENANCE.json`. A compatibility grep exposed six source-register derivation_status lines; these were not used as oracles.

No official `ar_expected*.json`, reviewer report/conclusion/raw log, or other investigator output was read. Synthetic files with those filenames under this investigator’s own copied source directory are newly constructed independent stimuli, clearly separated from withheld official fixtures. Native PR50 clones only independent synthetic repositories containing no reviewer material; its baked-in historical pin is absent there, and the baseline dependency is an explicitly labelled stub. This fixture supports failure-propagation observations, not actual PR50 baseline correspondence.

## Harness failures and correction discipline

Two initial mid-interruption checkpoints selected comment lines (`mutation_check.py:24`, `pr50_probes.py:40`) and therefore delivered no signal. Those runs are INVALID for the intended interruption measurement and remain intact. Separately justified executable checkpoints26 and41 were frozen before reruns `M12-R04/R05`, which delivered SIGINT. A first anchor partial probe (`M12-009`) consumed one iterator value but did not yield a world because itertools.product eagerly consumes input pools; it is only partial-input-consumption evidence. A separate frozen second-world fault (`M12-S13`) supplies post-first-evaluation evidence at a source-trace seam; it is CONDITIONAL and does not establish an actual predicate exception after an accepted first world. Actual predicate exceptions are supplied by M12-008 and post-first-admissible reconstruction failure by M12-086. These are own-harness limitations, not subject repairs or changed mathematical expectations.

## Coverage and limits

`COVERAGE_REGISTER.json` contains frozen persistent module/function/branch IDs with source lines, actual call/line/arc evidence and explicit untested statement lines. Same-line expressions and short-circuit outcomes are not resolved by the tracer, so no complete branch coverage or semantic correctness is inferred. Lambdas sharing a runtime first line may not be individually separable. Four SIGKILL stall cases have no final trace flush and contribute no trace coverage.

The supervisor bounds normal and initial-supplement cases at12s, CPU8s and512MiB; real stall supplements use2s wall bounds. Corrected checkpoint retries use bounded4s readiness plus8s wait, without explicit CPU/address-space rlimits. Credential values are redacted from environment metadata; relevant runtime variables and credential-key names remain, and native stdout/stderr/exits are unchanged. Original tests remain stdlib-only, no network; Python socket access is denied including children through sitecustomize, and synthetic Git allows local file protocol only. All temporary copies/repositories reside below `scratch/`; no subject dependency installation or repairs were made. No cache files were generated. Not tested: genuine3.8 or other Python/platform runtimes, actual frozen baseline dependency execution, native60/900s expiry, every interruption phase, resource-exhaustion/disk-full race space or exhaustive malformed inputs.

## Required section20 attestation

- **Acquired:** supplied source-only snapshot, complete work/independence/frozen metadata; existing full local Git consulted only for identity/count metadata and allowed implementation source-byte comparison. Frozen target is three commits/38 added/one modified from the start; the reported two/32 count corresponds to the earlier intermediate target, not the final frozen SHA.
- **Independently inspected:** the eight sources, relevant compatibility/navigation/contracts and baseline dependency source; no withheld reviewer material.
- **Executed:** retained independent synthetic cases and eight direct native controls on3.12. All runnable targets exercised. Reconstruct native CLI is an intentionally observed no-op; its API was independently exercised.
- **Derived:** simple finite known-answer rule/constraint expectations, explicit missing/copy/availability classifications from declared contracts, and conditional failure/exit policies. Built-in anchor fixture claims were not independently mathematically endorsed here.
- **Inaccessible/unexecuted:** unavailable runtimes and real baseline dependency/long native timeout expiry listed above.
- **Prior exposure:** complete work order plus exact embedded source/document lines recorded before freeze. Full blindness not claimed.
- **Reported findings reproduced/contradicted:** NOT_ASSESSED; no Phase2 reviewer claims inspected, hence no reconciliation result asserted.
- **Instruments that failed under these stimuli:** all eight showed unhandled interrupted/dependency/predicate/input conditions in their applicable tests; provenance also demonstrated controlled availability statuses, while PR50 demonstrated zero-exit child-failure reporting. These are bounded behaviors, not an all-instrument defect verdict.
- **Unresolved assumptions:** error schemas, parent exit significance, required expectation completeness, partial persistence/cleanup, empty-history semantics and trust in successful Git stdout.
- **Loss of historical access:** selected provenance controls still expose local agreement while history is unavailable; no global resilience conclusion. Source-only/no-network execution was maintained.
- **Reconstruction/closure:** underdetermined models and full historical-return cycle are outside this area; native resilience execution exercised its built-in cases but was not an independent closure assessment. NOT_TESTED as MANUS-12 closure work, not inferred complete.
- **Before closure:** genuinely run3.8; settle applicable error/exit/completeness contracts without reviewer majority; discriminate native baseline dependency and bounded native timeouts; Phase2 reconciliation remains separate after Phase1 evidence preservation.

## Artifact map

`REPORT.md`, `PROVENANCE.json`, `EXPECTATIONS_ORIGINAL.json`, `EXPECTATIONS_FREEZE.json`, `EXPECTATIONS_CORRECTIONS.json`, supplementary/updated freezes, `FINDINGS_REGISTER.json`, `COVERAGE_REGISTER.json`, `ASSESSMENT.json`, executable `probes/`, independent `fixtures/`, original `raw/` and retained unique `scratch/`. `SHA256SUMS` hashes the final package except itself.
