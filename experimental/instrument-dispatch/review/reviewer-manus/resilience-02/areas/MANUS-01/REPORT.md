# MANUS-01 — Historical preservation

**Phase 1 only · Work-order section 5 · HOLD MERGE**  
Frozen target: `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`  
Starting revision: `79e775c7d171fa5bf74a34ca64b1299109537074`

## Bounded result

Independent actual-byte comparisons found **177 of the 178 registered originals byte-identical** to the starting revision. The remaining registered path, `experimental/instrument-dispatch/review/REVIEW_ORDER_2.md`, is the explicitly authorized append-only exception: its complete **5,357-byte starting prefix remains identical**, followed by **1,005 appended bytes** containing two newline characters. This is preservation of the original prefix, not byte identity of the entire document. No aggregate pass or merge recommendation is issued.

The supplied register has 178 unique, valid path/hash entries. Every hash matches independently obtained starting Git blob bytes. The metadata copy also byte-equals the frozen register, with SHA-256 `3141794ad343fbd5a1ba875344d91e9803cb97ecfc86070f8d54910d1b0a7162`.

The register exactly equals the starting tracked-file union of `experimental/instrument-dispatch/review/`, `anchors/`, and `contracts/`: **164 + 11 + 3 = 178 files**. This establishes completeness for that expressly **conditional candidate scope**, not for an inaccessible authoritative declaration of scope. The starting repository contains 1,352 tracked blob paths, leaving **1,174 original paths outside the register**. Those paths were independently compared too: all are byte-identical at the frozen target. Being outside this register is not itself a demonstrated defect.

Synthetic controls showed a concrete detection boundary: when only `a` is registered, changing or deleting unregistered `b` leaves the independent manifest-only result unchanged and the allowed `provenance.assess` result `AGREE / ESTABLISHED` for `a`, with no `b` entry. An independently pinned full-tree reference detects the alteration/deletion. Removing the manifest and explicitly requesting the subject's tree fallback also detects altered `b`. This demonstrates an omission risk; **it does not show an actual missing registration in the 178-file candidate scope, or reproduce the withheld reviewer preservation checker**.

## Independence and target

The original independent expectations were written and SHA-256 frozen at **2026-12-01T14:22:08.674567+00:00**, before any implementation import or runtime probe. Their hash is `cd6f2b48ba455b8170197dacc54ffe8ebd2dfb49f56628f8b4f316d8af98c166`. Originals were not overwritten; the corrections register is empty. A synthetic reference comparator is based on byte equality and set enumeration, not subject outputs.

This was not fully blind. Before freeze I read the complete work order, independence plan, frozen-target metadata and allowed preservation hash metadata. Those inputs expose the registered count, historical comparison claim, AR correction IDs and zero corrected-mismatch statement. Static inspection of `provenance.py` exposed its contracts and embedded retrospective assertions at lines 3–30, including AR-01 at 21–25 and CHECK-02/ANCHOR-01 attribution at 27–29. A source-only grep exposed `anchors.py:90`, `reconstruct.py:19`, and `resilience_tests.py:191–192` (the embedded history values `x=2, y=0, z=2` and admissible-preservation expression). The latter values were not used as independent expectations. Statistical independence is not claimed.

No reviewer report, conclusion, original/corrected AR fixture, reviewer raw result or other investigator output was read. Protected Git blob payloads were compared and hashed in memory without decoding, displaying, interpreting, or saving their contents. Native protected-blob stdout is necessarily retained as SHA-256/length metadata rather than plaintext payload, in accordance with the confidentiality boundary. The supplied precomputed `BYTE_COMPARISON_ALL_STARTING_FILES.json` was hashed only, never read or used as the comparison oracle.

Local Git independently resolved the frozen HEAD and parent `d7009efa285d16213b697de2a996ce2ed1de05ad`; the repository is not shallow, with 157 reachable commits across refs and 126 ancestors of the target. Offline bundle verification succeeded. No remote acquisition was performed by this investigator.

## Actual preservation evidence

| Starting-file region | Files | Registered | Exact-byte equality | Separate exception |
|---|---:|---:|---:|---|
| Review subtree | 164 | 164 | 163 | Review order exact prefix retained |
| Anchor archive subtree | 11 | 11 | 11 | None |
| Contract subtree | 3 | 3 | 3 | None |
| Entire starting tree | 1,352 | 178 | 1,351 | Same review-order append |
| Frozen working tree versus frozen Git blobs | 1,390 | Not a registration scope | 1,390 | None |

No registered Git file-mode change was found. Reviewer reports, archived material, contract files and historical evidence are covered as opaque original bytes. All starting review files were compared, regardless of filename. Fourteen filenames suggest expected/fixture/result/sample/frozen material, but that is **not a complete semantic identification of original expectations**. The two new official AR expectation fixtures do not exist at the starting revision; no historical-start equality or semantic correction conclusion is possible for them in this phase.

For the review-order exception:

- Starting SHA-256: `c2384b7e46aec95630451a72ebe749e7cf2f4b2681f4dc1b408bb7f44586aa06`.
- Frozen SHA-256: `54a5fba5d9b055c29b4576c2db5ba42ad2a1826c52cdc0f46fef217eefab1a7d`.
- Appended-suffix SHA-256: `f46bdfdd8c977f1886c9f61bed68e65fe659237ac117a46a275af17a6f42fcfd`.
- Exact prefix comparison: true; starting/frozen newline counts: 92/94.

A simple unchanged-digest criterion would flag this registered file. That is not proof of a preservation violation under the authorized append-only exception, nor evidence of how the withheld checker handles it. Appended wording was not interpreted or endorsed.

## Comparison endpoint correction

Independent Git history and file-status metadata show:

| Endpoint | Commits since start | Added files | Modified | Deleted | Review order numstat |
|---|---:|---:|---:|---:|---|
| `1c85f6078c4d5582a3073704d545cf8e1c58c1c6` | 1 | 31 | 1 | 0 | +2 / −0 |
| `d7009efa285d16213b697de2a996ce2ed1de05ad` | 2 | 32 | 1 | 0 | +2 / −0 |
| Frozen `dbb7fbf4e576b0556e215f27c0a57ca7a714f050` | 3 | 38 | 1 | 0 | +2 / −0 |

The user-supplied two-commit/32-added-file observation is reproduced at the frozen parent. It is not the current frozen target's count, but is not contradicted as a historical observation. No commit messages or new reviewer conclusions were interpreted.

## Synthetic sensitivity evidence

Only synthetic dummy bytes were put into isolated local Git repositories under this investigator's scratch directory. A synthetic `commit-tree` object supplied a finite local reference; no real repository commit or publication occurred.

| Case | Manifest-only reference | Independently pinned complete tree | Allowed subject observation |
|---|---|---|---|
| SYN-01 control | `a MATCH` | `a MATCH, b MATCH` | `AGREE / ESTABLISHED`; only `a` |
| SYN-02 registered `a` altered | `a MISMATCH` | `a MISMATCH, b MATCH` | `DISAGREE / CONTRADICTED` |
| SYN-03 unregistered `b` altered | `a MATCH` | `a MATCH, b MISMATCH` | `AGREE / ESTABLISHED`; `b` absent |
| SYN-04 unregistered `b` deleted | `a MATCH` | `a MATCH, b MISSING` | `AGREE / ESTABLISHED`; `b` absent |
| SYN-05 manifest removed; explicit tree fallback; `b` altered | `a MATCH` in separate manifest reference | `a MATCH, b MISMATCH` | `NOT_ASSESSED / CONTRADICTED`; `b MISMATCH` |

The independent complete-tree oracle uses actual bytes from the synthetic pinned tree, separately from the subject's hash calculation. The subject's manifest-derived enumeration is visible at `provenance.py:85–94,102`; explicit fallback enumeration at 107–110. Five functions were called with actual line-transition tracing: `sha256`, `gitblob`, `_git`, `locate_manifest`, and `assess`. Native subject subprocess stdout/stderr and exits are retained. Function calls return dictionaries; subject CLI exit semantics were not measured. Line execution does not imply complete branch or semantic coverage.

The observed detection limit is not classified as a confirmed implementation defect: the source contract can be interpreted as checking only manifest-enumerated material. It becomes misleading if its generic historical status is taken as proof of whole-tree or complete-declared-scope preservation. That scope contract remains open. The original reviewer's `raw/preservation_check.py` was neither inspected nor executed and is **NOT_TESTED**.

## Findings and coverage

Seven persistent findings are recorded in `FINDINGS_REGISTER.json`, with the section 17 evidence fields, classifications, conditions, assumptions, raw references, limits and next investigations. Observed behavior, detection limits, open contracts and limitations are separated. No confirmed subject implementation defect was established in this bounded investigation.

`ASSESSMENT.json` contains all 13 frozen expectation groups: 12 executed, with HP-12 explicitly NOT_TESTED. The five synthetic subcases are nested under HP-10/HP-11 and are not an additional scored denominator. File comparisons, repeat harness execution and line counts are not inflated into independent tests or branch correctness.

`COVERAGE_REGISTER.json` records the 178 data records, byte/prefix regions, all five relevant subject functions, persistent AST branch identifiers/source locations and measured per-case transitions. Final branch IDs add source columns to distinguish nested same-line Boolean nodes; original raw IDs are retained. Short-circuit and same-line semantics, search/alternative navigation, malformed manifests, missing pins/history, registered missing files, exception/timeout branches, CLI behavior, and the protected reviewer checker remain explicitly untested. Other work-order investigators' areas were not investigated or accessed.

## Reproduction and retained evidence

Run from the investigator directory:

```sh
cd /home/ubuntu/method-layer-resilience-02/phase1/MANUS-01
PYTHONDONTWRITEBYTECODE=1 python3 probes/audit_preservation.py
```

The completed run is `raw/20261201T142555167670Z/`. Every local Git operation has a numbered command record with native stdout/stderr, exit code, stdin where applicable, timestamps and timeout. Protected-blob stdout is an explicitly opaque hash/length record. Key files are:

- `registered_byte_comparison.json`, `all_starting_byte_comparison.json`, `frozen_worktree_integrity.json`.
- `register_metadata_integrity.json`, `scope_completeness.json`, `preservation_groups.json`.
- `history_metadata.json`, `opaque_expected_result_candidates.json`.
- `synthetic_results.json`, `subject_trace.json`, `subject_coverage_measured.json`, `results.json`.

Python 3.12.3 and Git 2.43.0 ran on Linux aarch64. Python 3.8 is unavailable. Probes use the Python standard library and local Git only; bytecode writing is disabled, subprocesses have 60-second limits, and core dumps are disabled. Python socket audit events are denied and subprocesses are constrained to local Git operations, but there was no OS-level network namespace isolation. No network operation, dependency installation or subject repair was performed.

Three harness attempts failed before the completed fourth attempt: an investigator syntax error; guarded environment collection through `platform.platform()` spawning a non-Git subprocess; and collision with an existing investigator fixture after a patch assertion prevented the intended repairs. Failed versions, native stdout/stderr/exits and partial raw evidence remain intact. The patch assertion itself was retained as an honest terminal transcription, not falsely labeled redirected native output. These are investigator harness failures, not implementation failures or reasons to change expectations.

## Final attestation and closure limits

Acquired inputs were supplied local source, frozen full Git history, governing documents and preservation metadata. Independently inspected material was allowed implementation source/contracts, navigation metadata and opaque historical byte inventories. Independently executed operations were byte, prefix, hash, path-set and history comparisons plus five isolated synthetic probes; independently derived expectations were mathematical byte equality, prefix preservation and enumeration limits.

Reviewer material and semantic expectations remain withheld, and authoritative declared-scope completeness remains unresolved. Loss-of-history reconstruction, historical return, closure discrepancy and unrelated mathematical/dependency investigations are outside section 5 and NOT_TESTED here. No Phase2 reconciliation was undertaken. No reviewer conclusions were reproduced or contradicted; only supplied historical metadata was independently checked. No repository/source/baseline/reviewer/other-investigator output was modified, no publishing or real-repository commit occurred, and all writes remained under `phase1/MANUS-01`.

Before closure, preserve this package and authorize separate Phase2 inspection of the original scope declaration and preservation checker, including a discriminating omitted-registration case and append-only handling. The authority/applicability of the supplied starting pin and the functional correctness of preserved material are not established by byte correspondence. **HOLD MERGE remains unchanged.**
