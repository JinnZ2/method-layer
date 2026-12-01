#!/usr/bin/env python3
"""IR-06 independent routing probes. Does not write into either repository."""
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
from unittest.mock import patch

ML = Path('/home/ubuntu/independent_review/method-layer')
SIM = Path('/home/ubuntu/independent_review/Simulators')
TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
DEPENDENCY = 'b40dfdee8ee70310c62b712d8c2dc5c172c3f30e'
ORDER = 'cb900b5a26ff06b6c7febf4a9b37fd64e0139854'
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['SIMULATORS_PATH'] = str(SIM)
sys.dont_write_bytecode = True
sys.path.insert(0, str(ML / 'experimental/instrument-dispatch'))
import dispatcher as D
import envelope as E
import registry as R

IDS = {
    'source': 'ri01.effective_redundancy',
    'vintage': 'ri02.vintage_as_of',
    'frame': 'ri03.declared_frame',
    'term': 'ri04.citation_transfer',
    'reval': 'ri05.assumption_revalidation',
    'clock': 'ri05.claim_clock',
    'dependent': 'ri05.dependent_review',
    'grade': 'ri06.register_grade',
    'join': 'ri07.register_join',
    'gate': 'ri07.sourced_gate',
}
CHECKS = []
RESULTS = []


def emit(kind, data):
    print(json.dumps({'kind': kind, 'data': data}, sort_keys=True, default=repr), flush=True)


def check(label, actual, expected):
    ok = actual == expected
    CHECKS.append({'label': label, 'ok': ok, 'actual': actual, 'expected': expected})
    emit('check', CHECKS[-1])
    return ok


def reference(event):
    """Independently transcribed inspectable rules, no registry/dispatcher calls.

    This tests compliance with existing labels and thresholds, NOT that those
    labels and thresholds exhaust every methodological opportunity in WORK_ORDER.
    """
    t = event.get('type')
    p = event.get('payload') or {}
    want = set()
    if t == 'CLAIM_SUPPORT' and isinstance(p.get('sources'), (list, tuple)) and len(p['sources']) >= 2:
        want.add(IDS['source'])
    if t == 'VALUE_COMBINATION' and isinstance(p.get('operands'), (list, tuple)) and len(p['operands']) >= 2:
        want.add(IDS['vintage'])
    if t == 'BOUNDARY_TRANSFER':
        want.add(IDS['frame'])
    if t in ('TERM_TRANSLATION', 'TERM_RENAME'):
        want.add(IDS['term'])
    if t == 'INHERITED_ASSUMPTION':
        want.add(IDS['reval'])
    if 'clock' in p:
        want.add(IDS['clock'])
    if t == 'ASSUMPTION_INVALIDATED':
        want.add(IDS['dependent'])
    if t == 'ABSENCE_INFERENCE':
        want.add(IDS['grade'])
    if t == 'PREMISE_PROMOTION':
        want.add(IDS['join'])
    if isinstance(p.get('evidence'), (list, tuple)) and len(p['evidence']) >= 1:
        want.add(IDS['gate'])
    return want


def fixture(name, typ, payload):
    return {'event_id': 'IR06/' + name, 'type': typ, 'payload': copy.deepcopy(payload)}


def statuses(rec):
    return {r['instrument_id']: r['status'] for r in rec['records']}


def envelope_for(rec, ident):
    return next(e for e in rec['envelopes'] if e['instrument_id'] == ident)


def tree_occurrences(rec, path='root'):
    result = {path: sorted(r['instrument_id'] for r in rec['records']
                           if r['status'] not in (D.NOT_APPLICABLE, D.ROUTING_FAILED))}
    for i, child in enumerate(rec['followups']):
        result.update(tree_occurrences(child, path + '/' + str(i)))
    return result


def run_native(name, event, expected_status=None, child_expected=None):
    before = copy.deepcopy(event)
    rec = D.dispatch(event)
    want = reference(event)
    root_actual = {r['instrument_id'] for r in rec['records']
                   if r['status'] not in (D.NOT_APPLICABLE, D.ROUTING_FAILED)}
    expected_nodes = {'root': sorted(want)}
    if child_expected is not None:
        expected_nodes['root/0'] = sorted(child_expected)
    check(name + ': root reference applicability', sorted(root_actual), sorted(want))
    check(name + ': occurrence reference', tree_occurrences(rec), expected_nodes)
    check(name + ': caller input unchanged', event, before)
    if expected_status:
        for ident, st in expected_status.items():
            check(name + ': status ' + ident, statuses(rec).get(ident), st)
    emit('native_case', {'name': name, 'event': event, 'reference_root': sorted(want),
                         'reference_nodes': expected_nodes, 'record': rec,
                         'ran_tree': sorted(D.activated(rec)),
                         'assessment_states_root': {e['instrument_id']: e['finding']
                             for e in rec['envelopes']}})
    RESULTS.append((name, rec))
    return rec


# These values were chosen here, not copied from repository fixtures.
SOURCES = [{'id': 'IR06-copper', 'shared_nodes': ['IR06-mill']},
           {'id': 'IR06-tin', 'shared_nodes': ['IR06-mill']},
           {'id': 'IR06-zinc', 'shared_nodes': ['IR06-separate']}]
FRAME_A = {'boundary': 'IR06-district-east', 'horizon': 'IR06-season-17',
           'who_counts': 'IR06-resident-machines', 'sign_source': 'IR06-meter',
           'logic': 'IR06-additive', 'observer_access': 'verified'}
FRAME_B = dict(FRAME_A, boundary='IR06-district-west')
CITATION = {'term': 'IR06-buffer', 'source': 'IR06-synthetic-manual',
            'referent_at_measurement': 'IR06-water-buffer',
            'load_bearing': ['IR06-liquid-storage'],
            'present_referent': 'IR06-message-queue', 'load_bearing_now': 'REMOVED',
            'status': 'IR06-reader-declaration', 'declared_by': 'IR06-independent-reviewer'}
LAYER_A = {'name': 'IR06-probe-A', 'measurand': 'IR06-vibration', 'range': 'IR06-rack-17',
           'instrument': 'IR06-probe-red', 'grade': 'UNMEASURED', 'resolution': 7,
           'cells': {'17': 'NODATA'}}
LAYER_B = dict(LAYER_A, name='IR06-probe-B', instrument='IR06-probe-blue')
EVIDENCE = [{'value': 'sealed', 'source_text': 'IR06 valve sealed',
             'locator': {'doc': 'IR06-created-text', 'line_no': 17}, 'span': [11, 17]}]
BAD_EVIDENCE = copy.deepcopy(EVIDENCE)
BAD_EVIDENCE[0]['value'] = 'open'
CLOCK = {'time_constant': {'state': 'UNMEASURED', 'why': 'IR06 no decay study'},
         'rate_ceiling': {'state': 'UNMEASURED', 'why': 'IR06 no rate trial'},
         'coupling': {'state': 'UNMEASURED', 'why': 'IR06 no coupling trial'}}
OPERANDS = [{'name': 'IR06-watts', 'series_id': 'IR06-W', 'period': '2026-Q2',
             'release_date': '2026-07-03', 'value': 23},
            {'name': 'IR06-hours', 'series_id': 'IR06-H', 'period': '2026-Q2',
             'release_date': '2026-08-05', 'value': 31}]
VERSIONS = [{'series_id': 'IR06-W', 'period': '2026-Q2', 'release_date': '2026-07-03', 'value': 23},
            {'series_id': 'IR06-H', 'period': '2026-Q2', 'release_date': '2026-08-05', 'value': 31}]
ASSUMPTION = {'assumption_id': 'IR06-transit-window',
              'category': 'transportation_substitution_capacity',
              'original_formulation': 'IR06 transit duration is below seventeen days.',
              'calibration_interval': {'start': '2026-06-01', 'end': '2026-12-31'},
              'last_verified': {'date': '2026-10-02', 'conditions': {'IR06-transit_days': 11}},
              'evidence': ['IR06-declaration-17'], 'dependents': ['IR06-schedule-23'],
              'expiry_conditions': [{'variable': 'IR06-transit_days', 'op': '>=',
                                     'threshold': 17, 'basis': 'IR06 capacity constraint'}]}
OBS = {'IR06-transit_days': {'value': 19, 'as_of': '2026-11-11',
                           'grade': 'MEASURED_PRESENT', 'source': 'IR06-timed-trial-23'}}


def synthetic_inst(ident, when, adapter, requires=(), repo='method-layer',
                   path='experimental/instrument-dispatch/registry.py', pin=None):
    return {'id': ident, 'ri': 'IR06-CONTROL', 'repo': repo, 'path': path, 'pin': pin,
            'when': when, 'requires': list(requires), 'adapter': adapter,
            'vocabulary': 'IR06_SIGNAL', 'absence_observable': True,
            'observability_reason': 'synthetic routing control', 'finder_entry': None,
            'function': 'IR06 harness adapter'}


def signal(native=None):
    return (native if native is not None else {'signal': 'IR06-observed'}, E.PRESENT,
            'IR06 synthetic signal observed', 'IR06_SIGNAL', ['synthetic control only'])


def main():
    emit('environment', {'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                         'python': sys.version, 'platform': platform.platform(),
                         'cwd': str(Path.cwd()), 'sys_path_initial': sys.path,
                         'SIMULATORS_PATH': os.environ['SIMULATORS_PATH'],
                         'dont_write_bytecode': sys.dont_write_bytecode,
                         'method_revision': subprocess.check_output(['git', '-C', str(ML), 'rev-parse', 'HEAD'], text=True).strip(),
                         'dependency_revision': subprocess.check_output(['git', '-C', str(SIM), 'rev-parse', 'HEAD'], text=True).strip()})
    assert subprocess.check_output(['git', '-C', str(ML), 'rev-parse', 'HEAD'], text=True).strip() == TARGET
    assert subprocess.check_output(['git', '-C', str(SIM), 'rev-parse', 'HEAD'], text=True).strip() == DEPENDENCY

    native_cases = [
        ('N01-source', fixture('N01-source', 'CLAIM_SUPPORT', {'sources': SOURCES})),
        ('N02-vintage', fixture('N02-vintage', 'VALUE_COMBINATION', {'operands': OPERANDS, 'versions': VERSIONS, 'as_of': '2026-11-12'})),
        ('N03-frame', fixture('N03-frame', 'BOUNDARY_TRANSFER', {'frame_a': FRAME_A, 'frame_b': FRAME_B})),
        ('N04-translation', fixture('N04-translation', 'TERM_TRANSLATION', {'citation': CITATION})),
        ('N05-rename', fixture('N05-rename', 'TERM_RENAME', {'citation': CITATION})),
        ('N06-grade', fixture('N06-grade', 'ABSENCE_INFERENCE', {'layer': LAYER_A, 'asserted': 'absent'})),
        ('N07-join', fixture('N07-join', 'PREMISE_PROMOTION', {'layer_a': LAYER_A, 'layer_b': LAYER_B})),
        ('N08-dependent', fixture('N08-dependent', 'ASSUMPTION_INVALIDATED', {'dependents': ['IR06-schedule-23']})),
        ('N09-generic-two-triggers', fixture('N09-generic-two-triggers', 'IR06_ARBITRARY', {'clock': CLOCK, 'as_of': '2026-11-12', 'evidence': EVIDENCE})),
    ]
    for name, ev in native_cases:
        run_native(name, ev, {i: E.EXEC_OK for i in reference(ev)})

    multi = fixture('N10-simultaneous-followup', 'INHERITED_ASSUMPTION',
                    {'record': ASSUMPTION, 'observations': OBS, 'as_of': '2026-11-12',
                     'clock': CLOCK, 'evidence': BAD_EVIDENCE})
    multi_rec = run_native('N10-simultaneous-followup', multi,
                          {IDS[k]: E.EXEC_OK for k in ('reval', 'clock', 'gate')},
                          {IDS['dependent']})
    check('N10: revalidation detected expiry', envelope_for(multi_rec, IDS['reval'])['assessment_outcome'], 'INVALIDATED_BY_EVIDENCE')
    check('N10: evidence mismatch detected', envelope_for(multi_rec, IDS['gate'])['native_output']['gate'], ['UNRATED:span_mismatch'])
    check('N10: unmeasured clock did run but did not measure a discrepancy', envelope_for(multi_rec, IDS['clock'])['finding']['state'], E.UNMEASURED)
    valid_obs = copy.deepcopy(OBS)
    valid_obs['IR06-transit_days']['value'] = 13
    valid = fixture('N11-no-invalidation-followup', 'INHERITED_ASSUMPTION',
                    {'record': ASSUMPTION, 'observations': valid_obs, 'as_of': '2026-11-12'})
    vr = run_native('N11-no-invalidation-followup', valid, {IDS['reval']: E.EXEC_OK})
    check('N11: no unnecessary dependent activation', vr['followups'], [])
    check('N11: within-bounds assessment', envelope_for(vr, IDS['reval'])['assessment_outcome'], 'APPLICABLE')

    mixed = fixture('N12-multi-issue-contract', 'CLAIM_SUPPORT',
                    {'sources': SOURCES, 'frame_a': FRAME_A, 'frame_b': FRAME_B,
                     'citation': CITATION, 'operands': OPERANDS, 'versions': VERSIONS,
                     'clock': CLOCK, 'evidence': EVIDENCE, 'as_of': '2026-11-12'})
    mixed_rec = run_native('N12-multi-issue-contract', mixed,
                          {IDS[k]: E.EXEC_OK for k in ('source', 'clock', 'gate')})
    for key in ('frame', 'term', 'vintage'):
        inst = next(i for i in R.INSTRUMENTS if i['id'] == IDS[key])
        native_module = D._module(inst['repo'], inst['path'])
        out = inst['adapter'](copy.deepcopy(mixed['payload']), native_module)
        emit('contract_opportunity_direct_adapter', {'instrument_id': inst['id'],
             'direct_adapter_output': out, 'dispatch_status': statuses(mixed_rec)[inst['id']],
             'note': 'Direct execution proves a detectable opportunity, not a mandatory activation contract.'})
        check('N12: direct opportunity ' + inst['id'], out[1], E.PRESENT)

    negatives = [
        ('N13-unknown-label', fixture('N13-unknown-label', 'claim_support', {'sources': SOURCES}), {}),
        ('N14-single-source', fixture('N14-single-source', 'CLAIM_SUPPORT', {'sources': SOURCES[:1]}), {}),
        ('N15-single-operand', fixture('N15-single-operand', 'VALUE_COMBINATION', {'operands': OPERANDS[:1], 'versions': VERSIONS, 'as_of': '2026-11-12'}), {}),
        ('N16-no-generic-triggers', fixture('N16-no-generic-triggers', 'IR06_ARBITRARY', {'evidence': []}), {}),
        ('N17-clock-no-date', fixture('N17-clock-no-date', 'IR06_ARBITRARY', {'clock': CLOCK}), {IDS['clock']: 'NOT_EXECUTED:INSUFFICIENT_INPUT'}),
        ('N18-boundary-no-frames', fixture('N18-boundary-no-frames', 'BOUNDARY_TRANSFER', {}), {IDS['frame']: 'NOT_EXECUTED:INSUFFICIENT_INPUT'}),
        ('N19-source-input-absent', fixture('N19-source-input-absent', 'CLAIM_SUPPORT', {}), {IDS['source']: D.NOT_APPLICABLE}),
        ('N20-operand-input-absent', fixture('N20-operand-input-absent', 'VALUE_COMBINATION', {}), {IDS['vintage']: D.NOT_APPLICABLE}),
        ('N21-unsupported-term-label', fixture('N21-unsupported-term-label', 'TERM_RENAMED', {'citation': CITATION}), {IDS['term']: D.NOT_APPLICABLE}),
        ('N22-adapter-failure-peer-success', fixture('N22-adapter-failure-peer-success', 'IR06_ARBITRARY', {'clock': CLOCK, 'as_of': '2026-11-12', 'evidence': [{'value': 'IR06'}]}), {IDS['clock']: E.EXEC_OK, IDS['gate']: E.EXEC_FAILED}),
    ]
    for name, ev, st in negatives:
        rr = run_native(name, ev, st)
        if name == 'N22-adapter-failure-peer-success':
            check('N22: failed gate no finding', envelope_for(rr, IDS['gate'])['finding'], None)
            check('N22: clock native output retained', isinstance(envelope_for(rr, IDS['clock'])['native_output'], dict), True)

    # Oracle sensitivity controls: mutation is only to copies in this process.
    removed = [i for i in R.INSTRUMENTS if i['id'] != IDS['dependent']]
    removed_rec = D.dispatch(multi, registry=removed)
    expected_tree = reference(multi) | {IDS['dependent']}
    check('M01: scorer detects independently labelled missed followup', D.evaluate(removed_rec, expected_tree)['missed'], [IDS['dependent']])
    emit('mutant_omission', {'record': removed_rec, 'expected': sorted(expected_tree), 'score': D.evaluate(removed_rec, expected_tree)})
    widened = copy.deepcopy(R.INSTRUMENTS)
    next(i for i in widened if i['id'] == IDS['frame'])['when'] = [{'field': 'type', 'op': '==', 'value': 'CLAIM_SUPPORT'}]
    widened_rec = D.dispatch(mixed, registry=widened)
    check('M02: scorer detects unnecessary activation', D.evaluate(widened_rec, reference(mixed))['unnecessary'], [IDS['frame']])
    emit('mutant_unnecessary', {'record': widened_rec, 'expected': sorted(reference(mixed)), 'score': D.evaluate(widened_rec, reference(mixed))})

    # Routing clause failure, missing adapter, and missing dependency controls.
    broken = synthetic_inst('IR06.broken-clause', [{'field': 'type', 'op': 'IR06_INVALID_OP'}], lambda p, m: signal())
    isolated = D.dispatch(multi, registry=[broken] + R.INSTRUMENTS)
    check('F01: unsupported clause isolated', statuses(isolated)['IR06.broken-clause'], D.ROUTING_FAILED)
    check('F01: real peers preserve complete envelopes', isolated['envelopes'], multi_rec['envelopes'])
    check('F01: real followup preserved', statuses(isolated['followups'][0])[IDS['dependent']], E.EXEC_OK)
    emit('routing_clause_failure', isolated)
    not_run = [synthetic_inst('IR06.no-adapter', [], None),
               synthetic_inst('IR06.no-dependency', [], lambda p, m: signal(), repo='Simulators', path='IR06-absent-module.py', pin='IR06-no-pin')]
    nr = D.dispatch(fixture('F02-unexecuted', 'IR06_ARBITRARY', {}), registry=not_run)
    check('F02: no adapter explicit', statuses(nr)['IR06.no-adapter'], 'NOT_EXECUTED:NO_ADAPTER')
    check('F02: dependency absence explicit', statuses(nr)['IR06.no-dependency'], 'NOT_EXECUTED:DEPENDENCY_NOT_PRESENT')
    check('F02: no execution despite applicability', sorted(D.activated(nr)), [])
    check('F02: both applicable', sorted(D.applicable(nr)), ['IR06.no-adapter', 'IR06.no-dependency'])
    check('F02: correct applicability score is not execution coverage',
          D.evaluate(nr, ['IR06.no-adapter', 'IR06.no-dependency']),
          {'correct': ['IR06.no-adapter', 'IR06.no-dependency'], 'missed': [], 'unnecessary': []})
    emit('applicable_not_executed', nr)

    # Follow-up routing infrastructure failure, not an adapter failure.
    calls = []
    producer_native = {'signal': 'IR06-parent-observed', 'followup_events': [{'type': 'IR06_CHILD'}]}
    def producer(p, m):
        calls.append('producer')
        return signal(copy.deepcopy(producer_native))
    def peer(p, m):
        calls.append('peer')
        return signal({'signal': 'IR06-peer-observed'})
    fu_reg = [synthetic_inst('IR06.producer', [{'field': 'type', 'op': '==', 'value': 'IR06_PARENT'}], producer),
              synthetic_inst('IR06.child-version-probe', [{'field': 'type', 'op': '==', 'value': 'IR06_CHILD'}],
                 lambda p, m: signal(), repo='Simulators', path='tools/sourced.py',
                 pin='2d26e764a17e6465adcbe22bcead417a9ac6300147ac4406cea1c6c0f9cf97c6'),
              synthetic_inst('IR06.peer', [], peer)]
    fu_event = fixture('F03-version-failure', 'IR06_PARENT', {})
    clean_fu = D.dispatch(fu_event, registry=fu_reg)
    check('F03-negative: parent success reachable', statuses(clean_fu)['IR06.producer'], E.EXEC_OK)
    check('F03-negative: child peer invoked', statuses(clean_fu['followups'][0])['IR06.peer'], E.EXEC_OK)
    emit('followup_no_fault', {'calls': list(calls), 'record': clean_fu})
    calls.clear()
    original_hash = D.L.sha256_file
    def hash_fault(p):
        if str(p) == str(SIM / 'tools/sourced.py'):
            raise PermissionError('IR06 injected read denial during child version check')
        return original_hash(p)
    with patch.object(D.L, 'sha256_file', side_effect=hash_fault):
        fault_fu = D.dispatch(fu_event, registry=fu_reg)
    lost_env = envelope_for(fault_fu, 'IR06.producer')
    emit('followup_version_fault', {'expected': {'parent_status': E.EXEC_OK,
             'parent_native_retained': producer_native, 'child_routing_failure_recorded': True,
             'child_peer_executed': True}, 'calls': list(calls), 'record': fault_fu})
    # Characterization assertions confirm the observed defect, not desired behavior.
    check('F03-positive defect observed: completed producer labelled failed', statuses(fault_fu)['IR06.producer'], E.EXEC_FAILED)
    check('F03-positive defect observed: completed native output erased', lost_env['native_output'], None)
    check('F03-positive defect observed: completed finding erased', lost_env['finding'], None)
    check('F03-positive defect observed: child subtree dropped', fault_fu['followups'], [])
    check('F03-positive: later root peer still executes', statuses(fault_fu)['IR06.peer'], E.EXEC_OK)
    check('F03-positive: producer ran and child peer did not', calls, ['producer', 'peer'])
    check('F03-positive: failure attributed as execution not routing', fault_fu['routing_failures'], [])

    # Recursive prevention: positive same-id/type cycle, negative new-type path.
    recursion_calls = []
    def recursive(p, m):
        typ = p['current_type']
        recursion_calls.append(typ)
        remaining = p.get('remaining', [])
        fu = [] if not remaining else [{'type': remaining[0], 'current_type': remaining[0], 'remaining': remaining[1:]}]
        return signal({'seen_type': typ, 'followup_events': fu})
    rr_inst = synthetic_inst('IR06.recursive', [], recursive, requires=['current_type'])
    loop_ev = fixture('R01-cycle', 'IR06_LOOP', {'current_type': 'IR06_LOOP', 'remaining': ['IR06_LOOP']})
    loop = D.dispatch(loop_ev, registry=[rr_inst])
    check('R01: repeats blocked', statuses(loop['followups'][0])['IR06.recursive'], 'NOT_EXECUTED:RECURSION_BLOCKED')
    check('R01: exactly one adapter invocation', recursion_calls, ['IR06_LOOP'])
    emit('recursion_cycle', {'calls': list(recursion_calls), 'record': loop})
    recursion_calls.clear()
    acyclic = D.dispatch(fixture('R02-new-types', 'IR06_A', {'current_type': 'IR06_A', 'remaining': ['IR06_B', 'IR06_C']}), registry=[rr_inst])
    check('R02: different types not falsely blocked', recursion_calls, ['IR06_A', 'IR06_B', 'IR06_C'])
    check('R02: terminal execution succeeds', statuses(acyclic['followups'][0]['followups'][0])['IR06.recursive'], E.EXEC_OK)
    emit('recursion_acyclic_control', {'calls': list(recursion_calls), 'record': acyclic})
    recursion_calls.clear()
    depth_rec = D.dispatch(fixture('R03-depth', 'IR06_D0', {'current_type': 'IR06_D0', 'remaining': ['IR06_D1', 'IR06_D2', 'IR06_D3', 'IR06_D4', 'IR06_D5']}), registry=[rr_inst])
    end = depth_rec
    while end['followups']:
        end = end['followups'][0]
    check('R03: unique-type depth bound explicit', statuses(end)['IR06.recursive'], 'NOT_EXECUTED:DEPTH_LIMIT')
    check('R03: max-depth inclusivity measured', recursion_calls, ['IR06_D0', 'IR06_D1', 'IR06_D2', 'IR06_D3'])
    emit('recursion_depth_control', {'calls': list(recursion_calls), 'record': depth_rec})
    sibling_calls = []
    def sibling_producer(p, m):
        return signal({'followup_events': [{'type': 'IR06_LEAF', 'token': 'IR06-left'},
                                           {'type': 'IR06_LEAF', 'token': 'IR06-right'}]})
    def sibling_leaf(p, m):
        sibling_calls.append(p['token'])
        return signal({'token': p['token']})
    sibreg = [synthetic_inst('IR06.brancher', [{'field': 'type', 'op': '==', 'value': 'IR06_BRANCH'}], sibling_producer),
              synthetic_inst('IR06.leaf', [{'field': 'type', 'op': '==', 'value': 'IR06_LEAF'}], sibling_leaf, requires=['token'])]
    sib = D.dispatch(fixture('R04-siblings', 'IR06_BRANCH', {}), registry=sibreg)
    check('R04: same instrument/type in sibling chains not blocked', sibling_calls, ['IR06-left', 'IR06-right'])
    emit('recursion_sibling_control', {'calls': sibling_calls, 'record': sib})

    # Hash pinned git blobs and working files; no content is printed.
    reviewed_ml = ['experimental/instrument-dispatch/WORK_ORDER.md',
        'experimental/instrument-dispatch/dispatcher.py', 'experimental/instrument-dispatch/registry.py',
        'experimental/instrument-dispatch/activation_index.json', 'experimental/instrument-dispatch/locate.py',
        'experimental/instrument-dispatch/envelope.py', 'experimental/instrument-dispatch/revalidation.py',
        'premise-traceability/register_map.py']
    reviewed_sim = ['effective-redundancy-audit/effective_redundancy.py', 'labor-instrument/vintage_store.py',
        'declared-frame/v2/check_frame.py', 'term-drift-citation/citation.py',
        'claim-record/record.py', 'tools/sourced.py', 'claim-record/frames.py']
    support_sim = ['sheet-structure-scan/no_severity.py']
    support_sim += sorted(str(p.relative_to(SIM)) for p in (SIM / 'claim-record/frames').glob('*.json'))
    manifest = []
    for root, revision, paths, role in [(ML, TARGET, reviewed_ml, 'reviewed'),
                                       (SIM, DEPENDENCY, reviewed_sim, 'reviewed'),
                                       (SIM, DEPENDENCY, support_sim, 'runtime support hashed; not source-reviewed')]:
        for rel in paths:
            blob = subprocess.check_output(['git', '-C', str(root), 'show', revision + ':' + rel])
            current = (root / rel).read_bytes()
            item = {'path': str(root / rel), 'revision': revision,
                    'sha256_at_revision': hashlib.sha256(blob).hexdigest(),
                    'sha256_working': hashlib.sha256(current).hexdigest(), 'role': role}
            manifest.append(item)
            check('pinned blob equals working file: ' + rel, item['sha256_working'], item['sha256_at_revision'])
    order_blob = subprocess.check_output(['git', '-C', str(ML), 'show', ORDER + ':experimental/instrument-dispatch/review/REVIEW_ORDER_2.md'])
    emit('review_order_hash', {'revision': ORDER, 'path': 'experimental/instrument-dispatch/review/REVIEW_ORDER_2.md', 'sha256': hashlib.sha256(order_blob).hexdigest()})
    emit('source_manifest', manifest)
    emit('loaded_modules', sorted(set(str(getattr(m, '__file__', '')) for m in sys.modules.values()
            if str(getattr(m, '__file__', '')).startswith((str(ML), str(SIM))))))
    emit('summary', {'utc_end': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'checks': len(CHECKS), 'failed_characterization_checks': [c for c in CHECKS if not c['ok']],
        'production_fixture_count': len(RESULTS),
        'production_instruments_executed': sorted(set().union(*(D.activated(r) for _, r in RESULTS))),
        'production_reference_mismatch_count': sum(not c['ok'] for c in CHECKS if 'reference' in c['label']),
        'not_claimed': 'No baseline reproduction, exhaustive routing completeness, or real-world methodological truth.'})
    return 0 if all(c['ok'] for c in CHECKS) else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc()
        sys.exit(2)
