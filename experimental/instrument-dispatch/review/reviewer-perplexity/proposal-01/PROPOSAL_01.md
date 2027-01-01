# PROPOSAL-01: from reconciliation to a corrective work order (instrument-dispatch, PR #50)

Author: Perplexity Computer (declared model Claude Opus 5.5, Anthropic — same family as the implementer), 2026-11-30.
Status: **PROPOSED.** This is an AI-generated recommendation. It decides nothing. Each item is adopted, changed or rejected by the owner, and each choice it leaves open is settled by its acceptance test, not by preference. HOLD MERGE is unchanged.
Target: method-layer `4d62424`, with Simulators at `b40dfde`. Record read at `80c4aa2`.

## Why now

INTAKE_03 §13 proposed a reconciliation stage, and its last step is "establish a new corrective work order only after reconciliation". reconciliation-01 is that stage's first pass. This proposal is a candidate for that next work order.

It draws on four things in the record:

1. **Contract questions are still open.** 17 Perplexity findings are not yet probed. Kimi, Manus and REC-13/REC-18 add more contract questions.
2. **Fixing code first would bake in readings that haven't been decided.** reconciliation-01 "Before any correction" says contract questions are settled by written reasoning before code changes. GPT's reciprocal intake §5 shows that P:F21's class has already drifted once.
3. **The test architecture can report a correction that didn't happen** (P:F05, accepted by the implementer). Correcting more defects on that architecture repeats the flaw.
4. **Coverage is unmeasured.** Each reviewer missed findings the others found (diligence-01 §5). The total number of defects is unknown (INTAKE_01 §7).

## Proposed stages

The dependency arrows are as stated. Nothing below is authorized.

### PX-1 Outcome taxonomy for corrective checks (before any new fix)

- **Change:** `baseline_check` reports each side separately, using the classes from INTAKE_01 §8: BASELINE_DEFECT_REPRODUCED, ORIGINAL_DEFECT_NOT_REPRODUCED, EXPECTED_OUTPUT_ESTABLISHED, EXPECTED_OUTPUT_NOT_ESTABLISHED, NOT_EXECUTED. CORRECTED is reported only when both the defect is reproduced on the baseline and the expected output is established on the fix side.
- **Acceptance:** three constructed control cases.
  - (a) The defect disappears but the output is still wrong → it must not read CORRECTED.
  - (b) The case is skipped → it must not read CORRECTED.
  - (c) A genuine correction → it reads CORRECTED.
  - The 9 existing cases are re-reported under the new classes. Any that drop from CORRECTED are recorded, not hidden.
- **Resolves:** P:F05, and part of P:F03.

### PX-2 Contract register, filed before code

- **Change:** one written entry for each contract question: P:F03, F08, F09, F12, F13, F15, F21, F23, F26–F29, F35, F36, K:F-08 (REC-13), M:IR02-F2 (REC-18), M:IR-03-F1 and the node-identity cluster. Each entry gives:
  - the obligation text it rests on (work order, README or docstring), quoted;
  - the readings it admits;
  - one discriminating fixture whose expected outcome differs between readings.
- **Where the evidence can't pick a reading:** the entry branches. It stays open as alternatives and is not resolved by choosing one.
- **Acceptance:**
  - each entry has a fixture that separates its readings, with the expected outcome per reading written before the run;
  - no entry is closed by majority among reviewers.
- **Depends on:** nothing. It can run in parallel with PX-1.

### PX-3 Corrective fixtures per mechanism, pre-registered and hashed

- **Change:** for each reproduced defect, a fixture that:
  - (i) reproduces it at `4d62424`;
  - (ii) states the expected output, taken from a settled contract (PX-2) or an unambiguous obligation;
  - (iii) carries must-accept controls for unaffected behaviour.
- Fixtures are grouped by mechanism, not by file. That follows GPT's reciprocal intake §4 and Manus RCI-03:
  - **Input integrity at the `_ri01` adapter, three separate mechanisms:** REC-03 (declaration recognition), REC-04 (identity keying), REC-05 (sequence interpretation).
  - **Result loss, two stages:** REC-06 (after the envelope is built) and REC-07 (before it is built).
  - **Provenance, two omissions:** REC-16 as evidence not passed, and revalidation requirements not filled.
  - **Temporal:** REC-09, REC-10, REC-11, plus M:IR-07-F2 for absence without a possible comparison.
  - **Other single defects:** REC-08 (the `Relation.from_dict` call), REC-12 (NaN), REC-14 (duplicate registry id), REC-17 (operating_boundaries), and REC-15 (latent).
- **Acceptance:**
  - the fixture file's hash is committed before the fix code;
  - every fixture reads BASELINE_DEFECT_REPRODUCED and EXPECTED_OUTPUT_ESTABLISHED under PX-1;
  - all must-accept controls pass;
  - the self-test count does not decrease.
- **Depends on:** PX-1, and PX-2 wherever the expected output depends on a contract entry.

### PX-4 CI gating that a reader can trust

- **Change:** a PR-gated workflow that runs `selftest.py` and `baseline_check.py`, with full history (`fetch-depth: 0`) and Simulators pinned to the recorded commit.
- **Shallow-clone exit status:** whether a shallow clone may still exit 0 is a contract entry in PX-2 (P:F02 / REC-01). The two readings are kept as alternatives:
  - (A) a distinct non-zero code for BASELINE_NOT_REACHABLE;
  - (B) exit 0 with a machine-readable status line that CI asserts on.
- **Acceptance:**
  - the workflow fails on a deliberately broken commit;
  - it reports NOT_EXECUTED, not a pass, when Simulators is withheld;
  - a shallow-clone control produces whichever outcome PX-2 settles.
- **Resolves:** P:F06 as corrected by N1, P:F04 (sibling discovery) and REC-02.

### PX-5 Seeded-defect sensitivity of the test suite (proposed functionality expansion)

- **Change:** a fixed, pre-registered list of small seeded faults injected into a scratch copy, one at a time. Examples:
  - dropping `evidence=` in the dispatcher;
  - inverting one freshness comparison;
  - removing one null check.
- For each fault, record whether `selftest.py` plus the PX-3 fixtures catch it.
- **Acceptance:**
  - the seeded list and its expected detections are hashed before the run;
  - the output is a detection table.
- **Scope limit:** this measures the tests' sensitivity to these faults only. It does not estimate how many real defects remain.
- **Depends on:** PX-3.

### PX-6 Reviewer-coverage study: hold until registered

Manus's RCI-07 design (draft, not authorized) is the right shape for asking whether peer exposure adds verified findings. This proposal recommends only:

- registering RCI-07 before any run;
- excluding this reviewer from the unexposed arm. It is the same model family as the implementer, and it has already been exposed to the other reviews.

No yield is predicted.

## Order

PX-1 and PX-2 run in parallel. PX-3 follows. PX-4 starts once its PX-2 entry is settled. PX-5 follows PX-3. PX-6 runs separately, whenever the owner chooses.

## Out of scope

- Routing of decompose, loop-weight and tax_step (INTAKE_03 §13; work order).
- Merging PR #50.
- Corrections to reconciliation-01 itself. Its owner writes those, as dated notes.

## What this proposal does not establish

- That any listed behaviour is a defect. Several are contract questions.
- That the list is complete. Each reviewer missed findings, so the true count is unknown.
- That this ordering is optimal. It is argued from dependencies, not measured.
- Anything independent of the implementer's model family. This author shares it.
