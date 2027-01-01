Revised Work Order — Research Instrument Dispatch and Revalidation

Assigned to: Claude
Provisional implementation home: JinnZ2/method-layer
Integration: study-aperture, Simulators and the canonical shared tool index
License: CC0
Runtime: Python standard library only; no runtime network dependencies.

1. Objective

Extend the existing research instrument ecosystem with event-triggered activation, interoperable outputs and condition-dependent assumption revalidation.

Claude’s preliminary inventory identifies strong operational overlap for six of the seven proposed instruments and partial overlap for assumption revalidation.

These findings establish candidate correspondence, not tested functional equivalence.

Do not rebuild existing instruments unnecessarily.

2. Functional correspondence testing

Test existing instruments against the seven previously proposed operational definitions:

* RI-01: Source lineage and independence.
* RI-02: Temporal integrity.
* RI-03: Boundary correspondence.
* RI-04: Semantic and operational preservation.
* RI-05: Assumption revalidation.
* RI-06: Evidence coverage and visibility.
* RI-07: Premise integrity.

Record each operation as:

* COVERED
* PARTIALLY_COVERED
* NOT_COVERED
* UNRESOLVED
* NOT_TESTED

Identify precise functional gaps before extending existing tools.

Preserve instrument identities, original implementations and provenance.

3. Work Package A — Event Dispatcher

Develop an independent routing layer that identifies applicable instruments from structured research events.

Requirements:

* Explicit, inspectable activation conditions.
* Support for multiple instruments per event.
* Independent invocation of each instrument.
* Versioned references to canonical implementations.
* Activation rationale and execution records.
* Detection of missed and unnecessary activations.
* Recursive activation prevention.
* Explicit reporting of applicable but unexecuted instruments.
* No automatic modification of research conclusions.

Provide both executable routing and AI-readable procedural instructions for models without execution capabilities.

A routing failure must not silently alter an instrument’s findings.

4. Work Package B — Shared Output Contract

Develop a common output envelope without replacing native instrument outputs.

Include:

* Instrument identifier and version.
* Activation event and rationale.
* Input references.
* Discrepancy or finding.
* Evidence provenance.
* Evidence basis.
* Measurement validity.
* Assessment outcome.
* Applicable operating boundaries.
* Unresolved conditions.
* Revalidation requirements.
* Native instrument output.

Inspect tools/sourced.py and existing record contracts before defining new fields.

Preserve distinctions between unknown, unmeasured, excluded, below detection floor and established absence.

Do not force different instruments into artificial methodological equivalence.

5. Work Package C — Assumption Revalidation

Extend the existing temporal and premise-traceability instruments to inspect inherited operating assumptions.

Include:

* Environmental conditions.
* Physical and industrial capacity.
* Transportation and substitution capacity.
* Economic purchasing authority.
* Geopolitical relationships.
* Legal and institutional access.
* Material availability and functional compatibility.

Each assumption record should preserve its original formulation, calibration interval, last verified conditions, supporting evidence, dependent calculations and condition-triggered expiry.

Keep monetary purchasing authority separate from physical procurement feasibility and verified functional completion.

Distinguish assumptions that remain applicable, assumptions requiring revalidation, assumptions invalidated by evidence and unresolved assumptions.

Do not invalidate an assumption merely because it is old. Do not retain it merely because it has historically been accepted.

6. Shared Index Integration

Confirm the canonical finder index and add versioned activation metadata and invocation instructions.

The index should allow Perplexity, Claude, ChatGPT and other systems to discover and apply relevant instruments without duplicating their implementations.

Do not represent discoverability as guaranteed automatic activation.

Evaluate whether the existing search CLI gap can be addressed through the same routing infrastructure.

7. Validation

Use isolated synthetic fixtures to test:

* Functional correspondence with the seven proposed instruments.
* Correct, missed and unnecessary activation.
* Multiple simultaneous triggers.
* Insufficient inputs.
* Changed conditions with still-valid assumptions.
* Changed conditions that invalidate assumptions.
* Shared output fidelity.
* Native output preservation.
* Routing failure isolation.
* Recursive activation prevention.

Record software execution success separately from methodological detection success.

8. Deliverables

Return:

1. Tested instrument correspondence matrix.
2. Confirmed repository and index architecture.
3. Dispatcher implementation.
4. Shared output contract.
5. Assumption revalidation extensions.
6. Updated index entries and invocation instructions.
7. Synthetic fixtures and test results.
8. Remaining gaps and blind spots.
9. File-by-file change manifest and commit references.

Submit changes for independent review before merging.

9. Boundaries

Keep this work independent of BAEA-003 PR #3.

Preserve frozen baselines and existing instrument implementations. Do not execute unrelated experiments or undertake the unrelated resilience repository review.

Repository placement in method-layer is provisional pending architectural inspection.

Claude’s inventory is the starting evidence for this revision. Its reported correspondences have not yet been independently tested.

The objective is complementary instrument operation, not consolidation for its own sake.

End of revised work order.