# MANUS-03 — Navigation and evidence separation

**PHASE1 only · HOLD MERGE · Frozen SHA `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`**  
Starting SHA: `79e775c7d171fa5bf74a34ca64b1299109537074`. Assigned work-order section 7. No publication, commit, merge, source repair or Phase2 reconciliation was performed.

## Result and scope

The unchanged `experimental/anchor-provenance/check_entry.py` was executed against **41 pre-frozen case IDs**, with additional discriminating replications of C14 and C39 and a direct uninstrumented C01 control. All eleven requested navigation/acquisition conditions were meaningfully exercised. Nine finding records distinguish confirmed state-separation defects/gaps, expected navigation-only behavior, capability limitations and open error-handling contracts. There is **no aggregate pass designation**.

The checker correctly detects tested failures of its narrow named-path/draft-checksum assertions. However, it is not a full acquisition/evidence-state classifier. The most consequential results are:

1. **Inaccessible retained evidence becomes `MISSING`.** With a parent directory inaccessible to the current UID, native stat and native open both raise `PermissionError`. The checker reports the retained manifest and archive as `MISSING`, exits 1, and reports three navigation problems because the manifest is counted twice. This loses the explicitly requested MISSING/INACCESSIBLE distinction. Its disclaimer prevents interpreting that label as a global evidence-absence verdict.
2. **Known absent, unacquired and withheld local copies produce identical output.** C08/C10/C23/C24 all print the same lines and exit 1. The interface has no acquisition-context input; upstream acquisition/withholding facts cannot be recovered from local absence. This is a demonstrated capability limitation, not proof that the checker asserts global evidence absence.
3. **The machine minimum-acquisition list omits its documented verification executable.** A projection containing every real named minimum path, using permitted source bytes and an explicitly synthetic empty samples directory, passes the external unchanged checker with exit 0 and 21 `CHECKSUM_OK` lines. The documented checkout-local checker launch then exits 2 because `experimental/anchor-provenance/check_entry.py` was never included in that set. The operational-completeness finding is conditional on the minimum set being intended to support its own verification command; the literal named-path checker itself has not violated its contract.
4. **Unavailable navigation and inaccessible/wrong-type checksummed files fail through unhandled exceptions.** Ten primary cases exit 1 with traceback and no final summary. Exact controlled error classifications/extra exit-code policy are not declared, so these are retained failure-handling limitations/open contracts rather than fabricated violations of an exact error-code contract.

Matching a manifest checksum, finding an archive path or obtaining navigation exit 0 **does not establish evidence validity**. The checker explicitly says this. Invalid manifest content with matched supplied digest, changed unhashed archive bytes, empty evidence-output directories and an empty navigation set all return 0 under the literal contract. No false evidence-validity or historical-verification assertion was detected in those bounded outputs.

## Independence, acquisition and freeze

The complete supplied work order and independence plan were read; the entire frozen-target metadata JSON was loaded. Prior exposure includes the work order's comparison counts, correction IDs and zero corrected-mismatch claim. Source inspection additionally exposed checksum expectations, hard-coded classifications/exit rules, historical pins and permitted contract-register embedded expectations/reviewer-derived notes. **This was not fully blind, and statistical independence is not established.** Exact exposure locations are in `EXPECTATIONS_ORIGINAL.json` and `PROVENANCE.json`, including contract-register lines 28–38, 70, 102 and 134. Those embedded reviewer claims were not used as execution evidence or independent expected results.

`EXPECTATIONS_ORIGINAL.json` was created before any subject import or runtime probe. Its timestamped freeze is **2026-12-01T14:23:09.202540+00:00**, SHA256 **`8a439934bdea93cb5c06fc17b4041037b9c24f595aa4437e996f9ae40afe5d8e`**. Its bytes remain unchanged. `EXPECTATIONS_CORRECTIONS.json` is empty. A separately timestamped/hash-frozen supplemental record precedes the C14 native-open and C39 real-index projection replications; it adds discriminating replications without altering original expectations.

No reviewer reports, reviewer raw results, official `ar_expected`/correction fixtures, sample recorded outputs or other investigator results were opened. Git metadata involved names/counts only; Git blob content comparison was restricted to permitted implementation/navigation/contract files. Those four source files match frozen Git bytes.

The supplied full repository resolves to the frozen SHA, parent `d7009efa285d16213b697de2a996ce2ed1de05ad`, is not shallow, and has 157 all-history commits. Independent metadata commands distinguish the historical two-commit comparison at the intermediate parent from the current three-commit frozen comparison. Commands and native metadata are preserved in `raw/preflight.json` and `raw/source_integrity_and_git_metadata.json`; this does not interpret reviewer file contents or supersede the historical preservation investigator.

## Independently expected behavior

Expected outcomes come from declared contracts and independent fixture facts, not observed outputs:

- Work-order section 7 requires separating the seven evidence states and prohibits navigation failure implying evidence absence or discovery implying validity.
- Checker lines 6–10 declare named path/digest correspondence only, with binary final exit 0 when all named assertions hold and 1 when those assertions fail.
- AI_ENTRY lines 103–107 and machine stop/continue guidance separately require NOT_ACQUIRED when a target cannot be obtained, and history checks unavailable—not passed/failed—when history is missing.
- Synthetic bytes and their SHA256 values are independent known inputs. Supplied digests deliberately agree or disagree by construction.
- Exact semantic vocabulary need not be identical to the user labels, but outputs must retain the requested distinctions to serve as a full evidence-state classifier. Missing acquisition metadata is a limitation, not permission to infer upstream absence.
- Fixed named references do not promise recursive candidate discovery. An unlisted candidate conflict therefore remains unassessed, not an established defect in the narrow checker.

## Every requested condition: executions and exits

Each C-number refers to `raw/Cnn.command.json`, `.stdout`, `.stderr` and `.trace.json`. Complete per-case expectations, fixtures, native environment overrides, results and classification assessment are in `ASSESSMENT.json`. `Traceback` below means nonzero uncontrolled failure with no final navigation summary, not false success.

| Case | Condition | Observed classification/mechanism | Exit |
|---|---|---|---:|
| C01 | Independent matched control | PATH_OK, CHECKSUM_OK; navigation-only summary | 0 |
| C02 | Missing evidence manifest | MISSING twice: minimum reference and checksum reference | 1 |
| C03 | Renamed evidence manifest retained elsewhere | MISSING at old reference; alternative unused | 1 |
| C04 | Relocated intact evidence directory | MISSING old manifest/archive references | 1 |
| C05 | Relocated directory, explicitly repointed navigation | PATH_OK, CHECKSUM_OK | 0 |
| C06 | Canonical + identical candidate evidence manifests | Canonical reference checked; candidate unused | 0 |
| C07 | Canonical + conflicting unlisted evidence manifest | Conflict not discovered/adjudicated | 0 |
| C08 | Missing archive, intact manifest/navigation | MISSING archive path | 1 |
| C09 | Intact archive, stale navigation reference | MISSING stale path; intact artifact undiscovered | 1 |
| C10 | Incomplete acquisition, known context | MISSING; no NOT_ACQUIRED runtime state | 1 |
| C11 | Unreadable navigation index | PermissionError traceback | 1 |
| C12 | Unreadable checksummed file | Partial PATH_OK, then PermissionError traceback | 1 |
| C13 | Unreadable path-only file | PATH_OK despite verified denied native read | 0 |
| C14 | Evidence parent unsearchable | MISSING retained artifacts; native access denied | 1 |
| C15 | Git unavailable | Navigation corresponds; native Git exits 128 | 0 |
| C16 | Unique local Git repository control | Same navigation output as Git-unavailable control | 0 |
| C17 | Missing cross-directory dependency | MISSING dependency twice | 1 |
| C18 | Missing navigation index, intact evidence | FileNotFoundError traceback | 1 |
| C19 | Renamed navigation index retained elsewhere | FileNotFoundError traceback | 1 |
| C20 | Two identical alternative indexes, no canonical index | FileNotFoundError; alternatives undiscovered | 1 |
| C21 | Conflicting alternative indexes, no canonical index | FileNotFoundError; conflict not adjudicated | 1 |
| C22 | Canonical index + conflicting alternative | Canonical succeeds; unlisted conflict unused | 0 |
| C23 | Intentionally withheld artifact | MISSING; identical to C08/C10/C24 | 1 |
| C24 | Known absent local artifact | MISSING; identical to C08/C10/C23 | 1 |
| C25 | Independent byte/digest contradiction | CHECKSUM_DIFFERS includes expected/observed digests | 1 |
| C26 | Invalid manifest content, matching listed digest | CHECKSUM_OK; content validity unassessed | 0 |
| C27 | Altered archive without archive checksum entry | PATH_OK; archive bytes unverified | 0 |
| C28 | Empty samples directory | PATH_OK; directory contents unassessed | 0 |
| C29 | Missing samples directory | MISSING directory | 1 |
| C30 | Malformed navigation JSON | JSONDecodeError traceback | 1 |
| C31 | Missing minimum-acquisition field | KeyError traceback | 1 |
| C32 | Directory instead of checksummed file | Partial PATH_OK, then IsADirectoryError traceback | 1 |
| C33 | Directory instead of path-only file | PATH_OK; type unassessed | 0 |
| C34 | Only absent optional Simulators reference | SKIPPED_EXTERNAL; not external-case execution | 0 |
| C35 | Empty navigation/checksum sets | Vacuous navigation problems 0; no substantive evidence | 0 |
| C36 | No root argument, fixture cwd | Default-root behavior matches control | 0 |
| C37 | Actual source-only acquisition view | 35 PATH_OK, missing withheld samples directory, 21 CHECKSUM_OK | 1 |
| C38 | Two listed manifests, deliberately incorrect candidate digest | CHECKSUM_DIFFERS for explicitly listed conflict | 1 |
| C39 | Named set complete, verifier executable not acquired | External checker 0; documented local launch 2 | 0 / 2 |
| C40 | Unlisted evidence content missing, listed directory/index intact | Named navigation succeeds; content unassessed | 0 |
| C41 | Checksummed symlink to verified unreadable target | Partial PATH_OK, then PermissionError traceback | 1 |

**Followups.** C14's initial independent permission helper stopped during `pathlib.exists`/stat, so it did not itself prove a read attempt. The separate `raw/C14.followup.stderr` retains an actual `open(..., "rb").read()` PermissionError for UID 1000. C39's actual-machine-index projection is retained under `fixtures/C39-real-minimum-projection-*` and `raw/C39.projection*`; it has zero navigation problems but a missing checkout-local executable. A direct uninstrumented C01 launch returned the same stdout bytes and exit as the instrumented control.

## Requested evidence-state separation

| Requested state | What the instrument actually preserves |
|---|---|
| MISSING | Emits local named-reference failure, explicitly not a global evidence verdict. |
| INACCESSIBLE | Inconsistent: stderr PermissionError, PATH_OK for unreadable path-only files, or MISSING for inaccessible traversal. |
| UNDISCOVERED | Renamed/relocated retained evidence and alternative indexes are not separately reported; MISSING/FileNotFoundError. |
| WITHHELD | No input/state; own fixture context becomes indistinguishable MISSING. |
| NOT_ACQUIRED | Documented for target acquisition failure, but no runtime context/state in checker; incomplete local copies become MISSING. |
| UNVERIFIABLE | Parse/schema/read-type failures surface as traceback, not a stable final classification. Evidence validity remains unassessed even when navigation corresponds. |
| CONTRADICTED | Named byte correspondence is distinguishable via CHECKSUM_DIFFERS and exit 1. No assertion of broader evidence falsity. |

No tested navigation failure printed an evidence-absence verdict, and no matching navigation result printed evidence-validity or historical verification. The final disclaimer is present in completed runs; it is absent when an exception aborts execution.

## Function, branch and semantic coverage

`check_entry.py` defines **no Python functions**: its executable module is registered as persistent `MANUS-03-FUNC-CHECK_ENTRY-MODULE`, lines 12–28. Both navigation artifacts have persistent non-executable source/data IDs. `COVERAGE_REGISTER.json` records nine persistent branch-decision IDs, their individual arm IDs, source lines and actual trace/native evidence, plus exception regions and five explicit untested-region records.

The instrumented runs measured lines 2 and 12–28. Measured arcs support loop body/end, external-skip and checksum-path branches. Same-line root selection, existence-label, digest-label and final-exit ternaries **cannot be distinguished by line arcs alone**; their arm evidence is native argv/stdout/exits plus independent fixture facts, explicitly not opcode tracing. Executing these lines does not establish all semantic behavior or all branches of the Python runtime. No semantic-correctness or coverage percentage is claimed.

## Reproduction and preserved records

The exact native command, cwd, environment overrides and stream references for every primary case are in `raw/Cnn.command.json`. A retained fixture can be replayed with the recorded Python executable and immutable checker copy; retain new replay streams/traces under a new unique directory within MANUS-03. The primary campaign harness is `probes/run_cases.py`, static freeze builder `probes/freeze_expectations.py`, non-networking startup/trace instrumentation `probes/sitecustomize.py`, and followups `probes/followup.py`. Do not overwrite archived runs or expectation originals when replaying.

All new probes are Python standard-library-only. Instrumented Python runs use `PYTHONDONTWRITEBYTECODE=1`, `sys.dont_write_bytecode=True`, socket/HTTP audit-event denial, 10 CPU seconds and 512 MiB address space; subprocesses have a 20-second wall timeout. One unique synthetic repository was initialized and committed only inside this investigator's fixture directory; no subject/source repository commit or publication occurred. No dependency installation or repair occurred. No campaign-driver/followup-driver failures occurred; all subject exceptions are retained natively.

The package contains required `PROVENANCE.json`, `EXPECTATIONS_ORIGINAL.json`, `EXPECTATIONS_FREEZE.json`, `EXPECTATIONS_CORRECTIONS.json`, `FINDINGS_REGISTER.json`, `COVERAGE_REGISTER.json`, `ASSESSMENT.json`, executable probes, fixtures and raw evidence. SHA256 integrity inventory excludes deliberately unreadable synthetic fixture bytes unless their original own payload hash is already recorded; these permission fixtures remain available for exact command replay.

## Limits and final attestation

Only Python 3.12.3, Linux aarch64, current UID/EUID 1000 were executed. Python 3.8, other OSes, root/Windows permission semantics, interrupts, races, large/special files, adversarial paths, complete malformed-schema families and unavailable stdlib modules are **NOT_TESTED**. Network acquisition routes, external Simulators execution, other owners' subject instruments and historical recovery/reconstruction cycles are **NOT_TESTED** here. The actual source-only missing samples path is an acquisition restriction, not established evidence absence.

What was acquired and inspected: supplied source/navigation/contracts and frozen Git metadata; permitted source checksums independently matched frozen bytes. What was executed: bounded native navigation cases, verified permission denials, real minimum-index projection, one synthetic local Git control and a direct control. What was derived: expected local path and SHA256 correspondence and the required evidence-state distinctions, before runtime. What remained inaccessible: prohibited Phase2 reviewer/sample/expectation material, unavailable Python 3.8 and intentionally denied fixture files.

Reported reviewer findings reproduced or contradicted: **NOT_ASSESSED**, because those reports/results were not read. Candidate failure mechanisms do not establish the cause of any historical reviewer acquisition failure. History loss leaves navigation executable, but no history operation was deemed passed/failed from that result. Reconstruction underdetermination and historical-return discrepancies are **NOT_TESTED**, outside this navigation assignment.

Before closure, preserve Phase1, keep HOLD MERGE, explicitly resolve acquisition-context/error-policy/minimum-set scope contracts, then perform authorized Phase2 reconciliation and discriminating cross-instrument tests without rewriting this expectation or evidence record.
