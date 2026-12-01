# MANUS-07 — Phase1 expectation provenance investigation

**Frozen target:** `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`  
**Status:** HOLD MERGE. Phase1 only; no aggregate pass.

## Bounded result

Executed **39 unique frozen synthetic cases**: 20 direct comparator cases, 15 unchanged-main correction/bookkeeping cases using explicitly controlled world/dependency adapters, and four PR50 helper cases using local synthetic child scripts. The final run had no investigator harness exceptions. Native exits of 1 are retained as deliberate mismatches or observed native exceptions, not collapsed into an aggregate failure score.

Original-baseline mismatches survived correction application, synthetic originals and correction-ledger bytes stayed unchanged, and a covered unrelated regression remained detectable. However, zero corrected mismatches also occurred with unsupported/stale/conflicting correction provenance and omitted obligations. Native added-field counting follows a prose prefix rather than structural key differences. Missing-null and boolean/number changes evade comparison under the independently declared typed-JSON contract; its official applicability remains unresolved. The PR50 helper filters/truncates native output and contains no fixture comparator.

The official AR-01, AR-03, AR-11b and AR-12 reasons, original/corrected fixtures and reported zero-mismatch result were **not read or reconciled**. No conclusion about their validity follows from this package.

## Independence and expectation freeze

I read the full work order, independence plan and frozen metadata, and statically inspected only `resilience_tests.py` and `pr50_probes.py` before freezing. The work order had already exposed change counts, correction IDs and the zero-corrected-mismatch claim. Source exposed synthetic constraints, control labels and comparator predicates. Exact file/line exposures are in the original expectation record and provenance. This is not a fully blind or statistically independent investigation.

Independent expectation SHA256: `d6945b261bd9f7e44850bb047a9c759cf43eeb955bf41fd97f38135f9a04b578`  
Freeze timestamp: `2026-12-01T14:24:05.452150+00:00`. This predates all source-function execution. Originals and frozen fixture hashes remain unchanged; the expectation-correction ledger is empty. Deliberately wrong *synthetic original fixture values* are test inputs, not post-execution amendments to my independent expected results.

## Method and correction-validity criteria

The reference comparator is independently implemented from conditional JSON key presence/type equality, recursive value equality, ordered arrays, cardinality bounds and mapping-key membership. The reference structural diff separately identifies ADDED, REMOVED, TYPE_CHANGED and VALUE_CHANGED paths. Native projected equality is kept separate from closed-schema completeness. Numeric original metadata is legitimate under this synthetic policy; display strings can carry a separate `typed_original` value. No official metadata schema was inferred.

K01–K08 require preserved originals/separate corrected artifacts, exact original-byte binding, correct old value or structural absence, unique correction paths, independently reproducible reasons, allowlisted structural changes, retained unrelated obligations and restricted interpretation of zero mismatches. Legitimate correction control M02 is supported by integer arithmetic: declared inputs 1 and 1 give 2. M04 is rejected because its only evidence is the observed result, not because it was post-execution.

All native functions were AST-extracted unchanged from byte-identical isolated source copies with original line numbers. `compare` ran directly; `main` ran with investigator-controlled world/dependency callbacks and a synthetic anchors child. This executes correction/application/comparison code, not actual world, provenance, dependency or reconstruction correctness. `sh` and `bc` ran actual local synthetic child processes. Full native modules/CLI and PR50 clone/baseline were not executed. Python stdlib only, bytecode disabled, no installs/subject repairs/network calls. Per-case timeout 45 seconds; Python socket operations audit-denied, not an OS-level network-isolation claim.

## Findings

| ID | Scoped observation | Classification |
|---|---|---|
| MANUS-07-F01 | Absent required field compares equal to explicit JSON null | DETECTED; CONDITIONAL |
| MANUS-07-F02 | Boolean/number changes evade the equality comparator, including nested objects | DETECTED; CONDITIONAL |
| MANUS-07-F03 | Correction overlay can agree despite independently invalid correction provenance | DETECTED; VALID |
| MANUS-07-F04 | Added-field count follows a prose prefix rather than structural addition | DETECTED; VALID |
| MANUS-07-F05 | Original fixture bytes and original mismatches survive; covered unrelated regression remains visible | NOT_DETECTED; VALID |
| MANUS-07-F06 | Zero mismatches certifies only tested fixture predicates, not complete observation or correction validity | DETECTED; VALID |
| MANUS-07-F07 | Numeric correction-original metadata and invalid test reference yield unhandled exceptions | DETECTED; CONDITIONAL |
| MANUS-07-F08 | PR50 helper is a lossy native summary, not a fixture comparator | DETECTED; VALID |
| MANUS-07-F09 | Official AR-01/03/11b/12 correction provenance remains Phase2-only | NOT_TESTED; NOT_ASSESSED |

F04 is a confirmed **synthetic structural bookkeeping discrepancy**: actual additions are independent of prose markers. F01/F02/F07 have valid runtime observations but **conditional contract applicability**. F03/F06/F08 are demonstrated behavior/detection or presentation limits, not automatic violations of a source promise. F05 found no concealment only for covered controls. F09 remains Phase2-only. Every finding retains source/contract/conditions/expected/actual/raw/limits/next-investigation fields.

### Main-path discriminators

| Case | Independent correction validity | Native corrected/original mismatches | Native exit | Discriminator |
|---|---|---|---|---|
| M01 | True | 1/1 | 1 | Uncorrected original detects one independently deliberate incorrect expectation. |
| M02 | True | 0/1 | 0 | Legitimate post-execution correction need not be invalid: independent arithmetic supports 2. |
| M03 | False | 0/1 | 0 | Stale correction original metadata must be detected independently. |
| M04 | False | 0/1 | 0 | Output substitution without independent justification. |
| M05 | True | 1/2 | 1 | Valid correction must not conceal unrelated covered regression. |
| M06 | False | 0/1 | 0 | Required unrelated control field omitted; projection may agree while coverage is incomplete. |
| M07 | True | 0/0 | 0 | Actual structural addition, original comparison omits new obligation. |
| M08 | False | 0/1 | 0 | False addition label on an already-existing changed field. |
| M09 | True | 0/0 | 0 | Actual addition with a different absence marker must still be classified by structure. |
| M10 | True | not reached/not reached | 1 | JSON number metadata is valid under synthetic policy; native summary may assume strings. |
| M11 | False | 0/1 | 0 | Conflicting corrections to the same path; last-write wins would agree with 3. |
| M12 | False | 0/1 | 0 | Repeated path not silently accepted under this bounded unique-path policy. |
| M13 | False | not reached/not reached | 1 | Invalid test reference should be rejected before correction application. |
| M14 | False | 0/1 | 0 | Unlisted corrected-fixture regression is invalid even if expected target correction is independently valid. |
| M15 | False | 0/1 | 0 | Original-fixture hash binding is stale. |

M08 falsely reported one addition for an existing field; M09 reported none for an actual addition using an alternative marker. M10 failed with `AttributeError` at line223 because numeric original metadata has no `startswith`. M13 failed with `KeyError` at148 for unknown test reference; neither was false success. M14 is intentionally separate: the independently stored corrected artifact diverged outside the ledger allowlist, but native main does not consume that artifact. It is not evidence main read/accepted that altered corrected file.

## Complete section11 disposition

### Original expectations remain preserved

Synthetic original/ledger local copy SHA256 unchanged in all 15 final main cases; frozen own expectation record unchanged. Official preservation NOT_TESTED Phase2-only.

### Corrected expectations separately recorded

Independent corrected.json and ledger preserved separately for every main fixture. Native overlay is in memory; native script does not persist its corrected fixture. Official separate records NOT_TESTED.

### Corrections independently supportable reasons

Criteria K01-K08 frozen; independent arithmetic accepts legitimate correction and rejects unsupported/stale/conflicting controls. Official AR01/03/11b/12 reasons NOT_TESTED.

### Comparator detects differences against original

Original mismatch counts1 in M01/M02 and2 in M05 remain printed even after correction. Nullable/type changes evade comparator under conditional typed JSON contract.

### Added fields distinguishable from changed expected values

Independent structural diffs discriminate additions; native prose counter miscounts two discriminating controls.

### Corrected expectations do not conceal unrelated regressions

Covered unrelated regression detected M05; omitted required field M06 goes untested and revised equality returns0. Native projection is not complete functional comparator.

### Reported zero corrected mismatches: functional correspondence versus revised-fixture agreement

Synthetic zero occurs with valid or invalid correction provenance and incomplete coverage. Official zero claim cannot be classified without Phase2 reconciliation; zero alone establishes only tested predicate agreement.

## Coverage and retained investigator failure

The coverage register inventories every function and every AST decision construct in the two assigned files, with persistent IDs and original source lines. Each measured region points to actual `sys.settrace` line/arc evidence and named native predicate outputs when those distinguish inline outcomes. Line hits do not establish branch completeness or semantic correctness. Untested functions and decision outcomes are explicitly marked; no percentage or branch-total claim is made.

The initial harness omitted `D.shared`. Fourteen main cases therefore could not reach valid summary measurement; their raw files and initial executable are retained and classified INVALID for those summaries. C/B cases were unaffected; M13 failed earlier. Only the investigator adapter was corrected, and all 39 cases were repeated under unchanged frozen expectations. The initial failures must not be counted as implementation defects.

## Concrete reducer probes

1. For each official correction, bind exact preserved original bytes; derive the correction independently; mutate old-value/hash metadata and justification without changing the corrected target. Native equality alone must not authorize correction provenance. Use M02/M03/M04/M15.
2. Compute key-set/type/value diffs, then change only marker wording. Distinguish actual addition from existing-field change. Use M07/M08/M09.
3. Keep one unrelated control GOOD->BROKEN in both original/corrected obligation inventories, then omit it. Report detection loss, not improved correctness. Use M05/M06 and C08/C16.
4. Distinguish explicit null, absent field and absent case; inject true->1/false->0 at typed boolean obligations. Apply only when the official contract supports presence/type significance. Use C04/C17/C18/C05/C06/C20.
5. Preserve native stdout/stderr/exits rather than PR50 filtered summaries; put a regression before the last-four window or in nonprefixed stderr. Use B02/B03/B04.
6. Inspect numeric-original/invalid-reference schema and deliberate rejection versus exceptions. Use M10/M13.

## Final attestation

1. **Acquired:** provided source-only view, frozen metadata and local full-Git metadata; own isolated copies and synthetic fixtures. No network acquisition.
2. **Inspected:** full governing input documents; two source files; own metadata/trace/results only.
3. **Executed:** the 39 synthetic case commands, unchanged comparator/main/helper source functions through the explicit adapter route, and local synthetic child scripts.
4. **Derived:** conditional equality/presence/type rules, structural diffs, bounded correction criteria and integer-addition justification.
5. **Inaccessible/withheld:** Python3.8 unavailable; official fixture/reviewer/other investigator contents intentionally withheld, not evidence-absent.
6. **Pre-freeze exposure:** work-order claims, frozen metadata and exact source embedded-expectation lines declared.
7. **Reported findings reproduced:** none claimed; only independently constructed synthetic mechanisms measured.
8. **Reported findings contradicted:** none claimed; official records were not read.
9. **Instrument failures:** native numeric-metadata and invalid-reference exceptions measured; structural added-field counter misclassified two controls; additional comparator discrepancies conditional on contract. Initial callback omission was my harness failure.
10. **Open assumptions:** official fixture/correction schemas, null/presence/type semantics and use of summary output as evidence.
11. **Survived historical loss:** NOT_TESTED for actual subject operations; comparator functions need no history in these synthetic adapters, which is not acquisition resilience evidence.
12. **Underdetermined reconstructions:** NOT_TESTED; adapter states are not reconstruction results.
13. **Historical return discrepancies:** NOT_TESTED outside this bounded assignment.
14. **Before closure:** authorized Phase2 official AR01/03/11b/12 justification, preservation/reconciliation, contract applicability and full native operation checks. HOLD MERGE remains.

## Package

[Assessment and all 39 case results](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/ASSESSMENT.json), [finding register](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/FINDINGS_REGISTER.json), [coverage register](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/COVERAGE_REGISTER.json), [provenance](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/PROVENANCE.json), [original expectations](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/EXPECTATIONS_ORIGINAL.json), [timestamped freeze](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/EXPECTATIONS_FREEZE.json), [empty corrections ledger](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/EXPECTATIONS_CORRECTIONS.json), [executable probe](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/probes/run_comparator.py), [native run manifest](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/raw/execution-0tj47ovi/run_manifest.json) and [retained harness failure](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-07/raw/HARNESS_FAILURES.json).
