# MANUS-04 — Mathematical anchor validity, Phase 1

**Status: HOLD MERGE.** Frozen target: `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`. Starting revision: `79e775c7d171fa5bf74a34ca64b1299109537074`. Scope: all of supplied work-order section 8, CA-01 through CA-06 and `experimental/anchor-provenance/anchors.py`. No Phase 2, publication, commit, implementation repair or baseline modification was performed.

## Bounded result

The independent mixed-radix reference enumerator and the subject's finite enumerator produced the same admitted world sets for all six declared domains. The 19 declared fixture classifications and six must-accept controls corresponded to independently frozen truth-table results; returned countermodels were independently validated. This is **conditional finite-model validity**, not demonstrated factual premises, PR50 correspondence, or an aggregate pass.

The native CLI exited `0` and printed `anchors: 6   not derived: 0`. That exit means its own fixture checks matched. It did not detect the following investigation results:

- **MANUS-04-F01 — confirmed instrument defect:** CA-04's supposed invalidation changes the conclusion to the opposite proposition. Its original forbidden inference remains UNSOUND under the changed axioms; the control does not invalidate the stated anchor.
- **MANUS-04-F02 — confirmed documentation scope defect:** CA-03's register overstates what is lost under its bounded ±1 clock-offset model. `(v,a)=(3,0)` remains excluded even though `(2,1)` becomes admitted. Bounded uncertainty leaves a temporal constraint.

The remaining register entries distinguish conditional premises and open contracts, an overly strong identity-control restriction, scoped finite-engine behavior, and failures of the investigator's own initial coverage instrumentation. They are not grouped as confirmed implementation defects.

The package records **61 unique semantic cases**: 60 harness case IDs plus one native CLI case. Repetitions during tracing correction are not additional cases. The **196 Cartesian singleton worlds are subcase evidence**, not 196 independent trials. Exactly 67 worlds were admitted across the six base models.

## Independence, freeze and exposure

Independent expectations were created and frozen before any implementation import or execution. The exact freeze timestamp is **`2026-12-01T14:23:37.178258+00:00`**; authoritative creation and freeze timestamps are retained in the JSON records. SHA-256 of the unchanged original expectation file:

`a119304a7c351b0696f150025343f5ae92cd56be51304de685592665d7cb18ef`

The reference uses a separately written mixed-radix Cartesian enumerator, explicit forbidden combinations and Boolean truth tables. Expected statuses, admitted world sets, all fixture countermodels, controls, boundaries and conditional alternative-premise results were recorded before subject execution. No observed output was copied into an expectation. `EXPECTATIONS_CORRECTIONS.json` is empty; neither expectation original nor its freeze was overwritten.

This was **not blind or statistically independent**. The complete supplied work order exposed comparison counts, correction IDs and the zero corrected-mismatch claim. Allowed source exposed all anchor fixture classifications and derivation/grounding claims. The allowed contract register additionally contained incidental prior reviewer settlement/errata text. Those claims were not used as behavioral or factual authority. No withheld reviewer report, standalone conclusion artifact, raw log, official `ar_expected` fixture/correction, or another investigator output was opened.

Exact source exposure locations:

| Allowed source | Exposure |
|---|---|
| `experimental/anchor-provenance/anchors.py` | Lines 10–19, 48–126 and 132–165: classifications, controls, invalidation expectations and status construction |
| `experimental/anchor-provenance/anchor_register.json` | Lines 2–3, 24–35, 54–64, 88–99, 121–131, 148–158 and 179–189: declared grounding, limitations and derivation-status claims |
| `experimental/instrument-dispatch/contracts/register.json` | Lines 5, 8–39, 57–71, 89–103, 121–135, 138–150 and 198–210: applicable contracts; embedded settlement/errata claims specifically at 35–38, 70, 102 and 134 |
| Supplied `WORK_ORDER.md` / `INDEPENDENCE_PLAN.md` | Entire documents: user-provided scope and prior-exposure context |
| Supplied `FROZEN_TARGET.json` | Entire metadata document in overlapping truncated reads; final lines 1627–1700 completed just after freeze, before implementation execution. The original broad exposure index is not an exact pre-freeze chronology claim. |
| `experimental/instrument-dispatch/WORK_ORDER.md` | Lines 1–165: original PR50 requirements. This is not a six-anchor resilience work-order section. |

The shared model family, tools, source and execution environment do not establish statistical or evidentiary independence.

## Finite domains and relationship checks

| Anchor | Declared Cartesian domain | Admitted worlds | Known answer / control | Finite conclusion |
|---|---|---:|---|---|
| CA-01 | Five Booleans: performed, sensitive, negative, present, sep_absence; 32 worlds | 17 | Unperformed with present target is admitted; unperformed with absent target also admitted | No-run⇒absent UNSOUND; negative with unknown sensitivity⇒absent UNSOUND; perfect-sensitive negative⇒absent SOUND; truthful separate absence⇒absent SOUND |
| CA-02 | Three Booleans: same_label, same_origin, established_shared; 8 worlds | 6 | Same label/different origin is admitted; same label/same origin is also admitted | Same-label⇒same-origin UNSOUND; different-label⇒different-origin UNSOUND; truthful shared-origin⇒same-origin SOUND |
| CA-03 | v,a ∈ {0,1,2,3}, offset=0; 16 worlds | 10 | (2,1) excluded; (1,1) and (0,3) admitted; some strictly earlier verification admitted | The assumed exact-time inequality excludes future times, including the stated fixture |
| CA-04 | Three Booleans: up_measured, up_record, down_failed; 8 worlds | 6 | Failure with measured upstream is admitted; failure with no upstream measurement is also admitted | Failure⇒not-measured UNSOUND; failure+truthful upstream record⇒measured SOUND |
| CA-05 | out ∈ {bad, expected, other, none}; 4 worlds | 4 | `none` and `other` are countermodels; `expected` remains admitted | Not-bad⇒expected UNSOUND; expected⇒expected SOUND |
| CA-06 | Seven Booleans: declared, exists, retrieved, scope_match, applicable, criteria_met, sufficient; 128 worlds | 24 | Declaration with no evidence is admitted; declaration with sufficient evidence also admitted | Declaration⇒exists/sufficient UNSOUND; retrieved⇒exists SOUND; retrieved⇒applicable UNSOUND; retrieved+scope+criteria⇒sufficient SOUND under the complete definitions |

Every sound fixture's nonempty premise region and every countermodel are retained in `EXPECTATIONS_ORIGINAL.json` and `raw/probe_results.json`. The entire admitted world sets were compared, not only a few known answers. Every Cartesian world was also used as a singleton premise for both consistency and true⇒false rule evaluation. Thus excluded as well as admitted worlds were investigated. These checks establish bounded correspondence for the given vocabulary and predicates, not universal solver correctness for every possible input.

### CA-01 — Measurement correspondence

**Premises and domain.** No negative result without execution; a performed, sensitive run never misses a present target; separately established absence evidence is truthful. The model is Boolean and encodes sensitivity as a zero-false-negative guarantee, not a measured detection rate.

**Derivation and controls.** `performed=False, negative=False, present=True, sensitive=False, sep_absence=False` is a concrete countermodel to no-run⇒absence. A world with no run and no target is also admitted, so the anchor does not infer presence. A performed, sensitive, negative run together with presence would violate the non-missing axiom; absence follows conditionally by contradiction.

**Boundary/invalidation.** Adding a closed-world axiom no-run⇒absence removes the countermodels by assumption. It does not independently justify that axiom. Removing the perfect-sensitivity axiom admits performed+sensitive+negative+present. Removing truthful separate-absence admits sep_absence+present. Both independent conditional probes observed ADMITTED.

**Limits and PR50 dependence.** Target intensity, stochastic false negatives, undeclared detection floors and forged evidence are outside the base vocabulary. C-03/C-04 and real measurement semantics remain unresolved. No PR50 absence classification was exercised. See F03.

### CA-02 — Identity correspondence

**Premises and domain.** Label equality and origin equality are unlinked Booleans unless additional identity constraints are declared; established_shared⇒same_origin is assumed truthful. Reuse and aliasing are possible in the base domain.

**Derivation and controls.** `same_label=True, same_origin=False, established_shared=False` is an admissible countermodel. Unequal labels with the same origin are also admissible. Same labels with the same origin remain an accepting control.

**Boundary/invalidation.** One-way `same_label⇒same_origin` is sufficient to make the equal-label rule SOUND while preserving aliases. The source instead uses `same_label==same_origin`, which also excludes unequal labels for one origin. The independent probe observed aliasing admitted under the one-way condition and excluded under the source biconditional. This is a stronger sufficient condition, not a logical failure of that control. See F04.

**Limits and PR50 dependence.** No actual registry, provenance record, content hash or collision was investigated. C-05 and the relevant direction of identity mapping are unresolved.

### CA-03 — Temporal consistency

**Premises and domain.** Exact comparable ticks on one timebase; a verification claimed already complete is assumed to satisfy `v+offset≤a`. With offset zero, the admitted values for each a are v=0…a.

**Derivation and controls.** `(2,1)` violates the input inequality; `(1,1)` is exact-instant equality; `(0,3)` is earlier. The model checks consistency with an ordering requirement it assumes. It does not independently establish the causal premise, timestamp honesty, actual timebase comparability or verification validity.

**Boundary/invalidation.** With offset in {-1,0,1}, existential compatibility is `v-a≤1`. The source fixture `(2,1)` becomes admitted using offset -1, but `(3,0)` remains excluded. Thus the register's statement that the ±1 example means nothing is reconstructable is too broad for its declared bounded model. See F02.

Equal observed date intervals also do not determine exact-instant order: interval [0,1] permits v=.75,a=.25 and v=.25,a=.75. The interval control independently establishes ambiguity; it does **not** exercise subject date parsing, which is absent from this anchor model.

**Limits and PR50 dependence.** The domain excludes future times by the axiom being checked. Physical clock evidence and C-08 remain open; arbitrary or unbounded offsets differ from ±1. See F07.

### CA-04 — Result preservation

**Premises and domain.** A retrieved upstream record truthfully entails that measurement occurred. Base downstream failure and upstream measurement are otherwise unlinked Booleans; record loss is possible in the vocabulary.

**Derivation and controls.** `down_failed=True, up_measured=True, up_record=False` is a countermodel to failure⇒never-measured. Failure with no measurement remains admitted, so the base anchor does not claim a measurement necessarily occurred. Failure with a truthful upstream record entails measurement.

**Invalidation defect.** The source adds failure⇒measured, then tests failure⇒measured as SOUND. It does not retest its original forbidden inference, failure⇒not-measured. The independent original-rule probe observed UNSOUND with the countermodel above and a nonempty failure premise. The condition therefore reinforces the anchor rather than invalidating it. A separately constructed assumption failure⇒not-measured made the original forbidden inference SOUND, with a nonempty failure premise, as a discriminating control. That alternative is conditional, not an endorsed pipeline contract. See F01.

**Limits and PR50 dependence.** No actual pipeline execution, upstream record authenticity or loss mechanism was measured. C-03 and CA-06 premise support remain unresolved.

### CA-05 — Corrective correspondence

**Premises and domain.** bad and expected are distinct; at least one admissible alternative outside those two categories exists.

**Derivation and controls.** `out=none` and `out=other` satisfy not-bad but not-expected. `out=expected` remains an accepting control. When admissible output is restricted exactly to {bad,expected}, the non-bad region is {expected}, making the rule SOUND.

**Boundary/limits.** Merely saying expected⇒expected is a logical identity does not establish that the expected category is correct. The model tests neither a comparator nor a real correction. Empty admissible spaces additionally make universal implication vacuous; the generic solver correctly reports SOUND and consistency false in such controls.

**PR50 dependence.** Actual output categorization, NOT_EXECUTED handling, independent correction specifications and C-02 are not settled by this model.

### CA-06 — Evidence correspondence

**Premises and domain.** retrieved is interpreted as genuinely retrieved and verified; retrieved⇒exists. Applicability is defined completely as exists∧scope_match, and sufficiency completely as applicable∧criteria_met. Declaration itself does not constrain evidence truth.

**Derivation and controls.** A declaration with no evidence is an admitted countermodel. Retrieval with no scope match is also admitted, demonstrating that existence does not establish applicability or sufficiency. Substitution into the complete Boolean definitions establishes the retrieved+scope+criteria sufficient rule. A declaration with actually sufficient evidence remains admitted.

**Boundary/invalidation.** Audited declarations, declared⇒retrieved, make declared⇒exists SOUND. They leave declared⇒applicable and declared⇒sufficient UNSOUND, both observed by independent probes. This invalidates the existence component only, not the full relationship.

The word “needs” in source axiom names must not silently establish that criteria are complete sufficient conditions. In a separately frozen necessary-only interpretation, retrieved+scope+criteria⇒sufficient was UNSOUND. This is a conditional contract alternative, not a settled reading or confirmed implementation defect. See F05.

**Limits and PR50 dependence.** No bytes or hashes, custody/authentication, scope judgment or actual sufficiency criterion are computed by `anchors.py`. The truth of the retrieved predicate and completeness of the criteria remain premises. C-12 stays OPEN.

## Probe execution, coverage and measurement failures

Execution used a retained uniquely named copy under this investigator's `fixtures/` directory. `anchors.py` in that copy is byte-identical to the allowed source and frozen Git object. Its SHA-256 remained:

`1377dbb46049d8ead2cf949be1a4427492002230857d3b70dcd76f58b15216d1`

The main probe and native wrapper used Python 3.12.3, standard-library modules only, `PYTHONDONTWRITEBYTECODE=1` and `sys.dont_write_bytecode=True`, a 60-second CPU limit and a 1-GiB address-space limit. Python audit hooks denied socket/http/urllib network events. No network calls were made; no OS-wide network-namespace isolation is claimed. No dependency installation or subject repair occurred.

Commands, exact stdout/stderr, exits, timings and operating conditions are retained in `raw/`. Native execution uses `runpy` with `__main__` inside the no-network wrapper; native stdout and SystemExit are preserved, not substituted by a fabricated status. The main harness records quiet-mode behavior and three isolated in-memory failure injections: contradictory fixture expectation, impossible accepting control and ineffective CA-05 invalidation. Each made `run()` return 1; each changed object was restored and no subject bytes were changed. These injections exercise reporting sensitivity, not naturally occurring runtime errors.

**Final coverage inventory:** 77 distinct code objects, including separate same-line lambdas, and 43 static conditional/loop opcode branch IDs. IDs retain frozen source function/qualname, first source line, source body column and bytecode offset. `COVERAGE_REGISTER.json` includes real jump transitions and counts, classified separately as unmodified baseline, changed-premise extension, synthetic failure and native CLI.

The investigator's own initial tracing failed:

1. **Attempt 1:** line/call events appeared but no opcode events. A no-subject diagnostic produced plain `{call:2,line:3,return:2}` versus primed `{call:2,line:3,opcode:6,return:2}`. Priming the current frame's opcode flag before `sys.settrace` corrected this Python 3.12 instrumentation issue.
2. **Attempt 2:** qualname/first-line identities merged different lambdas written on the same source line. The catalog was incomplete. Source-column identity corrected this bookkeeping issue.

Both failed coverage attempts, their original executable bytes and behavioral logs are preserved under `raw/attempt1`, `raw/attempt2`, `probes/attempt1` and `probes/attempt2`. Only final column-distinct coverage evidence supports the function/branch inventory. The failed coverage measurement did not alter frozen expectations or erase the behavioral observations. F08 expressly assigns INVALID to the failed measurements, not to the final corrected observations.

**Explicit coverage limits:** loop `FOR_ITER` transitions whose next opcode is neither the literal disassembly target nor fallthrough remain `other`; they are not silently counted as covered taken edges. Cross-yield transitions are not measured. Source definition/RESUME lines without line events are not classified as proof that a called function was unexecuted. Native `__main__` exit-zero is observed; native exit-one remains NOT_TESTED even though synthetic library calls returned 1. Arbitrary malformed domains/predicates, interruption, natural unexpected exceptions and other Python runtimes remain NOT_TESTED. No line or branch count is presented as semantic correctness or a coverage percentage.

## Provenance and target verification

Read-only local Git independently confirmed frozen HEAD, parent `d7009efa285d16213b697de2a996ce2ed1de05ad`, non-shallow history and 157 available commits. No moving branch was used.

The work-order comparison is accurate for intermediate `d7009efa285d16213b697de2a996ce2ed1de05ad`: two commits since the start, 32 added files, one modified navigation file with two additions and no deletions. **The actual frozen target is later:** three commits, 38 added files and the same one modified navigation file with two additions and no deletions. This distinction is metadata, not reviewer-artifact interpretation. No reviewer blob was displayed or read. Allowed non-reviewer source files were compared to frozen Git bytes. Full historical preservation completeness is another investigator's assignment and was not asserted here.

## Final attestation and closure boundaries

1. **Acquired:** supplied allowed Phase1 source and supplied frozen full-clone Git metadata; the investigator did not perform a new network acquisition.
2. **Independently inspected:** complete governing work order, independence plan and target metadata; all `anchors.py`, declared anchor register, relevant contract register and original PR50 source work order.
3. **Independently executed:** the enumerator/rule/consistency APIs, all six anchors' declared fixtures, controls and source invalidations, 10 independent boundary/alternative-premise cases, solver empty/inconsistent controls, quiet run, synthetic failure reporting and native CLI, solely against the own isolated source copy.
4. **Independently derived:** admitted world sets, rule truth tables and countermodels, nonempty accepting controls, premise boundaries, CA-04 discriminating invalidation, bounded offset inequality, aliasing distinction and evidence necessary-versus-sufficient distinction.
5. **Inaccessible or untested:** Python 3.8 unavailable; real clock/detection/provenance/sufficiency evidence and PR50 runtime mapping not acquired or executed for this assignment. Reviewer materials and other investigators' outputs were intentionally withheld, not declared absent.
6. **Prior exposure:** work-order claims and allowed source-embedded expectations, grounding/status declarations and incidental contract settlement/errata text, as recorded above; no full-blindness claim.
7. **Reported findings reproduced:** NOT_ASSESSED. Reviewer findings were not read; native fixture agreement is not Phase2 reproduction of their conclusions.
8. **Reported findings contradicted:** NOT_ASSESSED. F01/F02 concern directly inspected source/control claims, not a comparison with withheld reviewer reports.
9. **Failed instruments:** CA-04's stated invalidation control is semantically ineffective for its original relationship; bounded CA-03 register scope is overstated. The finite solver did not show an enumeration/classification discrepancy in the tested domain. Own initial coverage instrumentation failed and is preserved.
10. **Unresolved assumptions:** perfect sensitivity, truthful absence/shared-origin/upstream/retrieval predicates, exact comparable clocks, label mapping, correctness of the expected-output category and complete evidence criteria, plus relevant open contracts.
11. **Historical-access loss:** finite operations executed from a source-only copy containing `anchors.py`, with no historical files or Git metadata in that copy and no subject historical reads. No filesystem-denial/removal experiment was performed; Git remained installed and the supplied full repository remained accessible elsewhere. This is source-only execution evidence, not a full historical-loss resilience test.
12. **Reconstruction underdetermination:** actual `reconstruct.py` reconstruction is NOT_TESTED/outside assignment. Anchor countermodels show logically multiple admissible states; they are not reported as an executed reconstruction cycle.
13. **Historical-return discrepancies:** NOT_TESTED/outside assignment; no historical return cycle took place and no closure discrepancy is invented.
14. **Before closure:** independently establish factual premises, settle or retain applicable contract alternatives, validate PR50 correspondence with frozen discriminating expectations, reassess invalidation/scoping defects through authorized separate work, and preserve Phase1 before any Phase2 reconciliation. HOLD MERGE remains.

## Artifact map and reproduction

All paths are inside `/home/ubuntu/method-layer-resilience-02/phase1/MANUS-04/`.

- `ASSESSMENT.json`: all six area-specific assessments, premises/domains/boundaries/known answers/controls/limits and all 61 case results.
- `EXPECTATIONS_ORIGINAL.json`, `EXPECTATIONS_FREEZE.json`, `EXPECTATIONS_CORRECTIONS.json`: immutable original expectations, timestamped digest and separately empty correction register.
- `FINDINGS_REGISTER.json`: eight persistent findings with all section-17 fields and separate classification axes.
- `COVERAGE_REGISTER.json`: final source-linked function and branch inventory, real trace edges, contexts and explicit untested regions.
- `PROVENANCE.json`: environment, acquisition, exact exposure records, metadata commands and independence limits.
- `probes/`: independent reference, audit harness, native wrapper, diagnostic and packaging code; preserved earlier harness versions.
- `fixtures/`: retained unique byte-identical subject copy.
- `raw/`: commands, stdout/stderr/exits, detailed world/predicate evidence, native traces, invalid earlier coverage attempts and postflight metadata.

JSON raw references of the form `raw/probe_results.json#CASE-ID` identify entries by their `id` within the `cases` array, not a claim of a JSON Pointer or HTML anchor.

To rerun, first preserve this package or make a **new unique copy inside this investigator directory**, update its own `raw/subject_copy_path.txt` to its own subject copy, then run `PYTHONDONTWRITEBYTECODE=1 python3 -B probes/audit_anchors.py` and `PYTHONDONTWRITEBYTECODE=1 python3 -B probes/native_runner.py <own-copy>/anchors.py`. Do not write into another investigator's directory. Do not rerun `independent_model.py` over an existing package: its exclusive creation intentionally refuses to overwrite expectations. Current raw artifacts must not be replaced in the preserved record.
