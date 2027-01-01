#!/usr/bin/env python3
"""Independent IR-02 observability probes; never writes inside either repository.
Run using python3 -B with PYTHONDONTWRITEBYTECODE=1 and SIMULATORS_PATH set.
All fixtures below were constructed for this review, not imported from fixtures.
"""
import copy
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import traceback

os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
sys.dont_write_bytecode = True
ROOT = Path('/home/ubuntu/independent_review')
ML = ROOT / 'method-layer'
SIM = ROOT / 'Simulators'
CODE = ML / 'experimental/instrument-dispatch'
TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
DEPENDENCY = 'b40dfdee8ee70310c62b712d8c2dc5c172c3f30e'
assert os.environ.get('SIMULATORS_PATH') == str(SIM)
sys.path.insert(0, str(CODE))
import dispatcher as D
import envelope as E
import registry as R

results = []
harness_errors = []

def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True).strip()

def emit(obj):
    print(json.dumps(obj, sort_keys=True, indent=2, default=repr), flush=True)

start_status = {str(p): git(p, 'status', '--porcelain') for p in (ML, SIM)}
assert git(ML, 'rev-parse', 'HEAD') == TARGET
assert git(SIM, 'rev-parse', 'HEAD') == DEPENDENCY
emit({'IR': 'IR-02', 'started_utc': utc(), 'python': sys.version,
      'platform': platform.platform(), 'cwd': os.getcwd(),
      'SIMULATORS_PATH': os.environ['SIMULATORS_PATH'],
      'dont_write_bytecode': sys.dont_write_bytecode,
      'target': TARGET, 'dependency_revision': DEPENDENCY,
      'entry_repository_status': start_status,
      'fixture_origin': 'authored in this script by independent IR-02 reviewer',
      'synthetic_registry_policy': 'in-memory copies only; no default registry modification'})

IDX = R.by_id()

def event(case_id, type_, payload):
    return {'event_id': case_id, 'type': type_, 'payload': copy.deepcopy(payload)}

def registry_metadata(reg):
    return [{k: (getattr(v, '__name__', repr(v)) if k == 'adapter' else v)
             for k, v in i.items()} for i in reg]

def inspect_record(rec, iid):
    row = next(r for r in rec['records'] if r['instrument_id'] == iid)
    envs = [e for e in rec['envelopes'] if e['instrument_id'] == iid]
    return row, envs[0] if envs else None


def run_dispatch(case_id, ev, reg, iid, status, state=None, guard=False,
                 additional=None, kwargs=None, contract=None):
    item = {'case_id': case_id, 'kind': 'dispatch', 'utc': utc(),
            'input': ev, 'registry': registry_metadata(reg), 'kwargs': kwargs or {},
            'expected_status': status, 'expected_finding_state': state,
            'expected_guard': guard,
            'positive_negative_expectation': contract or
            ('must preserve this status/state; must not manufacture absence on no evidence')}
    try:
        rec = D.dispatch(ev, registry=reg, **(kwargs or {}))
        row, env = inspect_record(rec, iid)
        observed_guard = bool(env and any(D.OBSERVABILITY_GUARD in s
                                          for s in env['unresolved_conditions']))
        checks = {
            'status_matches': row['status'] == status,
            'finding_state_matches': ((env['finding']['state'] if env and env['finding'] else None) == state),
            'guard_matches': observed_guard == guard,
            'native_hash_intact_when_envelope_present': env is None or E.native_intact(env),
        }
        if status.startswith('NOT_EXECUTED:'):
            checks['no_envelope_for_not_executed'] = env is None
            checks['reason_listed'] = {'instrument_id': iid, 'reason': status.split(':', 1)[1]} in rec['applicable_unexecuted']
        if status in (D.NOT_APPLICABLE, D.ROUTING_FAILED):
            checks['no_finding_or_outcome'] = env is None
        if status == E.EXEC_FAILED:
            checks['failure_has_no_finding_outcome_or_native'] = bool(env and env['finding'] is None and env['assessment_outcome'] is None and env['native_output'] is None)
        if additional:
            checks.update(additional(rec, row, env))
        item.update({'actual_record': rec, 'checks': checks,
                     'all_observation_checks_pass': all(checks.values()),
                     'ran_versus_detected': {
                         'record_reports_execution': row['status'],
                         'finding_state': env['finding']['state'] if env and env['finding'] else None,
                         'assessment_outcome': env['assessment_outcome'] if env else None,
                         'absence_claim_scope': 'only the declared/input discrepancy named by this instrument; not empirical world absence'}})
        if not all(checks.values()):
            harness_errors.append(case_id)
    except Exception:
        item['unexpected_exception'] = traceback.format_exc()
        harness_errors.append(case_id)
    results.append(item)
    emit(item)
    return item

# Two independently named sensor series, two operands, one as-of date.
V = {'operands': [
        {'name': 'left-readout', 'series_id': 'IR02-SENSOR-Q7', 'period': '2026-09', 'release_date': '2026-10-03', 'value': 17},
        {'name': 'right-readout', 'series_id': 'IR02-SENSOR-W8', 'period': '2026-09', 'release_date': '2026-10-03', 'value': 29}],
     'versions': [
        {'series_id': 'IR02-SENSOR-Q7', 'period': '2026-09', 'release_date': '2026-10-03', 'value': 17},
        {'series_id': 'IR02-SENSOR-W8', 'period': '2026-09', 'release_date': '2026-10-03', 'value': 29}],
     'as_of': '2026-10-09'}
vinst = IDX['ri02.vintage_as_of']
run_dispatch('IR02-01-not-applicable', event('IR02-01', 'IR02_UNRELATED', {}),
             [vinst], vinst['id'], D.NOT_APPLICABLE)
run_dispatch('IR02-02-observed-current-release-absence', event('IR02-02', 'VALUE_COMBINATION', V),
             [vinst], vinst['id'], E.EXEC_OK, E.ESTABLISHED_ABSENT,
             additional=lambda rec, row, env: {'native_rows_have_current_releases': all(r['current_release'] == r['used_release'] for r in env['native_output']['rows'])},
             contract='Positive absence control: supplied release dates equal the native current releases; no mixed-release discrepancy. Negative: this does not establish absence of missing real-world vintages.')
old = copy.deepcopy(V)
old['operands'][1]['release_date'] = '2026-10-01'
run_dispatch('IR02-03-detect-mixed-releases', event('IR02-03', 'VALUE_COMBINATION', old),
             [vinst], vinst['id'], E.EXEC_OK, E.PRESENT,
             contract='Positive discrepancy: supplied operand release differs from current; must detect PRESENT, not absence.')
empty = copy.deepcopy(V)
empty['versions'] = []
run_dispatch('IR02-04-cannot-look-up-version', event('IR02-04', 'VALUE_COMBINATION', empty),
             [vinst], vinst['id'], E.EXEC_OK, E.UNKNOWN,
             additional=lambda rec, row, env: {'no_current_version_is_not_absence': all(r['current_release'] is None for r in env['native_output']['rows'])})
missing = copy.deepcopy(V)
del missing['versions']
run_dispatch('IR02-05-required-input-missing', event('IR02-05', 'VALUE_COMBINATION', missing),
             [vinst], vinst['id'], 'NOT_EXECUTED:INSUFFICIENT_INPUT')
broken = copy.deepcopy(V)
del broken['operands'][1]['series_id']
run_dispatch('IR02-06-native-adapter-exception', event('IR02-06', 'VALUE_COMBINATION', broken),
             [vinst], vinst['id'], E.EXEC_FAILED,
             additional=lambda rec, row, env: {'specific_error_preserved': env['unresolved_conditions'] == ["KeyError: 'series_id'"]})

sinst = IDX['ri01.effective_redundancy']
separate = {'sources': [{'id': 'IR02-channel-amber', 'shared_nodes': ['IR02-node-alto']},
                        {'id': 'IR02-channel-violet', 'shared_nodes': ['IR02-node-basso']}]}
run_dispatch('IR02-07-declared-only-no-shared-node', event('IR02-07', 'CLAIM_SUPPORT', separate),
             [sinst], sinst['id'], E.EXEC_OK, E.EXCLUDED,
             contract='Cannot observe undeclared shared origin: disjoint declared nodes must be EXCLUDED, not ESTABLISHED_ABSENT; guard must not fire on already EXCLUDED.')
undeclared = copy.deepcopy(separate)
del undeclared['sources'][1]['shared_nodes']
run_dispatch('IR02-08-missing-node-declaration', event('IR02-08', 'CLAIM_SUPPORT', undeclared),
             [sinst], sinst['id'], E.EXEC_OK, E.UNKNOWN)
shared = copy.deepcopy(separate)
shared['sources'][1]['shared_nodes'] = ['IR02-node-alto']
run_dispatch('IR02-09-shared-declared-node-detected', event('IR02-09', 'CLAIM_SUPPORT', shared),
             [sinst], sinst['id'], E.EXEC_OK, E.PRESENT,
             contract='Positive declared-node collapse control; no claim about true external source origins. Guard must not fire on PRESENT.')

cinst = IDX['ri04.citation_transfer']
C = {'term': 'IR02 pulse-window', 'source': 'IR02 synthetic memorandum',
     'referent_at_measurement': 'receiver with an adjustable 7 ms gate',
     'load_bearing': ['adjustable gate'], 'present_referent': 'receiver with an adjustable gate',
     'load_bearing_now': 'PRESENT', 'status': 'independent synthetic declaration',
     'retest': 'NOT_INSTANTIABLE', 'declared_by': 'IR02 synthetic reviewer'}
run_dispatch('IR02-10-native-transfer-guard', event('IR02-10', 'TERM_TRANSLATION', {'citation': C}),
             [cinst], cinst['id'], E.EXEC_OK, E.EXCLUDED, guard=True,
             additional=lambda rec, row, env: {'native_verdict_preserved': env['native_output']['verdict'] == 'TRANSFERS',
                                               'retest_inability_preserved': env['native_output']['retest'] == 'NOT_INSTANTIABLE',
                                               'original_not_measured': env['native_output']['original_result'] == 'NOT_ASSESSED_HERE'},
             contract='Guard positive: reader-declared element PRESENT must be downgraded from adapter absence to EXCLUDED; retain TRANSFERS and inability to retest, but do not establish world absence.')
removed = copy.deepcopy(C)
removed['load_bearing_now'] = 'REMOVED'
run_dispatch('IR02-11-transfer-discrepancy-no-guard', event('IR02-11', 'TERM_TRANSLATION', {'citation': removed}),
             [cinst], cinst['id'], E.EXEC_OK, E.PRESENT,
             contract='Guard negative: declared removal detects transfer discrepancy; not refutation and not absence.')
unknown = copy.deepcopy(C)
unknown['load_bearing_now'] = 'UNASSESSED'
run_dispatch('IR02-12-unassessed-transfer-no-guard', event('IR02-12', 'TERM_TRANSLATION', {'citation': unknown}),
             [cinst], cinst['id'], E.EXEC_OK, E.UNKNOWN)

rinst = IDX['ri05.assumption_revalidation']
A = {'assumption_id': 'IR02-water-envelope', 'category': 'environmental_conditions',
     'original_formulation': 'Synthetic valve remains within the declared 41 unit threshold.',
     'calibration_interval': {'start': '2026-10-01', 'end': '2026-12-01'},
     'last_verified': {'date': '2026-10-04', 'conditions': {'IR02-pressure': 12}},
     'evidence': ['IR02-author-supplied-calibration'], 'dependents': ['IR02-flow-estimate'],
     'expiry_conditions': [{'variable': 'IR02-pressure', 'op': '>', 'threshold': 41,
                            'basis': 'IR02 synthetic limit'}]}
RP = {'record': A, 'as_of': '2026-10-09', 'observations': {}}
run_dispatch('IR02-13-unobserved-condition', event('IR02-13', 'INHERITED_ASSUMPTION', RP),
             [rinst], rinst['id'], E.EXEC_OK, E.UNMEASURED,
             additional=lambda rec, row, env: {'unobserved_why_retained': env['native_output']['conditions'][0]['why'] == 'unobserved'})
unmeasured = copy.deepcopy(RP)
unmeasured['observations'] = {'IR02-pressure': {'value': 12, 'as_of': '2026-10-08', 'grade': 'UNMEASURED', 'source': 'IR02 placeholder'}}
run_dispatch('IR02-14-unmeasured-within-bounds', event('IR02-14', 'INHERITED_ASSUMPTION', unmeasured),
             [rinst], rinst['id'], E.EXEC_OK, E.UNMEASURED,
             contract='Negative absence control: within-bounds but unmeasured observation must not establish absence of an expired condition.')
measured = copy.deepcopy(unmeasured)
measured['observations']['IR02-pressure']['grade'] = 'MEASURED_PRESENT'
run_dispatch('IR02-15-measured-within-bounds', event('IR02-15', 'INHERITED_ASSUMPTION', measured),
             [rinst], rinst['id'], E.EXEC_OK, E.ESTABLISHED_ABSENT,
             contract='Positive declared-condition absence control: dated, supplied measured-grade observation within threshold; no claim about independent verification of supplied grade.')

linst = IDX['ri06.register_grade']
L = {'measurand': 'IR02 valve obstructions', 'range': 'IR02 surveyed compartment',
     'instrument': 'IR02 synthetic inspection declaration', 'grade': 'UNMEASURED',
     'resolution': 3, 'cells': {'4': 'NODATA'}}
run_dispatch('IR02-16-unmeasured-absence-assertion', event('IR02-16', 'ABSENCE_INFERENCE', {'layer': L, 'asserted': 'absent'}),
             [linst], linst['id'], E.EXEC_OK, E.PRESENT,
             additional=lambda rec, row, env: {'underlying_layer_remains_unmeasured': env['native_output']['layer_state'] == E.UNMEASURED,
                                               'absent_is_not_established': env['native_output']['grade'] == 'UNMEASURED'},
             contract='Detect unsupported absence assertion: PRESENT is the mismatch finding, not a claim that physical obstructions were measured present.')
LA = copy.deepcopy(L)
LA.update({'grade': 'MEASURED_ABSENT', 'cells': {'4': 'NOTFOUND'}})
run_dispatch('IR02-17-measured-absence-assertion-matches', event('IR02-17', 'ABSENCE_INFERENCE', {'layer': LA, 'asserted': 'absent'}),
             [linst], linst['id'], E.EXEC_OK, E.ESTABLISHED_ABSENT,
             contract='No grade/assertion discrepancy in the supplied declarations; do not extrapolate to independently measured physical absence.')
run_dispatch('IR02-18-invalid-assertion-refused', event('IR02-18', 'ABSENCE_INFERENCE', {'layer': LA, 'asserted': 'not-inspected'}),
             [linst], linst['id'], E.EXEC_FAILED)

# Fault injection uses copies of registry entries, never modifies repository data.
noadapter = dict(vinst, id='IR02.no_adapter', adapter=None)
run_dispatch('IR02-19-no-adapter', event('IR02-19', 'VALUE_COMBINATION', V),
             [noadapter], noadapter['id'], 'NOT_EXECUTED:NO_ADAPTER')
run_dispatch('IR02-20-recursion-blocked', event('IR02-20', 'VALUE_COMBINATION', V),
             [vinst], vinst['id'], 'NOT_EXECUTED:RECURSION_BLOCKED',
             kwargs={'chain': ((vinst['id'], 'VALUE_COMBINATION'),)})
run_dispatch('IR02-21-depth-limit', event('IR02-21', 'VALUE_COMBINATION', V),
             [vinst], vinst['id'], 'NOT_EXECUTED:DEPTH_LIMIT', kwargs={'depth': D.MAX_DEPTH + 1})
missingdep = dict(vinst, id='IR02.missing_dependency', path='labor-instrument/IR02-nonexistent-native.py')
assert not (SIM / missingdep['path']).exists()
run_dispatch('IR02-22-missing-dependency', event('IR02-22', 'VALUE_COMBINATION', V),
             [missingdep], missingdep['id'], 'NOT_EXECUTED:DEPENDENCY_NOT_PRESENT')

witness_calls = []
def witness(payload, mod):
    witness_calls.append(copy.deepcopy(payload))
    return {'IR02_witness_called': len(witness_calls)}, E.PRESENT, 'IR02 witness executed', 'IR02_WITNESS', ['synthetic isolation witness only']
W = dict(IDX['ri05.dependent_review'], id='IR02.isolation_witness', adapter=witness,
         when=[{'field': 'type', 'op': '==', 'value': 'VALUE_COMBINATION'}], requires=[])
badrouting = dict(vinst, id='IR02.bad_routing', when=[{'field': 'type', 'op': 'IR02_INVALID_OP', 'value': 'VALUE_COMBINATION'}])
run_dispatch('IR02-23-routing-failed-isolated', event('IR02-23', 'VALUE_COMBINATION', V),
             [badrouting, W], badrouting['id'], D.ROUTING_FAILED,
             additional=lambda rec, row, env: {'routing_failure_listed': rec['routing_failures'] == [{'instrument_id': badrouting['id'], 'error': "ValueError: unknown op 'IR02_INVALID_OP'"}],
                                               'peer_executed': inspect_record(rec, W['id'])[0]['status'] == E.EXEC_OK},
             contract='Malformed activation operation is ROUTING_FAILED with no envelope; healthy peer must run. This injects a failure, not an unsupported production event.')
run_dispatch('IR02-24-execution-failure-isolated', event('IR02-24', 'VALUE_COMBINATION', broken),
             [vinst, W], vinst['id'], E.EXEC_FAILED,
             additional=lambda rec, row, env: {'not_mislabeled_routing_failure': rec['routing_failures'] == [],
                                               'peer_executed': inspect_record(rec, W['id'])[0]['status'] == E.EXEC_OK})

# The native vintage instrument runs successfully before its adapter's output
# carries a deliberately malformed follow-up. This separates native execution
# from the subsequent dispatcher routing stage; not a new production route.
followup_native_calls = []
def followup_adapter(good):
    def adapter(payload, mod):
        output = R._ri02(payload, mod)
        followup_native_calls.append({'good_followup': good, 'native_before_followup': copy.deepcopy(output[0]), 'native_finding_before_followup': output[1]})
        output[0]['followup_events'] = [{'type': 'IR02_ONLY_FOLLOWUP'}] if good else [{}]
        return output
    return adapter

parent_good = dict(vinst, id='IR02.followup_parent_good', adapter=followup_adapter(True))
child = dict(W, id='IR02.followup_child', when=[{'field': 'type', 'op': '==', 'value': 'IR02_ONLY_FOLLOWUP'}])
run_dispatch('IR02-25-valid-followup-control', event('IR02-25', 'VALUE_COMBINATION', V),
             [parent_good, child], parent_good['id'], E.EXEC_OK, E.ESTABLISHED_ABSENT,
             additional=lambda rec, row, env: {'child_executed': len(rec['followups']) == 1 and inspect_record(rec['followups'][0], child['id'])[0]['status'] == E.EXEC_OK})
parent_bad = dict(vinst, id='IR02.followup_parent_bad', adapter=followup_adapter(False))
fitem = run_dispatch('IR02-26-malformed-followup-misclassified', event('IR02-26', 'VALUE_COMBINATION', V),
             [parent_bad, W], parent_bad['id'], E.EXEC_FAILED,
             additional=lambda rec, row, env: {'native_success_proved_by_side_channel': followup_native_calls[-1]['native_finding_before_followup'] == E.ESTABLISHED_ABSENT,
                                               'error_is_followup_missing_type': env['unresolved_conditions'] == ["KeyError: 'type'"],
                                               'no_routing_failure_record': rec['routing_failures'] == [],
                                               'peer_executed': inspect_record(rec, W['id'])[0]['status'] == E.EXEC_OK},
             contract='Desired contract: successful native execution/finding remains available; malformed followup is a separate routing failure. Reproduction expectation: implementation instead erases native output/finding and marks EXECUTION_FAILED.')
fitem['contract_conformant'] = False
fitem['side_channel_native_calls'] = copy.deepcopy(followup_native_calls)
emit({'case_id': fitem['case_id'], 'contract_conformant': False,
      'native_execution_side_channel': followup_native_calls,
      'desired_positive_outcome': 'parent execution/finding preserved; follow-up routing failure separately visible',
      'actual_negative_outcome': 'parent EXECUTION_FAILED; native_output/finding null; routing_failures empty'})

# Direct shared-envelope API probes: no dispatcher adapter is involved.
def envelope_probe(case_id, execution, finding_, outcome, should_reject):
    item = {'case_id': case_id, 'kind': 'envelope_api', 'utc': utc(),
            'input': {'execution': execution, 'finding': finding_, 'assessment_outcome': outcome},
            'expected_contract_rejection': should_reject}
    try:
        env = E.wrap('IR02.direct_contract', 'synthetic-test', case_id, [], [], finding_,
                     execution=execution, assessment_outcome=outcome, native_output=None)
        item['actual_envelope'] = env
        item['actual_rejected'] = False
    except E.EnvelopeError as exc:
        item['actual_exception'] = str(exc)
        item['actual_rejected'] = True
    item['contract_conformant'] = item['actual_rejected'] == should_reject
    item['ran_versus_detected'] = 'Envelope construction/validation only; no native instrument executed and no absence was measured.'
    results.append(item)
    emit(item)
    return item

p_failed = envelope_probe('IR02-27-failed-envelope-with-absence', E.EXEC_FAILED,
                          E.finding(E.ESTABLISHED_ABSENT, 'IR02 deliberately unsupported absence'), None, True)
p_notrun = envelope_probe('IR02-28-notrun-envelope-with-absence', E.EXEC_NOT_RUN,
                          E.finding(E.ESTABLISHED_ABSENT, 'IR02 deliberately unsupported absence'), None, True)
p_missing = envelope_probe('IR02-29-executed-no-finding-rejected', E.EXEC_OK, None, None, True)
p_outcome = envelope_probe('IR02-30-failed-outcome-rejected', E.EXEC_FAILED, None, 'IR02_INVALID_OUTCOME', True)
p_clean = envelope_probe('IR02-31-clean-failure-envelope', E.EXEC_FAILED, None, None, False)
assert not p_failed['actual_rejected']
assert not p_notrun['actual_rejected']
assert p_missing['actual_rejected'] and p_outcome['actual_rejected'] and not p_clean['actual_rejected']

# Hash files at the explicitly scoped revision, and compare working bytes. No
# baseline is executed or printed: IR-02 has no baseline reproduction mandate.
reviewed = [
    (ML, TARGET, 'experimental/instrument-dispatch/WORK_ORDER.md', 'read original contract'),
    (ML, TARGET, 'experimental/instrument-dispatch/dispatcher.py', 'read and executed'),
    (ML, TARGET, 'experimental/instrument-dispatch/envelope.py', 'read and executed'),
    (ML, TARGET, 'experimental/instrument-dispatch/registry.py', 'read and executed'),
    (ML, TARGET, 'experimental/instrument-dispatch/locate.py', 'read and executed'),
    (ML, TARGET, 'experimental/instrument-dispatch/find.py', 'source read only; not executed'),
    (ML, TARGET, 'experimental/instrument-dispatch/revalidation.py', 'read and executed'),
    (ML, TARGET, 'premise-traceability/register_map.py', 'relevant ranges read; load_layer executed'),
    (SIM, DEPENDENCY, 'effective-redundancy-audit/effective_redundancy.py', 'read and executed'),
    (SIM, DEPENDENCY, 'labor-instrument/vintage_store.py', 'read and executed'),
    (SIM, DEPENDENCY, 'term-drift-citation/citation.py', 'read and transfers executed; accidental embedded selftest exposure disclosed'),
    (SIM, DEPENDENCY, 'claim-record/record.py', 'only import ranges read; imported by also_loads; derive_clock not invoked'),
    (SIM, DEPENDENCY, 'tools/sourced.py', 'function/import names inspected only; gate not invoked'),
]
manifest = []
for repo, rev, rel, access in reviewed:
    pinned = subprocess.check_output(['git', '-C', str(repo), 'show', rev + ':' + rel])
    working = (repo / rel).read_bytes()
    h = hashlib.sha256(pinned).hexdigest()
    assert working == pinned
    manifest.append({'absolute_path': str(repo / rel), 'revision': rev, 'sha256_at_revision': h,
                     'working_bytes_equal_pinned': True, 'review_access': access})
# Enumerate actual imported project Python modules for transitive execution trace.
imported = []
for name, module in sorted(sys.modules.items()):
    fn = getattr(module, '__file__', None)
    if fn and (str(ML) + '/' in fn or str(SIM) + '/' in fn):
        p = Path(fn).resolve()
        if p.is_file():
            repo, rev = (ML, TARGET) if p.is_relative_to(ML) else (SIM, DEPENDENCY)
            rel = str(p.relative_to(repo))
            pinned = subprocess.check_output(['git', '-C', str(repo), 'show', rev + ':' + rel])
            assert p.read_bytes() == pinned
            imported.append({'module': name, 'absolute_path': str(p), 'revision': rev,
                             'sha256_at_revision': hashlib.sha256(pinned).hexdigest()})
end_status = {str(p): git(p, 'status', '--porcelain') for p in (ML, SIM)}
assert end_status == start_status
summary = {'IR': 'IR-02', 'finished_utc': utc(), 'dispatch_cases': len([r for r in results if r['kind'] == 'dispatch']),
           'envelope_cases': len([r for r in results if r['kind'] == 'envelope_api']),
           'harness_errors': harness_errors,
           'contract_nonconformant_case_ids': [r['case_id'] for r in results if r.get('contract_conformant') is False],
           'repository_status_unchanged': True, 'exit_repository_status': end_status,
           'reviewed_manifest': manifest, 'imported_modules': imported,
           'limitations': ['No baseline output or historical correction comparison.',
                           'Synthetic declarations are not independently verified empirical evidence.',
                           'Malformed follow-up and direct envelope probes are injected API-boundary cases, not claims of occurrence in the stock registry.',
                           'Citation native file full-read accidentally exposed embedded selftest/example content; fixtures here do not use those contents.',
                           'No exhaustive instrument, routing, temporal, correspondence, or adapter-fidelity coverage.']}
(ROOT / 'evidence/IR-02_results.json').write_text(json.dumps({'results': results, 'summary': summary}, sort_keys=True, indent=2, default=repr) + '\n')
emit(summary)
print('IR02_HARNESS_EXIT=' + str(1 if harness_errors else 0), flush=True)
sys.exit(1 if harness_errors else 0)
