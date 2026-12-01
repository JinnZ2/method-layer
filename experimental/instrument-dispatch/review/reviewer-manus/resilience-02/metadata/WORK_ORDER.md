MANUS WORK ORDER — Independent Anchor, Provenance and Resilience Instrument Audit

Repository: https://github.com/JinnZ2/method-layer
Pull request: https://github.com/JinnZ2/method-layer/pull/50
Branch: claude/instrument-dispatch
Date: 2026-12-01
Status: PROPOSED — HOLD MERGE
License: CC0 1.0

1. Assignment

Independently investigate the anchor, provenance, navigation, reconstruction, dependency and resilience instruments introduced by Perplexity in RESILIENCE-01.

This is an audit of the investigative instruments themselves, not merely another review of the original PR #50 implementation.

Do not assume that Perplexity’s conclusions, expected results, classifications, mathematical anchors or test instruments are correct.

Preserve all original reviewer records and historical precedence.

2. Freeze the investigation target

Resolve the current branch to its full 40-character commit SHA before beginning.

Record:

* Frozen target commit.
* Parent commits.
* Repository acquisition route.
* Available git history.
* Python and operating-system versions.
* Available execution capabilities.
* Missing or inaccessible dependencies.
* Prior exposure to reviewer findings.

Perplexity’s starting revision was:

79e775c7d171fa5bf74a34ca64b1299109537074

ChatGPT independently retrieved a GitHub comparison showing two additional commits, 32 added files and one modified file with two added lines and no deletions.

ChatGPT did not independently execute the new instruments or verify their checksums.

Verify these observations independently.

Do not use a moving branch as the continuing investigation target.

3. Independence procedure

Conduct the investigation in two phases.

Phase 1 — Independent instrument investigation

Read the applicable work order, source code, contracts and navigation information.

Do not read Perplexity’s conclusions, raw result logs, original expectations or corrected expectations until independently constructed probes and expected results have been recorded.

Where reading implementation source exposes embedded expectations, declare that exposure.

Record and hash your independently constructed expectations before executing the probes.

If prior exposure prevents a blind investigation, declare the limitation. Continue without manufacturing independence.

Phase 2 — Reconciliation

After preserving Phase 1 results, inspect Perplexity’s report, fixtures, logs and expectation corrections.

Compare independently obtained results with reported results.

Investigate disagreements through discriminating probes.

Do not resolve disagreements by reviewer count.

4. Investigation targets

Primary directory:

experimental/anchor-provenance/

Investigate every executable file:

* anchors.py
* check_entry.py
* deps.py
* mutation_check.py
* pr50_probes.py
* provenance.py
* reconstruct.py
* resilience_tests.py

Also investigate:

* anchor_register.json
* dependency_map.json
* fixtures/ar_expected.json
* fixtures/ar_expected_corrections.json

Navigation instruments:

* experimental/instrument-dispatch/AI_ENTRY.md
* experimental/instrument-dispatch/ai_entry.json

Historical evidence:

* experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/

Inspect associated dependencies and contracts where required.

Construct a function-level and branch-level coverage register. Record every untested region.

5. MANUS-01 — Historical preservation

Independently verify the preservation of the original 178 registered files.

Do not rely exclusively on Perplexity’s preservation checker.

Compare actual bytes against the frozen starting revision.

Verify:

* Original reviewer reports.
* Anchor archives.
* Contract registers.
* Historical evidence.
* Original expected results.
* Append-only modification of REVIEW_ORDER_2.md.

Determine whether the preservation register is complete relative to its declared scope.

Distinguish preservation of registered files from completeness of the register.

Investigate whether a missing registration could allow an alteration to escape detection.

6. MANUS-02 — Authority inversion

Construct isolated synthetic repositories to test:

* Altered artifact with unchanged manifest.
* Unchanged artifact with altered manifest.
* Matched alteration of artifact and manifest.
* Incorrect externally supplied historical pin.
* Missing historical pin.
* Conflicting historical pins.
* Correct historical pin with unavailable commit objects.
* Manifest-derived pin represented as externally established.

Determine whether any condition produces false historical verification.

Distinguish byte correspondence to a supplied pin from evidence establishing the authority or applicability of that pin.

An externally supplied pin is not automatically an independently justified pin.

7. MANUS-03 — Navigation and evidence separation

Independently test:

* Missing manifest.
* Renamed manifest.
* Relocated evidence directory.
* Multiple candidate manifests.
* Conflicting candidate manifests.
* Missing evidence with intact navigation.
* Intact evidence with broken navigation.
* Incomplete acquisition.
* Unreadable files.
* Unavailable git history.
* Missing cross-directory dependencies.

Determine whether the instruments preserve distinctions between:

* MISSING
* INACCESSIBLE
* UNDISCOVERED
* WITHHELD
* NOT_ACQUIRED
* UNVERIFIABLE
* CONTRADICTED

Inspect both returned classifications and exit codes.

A navigation failure must not establish evidence absence.

A discovered artifact must not automatically establish evidence validity.

8. MANUS-04 — Anchor mathematical validity

Independently derive and inspect CA-01 through CA-06.

For each anchor, register:

* Mathematical or logical relationship.
* Domain.
* Premises.
* Assumptions.
* Boundary conditions.
* Known-answer case.
* Must-accept control.
* Counterexample or invalidation condition.
* Detection limitations.
* Dependence on the investigated implementation.

Determine whether finite model checking establishes the claimed relationship throughout the declared finite domain.

Inspect whether the declared domain itself excludes relevant counterexamples.

Distinguish internal logical validity from correspondence to PR #50.

Do not classify an anchor as independently grounded merely because its derivation is executable.

9. MANUS-05 — Reconstruction completeness

Construct independently solvable constraint systems covering:

* Unique solution.
* Multiple admissible solutions.
* No admissible solution.
* Unconstrained variables.
* Partially constrained variables.
* Redundant anchors.
* Contradictory anchors.
* Shared assumptions.
* Incomplete search domains.
* Solutions outside declared enumeration bounds.

Compare the reconstruction instrument against an independently implemented reference enumerator or mathematical derivation.

Determine whether all admissible states are preserved within the declared domain.

Investigate whether the instrument incorrectly converts:

* UNDERDETERMINED into UNIQUE.
* INCONSISTENT into UNCONSTRAINED.
* Search exhaustion into proof of impossibility.
* A selected representative solution into the complete solution space.

Distinguish uniqueness within a finite search domain from unrestricted mathematical uniqueness.

10. MANUS-06 — Dependency and independence tracing

Test dependency graphs containing:

* Direct circularity.
* Indirect circularity.
* Self-dependency.
* Shared foundational premises.
* Multiple paths to the same source.
* Missing dependency nodes.
* Disconnected components.
* Unresolved assumptions.
* Mixed grounded and ungrounded paths.
* Different representations of one underlying premise.
* Dependencies on the investigated implementation.

Determine whether the instrument detects circular support and counts independent foundations correctly.

Investigate whether its independence calculation is sensitive to graph representation, node duplication or renamed identifiers.

Distinguish structural graph independence from demonstrated evidentiary independence.

11. MANUS-07 — Expectation provenance

Independently investigate the corrections to AR-01, AR-03, AR-11b and AR-12.

Verify:

* Original expectations remain preserved.
* Corrected expectations are separately recorded.
* Corrections have independently supportable reasons.
* The comparator detects differences against original expectations.
* Added fields are distinguishable from changed expected values.
* Corrected expectations do not conceal unrelated regressions.

Determine whether the reported zero mismatches against corrected expectations represents functional correspondence or merely agreement with revised fixtures.

Do not presume that post-execution expectation corrections are invalid. Investigate the justification for each correction.

12. MANUS-08 — Harness sensitivity

Construct independent mutations of the investigative instruments.

Include mutations that:

* Always report historical agreement.
* Ignore external pins.
* Ignore missing evidence.
* Suppress circular dependencies.
* Count shared paths as independent.
* Discard admissible reconstruction states.
* Suppress unresolved classifications.
* Skip execution while reporting success.
* Replace expected results with observed results.
* Omit required comparison fields.

Record whether each mutation is detected.

Preserve non-mutated controls.

Report mutation coverage by defect class, not merely an aggregate score.

Perform all mutations in isolated temporary environments. Do not modify the frozen repository.

13. MANUS-09 — Acquisition-route resilience

Investigate the minimum acquisition requirements for each operation.

Compare, where available:

* Full clone.
* Shallow clone with full commit identifier.
* Raw-file acquisition.
* Archive-only acquisition.
* Source-only inspection.
* Partial acquisition with missing dependencies.
* Execution without network access.

For each route, record:

* Evidence accessible.
* Evidence acquired.
* Evidence discovered.
* Historical continuity assessable.
* Anchors independently assessable.
* Investigative operations executable.
* Operations unavailable.
* Recovery effort.

Do not attribute Grok’s original failure to a particular cause without Grok’s original evidence.

Reproducing a candidate failure mechanism does not establish historical causation.

14. MANUS-10 — Contract correspondence

Inspect C-01 through C-16 at the frozen target.

Determine which anchor and resilience conclusions depend on open contracts.

Investigate particularly:

* Exit-code semantics.
* NOT_EXECUTED handling.
* Evidence sufficiency.
* Timebase compatibility.
* Identity correspondence.
* Dependence on subject-defined classifications.

Do not silently settle open contracts through implementation behavior or reviewer-generated expectations.

Register unresolved contract questions separately from confirmed implementation defects.

15. MANUS-11 — Historical return and closure

Perform a complete reconstruction cycle:

1. Establish historical reference.
2. Establish independent anchors.
3. Record initial operating conditions.
4. Remove selected historical access in an isolated environment.
5. Reconstruct using available anchors.
6. Preserve the complete admissible reconstruction region.
7. Restore historical access.
8. Compare reconstructed and historical states.
9. Measure and classify closure discrepancies.
10. Investigate the source of each discrepancy.

Do not overwrite reconstructed results after historical access is restored.

Preserve both paths.

Historical agreement does not independently establish functional correctness.

Historical disagreement does not independently establish that the reconstruction is incorrect.

16. MANUS-12 — Runtime compatibility and failure handling

Inspect the declared Python compatibility range.

Where available, execute under Python 3.8 and the current available Python version.

Investigate:

* Missing dependencies.
* Malformed JSON.
* Missing required fields.
* Empty inputs.
* Invalid references.
* Interrupted execution.
* Subprocess failures.
* Nonzero exit codes.
* Partial results.
* Unexpected exceptions.

Register untested runtime environments explicitly.

Distinguish controlled failure from unhandled failure and false success.

17. Evidence requirements

Every finding must include:

* Persistent finding identifier.
* Frozen commit SHA.
* File and function.
* Source location.
* Applicable contract.
* Reproduction procedure.
* Independently established expected result.
* Actual observed result.
* Raw output reference.
* Operating conditions.
* Assumptions.
* Detection limitations.
* Proposed next investigation.

Maintain separate classification fields:

Evidence basis: OBSERVED, DERIVED, ESTIMATED, PROPOSED.

Measurement validity: VALID, CONDITIONAL, INVALID, NOT_ASSESSED.

Outcome: DETECTED, NOT_DETECTED (scoped), BELOW_DETECTION_FLOOR, UNRESOLVED, UNKNOWN, NOT_TESTED.

UNKNOWN requires an expiry or re-investigation condition.

Source inspection must not be represented as runtime reproduction.

18. Required deliverables

Proposed destination:

experimental/instrument-dispatch/review/reviewer-manus/resilience-02/

Provide:

REPORT.md
PROVENANCE.md
COVERAGE_REGISTER.json
FINDINGS_REGISTER.json
ANCHOR_ASSESSMENT.json
DEPENDENCY_ASSESSMENT.json
ACQUISITION_REGISTER.json
HISTORICAL_CLOSURE.json
EXPECTATIONS_ORIGINAL.json
EXPECTATIONS_CORRECTIONS.json
SHA256SUMS
probes/
fixtures/
raw/

Preserve original expectations even when subsequent investigation establishes errors.

All new executable probes should use Python standard-library dependencies only, with no network calls during synthetic tests.

Keep repository acquisition separate from isolated execution.

19. Restrictions

* HOLD MERGE.
* Do not modify the original implementation.
* Do not modify existing reviewer records.
* Do not rewrite historical evidence.
* Do not settle open contracts.
* Do not alter frozen baselines.
* Do not manufacture execution evidence.
* Do not claim independence that has not been established.
* Do not generalize software findings to other substrates.
* Do not repair a discovered defect within the same investigative record.

Proposed corrections may be documented separately.

If repository posting is available, place the completed package in a separately identified review commit or branch. Record the full commit SHA and exact changed-file register. Do not merge.

If posting is unavailable, return the complete review package.

20. Final attestation

State explicitly:

1. What was acquired?
2. What was independently inspected?
3. What was independently executed?
4. What was independently derived?
5. What remained inaccessible?
6. What was exposed before independent expectations were established?
7. Which reported findings were reproduced?
8. Which findings were contradicted?
9. Which investigative instruments failed?
10. Which assumptions remain unresolved?
11. Which operations survived loss of historical access?
12. Which reconstructions remained underdetermined?
13. What discrepancies appeared upon historical return?
14. What remains necessary before closure?

No aggregate pass designation is required.

The purpose is to establish the demonstrated operating conditions, limitations, historical correspondence and resilience of the investigative instruments.

END OF WORK ORDER