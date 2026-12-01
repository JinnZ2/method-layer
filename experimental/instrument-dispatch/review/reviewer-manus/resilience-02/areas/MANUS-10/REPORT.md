# MANUS-10 — Phase1 contract correspondence
# HOLD MERGE

Frozen target: `dbb7fbf4e576b0556e215f27c0a57ca7a714f050`. Starting revision: `79e775c7d171fa5bf74a34ca64b1299109537074`. No publication, commit, source repair or Phase2 reconciliation was performed.

## Bounded result

Independently inspected C-01–C-16 and the owned structural checker/selftest. Executed **71 independent synthetic cases**, six untraced native commands and three additional native trace commands using Python 3.12.3 and standard-library dependencies only, in a unique local copy under this investigator directory. Network calls were denied in the synthetic Python environment. Original expectations were frozen before the first subject import at `2026-12-01T14:23:26.026724+00:00`, SHA-256 `9b1b38bb66ffd71a59f179522c1d37cf7d4ef9360251f47922916860a3b4a0d2`.

There is no aggregate pass designation. The live register/native selftest exits do not establish semantic correctness or historical settlement. One source entry is SETTLED (C01); fifteen remain OPEN. This audit leaves every OPEN entry unresolved and does not independently re-close C01.

## Confirmed scoped defects and corrected oracle

**MANUS-10-F02 — Structured outcome discrimination.** The native checker accepts two equal JSON mappings whose insertion order differs, and exits 0 (`raw/native_K16.stdout`, `.exit`; `fixtures/K16.json`). The independent mapping-equivalence oracle expects refusal because they do not discriminate readings. This is a confirmed gate defect under structured-JSON outcome identity; a deliberately byte-order-sensitive textual contract would be a different, explicitly conditional scope. The fixture preparation originally sorted JSON keys, losing the insertion-order distinction. The executable fixture restores the predeclared ordering without changing mappings or expected refusal, and is retained.

**MANUS-10-F03 — Documented exit behavior.** In unchanged `baseline_check.main`, a synthetic recovered comparison consisting entirely of skipped cases exits 0, as does a corrected+skipped mixture, although rows are `NOT_DEMONSTRATED`. The docstring promises exit 0 only when every case is CORRECTED and exit 1 when some case is not demonstrated. The implementation subtracts unexecuted rows before its error decision (132–138). Wrong-output and corrected-only controls produce exit 1 and 0 respectively. This is a reproduced main/classifier contract mismatch through a controlled comparison seam, not an end-to-end production occurrence claim or a general settlement of open C02.

**MANUS-10-F01 / EC01 — Null expectation ambiguity.** K14 and native CLI accept A:null and B:positive. The original oracle expected refusal, but that was overstrong: a nested null could denote an intentionally expected JSON-null output rather than omitted expectation, and the schema does not distinguish them. The separately justified EC01 changes adjudication to UNRESOLVED, not expected acceptance. Original expectations and raw original mismatch are unchanged; a null acceptance is not labeled a confirmed defect.

## Contract register correspondence

| Contract | Source status | Cases / investigation | Independent disposition |
|---|---|---|---|
| C-01 | SETTLED | B01 | DECLARED_SETTLED_NOT_INDEPENDENTLY_RECLOSED |
| C-02 | OPEN | B02, B03, B04, B05, B06, D01, D02, D03, D04 | UNRESOLVED |
| C-03 | OPEN | D01, D02, D03, D04, D05, T10 | UNRESOLVED |
| C-04 | OPEN | D05, I04, T10 | UNRESOLVED |
| C-05 | OPEN | I01, I02, I07 | UNRESOLVED |
| C-06 | OPEN | I03 | UNRESOLVED |
| C-07 | OPEN | T06 | UNRESOLVED |
| C-08 | OPEN | T03, T04, T05, T08, T09 | UNRESOLVED |
| C-09 | OPEN | Static only; drift runtime NOT_TESTED | UNRESOLVED |
| C-10 | OPEN | D06, D07, D08 | UNRESOLVED |
| C-11 | OPEN | D09, D10 | UNRESOLVED |
| C-12 | OPEN | I04, I05, I06, I08, T01, T02 | UNRESOLVED |
| C-13 | OPEN | T07 | UNRESOLVED |
| C-14 | OPEN | I09 | UNRESOLVED |
| C-15 | OPEN | T11 | UNRESOLVED |
| C-16 | OPEN | D08, I10 | UNRESOLVED |

### Six particularly requested semantics

**Exit-code semantics:** checker refuses structural errors with exit 1 and its selftest flag exits 2; baseline unresolved seam exits 3. Native live checker/selftest exit 0 describes only their own predicates. B02/B03 show the documented skipped-exit discrepancy; C02 general policy remains OPEN.

**NOT_EXECUTED:** tested no adapter, insufficient input, missing dependency and depth-limit cases retain a separate applicable-unexecuted section with no manufactured envelopes. Adapter exceptions retain no finding/outcome, and the observability guard downgrades unobservable absence to EXCLUDED with an unresolved note. Routing evaluate can still label an unexecuted applicable instrument correct; this follows its routing-only description, so C10/C16 remain questions rather than automatic defects.

**Evidence sufficiency:** a declared grade/source label is not a retrieval or sufficiency measurement. Empty-cell MEASURED_ABSENT layer yields absence of *assertion-vs-grade disagreement*, not independently measured target absence. Discarded source-labelled evidence can invalidate in the implementation, but C13 remains unresolved. The declaration-only Boolean model contains counterexamples to exists AND scope AND criteria; C12 criteria are not settled by it.

**Timebase compatibility:** v=2, a=1 is impossible under offset 0 but admissible under offset -1. Equal dates count as fresh in the tested path; a future calibration start is not consulted; month-only dates raise ValueError; future observations are UNRESOLVED. C07/C08 policy alternatives remain open. No measured real clock compatibility or Python3.8 date behavior is claimed.

**Identity correspondence:** RI01 adapter groups declared label intersections, not independently established origin identities. Same label collapses and different labels remain separate. A partial collapse is retained under UNKNOWN when another source lacks declarations. Two graph IDs for one underlying statement count two structural paths. Canonical per-node arithmetic was stubbed, not executed. C05/C06 are unresolved.

**Subject-defined classifications:** dims echoes EVALUATED/ESTABLISHED/UNIQUE classifications, and false_verification with an empty truth mapping returns False. This cannot verify classification semantics or routing completeness. A comments-only lexical trigger causes detect_ok=True in the correspondence heuristic, exposing a limit on interpreting it as behavioral condition capability; C14/C16 remain open.

## Anchors and resilience conclusions that depend on open contracts

| Anchor application | Open contracts / extra conditions |
|---|---|
| CA01 at PR50 | C03, C04 and subject finding vocabulary; sensitive-absence exception requires sensitivity and truthful evidence |
| CA02 at PR50 | C05 and actual identity-scheme applicability |
| CA03 at PR50 | C08, compatible timebase/offset; imprecise dates additionally implicate C07 |
| CA04 at PR50 | C03 and subject execution/output vocabulary; retrieved-record truth premise is not self-proving |
| CA05 at PR50 | C02 and corrective-case defect/expected_established schema; expected correct output must be independently grounded |
| CA06 at PR50 / positive sufficiency | C12 and subject grade vocabulary, scope match and independently justified criteria |

These source dependency edges were checked against contract questions and call paths, not adopted merely because dependency_map/register assertions name them. Core finite nonimplication relationships are not the same as PR50 application. Positive sufficiency remains unresolved even when declaration-only insufficiency has a counterexample.

AR01–05/11/12 synthetic byte correspondence is conditional on script-held historical pins and declared file scopes; it does not by itself settle evidence authority/applicability/sufficiency. Real pr50_probes baseline reports additionally depend on C01 recovery and C02 exits. AR06/07 independence is graph-structural and depends on node identity/type declarations (C05/C12). AR08/09 finite reconstruction membership need not consume a C01–C16 contract for arithmetic itself, but real-world applicability of declared constraints still needs justified premises/criteria. AR10, dimensions and false-verification interpretations rely on subject classifications and explicit truth flags. The original AR runner, official expectations and H-controls were not executed/reconciled here.

## Coverage and operating limits

`COVERAGE_REGISTER.json` gives stable relative-path/function/line and If IDs, actual call/line/edge evidence from sys.settrace, and explicit untested functions, regions and paths. The owned selftest ok/reg functions and native checker main/load/check were additionally traced. No line-execution percentage or aggregate correctness metric is claimed. Short-circuit operands, comprehensions, loop exhaustion and exception route coverage are not separately measured; they are explicitly NOT_ASSESSED.

Canonical Simulators implementations were not acquired. Clock and redundancy API stubs, synthetic lexical module seam and baseline compare seam are explicitly conditional. Full archive/Git acquisition, historical return/reconstruction closure, arbitrary malformed register types, permission failures, interrupted/resource-limited execution and Python3.8 are NOT_TESTED by this bounded assignment. All scratch files/copies remain inside MANUS-10.

## Independence, preservation and prior exposure

This is not blind and does not establish statistical independence. The complete work order exposed historical comparison counts, correction identifiers and a reported zero corrected-mismatch claim. Permitted source exposed embedded expectations and historical snippets; exact file/line exposure is registered in PROVENANCE.json, including register C01 expected/basis lines, selftest assertions, anchor fixture literals, baseline controls and resilience source correction logic. No withheld official expectation fixture, reviewer report/raw log or other investigator output was opened. Reading allowed source declaration registers after freezing did expose their claimed statuses and runtime claims; these are labeled source exposure, not independent reproduction.

Read-only Git metadata independently confirms frozen HEAD/parent, non-shallow history and 157 available commits. Current frozen-target comparison is 3 commits, 38 added files and one modified file with 2 additions/0 deletions; the supplied two/32 observation refers to an earlier commit in metadata, not current target. Source hashes before/after agree, and inspected permitted source bytes match frozen Git hashes. Reviewer bytes were not displayed or interpreted; full 178-file preservation/completeness is outside this investigator assignment.

## Final attestation

1. **Acquired:** permitted local source plus parent-acquired full Git metadata/history; no new network acquisition.
2. **Inspected:** C01–C16 register, checker/selftest and relevant anchor/resilience/dispatch/evidence/time/identity source.
3. **Executed:** 71 independent cases; six native and three additional traced native commands; not full official AR or canonical Simulators runs.
4. **Derived:** JSON mapping equivalence; documented exit implication; label nonidentity and declaration insufficiency counterexamples; compatible-offset ordering; source contract/call correspondence.
5. **Inaccessible/not acquired:** canonical Simulators dependencies; Python3.8 executable; intentionally withheld reviewer/expectation materials.
6. **Exposed before freeze:** full work order and permitted source embedded expectations, specifically recorded in PROVENANCE.json.
7. **Reported findings reproduced:** no reviewer finding reconciliation was attempted; any overlap in source-embedded narratives is not a reviewer-result reproduction claim.
8. **Reported findings contradicted:** none assessed in Phase1. Original K14 own oracle overreach is separately corrected; current-vs-earlier Git count distinction is metadata, not a reviewer behavior contradiction.
9. **Instrument failures:** scoped structured outcome discrimination and baseline documented skipped-exit mismatch. Lexical/grade/routing/clock limitations remain separately conditional/open.
10. **Unresolved assumptions:** fifteen OPEN contracts, C01 independent closure provenance, origin identities, evidence truth/sufficiency, timebase compatibility and valid canonical stub-return applicability.
11. **Loss of historical access:** direct synthetic contract/dispatch/time/identity functions execute in a Git-less copy, but no historical-continuity proof follows.
12. **Underdetermined reconstructions:** reconstruction itself NOT_TESTED in this assignment; no uniqueness claim.
13. **Historical-return discrepancies:** NOT_TESTED; no return cycle executed.
14. **Before closure:** authorized explicit contracts, preserved alternative readings, independent chronological witnesses, canonical dependency acquisition and pre-frozen end-to-end discriminators; Phase2 requires separate authorization/procedure after Phase1 preservation.

## Evidence package

REPORT.md, ASSESSMENT.json, PROVENANCE.json, EXPECTATIONS_ORIGINAL.json, EXPECTATIONS_FREEZE.json, EXPECTATIONS_CORRECTIONS.json, FINDINGS_REGISTER.json, COVERAGE_REGISTER.json; executable probes/, exact independent fixtures/, raw native outputs/exits/traces/results, and retained unique scratch copy. No originals were overwritten and no source was repaired.
