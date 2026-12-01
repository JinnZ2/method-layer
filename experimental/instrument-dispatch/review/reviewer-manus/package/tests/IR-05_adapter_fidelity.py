#!/usr/bin/env python3
"""IR-05 independently selected synthetic fixtures. No repo fixtures or selftests.
All filesystem writes restricted to /home/ubuntu/independent_review/{tests,evidence}.
Native output snapshots below are REVIEWER serialization, not adapter output.
"""
import copy
import dataclasses
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import traceback
from enum import Enum

os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
sys.dont_write_bytecode = True
ML = Path('/home/ubuntu/independent_review/method-layer')
SIM = Path('/home/ubuntu/independent_review/Simulators')
HERE = ML / 'experimental/instrument-dispatch'
OUT = Path('/home/ubuntu/independent_review/evidence/IR-05_results.json')
os.environ['SIMULATORS_PATH'] = str(SIM)
sys.path.insert(0, str(HERE))
import dispatcher as D
import envelope as E
import registry as R
import revalidation as RV

TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
DEPENDENCY = 'b40dfdee8ee70310c62b712d8c2dc5c172c3f30e'
ORDER = 'cb900b5a26ff06b6c7febf4a9b37fd64e0139854'

def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True).strip()

def snapshot(x):
    """Loss-aware REVIEWER serializer. Keep native class, repr, slots/to_dict.
    Object identity comparison is separate because ids vary between runs.
    """
    if isinstance(x, Enum):
        return {'native_type': type(x).__module__ + '.' + type(x).__name__, 'value': x.value}
    if x is None or isinstance(x, (str, int, float, bool)):
        return x
    if isinstance(x, tuple) and hasattr(x, '_asdict'):
        return {'native_type': type(x).__name__, 'fields': snapshot(x._asdict()), 'repr': repr(x)}
    if isinstance(x, dict):
        return {str(k): snapshot(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [snapshot(v) for v in x]
    if isinstance(x, set):
        return sorted(snapshot(v) for v in x)
    fields = {}
    if dataclasses.is_dataclass(x):
        fields = {f.name: snapshot(getattr(x, f.name)) for f in dataclasses.fields(x)}
    elif hasattr(x, '__slots__'):
        fields = {k: snapshot(getattr(x, k)) for k in x.__slots__ if k != 'render'}
        if 'render' in x.__slots__:
            fields['render'] = 'callable; reviewer omitted executable function identity'
    out = {'native_type': type(x).__module__ + '.' + type(x).__name__, 'repr': repr(x), 'fields': fields}
    if hasattr(x, 'to_dict'):
        out['native_to_dict'] = snapshot(x.to_dict())
    return out

def attempt(fn):
    try:
        obj = fn()
        return {'returned': True, 'output': snapshot(obj)}, obj
    except Exception as exc:
        return {'returned': False, 'exception_type': type(exc).__name__, 'exception_message': str(exc),
                'traceback': traceback.format_exc()}, None

def clock(coupling=0.5):
    return {'time_constant': {'value': 6, 'units': 'days', 'basis': 'IR-05 synthetic thermal interval'},
            'rate_ceiling': {'value': 200, 'units': 'per_year', 'basis': 'IR-05 synthetic permissible rate'},
            'coupling': {'value': coupling, 'units': '1', 'basis': 'IR-05 synthetic elasticity'},
            'measured_on': '2026-07-03', 'measured_on_frame': 'iso_date'}

def layer(name='IR-05 alpine transect', grade='MEASURED_PRESENT', **changes):
    out = {'name': name, 'measurand': 'soil cobalt concentration', 'range': 'ridge transect 11',
           'instrument': 'IR-05 cobalt assay rig', 'grade': grade, 'resolution': 3,
           'cells': {'0': 7.2, '1': 'NODATA', '2': 'NOTFOUND'}}
    out.update(changes)
    return out

def assumption():
    return {'assumption_id': 'IR-05-A17', 'category': 'environmental_conditions',
            'original_formulation': 'Enclosure humidity remains below 70 percent.',
            'calibration_interval': {'start': '2026-05-01', 'end': '2026-09-30'},
            'last_verified': {'date': '2026-07-01', 'conditions': {'humidity': 45}},
            'evidence': ['IR-05 humidity register line 17'], 'dependents': ['IR-05 cooling calculation'],
            'expiry_conditions': [{'variable': 'humidity', 'op': '>=', 'threshold': 70,
                                   'basis': 'IR-05 independent synthetic operating limit'}]}

def citation(presence):
    return {'term': 'selectivity', 'source': 'IR-05 synthetic assay note page 8',
            'referent_at_measurement': 'assay with cobalt-selective membrane',
            'load_bearing': ['cobalt-selective membrane'],
            'present_referent': 'assay cell revision P', 'load_bearing_now': presence,
            'status': 'IR-05 declared synthetic reading', 'declared_by': 'IR-05 independent fixture author',
            'retest': 'NOT_INSTANTIABLE', 'coexisting': True, 'note': 'IR-05 no real source claim'}

FRAME = {'boundary': 'coastal basin J', 'horizon': '2026 flood season', 'who_counts': 'monitored outfalls',
         'sign_source': 'tide-gauge log', 'logic': 'mass balance', 'observer_access': 'verified'}
CASES = []
def case(name, iid, event_type, payload, state, status='EXECUTED', note=''):
    CASES.append({'case_id': 'IR-05-' + name, 'instrument_id': iid,
                  'event': {'event_id': 'IR-05-' + name, 'type': event_type, 'payload': payload},
                  'expected_status': status, 'expected_state': state, 'expectation': note})

case('01-shared-positive', 'ri01.effective_redundancy', 'CLAIM_SUPPORT',
     {'sources': [{'id': 'IR-05 north', 'shared_nodes': ['archive-IR05']},
                  {'id': 'IR-05 south', 'shared_nodes': ['archive-IR05']}]}, 'PRESENT',
     note='Declared shared node collapses two sources; per-node native Case.n_eff=1.')
case('01-separate-negative', 'ri01.effective_redundancy', 'CLAIM_SUPPORT',
     {'sources': [{'id': 'IR-05 north', 'shared_nodes': []},
                  {'id': 'IR-05 south', 'shared_nodes': []}]}, 'EXCLUDED',
     note='No declared shared node: no collapse within declared input; no global independence claim.')
case('01-two-groups-boundary', 'ri01.effective_redundancy', 'CLAIM_SUPPORT',
     {'sources': [{'id': 'IR-05 w1', 'shared_nodes': ['IR-05 west']},
                  {'id': 'IR-05 w2', 'shared_nodes': ['IR-05 west']},
                  {'id': 'IR-05 e1', 'shared_nodes': ['IR-05 east']},
                  {'id': 'IR-05 e2', 'shared_nodes': ['IR-05 east']}]}, 'PRESENT',
     note='Native per-node integers are 3,3; adapter union-find aggregate is 2, not a native return.')

VERSIONS = [{'series_id': 'IR-05 flow', 'period': '2026-Q2', 'release_date': '2026-07-10',
             'value': 17, 'adjustment_status': 'NSA'},
            {'series_id': 'IR-05 flow', 'period': '2026-Q2', 'release_date': '2026-08-10',
             'value': 19, 'adjustment_status': 'NSA'},
            {'series_id': 'IR-05 salt', 'period': '2026-Q2', 'release_date': '2026-08-10',
             'value': 4, 'adjustment_status': 'NSA'}]
OPS = [{'name': 'IR-05 flow operand', 'series_id': 'IR-05 flow', 'period': '2026-Q2',
        'release_date': '2026-08-10', 'value': 19},
       {'name': 'IR-05 salt operand', 'series_id': 'IR-05 salt', 'period': '2026-Q2',
        'release_date': '2026-08-10', 'value': 4}]
oldops = copy.deepcopy(OPS); oldops[0].update(release_date='2026-07-10', value=17)
case('02-mixed-positive', 'ri02.vintage_as_of', 'VALUE_COMBINATION',
     {'versions': copy.deepcopy(VERSIONS), 'operands': oldops, 'as_of': '2026-08-15'}, 'PRESENT',
     note='Native as_of returns two current Obs; adapter independently detects old operand release.')
case('02-current-negative', 'ri02.vintage_as_of', 'VALUE_COMBINATION',
     {'versions': copy.deepcopy(VERSIONS), 'operands': copy.deepcopy(OPS), 'as_of': '2026-08-15'},
     'ESTABLISHED_ABSENT', note='Both operands from same current release; preserve Obs identity metadata.')

fb = copy.deepcopy(FRAME); fb['boundary'] = 'inland basin Q'
case('03-mismatch-positive', 'ri03.declared_frame', 'BOUNDARY_TRANSFER',
     {'frame_a': copy.deepcopy(FRAME), 'frame_b': fb}, 'PRESENT', note='Native NOT DIRECTLY COMPARABLE.')
case('03-match-negative', 'ri03.declared_frame', 'BOUNDARY_TRANSFER',
     {'frame_a': copy.deepcopy(FRAME), 'frame_b': copy.deepcopy(FRAME)}, 'ESTABLISHED_ABSENT',
     note='Native DIRECTLY COMPARABLE with original why preserved.')

case('04-removed-positive', 'ri04.citation_transfer', 'TERM_TRANSLATION', {'citation': citation('REMOVED')},
     'PRESENT', note='Native DOES_NOT_TRANSFER; original_result and retest remain separate.')
case('04-retained-negative', 'ri04.citation_transfer', 'TERM_TRANSLATION', {'citation': citation('PRESENT')},
     'EXCLUDED', note='Native TRANSFERS; adapter ESTABLISHED_ABSENT; envelope visibly guarded to EXCLUDED.')

for label, val, state in [('crossed-positive', 82, 'PRESENT'), ('within-negative', 52, 'ESTABLISHED_ABSENT')]:
    case('05-reval-' + label, 'ri05.assumption_revalidation', 'INHERITED_ASSUMPTION',
         {'record': assumption(), 'as_of': '2026-07-20',
          'observations': {'humidity': {'value': val, 'as_of': '2026-07-18',
                                        'grade': 'MEASURED_PRESENT', 'source': 'IR-05 synthetic hygrometer line 17'}}},
         state, note='Compare exact local revalidate native result including dependent review followup.')
for label, asof, state in [('expired-positive', '2026-07-20', 'PRESENT'),
                           ('current-negative', '2026-07-10', 'ESTABLISHED_ABSENT')]:
    case('05-clock-' + label, 'ri05.claim_clock', 'CLOCK_INSPECTION', {'clock': clock(), 'as_of': asof}, state,
         note='Native DERIVED next_check=2026-07-15; deadline check is adapter logic.')
badclock = clock(); badclock['time_constant']['units'] = 'IR-05 unregistered duration'
case('05-clock-unregistered', 'ri05.claim_clock', 'CLOCK_INSPECTION',
     {'clock': badclock, 'as_of': '2026-07-20'}, 'UNMEASURED',
     note='Native UNDERIVABLE structured Finding becomes adapter string repr.')
clockrec = assumption(); clockrec['clock'] = copy.deepcopy(badclock)
case('05-reval-clock-boundary', 'ri05.assumption_revalidation', 'INHERITED_ASSUMPTION',
     {'record': clockrec, 'as_of': '2026-07-20',
      'observations': {'humidity': {'value': 52, 'as_of': '2026-07-18',
                                   'grade': 'MEASURED_PRESENT', 'source': 'IR-05 synthetic hygrometer line 17'}}},
     'ESTABLISHED_ABSENT', note='Fidelity check only: embedded native clock finding remains an object until JSON encoding.')
case('05-dependent-positive', 'ri05.dependent_review', 'ASSUMPTION_INVALIDATED',
     {'dependents': ['IR-05 cooling calculation', 'IR-05 corrosion forecast']}, 'PRESENT',
     note='This is a local listing adapter, no separate original canonical native instrument.')
case('05-dependent-empty-negative', 'ri05.dependent_review', 'ASSUMPTION_INVALIDATED',
     {'dependents': []}, 'PRESENT', note='Empty list is faithfully listed; unconditional PRESENT does not mean recalculation occurred.')
case('05-dependent-missing-negative', 'ri05.dependent_review', 'ASSUMPTION_INVALIDATED', {},
     None, 'NOT_EXECUTED:INSUFFICIENT_INPUT', note='Direct adapter KeyError; dispatcher refuses missing list without a native finding.')

case('06-assertion-mismatch-positive', 'ri06.register_grade', 'ABSENCE_INFERENCE',
     {'layer': layer(), 'asserted': 'absent'}, 'PRESENT',
     note='Native layer measured present; adapter flags contradictory absence assertion.')
case('06-assertion-match-negative', 'ri06.register_grade', 'ABSENCE_INFERENCE',
     {'layer': layer(grade='MEASURED_ABSENT', cells={'1': 'NODATA', '2': 'NOTFOUND'}), 'asserted': 'absent'},
     'ESTABLISHED_ABSENT', note='Native layer measured absent; adapter flags no grade/assertion mismatch.')
case('06-native-flags-boundary', 'ri06.register_grade', 'ABSENCE_INFERENCE',
     {'layer': layer(grade='MEASURED_DISCARDED', discards=[{'coarse_cell': '0', 'source_cell': '3',
                        'value': 'NOTFOUND', 'rule': 'IR-05 synthetic coarsen discard'}]), 'asserted': 'absent'},
     'PRESENT', note='Native DISCARD_RULE_UNDECLARED and retrievable discard/provenance should not be erased from native output.')
case('06-invalid-assertion-negative', 'ri06.register_grade', 'ABSENCE_INFERENCE',
     {'layer': layer(), 'asserted': 'IR-05 uncertain'}, None, 'EXECUTION_FAILED',
     note='Native layer loads; adapter rejects invalid assertion; dispatcher must not manufacture native finding.')

case('07-join-mismatch-positive', 'ri07.register_join', 'PREMISE_PROMOTION',
     {'layer_a': layer(), 'layer_b': layer(instrument='IR-05 incompatible assay rig')}, 'PRESENT',
     note='Native INCOMMENSURABLE(instrument) with full comparisons retained.')
case('07-join-match-negative', 'ri07.register_join', 'PREMISE_PROMOTION',
     {'layer_a': layer(), 'layer_b': layer(name='IR-05 replicate transect')}, 'ESTABLISHED_ABSENT',
     note='Native COMMENSURABLE with resolution and instrument-check record retained.')
case('07-join-bridge-negative', 'ri07.register_join', 'PREMISE_PROMOTION',
     {'layer_a': layer(), 'layer_b': layer(measurand='soil cobalt uptake proxy'),
      'relations': [{'measurand_a': 'soil cobalt concentration', 'measurand_b': 'soil cobalt uptake proxy',
                     'via': 'IR-05 synthetic bridging assay registration R17'}]},
     'ESTABLISHED_ABSENT', note='Native Relation constructor plus can_join supports declared bridge; adapter should return COMMENSURABLE.')

EVIDENCE = {'value': 'cobalt=7.2', 'source_text': 'cobalt=7.2; quality=verified', 'span': [0, 10],
            'locator': {'doc': 'IR-05 synthetic notebook.txt', 'line_no': 17,
                        'col_start': 5, 'col_end': 31, 'label': 'IR-05 assay column'}}
# The chosen value has 10 characters; literal slicing remains the independent positive control.
case('07-sourced-mismatch-positive', 'ri07.sourced_gate', 'EVIDENCE_INSPECTION',
     {'evidence': [dict(copy.deepcopy(EVIDENCE), value='cobalt=9.8')]}, 'PRESENT',
     note='Native gate returns Unrated(span_mismatch), carrying where and missing fields.')
case('07-sourced-match-negative', 'ri07.sourced_gate', 'EVIDENCE_INSPECTION',
     {'evidence': [copy.deepcopy(EVIDENCE)]}, 'ESTABLISHED_ABSENT',
     note='Native gate returns same Sourced object, value/source/locator/span; adapter retains PASS only.')
case('07-sourced-missing-negative', 'ri07.sourced_gate', 'EVIDENCE_INSPECTION',
     {'evidence': [dict(copy.deepcopy(EVIDENCE), source_text=None)]}, 'PRESENT',
     note='Native field_absent includes missing=(source,) and where=value; adapter retains reason only.')


def original_native(iid, p, mod):
    if iid == 'ri01.effective_redundancy':
        nodes = sorted({n for s in p['sources'] for n in s.get('shared_nodes', [])})
        calls = []
        for n in nodes:
            chans = [mod.Channel(s['id'], n not in s.get('shared_nodes', [])) for s in p['sources']]
            obj = mod.Case('event', 'event', 'held', {n}, chans)
            calls.append({'node': n, 'Case_input_review_snapshot': snapshot(obj),
                          'native_property': 'Case.n_eff', 'native_return': obj.n_eff})
        # Independent direct canonical ALL-shared-node input, not claimed equivalent to union-find.
        obj = mod.Case('IR-05 ALL declared nodes reference', 'synthetic', 'held', set(nodes),
                       [mod.Channel(s['id'], not bool(s.get('shared_nodes', []))) for s in p['sources']])
        return {'adapter_translated_native_calls': calls,
                'independent_all_shared_nodes_native_reference': {'input': snapshot(obj), 'return': obj.n_eff},
                'no_native_verdict_string': True}
    if iid == 'ri02.vintage_as_of':
        def fill(preserve):
            store = mod.VintageStore()
            added = []
            for v in p['versions']:
                args = [v[k] for k in ('series_id', 'period', 'release_date', 'value')]
                if preserve:
                    args.append(v.get('adjustment_status', 'SA'))
                added.append(store.add(*args))
            selected = [store.as_of(o['series_id'], o['period'], p['as_of']) for o in p['operands']]
            return {'add_returns': added, 'as_of_returns': selected}
        return {'adapter_translated_native_calls': fill(False),
                'independent_metadata_preserving_native_calls': fill(True), 'no_native_verdict_string': True}
    if iid == 'ri03.declared_frame':
        return mod.compare(p['frame_a'], p['frame_b'])
    if iid == 'ri04.citation_transfer':
        obj = mod.Citation(**p['citation'])
        return {'native_method_return': obj.transfers(),
                'native_object_provenance_fields': {k: getattr(obj, k) for k in ('declared_by', 'source', 'note',
                                            'referent_at_measurement', 'present_referent', 'status')}}
    if iid == 'ri05.assumption_revalidation':
        clockmod = D._module('Simulators', 'claim-record/record.py')
        return RV.revalidate(copy.deepcopy(p['record']), copy.deepcopy(p.get('observations', {})),
                             p['as_of'], clock_fn=clockmod.derive_clock)
    if iid == 'ri05.claim_clock':
        return mod.derive_clock({'clock': p['clock']})
    if iid == 'ri05.dependent_review':
        return {'native_call': 'NONE: registry local listing adapter is the operation',
                'input_dependents': p.get('dependents', 'MISSING')}
    if iid == 'ri06.register_grade':
        return mod.load_layer(p['layer'])
    if iid == 'ri07.register_join':
        a, b = mod.load_layer(p['layer_a']), mod.load_layer(p['layer_b'])
        relations = [mod.Relation(**r) for r in p.get('relations', [])]
        result = mod.can_join(a, b, relations)
        return {'native_method_return': result, 'loaded_layers': [a, b], 'relations': relations}
    if iid == 'ri07.sourced_gate':
        rows = []
        for ev in p['evidence']:
            ld = ev['locator']
            def call(preserve):
                loc = mod.Locator(ld['doc'], ld['line_no'], ld.get('col_start'), ld.get('col_end'), ld.get('label')) \
                      if preserve else mod.Locator(ld['doc'], ld['line_no'])
                s = mod.Sourced(ev.get('value'), ev.get('source_text'), loc,
                                span=tuple(ev['span']) if ev.get('span') is not None else None,
                                derivation=ev.get('derivation'))
                g = mod.gate(s)
                return {'native_input': s, 'native_return': g, 'return_is_native_input': g is s}
            rows.append({'adapter_translated_native_call': call(False),
                         'independent_full_locator_native_call': call(True)})
        return rows
    raise AssertionError(iid)


def main():
    assert git(ML, 'rev-parse', 'HEAD') == TARGET
    assert git(SIM, 'rev-parse', 'HEAD') == DEPENDENCY
    before = {str(root): git(root, 'status', '--porcelain') for root in (ML, SIM)}
    registry_ids = set(R.by_id())
    assert {c['instrument_id'] for c in CASES} == registry_ids
    reviewed = {
        'method-layer': ['experimental/instrument-dispatch/WORK_ORDER.md',
                         'experimental/instrument-dispatch/registry.py',
                         'experimental/instrument-dispatch/dispatcher.py',
                         'experimental/instrument-dispatch/envelope.py',
                         'experimental/instrument-dispatch/locate.py',
                         'experimental/instrument-dispatch/revalidation.py',
                         'experimental/instrument-dispatch/activation_index.json',
                         'premise-traceability/register_map.py'],
        'Simulators': ['effective-redundancy-audit/effective_redundancy.py',
                       'labor-instrument/vintage_store.py', 'declared-frame/v2/check_frame.py',
                       'term-drift-citation/citation.py', 'tools/sourced.py', 'claim-record/record.py',
                       'claim-record/frames.py', 'sheet-structure-scan/no_severity.py'] +
                      [str(f.relative_to(SIM)) for f in sorted((SIM / 'claim-record/frames').glob('*.json'))]}
    manifest = []
    for repo, paths in reviewed.items():
        root, rev = (ML, TARGET) if repo == 'method-layer' else (SIM, DEPENDENCY)
        for path in paths:
            frozen = subprocess.check_output(['git', '-C', str(root), 'show', rev + ':' + path])
            observed = (root / path).read_bytes()
            assert observed == frozen, path
            manifest.append({'repository': repo, 'revision': rev, 'path': str(root / path),
                             'sha256_at_revision': hashlib.sha256(frozen).hexdigest(), 'working_bytes_match': True})
    order_bytes = subprocess.check_output(['git', '-C', str(ML), 'show',
        ORDER + ':experimental/instrument-dispatch/review/REVIEW_ORDER_2.md'])
    manifest.append({'repository': 'method-layer', 'revision': ORDER,
                     'path': 'experimental/instrument-dispatch/review/REVIEW_ORDER_2.md via git show only',
                     'sha256_at_revision': hashlib.sha256(order_bytes).hexdigest()})
    env = {'utc_start': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'python': sys.version,
           'platform': platform.platform(), 'working_directory': os.getcwd(),
           'SIMULATORS_PATH': os.environ['SIMULATORS_PATH'], 'sys_dont_write_bytecode': sys.dont_write_bytecode,
           'method_layer_head': TARGET, 'simulators_head': DEPENDENCY,
           'baseline': '9bdf54c6bdf63141eb0d1882ddd0742242f4e6af: NOT EXECUTED; not IR-01',
           'initial_repository_status': before,
           'test_script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print('ENVIRONMENT\n' + json.dumps(env, indent=2))
    print('REVIEWED FILE MANIFEST\n' + json.dumps(manifest, indent=2))
    rows = []
    for c in CASES:
        iid, p = c['instrument_id'], c['event']['payload']
        inst = R.by_id()[iid]
        local = inst['repo'] == 'method-layer' and inst['path'].startswith('experimental/instrument-dispatch/')
        mod = None if local else D._module(inst['repo'], inst['path'])
        native_result, native_obj = attempt(lambda: original_native(iid, copy.deepcopy(p), mod))
        kwargs = {'clock_mod': D._module(*inst['also_loads'])} if inst.get('also_loads') else {}
        adapter_result, adapter_obj = attempt(lambda: inst['adapter'](copy.deepcopy(p), mod, **kwargs))
        event_before = copy.deepcopy(c['event'])
        # Full unchanged shipped registry, not a testing registry. No out-of-scope adapters present.
        dispatch_result, rec = attempt(lambda: D.dispatch(c['event']))
        target_record = next((r for r in rec['records'] if r['instrument_id'] == iid), None) if rec else None
        target_env = next((e for e in rec['envelopes'] if e['instrument_id'] == iid), None) if rec else None
        actual_status = target_record['status'] if target_record else None
        actual_state = target_env['finding']['state'] if target_env and target_env['finding'] else None
        adapter_preserved = None
        if adapter_obj is not None and target_env is not None and actual_status == 'EXECUTED':
            adapter_preserved = E.canonical(adapter_obj[0]) == E.canonical(target_env['native_output'])
        native_equals_adapter = None
        if adapter_obj is not None and native_result['returned']:
            exact_native = native_obj
            if iid == 'ri04.citation_transfer':
                exact_native = native_obj['native_method_return']
            elif iid == 'ri07.register_join':
                exact_native = native_obj['native_method_return'].to_dict()
            native_equals_adapter = snapshot(exact_native) == snapshot(adapter_obj[0])
        row = dict(c, original_native=native_result, adapter_representation=adapter_result,
                   dispatcher_complete_output=dispatch_result, target_record=target_record,
                   dispatcher_envelope=snapshot(target_env),
                   final_assessment={'actual_status': actual_status, 'actual_state': actual_state,
                         'assessment_outcome': target_env['assessment_outcome'] if target_env else None,
                         'adapter_native_field_equals_original_native_snapshot': native_equals_adapter,
                         'adapter_payload_preserved_at_envelope_boundary': adapter_preserved,
                         'native_intact_checks_adapter_payload_only': E.native_intact(target_env) if target_env else None,
                         'caller_event_unchanged': c['event'] == event_before,
                         'expected_outcome_met': actual_status == c['expected_status'] and actual_state == c['expected_state'],
                         'it_ran': actual_status in ('EXECUTED', 'EXECUTION_FAILED'),
                         'execution_completed_successfully': actual_status == 'EXECUTED',
                         'adapter_detection_signal_present': actual_state == 'PRESENT',
                         'note': 'PRESENT describes an adapter finding, not truth verification or independent real-world detection.'})
        rows.append(row)
        print('\nCASE ' + c['case_id'] + '\n' + json.dumps(snapshot(row), indent=2, sort_keys=True))
        print('CASE_SUMMARY %s %s expected=%s/%s actual=%s/%s expectation_met=%s' %
              (c['case_id'], iid, c['expected_status'], c['expected_state'], actual_status, actual_state,
               row['final_assessment']['expected_outcome_met']), flush=True)
    after = {str(root): git(root, 'status', '--porcelain') for root in (ML, SIM)}
    assert before == after, 'Repository working status changed'
    summary = {'case_count': len(rows), 'adapters_exercised': sorted(registry_ids),
               'expected_outcomes_met': sum(r['final_assessment']['expected_outcome_met'] for r in rows),
               'expected_outcomes_not_met': [r['case_id'] for r in rows if not r['final_assessment']['expected_outcome_met']],
               'repository_status_unchanged': before == after,
               'utc_end': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    results = {'environment': env, 'reviewed_file_manifest': manifest, 'cases': rows, 'summary': summary}
    OUT.write_text(json.dumps(snapshot(results), indent=2, sort_keys=True) + '\n')
    print('\nFINAL SUMMARY\n' + json.dumps(summary, indent=2), flush=True)
    return 0

if __name__ == '__main__':
    sys.exit(main())
