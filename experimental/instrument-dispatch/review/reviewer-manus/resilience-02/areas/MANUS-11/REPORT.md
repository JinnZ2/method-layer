# MANUS-11 — Historical return and closure

**PHASE1 · HOLD MERGE**  
Frozen target: `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`  
Starting reference: `79e775c7d171fa5bf74a34ca64b1299109537074`

## Scope and independence

This bounded section15 investigation executed17 cases:16 complete historical-return cycles and one deliberately unavailable-return control. No Phase2, reviewer reports, reviewer raw results, official expected fixtures/corrections or other investigators’ results were read. The complete supplied work order and permitted source embedded expectations were exposed before the original expectations were frozen; no full blindness or statistical independence is claimed. Exact exposures are in `PROVENANCE.json`.

Independent expectations were authored from declared finite domains, equality and arithmetic, then frozen at `2026-12-01T14:24:04.663956+00:00` with SHA256 `4e8bb68f1c45e586255d34de575a35523f9b20140efccd2befa668f3fc87387d` before the first subject import. The original and freeze were not overwritten; `EXPECTATIONS_CORRECTIONS.json` is empty. Deliberately wrong anchors are controlled inputs, not post-execution expectation revisions.

## What was executed

Each isolated fixture established a known local historical state and caller pin, recorded its domains and independent rules, then removed `.git` and `state.json` from the active directory. A separate worker reconstructed without history, with Python audit restrictions denying reads of the containing workspace, withheld vault and original expectations. It denied Python network sockets and allowed only local Git subprocesses. The harness preserved native reconstruction bytes and the complete independently bounded region before restoring historical access, then compared and classified discrepancies. Both original and returned historical paths remain available. These are Python process-level restrictions, not an OS/container or network-namespace isolation claim.

Synthetic fixture Git objects were created only under MANUS-11; no protected repository commit, implementation repair or publication occurred. Native commands, stdout, stderr, exits, timestamps, resource limits and traces are retained under `raw/`. The unwrapped native CLI was also executed for agreement, contradiction and unavailable-history cases; all exited0 while their machine statuses differed. Exit0 is not historical success.

## Case results

| Case | Native reconstruction | Native closure | Full states | Complete return |
|---|---|---|---:|---|
| HC-01 | UNIQUE | CLOSURE_CONSISTENT | 1 | yes |
| HC-02 | UNDERDETERMINED | CLOSURE_CONSISTENT | 4 | yes |
| HC-03 | UNDERDETERMINED | CLOSURE_DISCREPANCY | 4 | yes |
| HC-04 | UNIQUE | CLOSURE_DISCREPANCY | 1 | yes |
| HC-05 | INCONSISTENT | CLOSURE_DISCREPANCY | 0 | yes |
| HC-06 | UNCONSTRAINED | NOT_COMPARABLE_UNCONSTRAINED | 4 | yes |
| HC-07 | UNIQUE | CLOSURE_CONSISTENT | 3 | yes |
| HC-08 | UNIQUE | CLOSURE_CONSISTENT | 3 | yes |
| HC-09 | UNIQUE | CLOSURE_CONSISTENT | 1 | yes |
| HC-10 | UNDERDETERMINED | CLOSURE_DISCREPANCY | 4 | yes |
| HC-11 | UNIQUE | CLOSURE_DISCREPANCY | 1 | yes |
| HC-12 | INCONSISTENT | CLOSURE_DISCREPANCY | 0 | yes |
| HC-13 | UNDERDETERMINED | CLOSURE_DISCREPANCY | 3 | yes |
| HC-14 | UNIQUE | CLOSURE_DISCREPANCY | 1 | yes |
| HC-15 | UNDERDETERMINED | NO_HISTORY | 4 | no: negative control |
| HC-16 | UNIQUE | CLOSURE_CONSISTENT | 0 | yes |
| HC-17 | UNIQUE | CLOSURE_DISCREPANCY | 1 | yes |

The projected regions matched our independent projected enumeration in every bounded case; this is a scoped comparison, not an aggregate pass. The full-state region was separately preserved. Four-state underdetermination survived agreement (HC-02), disagreement (HC-03) and missing return (HC-15). Free-variable cases HC-06/07/08 retained the independent finite alternatives even though native output was null or only a constrained projection.

## Behavioral findings, conditional defects and open contracts

### MANUS-11-F01 — Projected closure accepts returned states outside an unread variable domain

**CONDITIONAL_DEFECT · DETECTED · CONDITIONAL**

{"HC-08": "Native UNIQUE, unresolved_region=[y], CLOSURE_CONSISTENT for history {x:2,y:9}.", "HC-16": "Native UNIQUE with admissible [{x:2}], CLOSURE_CONSISTENT although independent full region has zero states."}

Independent expectation: {"HC-08": "Full region {(2,0),(2,1),(2,2)}; returned (2,9) is outside it.", "HC-16": "Empty y domain makes full Cartesian region empty; returned (2,0) cannot belong.", "interpretation": "Under full-state closure claim, consistency must not certify either state; constrained-projection compatibility is a weaker conditional reading."}

Limits: Observed native behavior is VALID; defect designation depends on full-state rather than projection-only closure contract. closure receives no domains for unresolved variables and therefore cannot verify their membership from native record alone.

### MANUS-11-F02 — Missing historical key can match explicit null through history.get

**CONDITIONAL_DEFECT · DETECTED · CONDITIONAL**

{"history": {}, "native": "CLOSURE_CONSISTENT because history.get(x) yields None."}

Independent expectation: {"history": {}, "admissible": [{"x": null}], "expected": "Missing x is not an explicitly returned x=null state under complete-state contract."}

Limits: No declared input-completeness/nullability contract is enforced here. Caller-required complete dictionaries would exclude this input. Native missing-key case was actually executed; wider schema intent is unresolved.

### MANUS-11-F03 — Native uniqueness is constrained-projection uniqueness, not full-state uniqueness

**OBSERVED_BEHAVIOR · DETECTED · VALID**

{"HC-06": "UNCONSTRAINED, admissible=null, unresolved_region=[x,y]; closure NOT_COMPARABLE_UNCONSTRAINED.", "HC-07": "UNIQUE for [{x:2}], unresolved_region=[y]; original domains and complete three-state region retained by independent harness."}

Independent expectation: {"HC-06": "Four full states with no surviving anchors.", "HC-07": "Three full states with x=2 and free y in {0,1,2}."}

Limits: Bounded synthetic cases do not establish correctness beyond declared input domains. Agreement is not correctness; disagreement alone does not determine which path is wrong.

### MANUS-11-F04 — Loss of selected historical access does not produce historical establishment in bounded controls

**OBSERVED_BEHAVIOR · NOT_DETECTED · VALID**

{"all_initial": "17 locally generated fixture states ESTABLISHED against supplied fixture pin.", "all_removed": "17 HISTORY_UNAVAILABLE with local FILE_MISSING and FOUND_PRIMARY navigation.", "restored": "15 ESTABLISHED; HC-14 CONTRADICTED; HC-15 deliberately not restored.", "native_CLI": "HC-01 ESTABLISHED exit0; HC-14 CONTRADICTED exit0; HC-15 HISTORY_UNAVAILABLE exit0. Exit0 here is output transport, not a historical pass."}

Independent expectation: {"loss": "Unavailable isolated commit objects -> HISTORY_UNAVAILABLE, not historical absence, contradiction or agreement.", "return": "Unmodified pinned state -> ESTABLISHED; injected altered return -> CONTRADICTED."}

Limits: Pins in synthetic repos are constructed known references; their authority comes from controlled fixture creation, not real independent history. Native state lacks environmental WITHHELD annotation; FILE_MISSING describes active filesystem only. Other navigation, external-pin and inaccessible-history mechanisms are untested in MANUS-11.

### MANUS-11-F05 — Both reconstruction and returned history paths survived comparison unchanged

**OBSERVED_BEHAVIOR · NOT_DETECTED · VALID**

{"all_cases": "17 saved reconstruction hashes unchanged after comparison/return attempt.", "HC-03": "Four native difference dictionaries and all four admissible states preserved; independent minimum L1=3.", "scope": "Comparison records both paths; this does not establish either path is functionally correct."}

Independent expectation: {"preservation": "Every pre-return reconstruction hash remains unchanged; keep full region before return and separate history output.", "HC-03": "Four distinct admissible states; discrepancy vectors against all four; minimum numeric L1 distance3."}

Limits: Native closure returns a shallow dict copy of history, not a deep immutable archive; nested mutable histories not tested. Our complete-region artifact preserves free-variable domains that native output does not itself retain. Post-call files, not adversarial in-memory mutation or concurrent writers, were hash-measured.

### MANUS-11-F06 — Empty reconstruction regions distinguish contradictions from domain-limited exhaustion

**OBSERVED_LIMITATION · DETECTED · VALID**

{"both": "Native INCONSISTENT, CLOSURE_DISCREPANCY, admissible=[], differences=[].", "HC-12_diagnostic": "Returned state satisfies arithmetic but violates finite domain."}

Independent expectation: {"HC-05": "x=0 and x=1 is contradictory; zero states within or outside numeric domain.", "HC-12": "x+y=3 has no pair within {0,1}², but returned (2,1) solves it outside declared bounds."}

Limits: No distance to an empty set is defined; empty differences are not zero discrepancy. INCONSISTENT is bounded to declared enumeration. No unrestricted impossibility conclusion warranted.

### MANUS-11-F07 — Injected incorrect-anchor and changed-return controls have discriminating explanations

**OBSERVED_CONTROL · DETECTED · VALID**

{"HC-13": "Native original region has three states and discrepancy; separate corrected-anchor probe has four states including (2,1). Original results unchanged.", "HC-14": "Native provenance CONTRADICTED and closure discrepancy for x3 vs2. Original pinned and altered returned histories retained."}

Independent expectation: {"HC-13": "Intentionally wrong sum=2 excludes true fixture (2,1); changing only anchor to independent sum=3 in a separate diagnostic makes it admissible.", "HC-14": "Changing returned x from2 to3 should produce historical byte contradiction and closure discrepancy against preserved unique (2,1)."}

Limits: Synthetic causes are known by construction; these controls do not attribute real reviewer failures to these causes. Separate diagnostic anchors are not expectation corrections; original expectation record remains unchanged.

### MANUS-11-F08 — Genuine archive and starting-reference file versions disagree without enumeration error

**OBSERVED_HISTORICAL_DISCREPANCY · DETECTED · VALID**

{"native": "HC-17 UNIQUE at archive digest; CLOSURE_DISCREPANCY at starting digest.", "investigation": "Archive bytes exactly match actual Git 9bdf54c source. Allowlisted source diff identifies NOT_DECLARED addition and default changes; path-history commit4d62424d0f8b81ecb02b55be6587334afcdcd784 lies between archive and start. Starting and frozen selected file bytes agree."}

Independent expectation: {"byte_anchor": "Surviving archive SHA256 cbf631ce7a9867f4e07291dc0e24a2197ba1ffe7a093f317b288013f0a158f01.", "starting_reference": "Starting and target selected envelope bytes SHA256 c03c5349807d5ddb8f9284c157c53086945c46cda29d66b892616de2b4bf7d21.", "closure": "The archive-selected candidate must be unique and disagree with later starting-reference digest; no claim either source behavior is correct."}

Limits: Byte identity alone does not establish functional correctness or applicability of archived anchors to newer history. Subject archive pin and user historical pin are declared references; independent legitimacy not proved. No native envelope behavior executed in this historical-byte case.

### MANUS-11-F09 — No-return control leaves closure unknown rather than establishing historical agreement

**LIMITATION · UNKNOWN · CONDITIONAL**

{"native": "NO_HISTORY; reconstruction remains four-state underdetermined region. Historical .git deliberately remains withheld."}

Independent expectation: {"expectation": "With history unavailable, native NO_HISTORY; no complete historical-return cycle or agreement may be asserted."}

Limits: This one negative control deliberately does not complete step7. Sixteen other cases complete steps1-10. Missing comparison history is not absent historical evidence outside active directory.

No unqualified confirmed defect is asserted. HC-08/16 directly reproduce domain-erasure by constrained projection, and HC-09 directly reproduces missing/null conflation. Whether those are contract violations depends on the full-state closure claim and historical input-completeness boundary; those interpretations are explicitly conditional. The observed behavior is not uncertain. Native projected uniqueness should not be presented as full-state uniqueness.

## Discrepancy measurement and explanation

HC-03 preserves four vectors against all four sum=3 states; the independent minimum L1 discrepancy is3. HC-04 has a one-unit x discrepancy. HC-05 has contradictory anchors and an empty reconstruction region, so an empty differences list is not a zero discrepancy. HC-12 is bounded search exclusion: (2,1) solves sum=3 outside{0,1}². HC-13’s wrong-anchor control is explained by the deliberately injected sum=2; a separate sum=3 diagnostic includes returned history without overwriting the original region. HC-14’s altered historical return is independently contradicted by its pinned bytes. HC-10/11 distinguish out-of-domain and missing-key returned states; neither disagreement alone proves reconstruction error.

The genuine source-byte case HC-17 reconstructs the preserved9bdf54c archive candidate, while returned starting79e775c bytes are different. The archive SHA256 is `cbf631ce7a9867f4e07291dc0e24a2197ba1ffe7a093f317b288013f0a158f01`; starting and target selected-envelope SHA256 is `c03c5349807d5ddb8f9284c157c53086945c46cda29d66b892616de2b4bf7d21`. Archive bytes match the actual9bdf Git blob; an allowlisted source diff shows NOT_DECLARED/default changes, with path-history commit `4d62424d0f8b81ecb02b55be6587334afcdcd784` between archive and start. This is genuine historical version disagreement, not proof of reconstruction error and not a functional-correctness verdict. The archive is subject-provided and the starting pin user-supplied; authority and applicability remain conditional.

## Coverage and detection limits

`COVERAGE_REGISTER.json` gives persistent function/branch IDs and source lines, actual trace arcs, predicate outcomes for same-line constraint filtering, and returned determination-tag evidence for ternaries. All eight primary executable files receive an AST inventory; runtime coverage outside reconstruct/provenance is NOT_TESTED in MANUS-11. Line hits do not establish branch or semantic correctness. Alternatives/search/fallback-tree, missing/no pins, unreadable manifests, unavailable-dependency exceptions, nested mutation and wider state spaces are explicit untested regions.

Seventeen pre-return reconstruction hashes remained unchanged. Complete finite regions were preserved by the independent harness; native unresolved-variable names alone do not preserve their domains. Nested mutable objects and concurrent writers were not tested. Python3.8 and other runtime/OS environments were not executed.

## Final attestation

1. **Acquired:** supplied source/work orders/frozen metadata, read-only local Git metadata, selected allowlisted historical envelope bytes. Full history bundle was available but not needed; no reviewer blobs interpreted.
2. **Independently inspected:** reconstruction/provenance source and declared interfaces, anchor/contract source, selected archive; static AST coverage inventory for all8 instrument modules.
3. **Independently executed:**17 isolated reconstruction and closure cases, local fixture Git/provenance before loss and on return,3 genuine native CLI controls, separate wrong-anchor diagnostic and allowlisted real-file Git comparison.
4. **Independently derived:** complete finite Cartesian regions, projected regions, arithmetic uniqueness/contradictions, exact membership and discrepancy vectors/minimum distances. Cryptographic equality checks establish scoped byte correspondence only.
5. **Inaccessible/withheld:** Phase2 reviewer reports/raw/expectations and other investigators’ outputs were not accessed; HC-15 history deliberately remained withheld from its worker.
6. **Exposed before expectations:** full work-order counts/correction IDs/zero corrected-mismatch claim and source-embedded expectations/prior-review statements; exact locations in provenance.
7. **Reported findings reproduced:** NOT_ASSESSED; forbidden reviewer-result material was not read. Source claims are not promoted to independently reproduced reports.
8. **Reported findings contradicted:** NOT_ASSESSED for the same reason. Frozen comparison metadata independently shows3 commits/38 added/1 modified; earlier work-order comparison of2/32/1 corresponds to an earlier boundary, not an assumed false report.
9. **Instrument failures:** no crash in bounded calls; full-state certification cannot be inferred from native projected closure/uniqueness, and missing-key/null behavior is reproduced with conditional contract interpretation.
10. **Unresolved assumptions:** full-state versus projected-state closure, historical-state schema completeness, external-pin/archive authority/applicability; open source C-05/C-08/C-12 not settled here.
11. **Survived loss:** finite reconstruction from surviving independent rules; navigation/local missing-file classification and explicit HISTORY_UNAVAILABLE.
12. **Underdetermined reconstructions:** constrained HC-02/03/10/13/15; complete free-variable alternatives additionally HC-06/07/08. No chosen representative was substituted for the region.
13. **Historical-return discrepancies:** native discrepancies HC-03/04/05/10/11/12/13/14/17; projected/full-region disagreements HC-08/09/16. Each has a preserved cause/scope diagnostic, not a reviewer-majority resolution.
14. **Before closure:** settle explicit schema/scope with predeclared discriminating fixtures, state archive version applicability, restore HC-15 if closure is requested, then separately authorized Phase2 reconciliation.

## Artifacts and reproduction

Primary structured records: `ASSESSMENT.json`, `HISTORICAL_CLOSURE.json`, `FINDINGS_REGISTER.json`, `COVERAGE_REGISTER.json`, `PROVENANCE.json`, expectation originals/freeze/corrections. Executed probe versions, fixtures, raw commands/streams and local fixture histories are retained. `SHA256SUMS` covers the package except itself.

Safe replay: `cd /home/ubuntu/method-layer-resilience-02/phase1/MANUS-11 && PYTHONDONTWRITEBYTECODE=1 python3 -B probes/replay_cycles.py`. It creates a unique new replay raw subtree and new isolated Git directories, without rewriting original results or expectations. `prepare.py` intentionally refuses to overwrite original expectation files.

### Final validation addendum

The safe replay was executed in a fresh isolated subtree: the same17 case results and preservation checks matched the original run, giving34 case executions but only17 distinct independently expected cases (32 completed return cycles across repetitions). This is repeatability evidence, not added independent coverage. See `raw/replay_comparison.json`. The initially truncated middle of `FROZEN_TARGET.json` was fully read after expectation freeze; it contains acquisition metadata and filenames, not interpreted reviewer bytes. All required finding fields/raw references and the original expectation hash were validated.
