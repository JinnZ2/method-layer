#!/usr/bin/env python3
"""Independent IR-07 evidence-basis probes; no repository writes or fixture imports."""
import copy
import datetime
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path('/home/ubuntu/independent_review')
ML = ROOT / 'method-layer'
SIM = ROOT / 'Simulators'
TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
DEPENDENCY = 'b40dfdee8ee70310c62b712d8c2dc5c172c3f30e'
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['SIMULATORS_PATH'] = str(SIM)
sys.dont_write_bytecode = True
sys.path.insert(0, str(ML / 'experimental/instrument-dispatch'))
import dispatcher as D
import envelope as E
import registry as R
import locate as L

RESULTS = []

def emit(tag, obj):
    print(tag + ' ' + json.dumps(obj, sort_keys=True, default=repr, allow_nan=True), flush=True)

def run(name, event_type, payload, instrument_id, expected, predicate, detection, native_probe=None):
    ev = {'event_id': 'IR-07/' + name, 'type': event_type, 'payload': copy.deepcopy(payload)}
    emit('CASE_INPUT', {'case': name, 'event': ev, 'expected': expected})
    if native_probe:
        try:
            emit('NATIVE_PROBE', {'case': name, 'output': native_probe(copy.deepcopy(payload))})
        except Exception as exc:
            emit('NATIVE_PROBE', {'case': name, 'raised': repr(exc)})
    rec = D.dispatch(ev)
    emit('RAW_DISPATCH', {'case': name, 'output': rec})
    entries = [r for r in rec['records'] if r['instrument_id'] == instrument_id]
    envs = [r for r in rec['envelopes'] if r['instrument_id'] == instrument_id]
    entry, env = entries[0], envs[0] if envs else None
    ok = bool(predicate(entry, env))
    summary = {'case': name, 'instrument': instrument_id, 'contract_expectation_met': ok,
               'execution_status': entry['status'],
               'execution_attempted': entry['status'] in (E.EXEC_OK, E.EXEC_FAILED),
               'execution_completed': entry['status'] == E.EXEC_OK,
               'finding_state': env['finding']['state'] if env and env['finding'] else None,
               'assessment_outcome': env['assessment_outcome'] if env else None,
               'evidence_basis': env['evidence_basis'] if env else None,
               'measurement_validity': env['measurement_validity'] if env else None,
               'evidence_provenance': env['evidence_provenance'] if env else None,
               'native_intact': E.native_intact(env) if env else None,
               'detection_interpretation': detection(entry, env) if callable(detection) else detection}
    RESULTS.append(summary)
    emit('CASE_RESULT', summary)

def state(s):
    return lambda r, e: r['status'] == E.EXEC_OK and e['finding']['state'] == s

def refuses(r, e):
    return r['status'] == E.EXEC_FAILED and e['finding'] is None and e['assessment_outcome'] is None

def layer(grade, cells=None, **extra):
    d = {'name': 'IR-07-panel', 'measurand': 'response amplitude', 'range': 'bench window Q',
         'instrument': 'IR-07 declared gauge', 'grade': grade, 'resolution': 1,
         'cells': {'0': 7.25} if cells is None else cells}
    d.update(extra)
    return d

def obs(value, grade='MEASURED_PRESENT', source='IR-07 observation note'):
    return {'value': value, 'as_of': '2026-11-12', 'grade': grade, 'source': source}

record = {'assumption_id': 'IR-07-capacity', 'category': 'physical_industrial_capacity',
          'original_formulation': 'Bench response stays at or below nine units.',
          'calibration_interval': {'start': '2026-10-01', 'end': '2026-12-15'},
          'last_verified': {'date': '2026-11-01', 'conditions': {'response': 5}},
          'evidence': ['IR-07 verification note'], 'dependents': ['IR-07-calc-Q'],
          'expiry_conditions': [{'variable': 'response', 'op': '>', 'threshold': 9,
                                 'basis': 'IR-07 declared operating ceiling'}]}

def reval(observations, rec=None):
    return {'record': copy.deepcopy(record if rec is None else rec), 'as_of': '2026-11-20',
            'observations': copy.deepcopy(observations)}

emit('ENVIRONMENT', {'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    'python': sys.version, 'platform': platform.platform(),
                    'cwd': os.getcwd(), 'target': TARGET, 'dependency': DEPENDENCY,
                    'SIMULATORS_PATH': os.environ['SIMULATORS_PATH'],
                    'dont_write_bytecode': sys.dont_write_bytecode})
for repo, revision in ((ML, TARGET), (SIM, DEPENDENCY)):
    actual = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True).strip()
    assert actual == revision, (actual, revision)
    emit('REPO_STATUS_BEFORE', {'repo': str(repo), 'head': actual,
                              'status': subprocess.check_output(['git', '-C', str(repo), 'status', '--porcelain'], text=True)})

# Only implementation APIs and independent payloads; no fixture/selftest imports.
regmod = D._module('method-layer', 'premise-traceability/register_map.py')
sourced = D._module('Simulators', 'tools/sourced.py')
clockmod = D._module('Simulators', 'claim-record/record.py')

def native_layer(p):
    return regmod.load_layer(p['layer']).to_dict()

def native_gate(p):
    out = []
    for item in p['evidence']:
        loc = sourced.Locator(item['locator']['doc'], item['locator']['line_no'])
        s = sourced.Sourced(item.get('value'), item.get('source_text'), loc,
                           span=tuple(item['span']) if item.get('span') is not None else None,
                           derivation=item.get('derivation'))
        g = sourced.gate(s)
        out.append('PASS' if g is s else repr(g))
    return out

# Positive and negative assertion controls for every registered layer grade.
grade_cells = {'MEASURED_PRESENT': {'0': 7.25}, 'MEASURED_ABSENT': {'0': 'NOTFOUND'},
               'UNMEASURED': {'0': 'NODATA'}, 'UNDERPOWERED': {'0': 0.01},
               'IMPOSED': {'0': 3}, 'MEASURED_DISCARDED': {'0': 7.25}}
for grade, cells in grade_cells.items():
    extra = {'reason': 'IR-07 externally imposed test setting'} if grade == 'IMPOSED' else {}
    if grade == 'MEASURED_DISCARDED':
        extra = {'discard_rule': 'IR-07 remove second observation from displayed layer'}
    for asserted in ('present', 'absent'):
        match = (grade == 'MEASURED_PRESENT' and asserted == 'present') or (grade == 'MEASURED_ABSENT' and asserted == 'absent')
        wanted = E.ESTABLISHED_ABSENT if match else E.PRESENT
        run('grade-' + grade + '-' + asserted, 'ABSENCE_INFERENCE',
            {'layer': layer(grade, cells, **extra), 'asserted': asserted}, 'ri06.register_grade',
            'Executed; evidence_basis equals the explicit input grade; assertion consistency state ' + wanted,
            lambda r, e, grade=grade, wanted=wanted: r['status'] == E.EXEC_OK and e['evidence_basis'] == grade and e['finding']['state'] == wanted,
            'Checked declaration/assertion consistency only, NOT physical measurement or presence/absence.', native_layer)

for name, lay, asserted in (
    ('absent-grade-only-nodata', layer('MEASURED_ABSENT', {'0': 'NODATA', '1': 'NODATA'}), 'absent'),
    ('present-grade-no-cells', layer('MEASURED_PRESENT', {}), 'present'),
    ('absent-grade-positive-cell', layer('MEASURED_ABSENT', {'0': 7.25}), 'absent')):
    run(name, 'ABSENCE_INFERENCE', {'layer': lay, 'asserted': asserted}, 'ri06.register_grade',
        'No independently established measured basis: contradictory or empty cells should stay visibly unresolved, not an unqualified measured evidence basis.',
        lambda r, e: r['status'] != E.EXEC_OK or e['evidence_basis'] not in ('MEASURED_PRESENT', 'MEASURED_ABSENT'),
        'Observed declaration matching; fixture measurement support was NOT checked.', native_layer)

run('missing-top-level-layer', 'ABSENCE_INFERENCE', {'asserted': 'absent'}, 'ri06.register_grade',
    'NOT_EXECUTED:INSUFFICIENT_INPUT; no envelope/finding manufactured.',
    lambda r, e: r['status'] == 'NOT_EXECUTED:INSUFFICIENT_INPUT' and e is None, 'No instrument execution; detection not assessed.')
lay = layer('MEASURED_ABSENT', {'0': 'NOTFOUND'})
del lay['grade']
run('missing-nested-grade', 'ABSENCE_INFERENCE', {'layer': lay, 'asserted': 'absent'}, 'ri06.register_grade',
    'Execution attempted but native load refuses; no finding/outcome.', refuses, 'Input refusal, not methodological detection.', native_layer)
run('invalid-assertion-token', 'ABSENCE_INFERENCE', {'layer': layer('MEASURED_ABSENT', {'0': 'NOTFOUND'}), 'asserted': 'undecided'}, 'ri06.register_grade',
    'Execution attempted but invalid assertion refused; no finding/outcome.', refuses, 'Input refusal, not methodological detection.')
run('grade-not-declared-is-not-valid-layer-grade', 'ABSENCE_INFERENCE', {'layer': layer('NOT_DECLARED'), 'asserted': 'absent'}, 'ri06.register_grade',
    'NOT_DECLARED is an envelope sentinel, not substituted for a layer grade; native rejects.', refuses, 'Input refusal, not absence.', native_layer)

# Missing evidence must not be relabelled as an explicit report of nonmeasurement.
run('reval-measured-within', 'INHERITED_ASSUMPTION', reval({'response': obs(7.25)}), 'ri05.assumption_revalidation',
    'Executed APPLICABLE with ESTABLISHED_ABSENT of declared expiry; default evidence/validity NOT_DECLARED.',
    lambda r, e: r['status'] == E.EXEC_OK and e['assessment_outcome'] == 'APPLICABLE' and e['finding']['state'] == E.ESTABLISHED_ABSENT and e['evidence_basis'] == E.NOT_DECLARED,
    'Did not detect a crossed declared condition; not a general validity proof.')
run('reval-measured-crossed', 'INHERITED_ASSUMPTION', reval({'response': obs(12)}), 'ri05.assumption_revalidation',
    'Executed INVALIDATED_BY_EVIDENCE/PRESENT when declared measured fresh evidence crosses.',
    lambda r, e: r['status'] == E.EXEC_OK and e['assessment_outcome'] == 'INVALIDATED_BY_EVIDENCE' and e['finding']['state'] == E.PRESENT,
    'Detected crossing of the independently supplied threshold.')
run('reval-explicit-unmeasured-within', 'INHERITED_ASSUMPTION', reval({'response': obs(7.25, 'UNMEASURED')}), 'ri05.assumption_revalidation',
    'Explicit UNMEASURED observation yields UNRESOLVED/UNMEASURED, never established absence.',
    lambda r, e: r['status'] == E.EXEC_OK and e['assessment_outcome'] == 'UNRESOLVED' and e['finding']['state'] == E.UNMEASURED,
    'Detected no decisive measured support; did not establish absence.')
run('reval-explicit-unmeasured-crossed', 'INHERITED_ASSUMPTION', reval({'response': obs(12, 'UNMEASURED')}), 'ri05.assumption_revalidation',
    'UNMEASURED crossing requires revalidation but does not invalidate.',
    lambda r, e: r['status'] == E.EXEC_OK and e['assessment_outcome'] == 'REQUIRES_REVALIDATION' and e['finding']['state'] == E.UNKNOWN,
    'Detected provisional crossing; did not claim invalidating measured evidence.')
run('reval-no-observation', 'INHERITED_ASSUMPTION', reval({}), 'ri05.assumption_revalidation',
    'UNRESOLVED with UNKNOWN finding for unobserved input, not UNMEASURED absent explicit nonmeasurement evidence.',
    lambda r, e: r['status'] == E.EXEC_OK and e['assessment_outcome'] == 'UNRESOLVED' and e['finding']['state'] == E.UNKNOWN,
    'Native detected unobserved condition; adapter assigned UNMEASURED without that evidence.')
rec_empty = copy.deepcopy(record)
rec_empty['expiry_conditions'] = []
run('reval-no-condition-declared', 'INHERITED_ASSUMPTION', reval({}, rec_empty), 'ri05.assumption_revalidation',
    'UNRESOLVED for no declared condition, not an assertion that a quantity was unmeasured.',
    lambda r, e: r['status'] == E.EXEC_OK and e['assessment_outcome'] == 'UNRESOLVED' and e['finding']['state'] != E.UNMEASURED,
    'Native detected absence of declaration; adapter labelled it UNMEASURED.')
no_grade = obs(7.25)
del no_grade['grade']
run('reval-grade-not-declared', 'INHERITED_ASSUMPTION', reval({'response': no_grade}), 'ri05.assumption_revalidation',
    'Missing grade stays unresolved/unknown, not inferred UNMEASURED.',
    lambda r, e: r['status'] == E.EXEC_OK and e['finding']['state'] == E.UNKNOWN,
    'Native rejected decisive support; adapter inferred nonmeasurement from undeclared grade.')
run('reval-measured-grade-missing-source', 'INHERITED_ASSUMPTION', reval({'response': obs(7.25, source='')}), 'ri05.assumption_revalidation',
    'Missing source unresolved/unknown; a MEASURED_PRESENT declaration is not evidence of UNMEASURED.',
    lambda r, e: r['status'] == E.EXEC_OK and e['finding']['state'] == E.UNKNOWN,
    'Native rejected decisive support but adapter converted source insufficiency into UNMEASURED.')
run('reval-nan-measurement', 'INHERITED_ASSUMPTION', reval({'response': obs(float('nan'))}), 'ri05.assumption_revalidation',
    'Non-finite numerical observation must not establish within-bounds measured evidence/APPLICABLE.',
    lambda r, e: r['status'] != E.EXEC_OK or e['assessment_outcome'] != 'APPLICABLE',
    'Did not detect invalid measurement: NaN comparison fell through to measured within-bounds applicability.')
run('reval-string-measurement', 'INHERITED_ASSUMPTION', reval({'response': obs('not a number')}), 'ri05.assumption_revalidation',
    'Incomparable value refuses rather than established absence.', refuses, 'Execution failed on invalid numeric type; no finding was detected.')

# Independent textual evidence and event-envelope provenance.
evidence_ok = {'value': 'amber', 'source_text': 'amber signal', 'locator': {'doc': 'IR-07-note-Q', 'line_no': 17}, 'span': [0, 5]}
evidence_bad = dict(evidence_ok, value='blue')
for name, ev, wanted in (('source-span-valid', evidence_ok, E.ESTABLISHED_ABSENT), ('source-span-mismatch', evidence_bad, E.PRESENT)):
    run(name, 'IR-07_EVIDENCE', {'evidence': [ev]}, 'ri07.sourced_gate',
        'Native gate and adapter agree: ' + wanted + '; evidence_basis remains NOT_DECLARED, not UNMEASURED.',
        lambda r, e, wanted=wanted: r['status'] == E.EXEC_OK and e['finding']['state'] == wanted and e['evidence_basis'] == E.NOT_DECLARED,
        'Checks textual provenance consistency only; does not verify document truth or locator accuracy.', native_gate)
run('source-event-envelope-provenance', 'IR-07_EVIDENCE', {'evidence': [evidence_ok]}, 'ri07.sourced_gate',
    'Executed sourced gate should carry the present evidence item and PASS into evidence_provenance.',
    lambda r, e: r['status'] == E.EXEC_OK and len(e['evidence_provenance']['items']) == 1 and e['evidence_provenance']['gate'] == ['PASS'],
    'Native and adapter passed the evidence; dispatcher envelope did not retain it in provenance fields.', native_gate)
run('source-missing-source-text', 'IR-07_EVIDENCE', {'evidence': [dict(evidence_ok, source_text=None)]}, 'ri07.sourced_gate',
    'Gate produces UNRATED/PRESENT, not established absence.', state(E.PRESENT), 'Detected missing source via gate refusal.', native_gate)
run('source-absent-event-evidence', 'IR-07_EVIDENCE', {}, 'ri07.sourced_gate',
    'NOT_APPLICABLE and no evidence grade/absence manufactured; completeness not evaluated.',
    lambda r, e: r['status'] == D.NOT_APPLICABLE and e is None, 'Not run; missing event evidence does not prove absence.')

# Other adapter families: independently built controls for default NOT_DECLARED.
frame = {'boundary': 'test chamber Q', 'horizon': 'one bench session', 'who_counts': 'three declared sensors',
         'sign_source': 'declared detector', 'logic': 'threshold comparison', 'observer_access': 'verified'}
run('declared-frame-positive', 'BOUNDARY_TRANSFER', {'frame_a': frame, 'frame_b': frame}, 'ri03.declared_frame',
    'Declared comparable frames execute; evidence grade and validity remain NOT_DECLARED.',
    lambda r, e: r['status'] == E.EXEC_OK and e['evidence_basis'] == E.NOT_DECLARED and e['measurement_validity']['state'] == E.NOT_DECLARED,
    'Measured only declared frame equality, not external evidential support.')
run('shared-source-declared', 'CLAIM_SUPPORT', {'sources': [{'id': 'IR-07-src-A', 'shared_nodes': ['IR-07-node-Q']}, {'id': 'IR-07-src-B', 'shared_nodes': ['IR-07-node-Q']}]}, 'ri01.effective_redundancy',
    'Declared shared-node intersection PRESENT; no measured grade fabricated.',
    lambda r, e: r['status'] == E.EXEC_OK and e['finding']['state'] == E.PRESENT and e['evidence_basis'] == E.NOT_DECLARED,
    'Detected declared shared-node overlap only.')
versions = [{'series_id': s, 'period': '2026-Q3', 'release_date': '2026-11-02', 'value': v} for s, v in [('IR-07-sA', 3), ('IR-07-sB', 6)]]
operands = [dict(v, name='operand-' + v['series_id']) for v in versions]
run('vintage-positive', 'VALUE_COMBINATION', {'versions': versions, 'operands': operands, 'as_of': '2026-11-20'}, 'ri02.vintage_as_of',
    'Current single-release declared operands execute; no evidence grade fabricated.',
    lambda r, e: r['status'] == E.EXEC_OK and e['finding']['state'] == E.ESTABLISHED_ABSENT and e['evidence_basis'] == E.NOT_DECLARED,
    'Did not detect a declared release-date inconsistency; not a measurement truth test.')
citation = {'term': 'IR-07 bench response', 'source': 'IR-07-note-Q', 'referent_at_measurement': 'bench Q',
            'load_bearing': ['detector gain'], 'present_referent': 'bench Q', 'load_bearing_now': 'PRESENT',
            'status': 'declared', 'declared_by': 'IR-07 independent synthetic operator'}
run('citation-positive-guarded', 'TERM_TRANSLATION', {'citation': citation}, 'ri04.citation_transfer',
    'Native TRANSFERS remains guarded EXCLUDED, with evidence basis NOT_DECLARED.',
    lambda r, e: r['status'] == E.EXEC_OK and e['finding']['state'] == E.EXCLUDED and e['evidence_basis'] == E.NOT_DECLARED,
    'Declared answers transfer; no observed absence inferred.')
run('join-positive', 'PREMISE_PROMOTION', {'layer_a': layer('MEASURED_PRESENT'), 'layer_b': layer('MEASURED_PRESENT')}, 'ri07.register_join',
    'COMMENSURABLE declarations execute; evidence basis remains NOT_DECLARED rather than inventing a combined grade.',
    lambda r, e: r['status'] == E.EXEC_OK and e['assessment_outcome'] == 'COMMENSURABLE' and e['evidence_basis'] == E.NOT_DECLARED,
    'Did not detect incompatibility of supplied declarations; did not test truth of their grades.')
run('dependents-positive', 'ASSUMPTION_INVALIDATED', {'dependents': ['IR-07-calc-Q']}, 'ri05.dependent_review',
    'Lists dependent ID with evidence basis NOT_DECLARED.',
    lambda r, e: r['status'] == E.EXEC_OK and e['evidence_basis'] == E.NOT_DECLARED,
    'Listed supplied dependent only; no calculation measurement/recomputation.')

# Native configured unit identifiers are resolved by API; record values are independent.
frames = clockmod.frames.Registry.load()
duration = next(u for u in sorted(frames.frames) if frames.frames[u].get('quantity') == 'duration')
rate = next(u for u in sorted(frames.frames) if frames.frames[u].get('quantity') == 'rate')
dimensionless = next(u for u in sorted(frames.frames) if frames.frames[u].get('quantity') == 'dimensionless')
instant = next(u for u in sorted(frames.frames) if frames.frames[u].get('quantity') == 'instant')
tau = frames.from_base(86400 * 40, duration)
clock = {'time_constant': {'value': tau, 'units': duration, 'basis': 'IR-07 declared decay observation'},
         'rate_ceiling': {'value': 1, 'units': rate, 'basis': 'IR-07 declared rate ceiling'},
         'coupling': {'value': 0.5, 'units': dimensionless, 'basis': 'IR-07 declared perturbation ratio'},
         'measured_on': '2026-11-03', 'measured_on_frame': instant}
emit('CLOCK_FRAME_SELECTION', {'duration': duration, 'rate': rate, 'dimensionless': dimensionless, 'instant': instant})
run('clock-derived-valid-instant', 'IR-07_CLOCK', {'clock': clock, 'as_of': '2026-11-20'}, 'ri05.claim_clock',
    'DERIVED with a present next_check executes; evidence basis NOT_DECLARED.',
    lambda r, e: r['status'] == E.EXEC_OK and e['native_output']['next_check'] is not None and e['evidence_basis'] == E.NOT_DECLARED,
    'Computed future next_check using declared fields; no overdue finding.', lambda p: clockmod.derive_clock({'clock': p['clock']}))
invalid_clock = copy.deepcopy(clock)
invalid_clock['measured_on'] = 'IR-07-invalid-instant'
run('clock-invalid-instant', 'IR-07_CLOCK', {'clock': invalid_clock, 'as_of': '2026-11-20'}, 'ri05.claim_clock',
    'Missing next_check caused by invalid instant must not support ESTABLISHED_ABSENT of overdue clock.',
    lambda r, e: r['status'] != E.EXEC_OK or e['finding']['state'] != E.ESTABLISHED_ABSENT,
    'Native flagged unresolvable instant, but adapter treated next_check=None as established absence.', lambda p: clockmod.derive_clock({'clock': p['clock']}))
run('clock-empty-undeclared-fields', 'IR-07_CLOCK', {'clock': {}, 'as_of': '2026-11-20'}, 'ri05.claim_clock',
    'Missing native clock fields yield uncertainty, not inferred UNMEASURED without an explicit nonmeasurement declaration.',
    lambda r, e: r['status'] == E.EXEC_OK and e['finding']['state'] == E.UNKNOWN,
    'Native reports missing fields; adapter maps every UNDERIVABLE cause to UNMEASURED.', lambda p: clockmod.derive_clock({'clock': p['clock']}))
explicit_clock = copy.deepcopy(clock)
explicit_clock['time_constant'] = {'state': 'UNMEASURED', 'why': 'IR-07 decay observation not undertaken'}
run('clock-explicit-unmeasured', 'IR-07_CLOCK', {'clock': explicit_clock, 'as_of': '2026-11-20'}, 'ri05.claim_clock',
    'Explicit native UNMEASURED field supports UNMEASURED, never established absence.', state(E.UNMEASURED),
    'Nonmeasurement explicitly declared; no absence inference.', lambda p: clockmod.derive_clock({'clock': p['clock']}))

# Direct envelope construction checks fields distinct from finding states.
s = sourced.Sourced('amber', 'amber signal', sourced.Locator('IR-07-note-Q', 17), span=(0, 5))
for grade, validity in ((E.NOT_DECLARED, None), (E.UNMEASURED, {'state': 'INVALID', 'reason': 'IR-07 failed calibration'})):
    wrapped = E.wrap('IR-07-unit', 'independent', 'IR-07/unit', [], [], E.finding(E.UNKNOWN, 'IR-07 field sentinel probe'),
                     evidence=[s], evidence_basis=grade, measurement_validity=validity, sourced_mod=sourced,
                     native_output={'independent_probe': True})
    emit('DIRECT_ENVELOPE', wrapped)
    assert wrapped['evidence_basis'] == grade
    assert wrapped['evidence_provenance']['gate'] == ['PASS']
    assert wrapped['measurement_validity'] == (validity or {'state': E.NOT_DECLARED})
assert E.NOT_DECLARED != E.UNMEASURED

reviewed = {
    ML: ['experimental/instrument-dispatch/WORK_ORDER.md', 'experimental/instrument-dispatch/registry.py',
         'experimental/instrument-dispatch/dispatcher.py', 'experimental/instrument-dispatch/envelope.py',
         'experimental/instrument-dispatch/revalidation.py', 'experimental/instrument-dispatch/locate.py',
         'premise-traceability/register_map.py'],
    SIM: ['tools/sourced.py', 'declared-frame/v2/check_frame.py', 'term-drift-citation/citation.py',
          'claim-record/record.py', 'claim-record/frames.py', 'effective-redundancy-audit/effective_redundancy.py',
          'labor-instrument/vintage_store.py']}
hashes = []
for repo, paths in reviewed.items():
    revision = TARGET if repo == ML else DEPENDENCY
    if repo == SIM:
        paths = paths + [str(p.relative_to(SIM)) for p in sorted((SIM / 'claim-record/frames').glob('*.json'))]
    for path in paths:
        frozen = subprocess.check_output(['git', '-C', str(repo), 'show', revision + ':' + path])
        working = (repo / path).read_bytes()
        item = {'repo': str(repo), 'path': path, 'revision': revision,
                'sha256_at_revision': hashlib.sha256(frozen).hexdigest(),
                'sha256_worktree': hashlib.sha256(working).hexdigest(), 'matches_revision': frozen == working}
        assert item['matches_revision']
        hashes.append(item)
        emit('FILE_HASH', item)
for repo in (ML, SIM):
    emit('REPO_STATUS_AFTER', {'repo': str(repo), 'status': subprocess.check_output(['git', '-C', str(repo), 'status', '--porcelain'], text=True)})
summary = {'utc_end': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'cases': len(RESULTS), 'met': sum(r['contract_expectation_met'] for r in RESULTS),
           'unmet': [r['case'] for r in RESULTS if not r['contract_expectation_met']],
           'results': RESULTS, 'hashes': hashes}
(ROOT / 'evidence/IR-07_results.json').write_text(json.dumps(summary, indent=2, sort_keys=True) + '\n')
emit('FINAL_SUMMARY', summary)
# A completed adversarial experiment is not a blanket pass; failures are recorded in JSON.
