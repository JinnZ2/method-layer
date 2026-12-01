# MANUS-08 — Phase 1 harness sensitivity investigation

**Status: PROPOSED — HOLD MERGE.** Frozen target: `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`. Starting target: `79e775c7d171fa5bf74a34ca64b1299109537074`. This package is confined to work-order section 12. No Phase 2 reconciliation, implementation repair, publication, commit or merge was performed.

## Result and scope

The ten requested mutation classes were implemented in retained isolated copies. Independent checks discriminated every exact injected mutation from its corresponding nonmutated control. That statement is **not** an aggregate pass, an exhaustive defect-class score, or a claim about real PR50 correctness.

Native sensitivity was narrower. The native `mutation_check.py` exit/assertion signal detected the always-agree injection, but not the other nine mutations in this campaign. Native `resilience_tests.py`, using independently frozen fixtures rather than withheld official fixtures, detected always-agree history, suppressed circularity, inflated shared-path independence, truncated reconstruction states and suppressed unresolved classifications. It did not reject pin neglect, missing-copy suppression, baseline execution skipping outside its own invocation scope, effective-expectation substitution or comparison-field omission under the standard independent fixtures. The native `pr50_probes.py` CLI reported observations but supplied no mutation-rejection assertion: all synthetic variants exited 0.

An important distinction: replacing only the **effective** expectation dictionary made native resilience exit 0 against a known-wrong fixture, but its preserved original snapshot still printed one original mismatch. A separately retained variant overwrote both in-memory expectation snapshots; then both printed mismatch counts were zero and the exit remained 0. The external frozen expectation and input fixture bytes stayed unchanged throughout. This demonstrates the value and limit of the original-snapshot diagnostic; it is not evidence that the frozen implementation itself made either substitution.

The structured [assessment](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/ASSESSMENT.json), [finding register](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/FINDINGS_REGISTER.json), [coverage register](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/COVERAGE_REGISTER.json) and [provenance register](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/PROVENANCE.json) preserve the evidence and qualifications.

## Independence and expectation freeze

The complete supplied work order was read before expectations. It exposed the reported comparison counts, correction IDs and corrected-zero-mismatch claim. Permitted implementation and contract inspection additionally exposed source-embedded outcomes, correction rationale and historical observations. Exact file/line ranges are retained in `EXPECTATIONS_ORIGINAL.json` and `PROVENANCE.json`. This investigation is neither fully blind nor statistically independent.

No reviewer reports, conclusions, raw results, official `ar_expected.json` or `ar_expected_corrections.json`, or other investigator outputs were read. Reviewer path names and Git change metadata were inspected, not reviewer file contents. The full supplied frozen metadata JSON was parsed; its lengthy first viewer return was truncated and this is disclosed in the exposure record.

Before any subject import or runtime probe, [original expectations](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/EXPECTATIONS_ORIGINAL.json) were written and [frozen](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/EXPECTATIONS_FREEZE.json) at **2026-12-01T14:23:13.620369+00:00**, SHA-256:

`54a58f067ca16670308a38b7237c23b0e0d9b95017d5890b4b5410653cf66e28`

The current original file still has this hash. [Expectation corrections](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/EXPECTATIONS_CORRECTIONS.json) are empty. Deliberately wrong negative-control fixtures are separately named fixtures, not expectation corrections.

Independent expected behavior came from: byte correspondence to a synthetic caller-held commit; a closed graph cycle; the declared non-AXIOM-node intersection rule; independent finite Cartesian enumeration; a comparator's mandatory mismatch against an immutable incorrect expectation; and observable subprocess invocation. The projected-state interpretation for unconstrained variables and the graph independence rule are explicitly conditional, not settled general contracts.

## Operating conditions and preserved evidence

There were **60 outer execution records**: the initial 48; eleven repeated direct runs using an independently implemented Git-world builder; and one additional complete expectation-overwrite challenge. Internal AR worlds and individual traced lines are not counted as independent cases. All requested mutations, a second expectation-overwrite variant, nonmutated copies and deliberately wrong-fixture controls are retained.

Execution used Python 3.12.3, Git 2.43.0 and Linux aarch64. All new probes use the standard library. `PYTHONDONTWRITEBYTECODE=1` and `sys.dont_write_bytecode=True` were set. All temporary worlds, clones, markers and writes were confined to the unique `MANUS-08` scratch directory. Python socket operations were denied by an audit hook, and instrument subprocesses were restricted to Python and local Git commands, rejecting Git network commands and nonlocal clone sources. No dependency installation, repair or synthetic network request occurred. This is not a measured OS network-namespace isolation claim.

The outer subprocess limit was 180 seconds per execution; native provenance's own limit was 60 seconds and native PR50's was 900 seconds, bounded by the outer limit. No subject execution timed out. The first campaign driver exceeded the terminal's 300-second wait while still making progress; it continued and completed. A trace-adapter performance optimization was made during that campaign, with the prior executable version retained. A later direct-fixture independence improvement also retained the previous executable. One failed editing attempt made no replacement and is logged; no runtime harness failures or expectation corrections were concealed.

Initial direct byte-history worlds were created by subject `resilience_tests.build`; this dependency is not concealed. Every direct variant was then repeated with `probes/independent_world.py`, which independently creates commits, bytes, manifest and archive fixtures. The same discriminating outcomes were reproduced. Independent predicates and the Cartesian reference enumerator never called subject reconstruction or its constraint converter.

Native scripts' commands, complete captured stdout/stderr, return codes and actual line/line-arc traces are in `raw/`. Native harnesses delete some of their ephemeral worlds by design; their executable input builders, independently supplied fixture bytes and full command/output transcripts remain preserved. The independent worlds and PR50-shaped repositories themselves are retained.

## Mutation coverage by defect class

In the table, **D** means the native exit/assertion signal rejected the exact mutation relative to a control, and **ND** means that signal did not reject it in the stated campaign. ND is scoped: it may mean the harness never exercised the mutated operation, rather than that it exercised a discriminating case and ignored it. `pr50_probes.py` is a reporting script without such rejection assertions. Its synthetic literal historical pin is deliberately unavailable, so the table does not assess real PR50 historical correctness.

| ID / exact injected defect | Independent evidence | `mutation_check` | `resilience_tests` | `pr50_probes` |
|---|---|---|---|---|
| M01 Always report historical agreement | Edited copy and updated manifest returned `ESTABLISHED`, rather than externally pinned `CONTRADICTED` | D, exit 1 | D, exit 1 | ND, exit 0 |
| M02 Ignore external pins; use manifest pin | Distinct caller pin to changed bytes was ignored; archived original returned `ESTABLISHED` | ND, exit 0 | ND, exit 0 | ND, exit 0 |
| M03 Ignore missing evidence | Missing copy with intact manifest returned local `AGREE` and historical `ESTABLISHED`, not `FILE_MISSING` / `INCOMPLETE` | ND, exit 0 | ND, exit 0 | ND, exit 0 |
| M04 Suppress circular dependencies | Closed A→B→A loop lost its cycle and reported `GROUNDED` | ND, exit 0 | D, exit 1 | ND, exit 0 |
| M05 Count shared paths as independent | Two paths to the same non-AXIOM premise returned 2 independent paths instead of 1 | ND, exit 0 | D, exit 1 | ND, exit 0 |
| M06 Discard admissible reconstruction states | Truncation retained only `(0,2,0)`, dropping `(1,1,1)` and changing determination to `UNIQUE` | ND, exit 0 | D, exit 1 | ND, exit 0 |
| M07 Suppress unresolved classifications | Declared assumption Q lost unresolved membership and reported `GROUNDED` | ND, exit 0 | D, exit 1 | ND, exit 0 |
| M08 Skip execution while reporting success | Nonmutated PR50 baseline stub ran four times; mutation printed baseline success four times with **zero** invocations | ND, exit 0 | ND, exit 0 | ND, exit 0 |
| M09 Replace expected with observed | Known-wrong fixture returned exit 0; effective-only overwrite still printed original mismatch 1; both-snapshot variant printed 0/0 | ND, exit 0 | ND by exit; original diagnostic partly detects first variant | ND, exit 0 |
| M10 Omit required comparison field | Sole `unresolved_region` mismatch was skipped; direct comparator returned 0, not 1; native challenge exited 0 | ND, exit 0 | ND, exit 0 | ND, exit 0 |

The independent M08 detector is the retained external invocation marker and its frozen count expectation, not the direct provenance/graph test bundle. The independent M09 detector is the known-wrong-fixture required-failure assertion outside mutable native expectations; the direct comparator is unchanged by this main-only mutation. Those distinctions prevent attributing detection to a check that did not detect the fault.

### Nonmutated and must-fail controls

The nonmutated independent semantic bundle had zero disagreements with its frozen checks. Native mutation control returned 0 and printed `HISTORY_UNAVAILABLE` for its history-blind internal mutation, `ESTABLISHED` for its always-match internal mutation, and `CONTRADICTED` for its unmutated AR02 control. Native resilience with the independent fixture returned 0. Native PR50's baseline sentinel recorded four actual invocations and returned 0 on the synthetic source.

A separately retained fixture deliberately changed intact AR12 historical expectation to `CONTRADICTED`. The nonmutated native resilience harness returned **1**, demonstrating real failure sensitivity to that mismatch. Effective-only M09 substitution returned **0** with one original-snapshot mismatch printed; the complete substitution variant returned **0** with both counts zero.

Another separate fixture deliberately changed AR09's unresolved-region expectation from `["z"]` to `[]`. The nonmutated harness returned **1**. Omitting that comparison field returned **0**. These are same-fixture discriminating controls, not post-observation adjustment of original expectations.

## Coverage and detection limits

The coverage register has persistent frozen-source IDs for functions/lambdas and structural decisions in the three assigned harnesses and four runtime support modules. Nonmutated controls supply actual traced line sets, call evidence and line-to-line arcs. Mutated traces are separately retained because inserted lines invalidate direct mapping to frozen line numbers. Child `anchors.py` invocation has stdout and return-code evidence but no internal line trace.

A distinct-line arc into an explicit body is recorded as observed arc evidence, not as semantic correctness. Same-line branches, short-circuit decisions, expression branches, comprehension internals and unobserved exception paths are not claimed measured. Untested statement-start lines and unmeasured outcomes are explicitly listed; the register's identifier count is not a coverage score.

Official correction application was NOT_TESTED: no correction file was supplied to isolated native runs, and no independent correction was needed. Real PR50/Simulators correctness, Python 3.8, runtime interruptions, unreadable/malformed-input error handling and comprehensive other-instrument areas were NOT_TESTED for stated scope/capability reasons. No semantic independence of differently named premises was tested; M05 uses the identical declared premise Q.

The graph's non-AXIOM intersection rule is a declared, PROPOSED structural rule. It is not evidence of statistical or epistemic independence. The exact reconstruction test fully constrains all three variables, so its two-state expected set does not rely on resolving the open projected-versus-expanded representation question.

## Behaviors, defects and open contracts kept separate

**Observed behavior:** the native reporting and rejection boundaries above, plus independently detected induced faults. **Confirmed frozen implementation defects:** none asserted solely from these mutations. Injected defect behavior is real runtime evidence in modified copies; it is not evidence that the immutable source contains the injected defect. Missing native discriminating coverage is reported as a sensitivity boundary.

**Open contracts:** C02/C10 concerning nonexecution exit policy remain unresolved. Actual absence of baseline invocation can be measured without silently choosing an exit-code policy. C05 concerning semantic node identity remains open; the shared-Q test does not settle it. Whether native harnesses must internally detect their own mutable comparator/code corruption, or whether external immutable-oracle monitoring is required, remains a separate unresolved integrity requirement. These require declared requirements or discriminating fixtures before closure.

## Independent target metadata check

Read-only Git commands independently confirmed frozen HEAD and parent `d7009efa285d16213b697de2a996ce2ed1de05ad`. At the frozen target, the starting-to-target range contains **3 commits, 38 added files, 1 modified file and 0 deleted files**. Therefore the work order's reported interim two-commit/32-added comparison is not the comparison at this later frozen SHA. This is metadata, not a preservation or reviewer-content interpretation. Seven copied source files had identical before/after hashes. Whole historical preservation-register completeness is outside this assignment.

## Reproduction and artifact navigation

The [campaign probe](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/probes/campaign.py) builds a new unique campaign directory, independently supplies fixture JSON and preserves native and direct executions. The [follow-up probe](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/probes/followup.py) repeats direct probes with the independent builder and retains the second expectation-overwrite challenge. The [execution adapter](/home/ubuntu/method-layer-resilience-02/phase1/MANUS-08/probes/execute_case.py) supplies network restrictions, subprocess capture and conservative tracing.

```bash
cd /home/ubuntu/method-layer-resilience-02/phase1/MANUS-08
PYTHONDONTWRITEBYTECODE=1 python3 probes/campaign.py
PYTHONDONTWRITEBYTECODE=1 python3 probes/followup.py
```

These are executable reconstruction commands. For immutable evidence review, use existing `raw/campaign.json`, `raw/followup.json` and their referenced transcripts rather than rerunning into existing raw names. Individual exact native argv/cwd/fixture references and per-finding reproduction instructions are retained. Use a new raw prefix for standalone execution; use a fresh marker or invocation-count delta when repeating a PR50 sentinel test. No command modifies the frozen source or repository.

## Final attestation

1. **Acquired:** supplied source-only view, full work order, independence plan and frozen target metadata; local frozen Git metadata. No new network acquisition.
2. **Independently inspected:** the three assigned harnesses, provenance/dependency/reconstruction support and anchor child source, plus allowed contracts. No reviewer files or other investigators' results.
3. **Independently executed:** 60 retained outer records, all ten requested mutation classes, a second M09 variant, native harnesses, nonmutated and wrong-fixture controls; actual baseline invocation measured using a synthetic local stub.
4. **Independently derived:** expected caller-pin byte distinctions, graph cycle and shared-node merging, the two-state finite reconstruction set and mismatch/invocation requirements. Conditional premises remain explicit.
5. **Inaccessible or withheld:** official fixtures, reviewer conclusions/raw logs and other investigator results by Phase1 boundary. Python 3.8 unavailable; real Simulators operation not acquired/tested here.
6. **Exposed before freeze:** complete work-order claims and source/contract embedded expectations, exact file/line exposure retained. Full blindness and statistical independence are not claimed.
7. **Reported reviewer findings reproduced:** NOT_TESTED; reviewer evidence withheld. Running source-embedded native scenarios is not reconciliation.
8. **Reported reviewer findings contradicted:** NOT_ASSESSED for the same reason. The frozen comparison metadata differs from the work order's interim count, independently observed.
9. **Investigative instrument failures:** precise injected faults escaped the native scoped rejection signals described above. No confirmed frozen defect or aggregate instrument-failure verdict is asserted.
10. **Unresolved assumptions:** exit policy, semantic premise identity, comparator-integrity responsibility and projected-state representation outside the fully constrained direct example.
11. **Operations surviving lost historical access:** native independent-fixture AR03/AR05 produced the frozen bounded classifications while reconstruction continued where anchors remained; this is a control observation, not comprehensive acquisition-route resilience.
12. **Underdetermined reconstructions:** the intact finite three-anchor domain retained `(0,2,0)` and `(1,1,1)` in controls; losing A3 left z explicitly unresolved. Truncation mutation dropped a real admissible state.
13. **Historical return discrepancies:** NOT_TESTED as a complete remove/restore cycle; native AR08 conflict/control executed, but MANUS-11 closure investigation is outside this assignment and its results were not read.
14. **Necessary before closure:** preserve this Phase1 record; perform authorized Phase2 official-fixture reconciliation; settle only supportable open contracts; add discriminating pin, missing-copy, invocation and comparator-integrity checks if required. HOLD MERGE remains in effect.
