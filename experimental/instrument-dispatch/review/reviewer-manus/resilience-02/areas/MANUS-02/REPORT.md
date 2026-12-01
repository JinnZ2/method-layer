# MANUS-02 — Authority inversion, Phase 1

**Status: HOLD MERGE.** Frozen target: `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`. Starting revision: `79e775c7d171fa5bf74a34ca64b1299109537074`. Assignment: work-order section 6, `experimental/anchor-provenance/provenance.py`. No Phase 2, implementation repair, repository mutation, commit, or publication was performed.

## Assessment

The instrument distinguishes **local digest agreement** from **correspondence of listed paths to a supplied commit** in the tested complete-manifest controls. Changed artifact bytes, including a matched artifact/manifest edit, were contradicted when compared with the independently recorded original pin. Missing caller pins and unavailable commit objects did not produce historical establishment.

That is narrower than independent historical authority. A manifest-derived pin passed through the caller argument was labeled `CALLER` and produced `ESTABLISHED` correspondence to the edited commit. Repeated conflicting CLI pins silently selected the last value, and conflicting primary-manifest/caller pins were not diagnosed. An incorrect designated baseline sharing selected bytes was correspondence-established. An editable manifest could omit an altered artifact and establish its unchanged subset.

These are demonstrated authority, scope, and integration limitations, **not false byte comparisons to the actually selected supplied commit**. The API explicitly asks callers to supply an outside-tree reference; an adversarial caller can violate that precondition. No unconditional subject-implementation defect is confirmed by this bounded investigation. Independent pin justification, reference applicability, conflict policy, and manifest completeness remain separate unresolved requirements. There is **no aggregate pass designation**.

## Independence, freeze, and exposures

The complete work order, independence plan, and frozen metadata were read. The work order already disclosed comparison counts, correction IDs, and the zero corrected-mismatch claim. Static source inspection preceded execution. No reviewer report, raw result log, official `ar_expected` fixture/correction, or another investigator's result was read. Full-repository use was restricted to revision/change metadata and the assigned implementation's hashes. Reviewer filenames and line-count metadata were visible, not reviewer file bytes.

This was not fully blind. Exact exposures are retained in `EXPECTATIONS_ORIGINAL.json` and `PROVENANCE.json`:

- `provenance.py:8–19,27–29,67–71`: declared interface and in-tree/caller rule; used as conditional label contracts, not an observed-output oracle.
- `provenance.py:21–25`: embedded reviewer correction claim concerning missing/renamed manifests, copy-missing classification, and AR-01; not used as execution evidence.
- The allowed contract register was read in full. It unexpectedly includes reviewer-result assertions at `contracts/register.json:27–38,70,102,134`, including expected-per-reading fields at 28–32. This exposure is declared; those assertions were not relied upon.
- Full `WORK_ORDER.md:1–496`, `INDEPENDENCE_PLAN.md:1–26`, and `FROZEN_TARGET.json:1–1700` were exposed.

Original expectations were frozen at **2026-12-01T14:23:06.852444+00:00**, before any subject import or subject runtime probe. Their SHA-256 is:

`f666f78bab064fc2f8539c058d76673c5f5b0fafadcd3282edd7b47c12829db9`

The original was retained unchanged. `EXPECTATIONS_CORRECTIONS.json` is empty. Shared model family, environment, source, and foundational assumptions prevent a claim of statistical independence.

## Independent basis and execution

The reference was an investigator-created SHA1 Git repository. Commit **A** held two fixed strings: `artifact.txt = original artifact\n` and `other.txt = stable companion\n`. An outside-copy investigator reference fixed A **before alteration**. Commit **B** altered the artifact. Commit **S** restored A's selected artifact bytes but added another path and was deliberately not the designated baseline A. Actual full generated SHAs and byte fixtures are preserved per case.

SHA256 digest equality was derived independently from these fixed strings. Historical comparison used the independently known Git blob relationship `SHA1("blob " + decimal_length + NUL + bytes)`. Equality establishes correspondence to the chosen commit for the compared paths, not authority, authenticity, applicability, completeness, or functional correctness. Collision resistance was not investigated.

All new probes are Python standard-library-only. Each case has a unique retained local Git repository/copy tree under this directory. No dependencies were installed. `PYTHONDONTWRITEBYTECODE=1` and `sys.dont_write_bytecode=True` were used. Subject source was copied without changes; its SHA-256 is `f30eed2e9e87d523cf12c7f9218424705328383b61058dcdac1d813aae8b7a4b`.

Execution used Python 3.12.3, Linux aarch64, and Git 2.43.0. Subject limits were CPU 15 seconds, address space 512 MiB, file size 32 MiB, and wall time 60 seconds. Git repositories had no remotes and protocols were disabled. Python audit guards denied socket/urllib activity and non-object-read subprocesses. No denied network attempts were recorded. This is not a kernel network namespace or a claim of a general security sandbox.

There were **20 unique scenarios covering all eight requested case types**, not 100 independent cases. The first API/instrumented-CLI run comprised 40 subject invocations. A corrected tracer run repeated those 40 in newly unique repositories. Direct native CLI verification added 20 replays with an audit-only `sitecustomize` guard, no tracer. All direct native outputs matched instrumented CLI outputs. Commands, stdout, stderr, exits, audit events, environment, traces, and fixture setup Git commands are retained.

## Case results

A, B, and S below are the independently defined symbolic commit roles, not moving branch names. `ESTABLISHED` always requires the listed-path/selected-pin qualification.

| Case | Operating condition | Local agreement | Historical result | Pin source |
|---|---|---|---|---|
| CTRL-01 | A copies, A manifest, independent A pin | AGREE | ESTABLISHED | CALLER |
| A01 | B copies, unchanged A manifest/pin | DISAGREE | CONTRADICTED | CALLER |
| A02 | A copies/pin, manifest hashes changed to B | DISAGREE | ESTABLISHED | CALLER |
| A03 | Matched B copies/manifest, independent A pin | AGREE | CONTRADICTED | CALLER |
| A04a | A copies, incorrect available B pin | AGREE | CONTRADICTED | CALLER |
| A04b | A copies, incorrect designated-baseline S pin, selected bytes equal | AGREE | ESTABLISHED | CALLER |
| A05a | Missing caller pin, in-tree A anchor | AGREE | NO_EXTERNAL_PIN | IN_TREE_ONLY |
| A05b | Missing caller pin and no in-tree anchor | AGREE | NO_EXTERNAL_PIN | NONE |
| A06a | A copies/pin, primary manifest anchor B | AGREE | ESTABLISHED | CALLER |
| A06b | B copies, CLI `--pin A --pin B` | AGREE | ESTABLISHED | CALLER |
| A06c | B copies, CLI `--pin B --pin A` | AGREE | CONTRADICTED | CALLER |
| A07 | Correct A full SHA, empty Git object store | AGREE | HISTORY_UNAVAILABLE | CALLER |
| A08a | B anchor read solely from editable manifest and re-exported as caller pin | AGREE | ESTABLISHED | CALLER |
| A08b | Same B evidence without re-exporting the in-tree pin | AGREE | NO_EXTERNAL_PIN | IN_TREE_ONLY |
| A03-subset | Altered artifact omitted; only unchanged companion listed, A pin | AGREE | ESTABLISHED | CALLER |
| SUP-01 | A manifest/pin, artifact copy missing | FILE_MISSING | INCOMPLETE | CALLER |
| SUP-02 | Manifest additionally claims path absent from A | FILE_MISSING | CONTRADICTED | CALLER |
| SUP-03 | No manifest, A pin, no tree fallback | NOT_ASSESSED | NOT_ASSESSED_NO_MANIFEST | CALLER |
| SUP-04 | No manifest, explicit A tree fallback, both A copies | NOT_ASSESSED | ESTABLISHED | CALLER |
| SUP-05 | Malformed JSON manifest, A pin, no fallback | MANIFEST_UNREADABLE | NOT_ASSESSED_NO_MANIFEST | CALLER |

Native exit codes were **0 in every scenario**, including contradiction and unavailable history; none of these exits was counted as an evidentiary pass. A provenance-specific nonzero policy is not declared. Other instruments' C-01/C-02 questions were not silently settled or applied here. The field-comparison checks found no divergence from the frozen declared-label expectations; that observation does not establish independent authority.

The two conflict cases A06b/c were exercised meaningfully through the **native CLI**. The API accepts one string, so their reduced single-pin API runs are explicitly labeled as such and are not extra conflict evidence.

## Finding register and open contracts

The eight fully fielded records are in `FINDINGS_REGISTER.json`:

1. **MANUS-02-F01:** Complete-manifest local/history separation; no false correspondence detected within these controls.
2. **MANUS-02-F02:** Caller-route provenance laundering, conditional on a violated outside-tree-origin precondition and a consumer's authority interpretation.
3. **MANUS-02-F03:** Last-value repeated CLI pin selection with no conflict or selected-SHA output; duplicate-option policy unresolved.
4. **MANUS-02-F04:** Primary manifest/caller anchor conflict is silent; in-tree hint is not independently authoritative.
5. **MANUS-02-F05:** Equal selected bytes cannot detect incorrect baseline applicability.
6. **MANUS-02-F06:** Editable manifest can narrow the compared scope; `per_file` does expose the selected keys to a careful consumer.
7. **MANUS-02-F07:** Missing/unavailable-reference and completeness boundary behavior, with no false establishment in those controls.
8. **MANUS-02-F08:** The investigator's own initial opcode measurement failed and was separately corrected; not a subject defect.

`ASSESSMENT.json` separates observed behavior, confirmed defects (none confirmed), authority/scope limitations, and unresolved contracts. The decisive questions are whether `CALLER` is only an argument route, whether multiple offered references require disclosure/rejection, which independent path inventory authorizes completeness, and how CLI consumers treat classification versus exit status. No proposed implementation correction was applied.

## Coverage and retained harness failure

`COVERAGE_REGISTER.json` includes persistent frozen-source function IDs, AST region IDs, conditional-bytecode branch IDs with function/source lines, actual edge counts, and per-case trace references. Opcode offsets are specific to this recorded Python compiler/runtime.

The corrected run measured **88 distinct source lines**, **43 conditional instructions**, **63 of 86 edge slots**, and **both edges for 27 conditional instructions**. These are control-flow measurements, not semantic or mathematical correctness percentages.

The initial adapter emitted line events but **zero opcode events**. Its opcode measurements are classified **INVALID**, not treated as untested subject branches. The original adapter and all first-run output were retained. An independently known two-arm tracer control demonstrated that this Python 3.12 runtime required current-frame opcode pre-enabling before `sys.settrace`; the corrected run captured actual opcode arcs. CPython 3.12 loop exhaustion skips `END_FOR`, so the reducer uses full actual transitions and normalized effective targets, rather than the raw adapter's naive zero loop-jump counters. Both issues and their separate justification are retained in the coverage register and `raw/HARNESS_MEASUREMENT_CORRECTIONS.txt`.

Explicit untested regions include Git executable/timeout exceptions; alternative/search-found navigation and search anchor filtering; other malformed schema/permission/exception cases; `anchor_commit`-only manifests; empty manifest; failed tree listing; nonempty suffix/prefix; mixed missing-after-contradiction orderings; SHA256 Git object format; aliases/CLI validation/interruption; symlinks/traversal/collisions; and Python 3.8. The requested eight section-6 case types were executed; these limitations concern broader input/runtime regions.

## Provenance and attestation

Independent local Git metadata confirmed the frozen target and parent `d7009efa285d16213b697de2a996ce2ed1de05ad`, full-history status, 157 available all-history commits, and 126 target ancestors. Starting-to-frozen metadata is **3 commits / 38 added / 1 modified / 0 deleted**. The earlier `d7009efa...` comparison is **2 commits / 32 added / 1 modified / 0 deleted**, matching the work order's earlier observation rather than the later frozen target. `REVIEW_ORDER_2.md` numstat showed two additions and no deletions; this assignment did not inspect reviewer bytes or independently establish append placement or preservation-register completeness.

1. **Acquired:** Supplied local work order, plan, frozen metadata, assigned source, allowed contract register, and Git metadata. Bundle/preservation/byte-comparison inputs remained unopened.
2. **Inspected:** Assigned source statically, declared contracts with disclosed embedded assertions, and frozen Git/environment metadata.
3. **Executed:** The preserved 20-case matrix, native CLI replays, and own tracer control; no other investigated instrument.
4. **Derived:** Fixed-byte hash relationships, selected-path correspondence, baseline identity distinctions, and authority/scope conditions independently of observed outputs.
5. **Inaccessible/withheld:** Python 3.8 unavailable; Phase2 reviewer reports/logs/official expectations and other investigators' outputs deliberately withheld.
6. **Exposed before freeze:** Complete work-order claims, metadata, declared source labels, source correction claim, and contract-register embedded assertions at the exact lines above.
7. **Reported findings reproduced:** Not assessed; reviewer reports were not read. Own results were repeated through native execution.
8. **Reported findings contradicted:** Not assessed. The reported earlier comparison counts match its earlier commit point, not the final target; this is a temporal metadata distinction.
9. **Instruments failed:** Own first opcode tracer failed measurement validation; corrected only the investigator adapter. No unconditional provenance comparison defect confirmed within the tested matrix.
10. **Unresolved assumptions:** Reference authority/applicability, inventory completeness, conflict handling, and automation status consumption.
11. **Survived lost historical access:** Local manifest/copy agreement remained executable in A07; historical continuity appropriately remained unavailable. Independent anchor operations were outside this assignment.
12. **Underdetermined reconstructions:** NOT_TESTED; reconstruction is outside this bounded authority assignment.
13. **Historical-return discrepancies:** NOT_TESTED; no reconstruction/return cycle was performed or invented.
14. **Necessary before closure:** Independently evidenced pin authority/applicability and scope contracts; explicit conflict/CLI consumer policy; broader untested-region execution; and separately authorized Phase2 reconciliation after this record is preserved.

## Reproduction and package

From this directory:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B probes/investigate_authority.py
PYTHONDONTWRITEBYTECODE=1 python3 -B probes/verify_native_cli.py
PYTHONDONTWRITEBYTECODE=1 python3 -B probes/build_records.py
```

The first command creates new unique retained fixtures and does not overwrite original expectations. Exact recorded native commands require their recorded environment overrides, including `PYTHONPATH` for the audit-only guard. The completed evidence run is `raw/authority-l6rg173p/`; the retained initial measurement run is `raw/authority-t755vu6u/`. Refer to `PROVENANCE.json`, `ASSESSMENT.json`, the expectation freeze, findings/coverage registers, `probes/`, `fixtures/`, and `raw/`. Final integrity validation and `SHA256SUMS` cover the completed investigator-owned package. Re-running reducers intentionally creates a new investigator output state and would require a new integrity register; it must not be confused with the delivered frozen record.
