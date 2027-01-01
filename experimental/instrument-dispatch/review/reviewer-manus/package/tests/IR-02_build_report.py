#!/usr/bin/env python3
"""Produce the IR-02 plain text report from this review's own saved evidence."""
import datetime
import json
from pathlib import Path

ROOT = Path('/home/ubuntu/independent_review')
d = json.loads((ROOT / 'evidence/IR-02_results.json').read_text())
by_case = {r['case_id']: r for r in d['results']}
s = d['summary']
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
command = 'cd /home/ubuntu/independent_review && PYTHONDONTWRITEBYTECODE=1 SIMULATORS_PATH=/home/ubuntu/independent_review/Simulators python3 -B /home/ubuntu/independent_review/tests/IR-02_observability.py'

text = '''IR-02 OBSERVABILITY SEMANTICS -- READY-TO-FREEZE EVIDENCE REPORT
PR #50, method-layer. This freezes review evidence; it is not merge approval.

SCOPE AND RESULT
Method-layer target: 4d62424d0f8b81ecb02b55be6587334afcdcd784.
Baseline reference only: 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af.
Simulators dependency: b40dfdee8ee70310c62b712d8c2dc5c172c3f30e.
Only IR-02 was tested. No baseline code/output, repository selftest command,
corrective_cases.py, or fixture module was executed. There is no claimed
historically confirmed correction. No decompose, loop-weight or tax_step routing
was added or measured.

26 dispatcher cases and 5 direct-envelope cases executed. Harness exit 0 means
all asserted observations were reproduced, including the adverse observations;
it does NOT mean all methodological contracts passed. Three adverse cases yield
one demonstrated routing-phase defect and one shared-envelope contract question.
Normal tested paths distinguish the requested conditions. The frozen target
loses the execution/routing distinction in the tested malformed-follow-up case.
The broader validity of failed/not-run envelopes containing findings needs an
explicit contract decision; acceptance alone does not prove a stock-event defect.

Finding counts:
confirmed correction: 0
remaining implementation defect: 1
methodological contract question: 1
unmeasured instrument coverage: 0
proposed functionality expansion: 0
Unexecuted coverage is described as a limitation, not called established absence
or counted as a correction.

DISCLOSURES
Model family and builder: OpenAI GPT/ChatGPT family; exact model identifier is
not exposed to this sub-session. Manus is the execution host. This is not an
assertion of model-family independence from any other reviewer.
Session separation: fresh delegated sub-session for this obligation, without
the parent conversation or another reviewer's findings/reports. The clones and
filesystem are shared; filesystem isolation is not claimed.
Prior repository exposure: none supplied in this fresh session before this task.
The original WORK_ORDER.md, governing order through the authorized git show,
implementation code and relevant native source were read during this review.
Prior implementer-findings exposure: no first-review findings, PR description,
README.md, review reports, samples or corrective_cases.py were opened. The
required governing order and implementation comments contain review references;
that unavoidable exposure is not equivalent to prior-findings independence.
Protocol exception: an initial whole-file read of the allowed native source
Simulators/term-drift-citation/citation.py also displayed embedded worked cases,
breaks/rationale and selftest content (selftest starts at line 545). This was an
accidental over-broad source read, contrary to the selftest-content restriction.
Those tests were not executed or copied. Subsequent native reads were bounded.
Consequently this report does NOT claim perfect blind-content compliance; a
replacement session is needed if zero embedded-selftest exposure is mandatory.
Fixture selection: all test event literals were independently authored in
IR-02_observability.py. No repository fixture imports/copies were used. The
citation fixture is a synthetic adjustable receiver gate, not a delivered case.
Dates, sensor series IDs, thresholds, layer cells and registry fault injections
were selected here. Registry modifications are in-memory copies only.
Evidence access: local pinned source, actual native imports/calls, synthetic
inputs, complete raw outputs and a side-channel native-call capture. No browser,
network research, real-world measurement or external event corpus was used.
Environment: Ubuntu/Linux aarch64 sandbox, Python 3.12.3. Explicit
PYTHONDONTWRITEBYTECODE=1, python3 -B and sys.dont_write_bytecode=True;
SIMULATORS_PATH=/home/ubuntu/independent_review/Simulators; instrument-dispatch
inserted into sys.path. Both HEADs were asserted equal to the scoped revisions.
Git status was empty at entry and exit; all reviewed/imported file bytes matched
their respective pinned revisions. No repository checkout/reset/edit, merge,
push or commit was performed.
Baseline reproduction: not attempted, as directed for IR-02. No inability to
reproduce was inferred and no correction comparison can be made.

TIMES AND REPRODUCTION
Initial repository/environment check UTC: 2026-12-01T01:58:06Z.
Primary test execution UTC: 2026-12-01T02:01:12Z (start and finish second).
'''
text += 'Report generated UTC: ' + now + '.\n'
text += 'Exact command, shared by every case/finding:\n' + command + '\n'
text += '''The script prints every fixture, registry metadata, expected positive/negative
outcome, actual full dispatch record or envelope, observed checks and times.
Raw stdout/stderr is evidence/IR-02_raw.log. Complete machine-readable results
are evidence/IR-02_results.json. Re-running overwrites those two evidence files;
freeze/copy them first if preserving this exact run. Report generation command:
'''
text += 'cd /home/ubuntu/independent_review && PYTHONDONTWRITEBYTECODE=1 python3 -B /home/ubuntu/independent_review/tests/IR-02_build_report.py\n'
text += '''
FINDING IR02-F1
Class: remaining implementation defect
Title: follow-up routing failure replaces a successful instrument finding.
Source: method-layer/experimental/instrument-dispatch/dispatcher.py:172-207,
particularly the same try block covering adapter call, envelope construction and
follow-up dispatch at lines 197-201.
Contract: WORK_ORDER.md:61 says a routing failure must not silently alter an
instrument's findings; line 135 separates execution success from detection.
Reproduction cases: IR02-25-valid-followup-control and
IR02-26-malformed-followup-misclassified. Exact command is printed above.
Positive expectation: after successful native vintage_as_of processing,
a valid follow-up runs and the parent's EXECUTED/ESTABLISHED_ABSENT remains.
Negative expectation: a follow-up missing type should produce separately visible
follow-up routing failure, not erase the parent's successful output/finding or
mislabel its native execution as failed.
Actual: the valid follow-up control preserves the parent and executes the child.
In the malformed case the adapter successfully calls the real _ri02/VintageStore
logic; the captured pre-follow-up native rows have both current releases equal
to used releases and the adapter finding is ESTABLISHED_ABSENT. It then adds
followup_events=[{}]. Reading fu["type"] raises KeyError, and the dispatcher emits:
  parent record status: EXECUTION_FAILED
  envelope execution: EXECUTION_FAILED
  finding: null
  assessment_outcome: null
  native_output: null
  unresolved_conditions: ["KeyError: 'type'"]
  routing_failures: []
The independent healthy peer still reports EXECUTED. The test proves the native
instrument ran successfully and detected no supplied release discrepancy before
follow-up processing, while the final parent record loses that evidence.
This is an adapter-output fault injection into a supported follow-up boundary,
not evidence that the stock revalidation adapter emits malformed follow-ups.
Impact is bounded: consumers relying only on the final record cannot distinguish
this post-execution routing error from failure to obtain a native result. Peer
isolation works in the tested case. No external-world absence is established.

FINDING IR02-F2
Class: methodological contract question
Title: shared envelope validation admits absence findings for failed/not-run
execution states.
Source: method-layer/experimental/instrument-dispatch/envelope.py:96-142,
particularly validate at lines 134-141.
Contract: the finding definition requires looked/able-to-see evidence for
ESTABLISHED_ABSENT. Dispatcher.py:13-16 explicitly promises no finding and no
outcome on execution failure. The shared envelope validator enforces no outcome
for non-executed states but not no finding.
Reproduction cases: IR02-27-failed-envelope-with-absence,
IR02-28-notrun-envelope-with-absence, with controls IR02-29 through IR02-31.
Exact command is printed above.
Positive expectation: clean EXECUTION_FAILED with finding=null/outcome=null
should validate. EXECUTED with no finding and failed with non-null outcome
should be rejected; these controls establish that validation actually ran.
Negative reviewer expectation: an ESTABLISHED_ABSENT finding with
EXECUTION_FAILED or NOT_EXECUTED, no native output and no evidence should not
validate as a complete shared record. This follows a stricter cross-API reading
of the dispatcher promise. The envelope module does not explicitly state that
non-executed partial findings must always be null, so this requirement is an
unresolved contract interpretation, not an established API invariant.
Actual: E.wrap invokes validate and accepts both contradictory envelopes:
  execution: EXECUTION_FAILED (case 27) / NOT_EXECUTED (case 28)
  finding: {"state":"ESTABLISHED_ABSENT",
            "statement":"IR02 deliberately unsupported absence"}
  assessment_outcome: null
  native_output: null
  evidence_provenance: {"items":[],"gate":[]}
  evidence_basis: NOT_DECLARED
  measurement_validity: {"state":"NOT_DECLARED"}
The executed/no-finding control is rejected with "an executed instrument carries
a finding". Failed/non-null-outcome is rejected with "an instrument that did not
execute has no outcome; a routing failure must not manufacture one". The clean
failed envelope validates.
It ran versus detected: only envelope construction/validation ran in these five
cases. No native instrument executed and no absence was observed. This is an
observed API acceptance fact, NOT a demonstrated absence fabrication by the
normal dispatcher, which emitted clean null findings on tested failures.
Execution and finding remain lexically distinguishable. Decide whether failure
may intentionally retain partial findings, whether NOT_EXECUTED can retain
pre-existing evidence, and how such findings must be marked. If the no-finding
promise is intended across the shared API, these cases identify the missing
validation rule; if it is dispatcher-only, document that distinction. The raw
contract_conformant=false labels score the reviewer expectation above, not a
separately established envelope requirement. No regression/correction is claimed.

SUCCESSFUL OBSERVABILITY CHECKS (NOT HISTORICAL CORRECTION FINDINGS)
Not applicable: IR02-01 reports NOT_APPLICABLE, a failed activation clause and
no envelope. This is neither excluded observability nor a finding of absence.
Cannot observe: IR02-07 reports EXECUTED/EXCLUDED for disjoint declared nodes;
IR02-08 reports UNKNOWN when a shared-node declaration is missing. IR02-09
provides a declared shared-node positive discrepancy control (PRESENT).
Guard fires: IR02-10 preserves native TRANSFERS plus NOT_INSTANTIABLE and
NOT_ASSESSED_HERE, but records EXCLUDED with explicit OBSERVABILITY_GUARD.
Guard does not fire on the tested PRESENT/UNKNOWN/EXCLUDED returns, or on true
absence_observable vintage/revalidation/register-grade controls. This checks
this boolean guard path, not completeness of every registry declaration.
Not executed: IR02-05 and IR02-19 through IR02-22 produce respectively
NOT_EXECUTED:INSUFFICIENT_INPUT, :NO_ADAPTER, :RECURSION_BLOCKED, :DEPTH_LIMIT,
and :DEPENDENCY_NOT_PRESENT. Each has its exact reason in applicable_unexecuted
and no envelope. Missing dependency is a real nonexistent native file reference
in an in-memory registry copy, while the real Simulators path remains set.
Execution failed: IR02-06, IR02-18 and IR02-24 emit EXECUTION_FAILED with null
finding/outcome/native and explicit error. IR02-24's healthy peer executes.
Routing failed: IR02-23's injected invalid activation operation emits
ROUTING_FAILED, records an error in routing_failures, and has no envelope for
that instrument; the healthy peer executes.
Observed input-supported absence: IR02-02 has two actual current-release rows
supporting no supplied vintage discrepancy. IR02-03 detects a changed release;
IR02-04's empty version store is UNKNOWN, never ESTABLISHED_ABSENT.
Unobserved/unmeasured: IR02-13 and IR02-14 both remain UNMEASURED/UNRESOLVED;
native condition why fields distinguish unobserved from supplied but unmeasured.
IR02-15 only switches to APPLICABLE/ESTABLISHED_ABSENT after a supplied dated
measured-grade observation is within the declared threshold.
Grade assertion: IR02-16 detects unsupported absence as PRESENT while its
native layer_state remains UNMEASURED. PRESENT is a discrepancy finding, not a
physical presence measurement. IR02-17 records no grade/assertion discrepancy
when the supplied grade is MEASURED_ABSENT; it is not independent empirical
confirmation of that author-declared grade. Invalid assertion IR02-18 fails.

ACTUAL RECORD PROJECTIONS
These are exact selected field values from saved records, not hypothetical
outputs. Full records, inputs, rationales, native outputs and hashes are in the
raw log and results JSON. Each case's expected status/state/guard and additional
checks are recorded in the script and raw log. Null finding denotes no finding,
not ESTABLISHED_ABSENT.
'''
for r in d['results']:
    if r['kind'] == 'dispatch':
        rec = r['actual_record']
        proj = {'records': rec['records'],
                'envelopes': [{k: e[k] for k in ('instrument_id', 'execution', 'finding', 'assessment_outcome', 'unresolved_conditions')} for e in rec['envelopes']],
                'applicable_unexecuted': rec['applicable_unexecuted'],
                'routing_failures': rec['routing_failures']}
        # Keep the plain text report concise while retaining actual statuses,
        # reasons and finding/guard values. Full metadata stays in raw evidence.
        proj['records'] = [{k: row[k] for k in ('instrument_id', 'status', 'missing', 'error') if k in row} for row in proj['records']]
    else:
        proj = {'actual_rejected': r['actual_rejected'], 'expected_rejection': r['expected_contract_rejection']}
        if 'actual_exception' in r:
            proj['actual_exception'] = r['actual_exception']
        if 'actual_envelope' in r:
            proj['envelope'] = {k: r['actual_envelope'][k] for k in ('execution', 'finding', 'assessment_outcome', 'native_output')}
    text += r['case_id'] + '\n' + json.dumps(proj, sort_keys=True, separators=(',', ':')) + '\n'

text += '''
REVIEWED FILE HASH MANIFEST
Each hash below was computed on git-show bytes at the stated revision; working
file bytes were compared equal. Dependency hashes are explicitly at b40dfdee,
not the method-layer revision. A source hash does not prove execution coverage.
'''
for m in s['reviewed_manifest']:
    text += m['absolute_path'] + '\nrevision: ' + m['revision'] + '\nSHA256: ' + m['sha256_at_revision'] + '\naccess: ' + m['review_access'] + '\n'
text += '''
IMPORTED-ONLY TRANSITIVE DEPENDENCY FILES
These files were imported by claim-record; their behavior was not independently
reviewed or invoked for a clock calculation in these tests.
'''
for m in s['imported_modules']:
    if m['module'] in ('frames', 'no_severity'):
        text += m['absolute_path'] + '\nrevision: ' + m['revision'] + '\nSHA256: ' + m['sha256_at_revision'] + '\n'
text += '''
LIMITATIONS AND FREEZE BOUNDARY
No instrument coverage completeness or activation completeness was measured.
Native declared_frame, sourced.gate, register_join and derive_clock were not
invoked. No claim about their absence semantics is established here. NOT_PRESENT
import-file handling was exercised, not every kind of dependency import failure.
The explicit DEPTH_LIMIT/RECURSION_BLOCKED status paths were invoked with depth
and chain arguments; exhaustive recursive-tree behavior was not tested.
No BELOW_DETECTION_FLOOR native scenario was exercised; it remains unmeasured.
Synthetic measured grades, node names and citation answers are input declarations,
not new evidence about the world. Absence findings above concern named input
consistency/expiry discrepancies only. The report does not adjudicate broader
methodological equivalence, temporal edge cases, shared-origin truth, adapter
fidelity or other reviewers' obligations. No baseline output exists for IR-02.
The accidental native embedded-selftest exposure limits the strict blind-review
claim; it does not change the recorded executions and must travel with them.
All test/report/output artifacts were written outside the repositories under
the IR-02 prefix. Final artifact hashes are in evidence/IR-02_SHA256SUMS.txt.

ARTIFACTS
/home/ubuntu/independent_review/evidence/IR-02.txt
/home/ubuntu/independent_review/tests/IR-02_observability.py
/home/ubuntu/independent_review/tests/IR-02_build_report.py
/home/ubuntu/independent_review/evidence/IR-02_raw.log
/home/ubuntu/independent_review/evidence/IR-02_results.json
/home/ubuntu/independent_review/evidence/IR-02_SHA256SUMS.txt

End of independent IR-02 report.
'''
(ROOT / 'evidence/IR-02.txt').write_text(text)
print('Report written: /home/ubuntu/independent_review/evidence/IR-02.txt')
print('Report UTC: ' + now)
print('Finding count: 1 remaining implementation defect, 1 methodological contract question; 0 confirmed corrections')
