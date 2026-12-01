# MANUS-05 — Reconstruction completeness, Phase 1

**HOLD MERGE.** Frozen target `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`; starting revision `79e775c7d171fa5bf74a34ca64b1299109537074`. This is a bounded instrument investigation, not Phase2 reconciliation and not an aggregate pass.

## Scope and demonstrated result

Both functions in `experimental/anchor-provenance/reconstruct.py` were statically inspected and executed from immutable per-case copies. An independently written recursive enumerator traversed **all declared variables**, with exact scalar predicates and finite domains. Its complete expectations were recorded before any subject import. Twenty systems cover all ten Section 9 categories plus ten discriminating controls/extensions. All native processes exited 0; this is execution evidence, not a correctness designation. 38 synthetic closure calls were preserved.

The principal result is a distinction between **full-state cardinality** and **constrained-projection cardinality**. The source defines a state over declared variables (lines 7–9) and promises all admissible states (line 12), but enumerates only variables named in constraints (lines 26, 32–33). A single constrained projection is labeled `UNIQUE` even when unresolved variables have multiple admissible values. The unresolved names are retained: this is not evidence that all uncertainty was silently deleted. Expanding the projections with the original input domains recovers the complete region in every tested fixture, but that requires information the result does not contain.

## Frozen expectations and independence limits

Expectations were frozen at `2026-12-01T14:23:48.198809+00:00`. `EXPECTATIONS_ORIGINAL.json` SHA-256 is `42638c2db805673ea9d5b246492a8bc737d27acf6c254fb7494e2d7079b89c51`. The first native run began after this freeze. The runner checked the original, fixture and reference hashes before execution; each worker rechecked the original and fixture hashes before its subject import. No expectation correction was required, and the original record was not overwritten.

This was **not fully blind or statistically independent**. The full user work order already exposed comparison counts, correction IDs and the zero corrected-mismatch statement. Source `reconstruct.py` lines 3–20 and 24–50 exposed declared expectations and actual logic. `anchor_register.json` lines 2–3 and the six anchor blocks (6–35, 38–64, 67–99, 102–131, 134–158, 161–189) exposed author claims and embedded outcomes. Permitted contract source `contracts/register.json` lines 5, 27–38, 69–71, 101–103 and 133–135 includes expected-per-reading fields, observations and errata. These incidental source exposures are recorded, not used as independent runtime evidence. No reviewer report, reviewer raw log, official `ar_expected` fixture/correction, or another investigator output was read. No Phase2 was performed.

## Cases and complete regions

`ASSESSMENT.json`, frozen expectations and own raw results retain every complete reference region, every untouched native result and the separately expanded native region. The table counts full reference states versus native projected entries, not a pass score.

| Case | Required category / discriminating extension | Full reference states | Native determination | Native projected entries |
|---|---|---:|---|---:|
| M05-C01 | Unique solution | 1 | UNIQUE | 1 |
| M05-C02 | Multiple admissible solutions | 2 | UNDERDETERMINED | 2 |
| M05-C03 | No admissible solution | 0 | INCONSISTENT | 0 |
| M05-C04 | Unconstrained variables | 4 | UNCONSTRAINED | None |
| M05-C05 | Partially constrained variables | 3 | UNIQUE | 1 |
| M05-C06 | Redundant anchors | 1 | UNIQUE | 1 |
| M05-C07 | Contradictory anchors | 0 | INCONSISTENT | 0 |
| M05-C08 | Shared assumptions | 5 | UNDERDETERMINED | 5 |
| M05-C09 | Incomplete search domains | 1 | UNIQUE | 1 |
| M05-C10 | Solutions outside declared enumeration bounds | 0 | INCONSISTENT | 0 |
| M05-C11 | Expanded-domain control for C09 | 2 | UNDERDETERMINED | 2 |
| M05-C12 | Expanded-domain control for C10 | 1 | UNIQUE | 1 |
| M05-C13 | Empty unconstrained domain with no anchors | 0 | UNCONSTRAINED | None |
| M05-C14 | Empty unresolved domain with active anchor | 0 | UNIQUE | 1 |
| M05-C15 | Zero-read tautological anchor | 2 | UNIQUE | 1 |
| M05-C16 | Zero-read contradictory anchor | 0 | INCONSISTENT | 0 |
| M05-C17 | Domain duplicate representation | 1 | UNDERDETERMINED | 2 |
| M05-C18 | All-admissible-region retention | 100 | UNDERDETERMINED | 100 |
| M05-C19 | Redundancy with partial constraint | 3 | UNIQUE | 1 |
| M05-C20 | Shared assumption asserted control | 1 | UNIQUE | 1 |

The ten requested categories are C01–C10. In C08 a single unestablished premise `p` is shared by two implications: `p=False` leaves four states, `p=True` leaves one, giving five states. C20 explicitly asserts `p=True` and narrows to one state; two conditional anchors do not independently establish that premise. C06/C19 demonstrate that redundant anchors do not add information. C07 and C16 remain inconsistent rather than unconstrained. C02 retains both admissible roots, and C18 retains all 100 full states, not a representative.

## Findings: behavior, defects, contracts and limits

**MANUS-05-F01 — Full-state underdetermination becomes `UNIQUE` (detected).** In C05 and redundant C19, `x=1` with `y∈{10,20,30}` gives three full states. Native output is `admissible=[{x:1}]`, `UNIQUE`, `unresolved_region=[y]`. C15's tautology over `x∈{0,1}` gives two full states but native output `[{}]`, `UNIQUE`. This is a confirmed mismatch under the explicit full-state contract; it is a correctly counted single projection under a weaker, separately stated reading. The output needs scope qualification or a clarified contract before full-state uniqueness may be inferred.

**MANUS-05-F02 — Empty domains produce zero full states but `UNCONSTRAINED`/`UNIQUE` (conditional detected).** C13 (`x=[]`, no anchors) returns `None`, `UNCONSTRAINED`; C14 (`x∈{0,1}, y=[]`, `x=1`) returns `[{x:1}]`, `UNIQUE`. The mathematical region is empty in both. Validity is conditional on accepting empty finite domains; a nonempty-domain precondition was not found in this source and must not be silently assumed. The separately expanded regions are correctly empty.

**MANUS-05-F03 — Closure acceptance is projected, not full-state membership (detected).** C05 history `{x:1,y:999}` is outside the declared `y` domain but returns `CLOSURE_CONSISTENT`. C15 history `{x:7}` is outside its declared domain but also returns consistent, because every history projects to `{}`. C14 likewise accepts a history even though no full state exists. Source lines 44–47 compare only constrained coordinates. This is a confirmed mismatch under the declared full-state membership contract; projected consistency is a weaker reading. Both input histories and reconstruction results remained unchanged. Discrepancy lists against every admissible projection were retained when a constrained coordinate failed.

**MANUS-05-F04 — Duplicate domain representation inflates cardinality (unresolved contract).** C17 `x=[1,1]`, `x=1` returns two identical entries and `UNDERDETERMINED`. Under mathematical set semantics there is one distinct state. This is conditional on whether the caller must supply duplicate-free domains; it is not evidence of a missing solution. The input contract remains open.

**MANUS-05-F05 — Finite bounds qualify labels (scoped behavior, not an unrestricted defect).** C09 `x²=1` in `{0,1,2}` returns `UNIQUE`, while the unrestricted integer region contains both ±1. Expanded C11 restores both. C10 `x=3` in `[-2,2]` returns `INCONSISTENT`; expanded C12 restores `x=3`. Source line 7 explicitly declares finite domains, and the instrument does not expressly claim unrestricted impossibility. Natural finite search exhaustion was observed; interrupted searches were not tested. A detached label without retained domain bounds is insufficient for unrestricted claims.

**MANUS-05-F06 — Region preservation is conditional on retaining domains (scoped behavior).** Each tested complete region matched a separately documented projection-plus-original-domain expansion. This is not literal complete-list output in partial/no-anchor cases and does not validate native cardinality or closure labels. `UNCONSTRAINED` with `None` can be understood symbolically only with external domains. No omitted admissible region was detected under the stated honest-metadata/pure-predicate assumptions.

Every finding's command, source lines, contract, independent expected result, actual result, raw references, conditions, assumptions, detection limits and next investigation are in `FINDINGS_REGISTER.json`. Evidence basis, measurement validity and outcome fields remain separate.

## Runtime, measured coverage and limits

Python `3.12.3` on `Linux-6.18.38+-aarch64-with-glibc2.39`; standard-library-only probes. Native workers configure socket/audit-hook network denial and make no network calls. Each case uses a unique copy under this investigation's scratch tree, `PYTHONDONTWRITEBYTECODE=1`, `sys.dont_write_bytecode=True`, a 10-second CPU limit, 512-MiB address-space limit and 15-second subprocess timeout. No subject repair, dependency installation, baseline modification or publication occurred.

`COVERAGE_REGISTER.json` provides persistent function and branch IDs, source lines, line counts, actual arcs, predicate outcomes, condition snapshots and references to opcode traces. Both source-defined functions and all non-definition body lines were observed. Same-line ternary outcomes were measured from actual admissible counts/selected labels rather than inferred from line execution. The registered branch outcomes are bounded evidence, not exhaustive semantic coverage.

Explicit **NOT_TESTED** regions include zero iterations from an empty constrained domain; malformed/missing references; generator constraint inputs; inaccurate reads metadata; stateful/nondeterministic/raising predicates; interrupted/resource-exhausted searches; continuous/infinite domains; malformed histories and missing-versus-None identity; Python 3.8; and an actual historical removal/restoration cycle. No operation is treated as Python 3.8-compatible because Python 3.12 ran it. No synthetic closure discrepancy establishes historical causation or actual historical disagreement.

## Provenance and final attestation

The supplied offline full repository and source view were acquired by the parent; this investigator performed no network acquisition. Local Git metadata independently confirms frozen HEAD `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`, parent `d7009efa285d16213b697de2a996ce2ed1de05ad`, non-shallow history and 157 available commits. The source-view `reconstruct.py` hash matches the frozen Git blob: `95841844009445800c5e59e5d3b48c6a5596d2e75b2f1d4f972faa00e973494d`. The supplied two-commit/32-added/one-modified observation corresponds to the frozen target's **parent**; the target itself is three commits beyond the starting SHA with 38 added, one modified, no deleted files. Modified review-order metadata records two additions/no deletions; this is not an audit of reviewer-byte preservation.

Independently inspected: complete supplied work order/independence/frozen metadata, reconstruction source and relevant contract/anchor source. Independently executed: the 20 systems and synthetic closures in source-only copies with no Git-history dependency. Independently derived: all finite regions, unrestricted integer roots/out-of-bound solution, and shared-premise truth-table regions. Python 3.8 remained unavailable; reviewer reports/logs/official expectations remained deliberately withheld. Reported reviewer findings were neither reproduced nor contradicted because they were not read. Instrument failures are scoped to full-state determination/closure and conditional empty/duplicate-domain behavior. Actual historical loss/return and Phase2 remain not tested.

Full-state underdetermination remains in C02, C04, C05, C08, C11, C15, C18 and C19, and in C09's unrestricted integer interpretation. Needed before closure: resolve full/projection and domain input contracts, assess downstream retention/interpretation of domains, execute missing runtime regions where relevant, and perform separately authorized Phase2 after preserving Phase1. **No aggregate pass and no merge recommendation.**

## Reproduction and artifacts

Run from this directory: `PYTHONDONTWRITEBYTECODE=1 python3 probes/run_cases.py` (all cases), or append case IDs, e.g. `M05-C05 M05-C15`. Reruns create new unique raw/scratch directories and do not replace the original evidence. Do not rerun `freeze_expectations.py` over original records; exclusive creation intentionally fails.

- `EXPECTATIONS_ORIGINAL.json`, `EXPECTATIONS_FREEZE.json`, `EXPECTATIONS_CORRECTIONS.json`: preserved pre-run oracle, hash/timestamp, empty correction register.
- `probes/reference.py`: independent full-domain recursive enumerator; `probes/native_worker.py`: native isolated execution/tracing; `probes/run_cases.py`: bounded execution/comparison.
- `fixtures/cases.json`: all exact independently solvable systems.
- `raw/runner.stdout`, `raw/runner.stderr`, `raw/runner.exit`: runner record. Per-case native command/environment/exits are in `exit.json`, stdout in `stdout.json`, stderr in `stderr.txt`, and separate comparison in `comparison.json` under `/home/ubuntu/method-layer-resilience-02/phase1/MANUS-05/raw/20261201T142546-befe363dd4fe`.
- `ASSESSMENT.json`, `FINDINGS_REGISTER.json`, `COVERAGE_REGISTER.json`, `PROVENANCE.json`: structured audit and limits; `SHA256SUMS`: package integrity manifest.
