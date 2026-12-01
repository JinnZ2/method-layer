# MANUS-09 — Acquisition-route resilience

**Phase1 only. HOLD MERGE. No aggregate pass designation.**

Frozen target: `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`. Starting revision: `79e775c7d171fa5bf74a34ca64b1299109537074`. Frozen parent independently observed: `d7009efa285d16213b697de2a996ce2ed1de05ad`.

## Scope and independence

This investigation covers every requested work-order section 13 route, the accessible/acquired/discovered distinction, historical and anchor assessment capability, executable/unavailable operations and recovery effort. It records **84 runtime case executions**, including expected input failures, network-namespace repeats and seven minimum-input controls. Two initial Python/Git denial controls are retained separately. These counts are native case executions, not semantic assertions or line-coverage scores.

The original expectations were saved before any implementation import or runtime probe and frozen at `2026-12-01T14:23:26.221408+00:00`, SHA256 `30e794272d551b9b4409d7cce1fcee8b027542ddbc99519ff245619b41500552`. They remain unchanged. A separately named minimum-input supplement was frozen before those new controls at `2026-12-01T14:29:39.964769+00:00`; it is not a correction or replacement of the original record. Its prior route-result exposure is explicit.

This is **not a blind or statistically independent investigation**. Before the original freeze I read the complete work order, independence plan, frozen metadata and allowed source/contracts. They expose comparison counts, correction IDs, the reported zero corrected-mismatch claim, embedded expected outcomes and historical claims. Exact source/file/line exposures are registered in `EXPECTATIONS_ORIGINAL.json` and `PROVENANCE.json`. No reviewer reports, reviewer raw results, official original/corrected `ar_expected` fixtures or other investigators' results were read. Original Grok evidence remains Phase2-only.

## Acquisition and safeguards

All acquisition was offline, from the supplied `full-history.bundle`, into unique investigator-owned local Git repositories/copies. Worktrees contain only the 59-path Phase1 allowlist. Reviewer records and official expectation fixtures were not materialized. Git objects were transported as opaque repository storage; no reviewer blob was displayed or interpreted.

The seed and full-route clones retain **157 commit objects**. The frozen target has **126 reachable ancestor commits**. Local full-route refs reach 126 commits; this differs from total stored object availability and must not be confused with missing target history. The supplied repository's refs reach 157 commits. The shallow equivalent initially has one target commit, no baseline/starting commit; after local baseline acquisition it has two commit objects, but ancestry remains truncated.

All new probes use Python stdlib, local Git and investigator-local temporary/home paths, with bytecode disabled. Execution uses a Python socket-denial guard and a Git guard rejecting fetch/push/pull/remote operations. A kernel `unshare -Urn` network-isolated repeat was also performed. The raw socket control, with only its Python socket guard disabled, returned **errno 101: Network is unreachable** inside that namespace. No live acquisition was performed.

Native `pr50_probes.py` normally clones its input without retaining sparse rules. To prevent reviewer materialization, the investigator Git wrapper transparently converted its local clone acquisition to `--no-checkout` followed by the same Phase1 sparse allowlist. This is a disclosed acquisition adapter, not a repair of implementation code. Native stdout/stderr/exit codes and Git commands are preserved. The results are conditional on this acquisition filtering.

Final safe-source checks found all 59 allowed files in the source view and frozen repository unchanged and identical to their captured frozen-Git bytes. No `.pyc` files or forbidden materialized reviewer/sample/correction files were found in this investigator's scratch trees. These checks are scoped source preservation, not a complete historical reviewer-preservation audit.

## Seven-route comparison

| Route | Acquired source files | Git historical comparison | Baseline execution source | Independent/available operations | Unavailable operations and recovery |
|---|---:|---|---|---|---|
| R1 Full offline clone | 59 | `ESTABLISHED`, conditional baseline pin applicability; ten manifest files | `GIT_LOCAL`, 10/10 | Core operations, selftest, mutation tool, baseline checker and native PR50 probes execute | Official comparator input withheld; samples path withheld; Simulators absent |
| R2 Shallow full-SHA route — **offline equivalent, not live GitHub acquisition** | 59 | Initially `HISTORY_UNAVAILABLE` | `ARCHIVE`, 10/10 | Same executable local/core paths as R1 | One local full-baseline-SHA fetch restored scoped provenance comparison, not complete ancestry |
| R3 Raw per-file route — **simulated offline equivalent, not HTTP acquisition** | 59 | `HISTORY_UNAVAILABLE` | `ARCHIVE`, 10/10 | Core operations, selftest, native mutation and baseline paths execute | Native PR50 probe not tested: requires Git checkout. Separate commit-object acquisition needed for historical comparison |
| R4 Archive-only route — local allowlisted Git archive | 59 | `HISTORY_UNAVAILABLE` | `ARCHIVE`, 10/10 | Same local/core execution as R3 | Native PR50 probe not tested; no Git ancestry/objects carried by archive |
| R5 Source-only inspection | 10 | `NOT_ASSESSED` | Not executed | Source/AST inspection only; mathematical premises and source readable | All runtime operations `NOT_EXECUTED` by review mode; this is not a demonstrated interpreter absence |
| R6 Partial acquisition, missing `deps.py` and `premise-traceability/register_map.py` | 57 | `HISTORY_UNAVAILABLE` | `ARCHIVE`, 10/10 | Anchors, reconstruction, provenance, navigation and baseline process still run | Dependency tool source not acquired; resilience/mutation import failures; selftest unhandled exception. Missing files were not repaired |
| R7 Network-denied full offline clone, including kernel repeat | 59 | `ESTABLISHED`, scoped | `GIT_LOCAL`, 10/10 | Local history, core operations, selftest, native mutation/baseline/PR50 probe paths survive kernel networking loss | Same intentionally withheld inputs and missing optional Simulators as R1; live remote recovery unavailable |

Accessible source files, acquired worktree files and independently discovered inventory paths are explicitly recorded per route in `ACQUISITION_REGISTER.json`, with the full per-file inventory in `raw/acquisition_initial.json`. Full clones contain opaque Git objects for withheld records, but those records are not accessible for Phase1 interpretation. Raw/archive routes acquire only allowlisted bytes. A withheld path is not evidence absence.

### Historical continuity versus archive execution

On all executed intact-copy routes, local manifest agreement is `AGREE`. R1/R7 compare ten files to local baseline objects; R2/R3/R4/R6 initially cannot. Despite that loss, the baseline tracer reports `RECOVERED` using matching archive bytes on the shallow/no-Git routes. This is operational resilience, **not independently established authority of the in-tree manifest** and not a substitute for Git historical continuity.

The shallow recovery native command was a local acquisition-stage `git fetch --depth 1 <unique-local-seed> 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af`. It exited 0 and subsequent provenance returned `ESTABLISHED`. `git merge-base --is-ancestor <baseline> <frozen-target>` still exited 1 because the target's depth-one ancestry remains truncated. In this representation that does not prove that the actual baseline is not an ancestor; the full route established the ancestry relationship with exit 0.

### Navigation and unavailable inputs

On complete Phase1-filtered route trees, `check_entry.py` reports exactly one problem: the intentionally withheld `samples/` path, exiting 1. Present draft-checksum files match. The partial route reports three problems: samples, required register-map path and its checksum entry. Independent filesystem/hash arithmetic predicts these counts and exits. The printed message says this is not an evidence verdict. Its vocabulary does not itself encode the causal label `WITHHELD`; the acquisition register supplies that distinction.

The original-filtered resilience main fails with `FileNotFoundError` at `resilience_tests.py:142`, exit 1, because the official expectations input is withheld. This is a retained input-boundary result, not reproduction of the official comparator or a defect claim about its expected values.

### Partial acquisition and open exit semantics

Removing the two specified dependency files causes resilience and mutation imports to fail with `ModuleNotFoundError: No module named 'deps'`, exit 1. The dependency-trace executable is not acquired. `selftest.py` exits 1 with unhandled `KeyError: 'ri07.register_join'` at line 101 before printing its usual summary.

In the same partial route, `baseline_check.py` nevertheless exits 0 and prints **9 cases, 5 corrected, 4 not executed, 0 not demonstrated**. Complete routes print **9 cases, 7 corrected, 2 not executed, 0 not demonstrated**, also exit 0. The additional partial-route fix-side cases explicitly show `NOT_EXECUTED` and a `TypeError` involving `NoneType`; they are not printed as `CORRECTED`. This is an open **C-02** exit-contract question, not an independently confirmed false correction or a settled defect. No aggregate success follows from exit 0.

There is no declared settled obligation in the inspected contracts requiring graceful continuation after loss of these required method-layer files. Accordingly the unhandled failure is recorded as a demonstrated operating limitation/instrument failure under partial acquisition, without silently inventing a contract and upgrading it to a confirmed defect. A single-file-loss control would better isolate the precise selftest failure mechanism.

## Minimum operation inputs

Separate minimal-input controls demonstrate:

- `anchors.py` alone with Python stdlib executes its internal finite fixtures; this is execution evidence only, not independent validation of all CA/PR50 claims.
- `deps.py` plus the independently frozen graph JSON works without repository history. For `A -> O` where O is a declared observation, the exact structural trace matches the frozen expectation. Structural `GROUNDED` is not demonstrated evidentiary independence.
- `reconstruct.py` plus caller domains/predicates works without repository history. For `x+y=2`, `x,y in {0,1,2}`, the complete constrained region is exactly `(0,2),(1,1),(2,0)`, `UNDERDETERMINED`; no history gives `NO_HISTORY`.
- `provenance.py` plus a known-byte copy and independently generated own manifest can assess local correspondence without Git; no caller pin gives `NO_EXTERNAL_PIN`.
- `check_entry.py` plus an independently constructed one-file navigation JSON and known bytes produces zero navigation problems and exit 0.
- `mutation_check.py`, `provenance.py`, `resilience_tests.py`, `deps.py`, `reconstruct.py` and local Git/temp capacity execute the two built-in mutations without official expectation fixtures or `anchors.py`.
- `resilience_tests.py`, the four imported/child modules and an independently frozen **own** expected-input fixture execute in a fresh minimal tree. Only five comparison fields are independently specified: intact continuity, matched tamper contradiction, unavailable-history classification, and the two AR-09 constrained pairs/unresolved z. No official fixture or correction file was read or copied. The native printed zero mismatches refer only to this narrow own fixture, **not** the user's reported official corrected-expectation claim. The main ran additional scenarios, but their semantic outcomes are not promoted to independent coverage.

The composite requirements for `pr50_probes.py`, `trace_baseline.py`, `baseline_check.py` and `selftest.py` are documented as static/runtime-supported sufficient dependency closures, not universal deletion-minimality proofs. Exact composite minimum subsets and a wholly absent Git executable are explicitly `NOT_TESTED`.

## Findings and coverage

The eight persistent records `MANUS-09-F01` through `F08` separate observed behavior, operating limitations and the open C-02 contract. Each carries frozen SHA, file/function/source lines, contract, reproducible native commands, expected/actual evidence, raw paths, conditions, assumptions, detection limits, next investigation and the separate classification fields required by section 17. **No confirmed settled-contract defect is asserted in this bounded record.**

`COVERAGE_REGISTER.json` covers all eight assigned executable instruments plus the three acquisition-related baseline/selftest instruments, with persistent function/lambda and branch IDs/source lines, actual trace line counts and native line-to-line arcs, case references and explicit unhit regions. There are 129 nonempty subject trace records. Function-call entries were not measured; one-line definitions, lambdas, boolean short-circuiting and exceptional branches cannot be fully distinguished from line arcs. Thus **line execution is not represented as complete function-entry, branch or semantic correctness**. Independently checked control results are separately identified in `ASSESSMENT.json`.

Acquisition, kernel-repeat and minimum-input harness runs exited 0; subject failures and negative outcomes remain preserved. An initial package-validation run exited 1 after detecting duplicate IDs for nested comprehension nodes in the investigator's derived coverage metadata. Its JSON, command and exit are retained as `raw/package_validation.initial.*`. The coverage builder was corrected to include deterministic frozen-AST ordinals; subject implementation and expectations were not changed. Commands, environment overrides, stdout, stderr, exits, timeout limits, trace records and fixtures are retained under `raw/`, `probes/` and `fixtures/`. Reproduction should use fresh unique local directories rather than overwrite these preserved originals.

## Independent Git comparison metadata

Metadata-only native Git commands independently show that the frozen target differs from the starting SHA by **3 commits, 38 added files, 1 modified file and no deletions**. The parent `d7009efa...` has **2 commits, 32 added files and 1 modified file**, consistent with the earlier reported comparison at that earlier target. This is a target/time-scope distinction, not a reviewer-content reconciliation. No reviewer diff content was read.

## Final attestation

1. **Acquired:** offline Git history, allowed source/contracts/navigation and unique route copies; own expected fixtures; no live remote data.
2. **Independently inspected:** full assigned order/plan/manifest, allowed eight-instrument source, related navigation/contracts/baseline/selftest source, Git metadata and own runtime evidence. Exact pre-freeze embedded expectations are declared.
3. **Independently executed:** the 84 recorded route/recovery/kernel/minimum cases, plus the two initial denial controls. Every requested route is accounted for; R5 is deliberately source-only, not executed.
4. **Independently derived:** known-byte/hash controls, filesystem navigation counts, the simple structural graph control, finite admissible pairs and Git acquisition/history distinctions under explicitly declared pin applicability.
5. **Inaccessible or withheld:** reviewer conclusions/raw records, official expected/correction fixtures and other investigators' results; Simulators; live-network acquisition; Python 3.8 runtime.
6. **Exposed before expectations:** complete supplied work order, recorded target/change metadata, declared source expectations/correction descriptions and allowed contract-register historical claims; see exact file/line register. No full blindness claim.
7. **Reported findings reproduced:** no official reviewer finding/zero corrected-mismatch claim was reconciled in Phase1. Candidate acquisition behavior was independently measured.
8. **Findings contradicted:** none of the withheld reviewer findings was assessed. The earlier two-commit/32-file count applies to the parent, not this frozen target.
9. **Instruments failed under tested conditions:** original-filtered resilience main lacks withheld fixture input; partial resilience/mutation imports fail; partial selftest raises an unhandled exception. The baseline process can complete while some cases remain not executed.
10. **Unresolved assumptions:** pin authority/applicability, C-02 exit semantics, complete composite minimal closures and exact single-deletion selftest causation. Grok historical cause is `UNKNOWN`, reassess only upon authorized Phase2 original-evidence access.
11. **Operations surviving historical/network loss:** local anchor/core operation execution, independent finite reconstruction, structural dependency trace and archive-backed baseline execution; they do not establish absent-history provenance.
12. **Underdetermined reconstruction:** own `x+y=2` control preserves three pairs. The independent minimal AR-09 control preserves two constrained x/y pairs and unresolved z. No unrestricted mathematical uniqueness asserted.
13. **Historical-return discrepancies:** the shallow object's recovery restores scoped byte comparison but not ancestry. A full reconstruction/history-return cycle is outside this assignment and was not claimed.
14. **Necessary before closure:** authorized Phase2 reconciliation, independently established historical pin applicability, explicit C-02 policy, missing-environment/dependency controls where relevant and actual live acquisition evidence if remote-route claims are to be assessed. Do not attribute Grok's historical failure to these candidate mechanisms without original evidence.

No publication, commit, merge, implementation repair, baseline alteration or Phase2 reconciliation was performed. All new files and scratch remain exclusively under `phase1/MANUS-09`.
