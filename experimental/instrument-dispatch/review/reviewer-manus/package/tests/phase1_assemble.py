#!/usr/bin/env python3
"""One-use evidence assembly; no repository, raw subagent log, or prior-review access."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import os

ROOT = Path('/home/ubuntu/independent_review')
EVIDENCE = ROOT / 'evidence'
OUTPUT = ROOT / 'PHASE1_FROZEN.txt'
NAMES = [*[f'IR-{i:02}.txt' for i in range(1, 8)], 'baseline.log', 'selftest.log', 'clone.log']
EXPECTED = {
    'IR-01.txt': 'f41acebf9fdd0aecce6c3644b4db0cd963bfb0fcdf4248b7927ea61ad51c6986',
    'IR-02.txt': '9e3d568da82af200f139ac869630f1f522c9ec7fb45dceae56bf4c961152e666',
    'IR-03.txt': '63d9b1db823394e7952f6b8bb320171651621262a04756007862654781437f50',
    'IR-04.txt': '5d3ef0ec8ce53d35ee625873123f6832e8c4a522f9f4a893f0bc3d8e11ca1af5',
    'IR-05.txt': '9832a08956ac9d4859200fccb81f0707327743ddba317e7ec8f6d7b241ea43de',
    'IR-06.txt': '17086599e1f06312dc37bc3a046b80e3b137dba681d86e95c292c46aea8a8e7f',
    'IR-07.txt': '48a20bf81663cbcd19e8529b43d29c5ed05d2847eae3f8cbaca71e9968f48a1f',
    'baseline.log': 'a472ee7d7a3c77bdc9beaad5cc9e605a07aeceded38f46517dbb5426a5451af0',
    'selftest.log': 'c4288803124f50719f32dd80aff02f6ac86a70d84a77beb1e1166fba988dbf7c',
    'clone.log': 'dcedfbdcaac994bf88a4bc55381a80974e3b29f8305f60d527ffbd8190d64e0d',
}
inputs = {}
for name in NAMES:
    data = (EVIDENCE / name).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED[name]:
        raise RuntimeError(f'Input changed before freeze: {name}: {digest}')
    inputs[name] = data
freeze = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
core = r'''PHASE 1 FROZEN INDEPENDENT-REVIEW EVIDENCE RECORD
PR #50 / method-layer / experimental/instrument-dispatch
Plain text. Evidence freeze only; no merge approval, Phase 2 comparison, or claim of global correctness.
Freeze UTC: __FREEZE__
User local calendar date: 2026-11-30. Execution/freeze UTC calendar date: 2026-12-01.

READING GUIDE AND AUTHORITY
The concise consolidated core below preserves every independently classified finding, the measured test boundaries, failures, disclosures, and unresolved questions. The integral annex reproduces all seven supplied new reports in full, followed by the exact supplied baseline/selftest/clone logs. That annex is part of this single record, not an assertion that inaccessible logs were reviewed. It retains detailed positive/negative outputs, exact reported commands, UTC dates, reviewed-file hashes, artifact references, and substantive limitations without selective abridgement. Repeated report-level boilerplate is retained to avoid altering any independent author's caveat.

Only the seven new reports and the mandatory baseline/selftest/clone logs supply substantive review evidence here. No repository source, README, first-review file, corrective rationale, PR narrative, test script, or raw subagent result/log was opened by this assembler. Paths to such artifacts in the annex are citations supplied by the independent reports, not assembler access claims. The source reports, their reported executions, and their findings remain distinct from assembly-level reading and hashing. No new execution or research was performed for this assembly.

The assigned parent context is a fresh current task with no prior conversation supplied: only the user work order, governing REVIEW_ORDER_2 and original WORK_ORDER, code, and mandatory baseline/selftest outputs before Phase 1. The governing order exposes correction categories and says an earlier ChatGPT session saw summaries. That describes an earlier session; it is not evidence of memory, access, or prior conversation in the current parent session. Mandatory baseline labels expose implementer defect descriptions. Thus blind means README, first-review reports/findings, and corrective rationale were withheld, not zero exposure to defect categories or implementation comments. The assembler's access-scope deviation and each subagent's inadvertent native-fixture exposure are separately disclosed below.

TARGET PINS AND EXECUTION PROVENANCE
Target method-layer: 4d62424d0f8b81ecb02b55be6587334afcdcd784
Baseline method-layer: 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af
Dependency Simulators: b40dfdee8ee70310c62b712d8c2dc5c172c3f30e
Governing order: cb900b5a26ff06b6c7febf4a9b37fd64e0139854:experimental/instrument-dispatch/review/REVIEW_ORDER_2.md
Governing order SHA256 reported consistently: c2384b7e46aec95630451a72ebe749e7cf2f4b2681f4dc1b408bb7f44586aa06
Original WORK_ORDER target SHA256 reported consistently: 8aaba1537aee1b856989a153377efdbbc58bc2fbf4e5262d9ae35943a95db94b
Clone paths: /home/ubuntu/independent_review/method-layer and /home/ubuntu/independent_review/Simulators

Supplied clone.log begins 2026-12-01T01:56:51Z, records both detached target HEADs, both shallow-state outputs false, and baseline object type commit. All seven reports assert pinned HEADs, clean working trees before/after, and no repository changes. Parent executed Python 3.12.3, Git 2.43.0, cloud Ubuntu sandbox, Linux aarch64. Subagents report -B/PYTHONDONTWRITEBYTECODE=1, explicit SIMULATORS_PATH=/home/ubuntu/independent_review/Simulators, and standard-library harnesses. Reported runtime is Linux 6.18.38+, glibc 2.39. Neither repository was modified; no commit, merge, push, or routing expansion was performed. The assembler did not independently inspect repositories to recertify these statements.

MANDATORY BASELINE AND SELFTEST: EXECUTION, NOT INDEPENDENT ACCEPTANCE
baseline.log prints exactly COMMAND: python3 baseline_check.py at 2026-12-01T01:57:06Z, nine CORRECTED labels, corrected=9/skipped=0/not demonstrated=0, EXIT_STATUS=0, finish in the same UTC second. The nine label-defined transitions, as independently rerun by IR-01, are:
P1-03 PRESENT -> EXCLUDED
P1-04 ESTABLISHED_ABSENT -> EXCLUDED
P1-12 dispatch raised ValueError -> ran=['rc.good']
P1-13 next saw 'TAMPERED', caller holds 'TAMPERED' -> next saw 'orig', caller holds 'orig'
P1-15 UNMEASURED -> MEASURED_ABSENT
P1-16 EXECUTED / ESTABLISHED_ABSENT -> EXECUTION_FAILED / None
P1-18a INVALIDATED_BY_EVIDENCE -> REQUIRES_REVALIDATION
P1-18b INVALIDATED_BY_EVIDENCE -> UNRESOLVED
P1-21 mapping line present: False -> mapping line present: True
The descriptions accompanying these labels remain verbatim in the mandatory-log annex; they are disclosed implementer-selected labels, not adopted independent explanations.

selftest.log prints exactly COMMAND: python3 selftest.py; start 2026-12-01T01:57:06Z, finish 2026-12-01T01:57:07Z. Outputs: exec checks 71 failed 0; detect checks 21 failed 0; skipped (Simulators not reachable) 0; checks 92 failed 0; EXIT_STATUS=0. These are supplied implementer selftest results, not 92 independently chosen controls, not empirical instrument accuracy, and not a replacement for IR-01..07. IR-01 read/reconciled this log but did not rerun or inspect selftest fixtures. These mandatory logs do not encode a complete original shell invocation/cwd/environment; the recorded command strings are preserved exactly, without inventing omitted flags. Independent reproduction commands are in the reports.

FINDING REGISTER: EXACTLY ONE ALLOWED CLASS PER REPORTED FINDING
Allowed classes are confirmed correction; remaining implementation defect; methodological contract question; unmeasured instrument coverage; proposed functionality expansion. Each entry below retains its source class, with no cross-class duplication or reclassification. Repeated cross-obligation observations remain separate independently reported findings; totals are not counts of unique root causes.

IR-01-F1 | confirmed correction | Nine supplied fixture-defined baseline DEFECT -> target CLEAN transitions reproduced, zero skips/errors, byte-identical corrective_cases.py on both sides. Several CLEAN predicates reject the old failure rather than establish one exact replacement. Not global correctness or methodological equivalence.
IR-01-F2 | confirmed correction | Independently authored nested list/dictionary mutation leaks on baseline but not target; passive negative clean on both. Ordinary Python payload/alias and synthetic adapters only, not arbitrary objects, native coverage, or followups.
IR-01-F3 | remaining implementation defect | Actual empty-history Git repository causes BASELINE_NOT_REACHABLE diagnostic but exit 0. No fixture comparison executes in this deliberate control; unavailable history is not a successful reproduction. External CI behavior and network shallow cloning untested.

IR02-F1 | remaining implementation defect | Malformed follow-up [{}] after a successful native vintage call erases parent finding/native output and mislabels parent EXECUTION_FAILED; KeyError: 'type'; routing_failures empty. Healthy root peer survives. Supported boundary injection, not evidence stock adapters naturally produce that event.
IR02-F2 | methodological contract question | Shared envelope validation accepts ESTABLISHED_ABSENT with EXECUTION_FAILED or NOT_EXECUTED and null native/output/evidence. Direct API cases only; normal tested dispatcher failures have null findings. Whether partial findings are permitted outside the dispatcher requires a contract decision.

IR-03-F1 | methodological contract question | Equal raw shared_nodes labels collapse independently assigned different origins; aliases fail to collapse one assigned origin. Qualified-ID controls correctly represent declared relationships. Extra origin_record/display_name are fixture metadata, not promised resolver inputs, so raw-label mismatches do not establish supported implementation defects. Caller responsibility for canonical identity remains unresolved.

IR-04-F1 | remaining implementation defect | After expiry, calibration end replaces the freshness cutoff even when last_verified is later; stale pre-verification safe/crossing readings establish APPLICABLE/INVALIDATED_BY_EVIDENCE. Future last verification is silently accepted. Later-current controls behave correctly.
IR-04-F2 | remaining implementation defect | Missing/impossible/inverted calibration start silently returns APPLICABLE/ESTABLISHED_ABSENT; missing/invalid end refuses. Existing required start/end date validation is asymmetric. Refusal versus explicit unresolved status is a design choice, not grounds to erase the defect.
IR-04-Q1 | methodological contract question | Native clock Registry.due is inclusive on next_check day, while nested assumption revalidation requires the date to have passed. Equality meaning is not explicitly settled by the work order.
IR-04-Q2 | methodological contract question | On calibration-end observation assessed after expiry, inclusive >= freshness gives APPLICABLE although prose says after the interval ended. Date-only contract cannot settle time-of-day boundary semantics.
IR-04-Q3 | methodological contract question | Underivable/malformed optional nested clock leaves aggregate APPLICABLE, while native clock uncertainty is retained only inside native_output and envelope unresolved/revalidation fields stay empty. Conjunctive versus separate clock-axis semantics remain unresolved.

IR-05-F1 | remaining implementation defect | Declared native Relation constructor/can_join yields COMMENSURABLE, but adapter invokes nonexistent Relation.from_dict and fails AttributeError before can_join. No-relation controls execute. One valid bridge, not universal join coverage.
IR-05-F2 | remaining implementation defect | native_output often means replacement adapter summary: ri01 aggregate/per-node wrapper, ri02 Obs metadata omitted, ri06 Layer flags/discard/full record omitted, sourced Sourced/Unrated reduced to PASS/reason. Input NSA adjustment status and locator columns/label also dropped. Dispatcher preserves adapter summary, not original native return. Lossless compare tuple/JoinResult.to_dict transformations are expressly excluded from this defect.
IR-05-F3 | remaining implementation defect | Supplied source/declarant/revalidation evidence never populates explicit envelope evidence_provenance, which stays items=[]/gate=[]. Native citation/revalidation return omissions are not falsely attributed to adapter return mutation. Caller event remains unchanged, but empty envelope provenance is not proof no evidence or gate existed.
IR-05-F4 | methodological contract question | Native Finding object becomes full diagnostic repr text in claim-clock adapter/CLI JSON; text survives, typed code/field/detail access does not. Work order supplies no typed interchange schema; no diagnostic-message loss or clock arithmetic defect asserted.

IR-06 finding 1 | remaining implementation defect | Fault-injected child version-check PermissionError erases completed parent finding/native output, drops followup subtree and child healthy peer, and misattributes routing failure to parent execution. Root peer survives. In-memory mock/synthetic registry, not naturally observed production I/O failure.
IR-06 finding 2 | methodological contract question | Mixed valid payload has detectable frame/citation/vintage discrepancies in separate direct calls but exact-label dispatch routes source/clock/gate only. Upstream event splitting versus payload-wide opportunity detection is not settled; no binding rule proves production missed applicability.
IR-06 finding 3 | methodological contract question | Missing source/operand cardinality inputs become NOT_APPLICABLE rather than unknown/insufficient; missing execution-only frame/as_of inputs are applicable but NOT_EXECUTED:INSUFFICIENT_INPUT. Existing rule behavior is measured; absent cardinality does not establish actual cardinality.
IR-06 finding 4 | unmeasured instrument coverage | Current-rule fixture agreement and all ten IDs executing somewhere do not establish research-domain activation completeness, upstream label accuracy, all semantic combinations/failure graphs, or per-occurrence exhaustive coverage. evaluate() scores applicability, not successful execution/detection.

IR-07-F1 | remaining implementation defect | Missing/undeclared observation/condition/grade/source and empty clock inputs become shared finding UNMEASURED even though native reasons distinguish missing/unobserved from explicit nonmeasurement. evidence_basis still defaults NOT_DECLARED; this is not a defect in that default.
IR-07-F2 | remaining implementation defect | Invalid standalone clock instant with next_check=null retains native CLOCK_NOT_DERIVED diagnostic but adapter emits ESTABLISHED_ABSENT ('clock DERIVED next_check None') without possible due-date comparison. Native DERIVED wording does not support the stronger absence assignment.
IR-07-F3 | remaining implementation defect | Python-dictionary NaN observation is accepted as measured/fresh/within bounds and APPLICABLE/ESTABLISHED_ABSENT. Finite safe/crossed controls work, incomparable string fails. NaN is not RFC-standard JSON; strict producer reachability not asserted.
IR-07-F4 | remaining implementation defect | Actual event source gate PASS/UNRATED never enters explicit envelope provenance items/gate. Direct wrap evidence control proves the field path works if supplied. Generic input_refs/external caller event survive; direct repr storage fidelity is not comprehensively certified.
IR-07-F5 | methodological contract question | MEASURED_ABSENT with NODATA/positive cell or MEASURED_PRESENT without cells receives author-declared grade basis and no assertion/grade discrepancy. Native holds declarations, not truth; cells optional. Stronger demonstrated-measurement interpretation remains unestablished; no inference measurement never occurred elsewhere.

Report-level counts (same class order):
IR-01: 2 / 1 / 0 / 0 / 0
IR-02: 0 / 1 / 1 / 0 / 0
IR-03: 0 / 0 / 1 / 0 / 0
IR-04: 0 / 2 / 3 / 0 / 0
IR-05: 0 / 3 / 1 / 0 / 0
IR-06: 0 / 1 / 2 / 1 / 0
IR-07: 0 / 4 / 1 / 0 / 0
Totals: confirmed correction 2; remaining implementation defect 12; methodological contract question 9; unmeasured instrument coverage 1; proposed functionality expansion 0. Total reported findings 24. IR-01-F1 aggregates nine transitions. Overlaps include parent/followup failure isolation (IR-02/IR-06) and explicit envelope provenance (IR-05/IR-07); independent observations are not discarded or double-described as unique repaired/remaining bugs.

ALL SEVEN OBLIGATIONS: WHAT RAN VERSUS WHAT WAS DETECTED
The annex preserves the exact command for every case group and every provided detailed positive/negative output. No aggregate pass count is substituted for failed/refused/unexecuted cases.

IR-01 (execution 2026-12-01T01:58:07Z through 02:01:32Z; report 02:03:01Z): ordinary and traced baseline comparisons ran four real fixture processes, all exit 0. Baseline DEFECT=9/CLEAN=0/ERROR=0/SKIPPED=0; target DEFECT=0/CLEAN=9/ERROR=0/SKIPPED=0. Both executed corrective_cases.py files are 8167 bytes, SHA256 617ef7aa3ddf5d4a33013090acc217c9170f4959cdb4f9301324a717ad1ed804; identity is source bytes, not every runtime input object serialization. Independently selected nested positive/passive negative controls execute four case runs/eight synthetic adapter calls on both revisions. At 02:00:57Z baseline positive caller_unchanged=false/observer_saw_pristine_input=false; target both true; passive negative CLEAN both. Synthetic verdict controls: DEFECT/CLEAN CORRECTED exit 0; CLEAN/CLEAN, DEFECT/DEFECT, CLEAN/DEFECT, ERROR/CLEAN NOT_DEMONSTRATED exit 1; SKIPPED/CLEAN SKIPPED exit 0. Missing-history control at 02:00:58Z prints BASELINE_NOT_REACHABLE: commit 9bdf54c6bdf6 not in this clone; stderr empty; exit 0; no comparison fixtures run. Native methodological instruments do not execute in the independent synthetic isolation controls. P1-16 correction means proper input refusal, not successful native detection.

IR-02 (environment 01:58:06Z; primary run 02:01:12Z; report 02:03:49.035170Z): 26 dispatcher cases plus 5 envelope API cases; harness exit 0 reproduces adverse observations too. Positive/negative observability controls cover not-applicable, current versus mixed/unknown vintage, disjoint/missing/shared node declarations, TRANSFERS guard versus DOES_NOT_TRANSFER/UNASSESSED, unobserved/unmeasured/measured conditions, register assertion mismatch/match/invalid refusal, all five NOT_EXECUTED reasons, native failure and routing failure with healthy peers, valid/malformed followups, failed/notrun envelopes with absence and validator rejection/clean-failure controls. Exact per-case projections IR02-01..31 are preserved in its annex. Envelope API cases execute no native instrument and observe no absence. Input-supported absence means no supplied discrepancy, not empirical world absence. This report's valid-followup prose versus selected root projection has an unresolved documentation gap discussed below.

IR-03 (02:00:44.197321Z through 02:00:44.306198Z): 7 independent default-registry events, 7 direct adapter calls, 2 native arithmetic controls; process exit 0. All seven declared-token checks and adapter/dispatch native payload comparisons pass, but raw-label collision C01 and alias C03 mismatch constructed origin relationships. C02 distinct qualified IDs EXCLUDED/n_eff=2; C04 common qualified ID PRESENT/n_eff=1; C05/C06 missing declarations UNKNOWN, nominal count not established effective-origin count; C07 explicit empty lists EXCLUDED. Native differently named False/False channels n_eff=1; identically named True/True channels n_eff=2; booleans control arithmetic, not lineage discovery. Other registry instruments are NOT_APPLICABLE for those events.

IR-04 (final 02:02:07.796913Z through 02:02:07.865172Z; report 02:02:40Z): 43 direct revalidate calls; 35 primary dispatcher successes, 7 explicit failures, 1 missing-as_of insufficient-input nonexecution; direct_exceptions=8 including direct None-date control. 37 review-oracle matches, six discrepancies [later_verification_stale_safe, later_verification_stale_crossed, missing_calibration_start, invalid_calibration_start, inverted_calibration_interval, future_last_verification]; all 43 represented dispatch/direct boundaries match. Final shell PROCESS_EXIT_CODE=1 is an actual adverse review result, not a crash. Safe/crossed/threshold-equality, pre-verification/equality, historical/in-calibration/expired/fresh, future safe/adverse, mixed humidity, unobserved/unmeasured/missing-source, invalid/missing dates and valid leap-day controls are preserved. Native before/on/after due and underivable/invalid-anchor clock controls distinguish native operation from aggregate mapping. Initial 40-case harness used object identity and falsely flagged one boundary mismatch; canonical comparison corrected it, intermediate 40/40 boundary matches retained same six review discrepancies, final adds three controls. Initial/intermediate evidence was retained. Baseline temporal source diff read, no baseline execution.

IR-05 (substantive run 02:02:13.187614Z through 02:02:13.307579Z; CLI 02:02:13.388692Z; report 02:05:31.701871Z): 28 independently selected cases across all ten registered adapters: 25 EXECUTED, 2 EXECUTION_FAILED, 1 insufficient-input nonexecution; 27 expected primary outcomes match, native-supported declared bridge fails. Both harnesses and actual dispatcher CLI exit 0, not blanket fidelity approval. Complete per-case original-native -> representation -> envelope -> assessment chains are preserved for source overlap/separation/two groups, vintage mixed/current, frame mismatch/match, citation removed/retained, revalidation crossed/within/optional clock, standalone expired/current/unregistered clock, dependent positive/empty/missing, grade mismatch/match/discard flags/invalid assertion, join mismatch/match/bridge, sourced mismatch/match/missing. Real CLI preserves full diagnostic repr text and native_intact=True, stderr empty. Direct native references reconstruct adapter-translated arguments separately, not call-interception traces; fuller metadata comparisons explicitly separate. All 25 successful adapter tuples equal envelope native_output; hash of null on failure is not native-result preservation. Initial bookkeeping counted failed attempt incorrectly; final changes bookkeeping, not fixtures; initial files retained. Dependent listing has no independent native detection/recomputation operation, even empty list returns PRESENT/REVIEW_LISTED.

IR-06 (final start 02:03:26Z; end 02:03:26.779029Z): 22 independent production-registry fixtures agree with separately transcribed current rules; ten production IDs execute somewhere; final exit 0/148 characterization assertions. Native discrepancy and explicit unmeasured/listing signals are separately reported. N01..N22, M01 deliberate omission/M02 deliberate unnecessary activation, F01 applicability-failure isolation, F02 no-adapter/no-dependency applicable-unexecuted score control, F03 child-version fault and no-fault, R01 ancestry block/R02 different types/R03 depth/R04 sibling controls are all preserved. Root simultaneous revalidation/clock/gate plus invalidation child activates as expected; within-bounds negative emits no child. N12 separately executed unused opportunities are not its dispatch activations. Attempt 1 exit 2 is a real harness manifest-path failure after probes; only nonexistent frames.json metadata fixed to frames/*.json. Attempt 2 exit 0/147 assertions; final adds one explicit applicability-score-versus-execution check/role correction, fixtures unchanged. Failure-fault suite success confirms an adverse boundary, not safe isolation under all faults.

IR-07 (02:01:03.402187Z through 02:01:03.585787Z; report 02:01:49Z): 44 primary cases plus 2 direct envelope checks; harness exit 0; 42 execution attempts, 38 completed, 4 failed, 1 insufficient-input, 1 not-applicable. 33 reviewer expectations met, 11 unmet; some unmet concern declaration-only contract, not all implementation defects. Twelve six-grade/both-assertions cases preserve explicit evidence_basis; NOT_DECLARED envelope default on nine non-grade adapters stays distinct from explicit UNMEASURED; invalid native grade/assertion and missing layer/grade refuse. Finite safe/crossed, explicit unmeasured safe/crossed, missing/undeclared conditions/evidence, NaN/string, valid/invalid instant, source match/mismatch/missing/no-event, grade empty/NODATA/positive-cell, and other limited adapter controls are preserved. Direct measurement_validity INVALID storage is preserved but not a native calibration test; dispatched validity defaults NOT_DECLARED. Native gate detection and direct envelope evidence storage run; dispatch explicit provenance still empty. No failed/nonexecuted primary case counts as detection or establishes absence.

CONTRADICTION RECONCILIATION AND UNRESOLVED EVIDENCE GAPS
Only explicit contradictions resolvable from supplied evidence are reconciled; none is repaired using repository research or first-review comparison.
1. Supplied baseline CORRECTED labels agree exactly with IR-01's independent rerun and file identity checks. Narrow nine-predicate correction claims coexist with remaining failures. No all-correct claim follows.
2. IR-02 says normal tested native outputs distinguish unobserved/unmeasured by native why fields; IR-07 finds the shared finding state conflates them as UNMEASURED. These operate at different representation levels. Native detailed distinctions are retained, shared finding conflation remains IR-07's defect; neither observation is erased.
3. IR-03 origin contract and IR-05 adapter-generated origin summary concern different boundaries. Passing declared-token/native-scalar checks do not establish real-origin identity or original-output fidelity. Qualified fixture IDs are caller-supplied.
4. IR-04's nested unresolved-clock aggregate question and IR-07's standalone invalid-next_check absence defect concern separate adapter/aggregation paths. Native diagnostic retention does not settle whether either stronger shared verdict is justified. Classes remain as independently reported.
5. IR-05's native_intact and adapter/envelope equality pass coexist with native-summary replacement and empty provenance; integrity begins after adaptation. IR-07 corroborates the provenance gap. No conflicting claim of full native fidelity is accepted.
6. IR-06's zero current-rule applicability mismatches/all-ten execution does not conflict with controlled child execution loss or unmeasured ontology completeness. Applicability, successful invocation, and methodological detection are separate quantities.
7. IR-02 prose calls the valid follow-up child executed, while its selected root projection for IR02-25 shows IR02.followup_child NOT_APPLICABLE and omits the nested followup tree. A child may be inapplicable at root and execute within a followup, but the allowed report does not display that nested control record. Child execution is reported by the author, not independently verifiable from the supplied projection; this documentation gap is UNRESOLVED. It does not contradict the directly supplied malformed-parent/native-capture evidence, nor justify inventing a child execution record.
8. Exact model metadata availability differs across subagent self-disclosures. The parent-level family/builder disclosure below governs the parent, not a retroactive assertion about unavailable subagent metadata. No serving variant, builder diversity, architectural independence, or session-memory continuity is inferred.
9. Some reports provide hashes of scripts/raw evidence directly; others only reference external manifests/sidecars. Those unprovided values remain unverified in this assembly. No source/test/raw file was opened or hashed to fill them. All reported source/artifact hashes are retained verbatim in the annex and labeled report-supplied. Assembler independently computes only the ten allowed report/log input hashes below. No hash is substituted for a missing execution or claim.

SEPARATE REQUIRED DISCLOSURES
Parent assistant model/builder/host: OpenAI ChatGPT model family, surfaced as a Manus agent by Manus. Precise model identifier unavailable. No architectural-independence claim from ChatGPT; delegation is not different-model-family review.
Parent session separation: fresh current task; no prior conversation supplied. Earlier session summary exposure mentioned by the governing order is not ascribed to this current session. Before Phase 1, authorized current-task exposure consists of work order/governing order/original work order, implementation code, and mandatory baseline/selftest outputs. Correction categories, labels, source comments, and clone commit subject are disclosed exposures, not secret prior-session memory.
Subagent separation: seven fresh delegated sub-sessions independently chose their positive/negative fixtures, informed by permitted source/API vocabulary and task categories. They shared pinned filesystem/repositories; filesystem or architectural separation is not claimed. IR-01's nine mandatory implementer fixtures are not independent fixture selection; its additional nested/alias/passive and comparison controls are independent. Same-family limitation applies to the seven delegations; their exact variants were unavailable, and IR-01/IR-04 did not themselves have complete family metadata.
No prior-review comparison: README, first-review reports/findings, corrective rationale and Phase 2 comparisons remain unread by the parent/assembler for this record. No agreement/disagreement score, first-review disposition, or merge action is added.
Native content deviations: IR-02 accidentally whole-read citation.py embedded worked-case/rationale/selftest content. IR-04 accidentally whole-read record.py embedded _complete/selftest beginning and did not read remaining truncated portion. IR-05 accidentally whole-read citation.py/sourced.py and bounded no_severity.py selftest; citation import also builds module-defined example objects as an import side effect, not fixtures executed as tests. IR-06 accidentally whole-read record.py acceptance/selftest beginning and sourced.py selftest. IR-07 over-broad frames.py lines 203-235 reached acceptance-example/rationale; citation inspection reached section marker but no delivered case payload. All disclose no copying/use or execution as tests, with later bounded reads. IR-01/IR-03 do not report that native fixture-access lapse. Independence of constructed fixtures does not nullify exposure; perfect embedded-fixture blindness cannot be claimed. IR-02 explicitly says replacement needed if zero exposure is mandatory. No replacement was executed for this assembly.
Assembler exposure deviation: while identifying runtime provenance, this assembler also read /home/ubuntu/independent_review/evidence/environment.log, an ancillary runtime/metadata file outside the literal seven-report-plus-baseline/selftest/clone allowlist. This is disclosed as an assembly input-scope departure. It contained runtime/pin/order-hash metadata, not repository source or a first-review report. It supplies no classified finding here; runtime statements are taken from the assigned context and allowed reports. No governing_order.txt/original_work_order.txt/first-review file/repository file/raw subagent log was opened by the assembler.
Evidence access: local permitted supplied records only for synthesis; no web, real-world measurements, source truth, locator authentication, or empirical event corpus. Reported source hash verification and repository cleanliness are attestations of subagent execution, not independent assembler reruns. Parent baseline/selftest are mandatory supplied evidence, not subagent fixture-independence proof.

UNTESTED CLAIMS AND LIMITS
No global correctness, whole-PR readiness, global lineage/statistical independence, empirical world absence/presence, real measurement calibration/grade truth, authentic source/locator validity, complete native input/output serialization, all temporal chronologies/calendars, custom deepcopy objects, comprehensive native branch coverage, exhaustive event ontology/upstream label correctness, all simultaneous/failure/recursive occurrence graphs, or external CI acceptance was established. No decompose/loop-weight/tax_step routing was added or measured; this is expressly out of scope, not an implicit missed-activation or functionality-expansion finding. IR-02 declared-frame/gate/register_join/derive_clock/BELLOW-floor coverage omissions remain its local limits even though other reports executed some of those operations; complementary execution elsewhere does not retroactively satisfy an untested IR-02 semantics claim. IR-02's native BELOW_DETECTION_FLOOR scenario remains unmeasured. Dependent review is listing only, with no native recomputation/independent detection function. IR-02..07 performed no baseline execution or historical correction comparison; IR-04's baseline diff is source-only. IR-01 real baseline reproduction succeeded; deliberate missing-history comparison did not run. Exact individual inputs/results not printed in a supplied report remain outside this assembly's access; the integral report annex preserves all provided case detail but is not a substitute claim that every raw fixture object/log has been independently inspected.

FREEZE RULE
These complete bytes constitute the Phase 1 boundary. The file is created once using exclusive creation, synchronized and made read-only, then SHA256 is computed externally and returned to the parent. No self-hash is embedded, since that would require changing the bytes it authenticates. The file must not be overwritten, appended to, regenerated, or corrected after this freeze. Any later correction/comparison must be a separate dated artifact referencing this hash, not an edit to this record. Read-only permissions and a hash detect/deter modification; they do not by themselves guarantee tamper-proof storage against an administrator. No post-freeze comparison or repository work was performed here.

INPUT FILE SHA256 MANIFEST
Each hash in this section is independently computed by the assembler on the complete allowed input bytes at freeze. Source/test/output hashes inside individual reports are separately retained as reported attestations, not assembler-verified hashes.
'''
core = core.replace('__FREEZE__', freeze).replace('BELLOW-floor', 'detection-floor')
parts = [core.encode('utf-8')]
for name in NAMES:
    parts.append(f'{EVIDENCE / name}\nbytes={len(inputs[name])} SHA256={EXPECTED[name]}\n'.encode())
parts.append(b'\nINTEGRAL EVIDENCE ANNEX: COMPLETE SUPPLIED NEW REPORTS\n')
for name in NAMES[:7]:
    parts.append(f'\n================ BEGIN {name} ================\n'.encode())
    parts.append(inputs[name])
    if not inputs[name].endswith(b'\n'):
        parts.append(b'\n')
    parts.append(f'================ END {name} ================\n'.encode())
parts.append(b'\nINTEGRAL MANDATORY LOG ANNEX: EXACT SUPPLIED OUTPUT\n')
for name in NAMES[7:]:
    parts.append(f'\n================ BEGIN {name} ================\n'.encode())
    parts.append(inputs[name])
    if not inputs[name].endswith(b'\n'):
        parts.append(b'\n')
    parts.append(f'================ END {name} ================\n'.encode())
parts.append(b'\nEND OF PHASE 1 FROZEN RECORD. NO PHASE 2 COMPARISON INCLUDED.\n')
data = b''.join(parts)
# Sanity checks before the sole creation; no report edit after creation.
assert b'proposed functionality expansion 0' in data
assert data.count(b'================ BEGIN IR-') == 7
assert data.endswith(b'\n')
assert b'__FREEZE__' not in data
assert all(inputs[name] in data for name in NAMES)
with OUTPUT.open('xb') as stream:
    stream.write(data)
    stream.flush()
    os.fsync(stream.fileno())
OUTPUT.chmod(0o444)
print('REPORT_PATH=' + str(OUTPUT))
print('FREEZE_UTC=' + freeze)
print('BYTES=' + str(len(data)))
print('SHA256=' + hashlib.sha256(data).hexdigest())
print('MODE=0444; frozen bytes will not be edited')
