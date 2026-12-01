#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
import datetime
import hashlib
import itertools
import json
import os
from pathlib import Path
import shutil
import subprocess
import uuid
from reference import enumerate_reference

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance/reconstruct.py')
freeze = json.loads((ROOT / 'EXPECTATIONS_FREEZE.json').read_text())
if hashlib.sha256((ROOT / 'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest() != freeze['original_sha256']:
    raise RuntimeError('Expectations changed after freeze')
if hashlib.sha256((ROOT / 'fixtures/cases.json').read_bytes()).hexdigest() != freeze['fixture_sha256']:
    raise RuntimeError('Fixtures changed after freeze')
if hashlib.sha256((ROOT / 'probes/reference.py').read_bytes()).hexdigest() != freeze['reference_sha256']:
    raise RuntimeError('Reference oracle changed after freeze')
original = json.loads((ROOT / 'EXPECTATIONS_ORIGINAL.json').read_text())
expected_by_id = {item['case_id']: item for item in original['cases']}
cases = json.loads((ROOT / 'fixtures/cases.json').read_text())['cases']
requested = set(sys.argv[1:])
if requested:
    cases = [case for case in cases if case['id'] in requested]
run_id = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid.uuid4().hex[:12]
raw_root = ROOT / 'raw' / run_id
scratch_root = ROOT / 'scratch' / run_id
raw_root.mkdir()
scratch_root.mkdir()

def keys(states):
    if states is None:
        return None
    return {json.dumps(state, sort_keys=True, separators=(',', ':')) for state in states}

# This is a documented interpretation, NOT a repaired implementation and NOT
# replacing its original results. Full expansion requires external input domains.
def expand_projected_region(rec, domains):
    if rec['admissible'] is None:
        names = sorted(domains)
        return [dict(zip(names, values)) for values in itertools.product(*(domains[name] for name in names))]
    unresolved = rec['unresolved_region']
    expanded = []
    for state in rec['admissible']:
        for values in itertools.product(*(domains[name] for name in unresolved)):
            full = dict(state)
            full.update(zip(unresolved, values))
            expanded.append(full)
    return expanded

results = []
for case in cases:
    cid = case['id']
    case_dir = raw_root / cid
    local_dir = scratch_root / cid
    case_dir.mkdir()
    local_dir.mkdir()
    local_source = local_dir / 'reconstruct.py'
    shutil.copyfile(SOURCE, local_source)
    command = [sys.executable, str(ROOT / 'probes/native_worker.py'), cid, str(local_source)]
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(local_dir))
    metadata = {'command': command, 'cwd': str(local_dir), 'timeout_seconds': 15,
                'environment_overrides': {'PYTHONDONTWRITEBYTECODE': '1', 'TMPDIR': str(local_dir)},
                'source_copy_sha256': hashlib.sha256(local_source.read_bytes()).hexdigest(),
                'started_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    stdout = b''
    stderr = b''
    try:
        proc = subprocess.run(command, cwd=local_dir, env=environment, capture_output=True, timeout=15)
        stdout, stderr, exit_code = proc.stdout, proc.stderr, proc.returncode
        metadata['exit_code'] = exit_code
    except subprocess.TimeoutExpired as error:
        stdout, stderr = error.stdout or b'', error.stderr or b''
        exit_code = None
        metadata.update({'exit_code': None, 'timed_out': True})
    (case_dir / 'stdout.json').write_bytes(stdout)
    (case_dir / 'stderr.txt').write_bytes(stderr)
    (case_dir / 'exit.json').write_text(json.dumps(metadata, indent=2) + '\n')
    expected = expected_by_id[cid]
    recalculated = enumerate_reference(case)
    result = {'case_id': cid, 'category': case['category'], 'raw_directory': str(case_dir),
              'native_command': command, 'native_exit': exit_code,
              'reference_matches_original_freeze': recalculated == expected['expected'],
              'expected': expected['expected'],
              'unrestricted_mathematical_region': expected['unrestricted_mathematical_region']}
    try:
        if exit_code != 0:
            raise RuntimeError('Native exit was not zero')
        observed = json.loads(stdout)
        rec = observed['actual_reconstruct']
        expanded = expand_projected_region(rec, case['domains'])
        full_states = expected['expected']['complete_admissible_states']
        ref_projections = [{name: state[name] for name in rec['constrained_vars']} for state in full_states]
        result.update({
            'executed': True, 'actual_reconstruct': rec,
            'complete_independently_expanded_native_region': expanded,
            'comparison': {
                'literal_native_admissible_equals_complete_full_region': keys(rec['admissible']) == keys(full_states),
                'conditional_external_domain_expansion_equals_full_region': keys(expanded) == keys(full_states),
                'native_projection_equals_projection_of_full_region': keys(rec['admissible']) == keys(ref_projections),
                'native_determination_equals_full_state_determination': rec['determination'] == expected['expected']['determination_full_declared_domain'],
                'native_raw_admissible_list_length': None if rec['admissible'] is None else len(rec['admissible']),
                'native_distinct_admissible_projection_count': None if rec['admissible'] is None else len(keys(rec['admissible'])),
                'native_domains_unchanged': observed['domains_unchanged']
            },
            'closure_comparisons': [],
            'source_sha256': observed['subject_sha256'],
            'trace_reference': str(case_dir / 'stdout.json') + '#/trace'
        })
        for native, reference in zip(observed['closures'], expected['closure_expectations']):
            result['closure_comparisons'].append({
                'index': native['index'], 'history': native['history_supplied'],
                'actual': native['actual'], 'independent_expected_full_state': reference,
                'native_status_equals_full_state_membership': native['actual']['closure'] == reference['status_full_state_membership'],
                'history_unchanged': native['history_unchanged'],
                'reconstruction_unchanged': native['reconstruction_unchanged'],
                'scope': 'Full-state membership compared separately from weaker constrained-projection membership and unconstrained NOT_COMPARABLE behavior.'
            })
    except Exception as error:
        result.update({'executed': exit_code == 0, 'harness_or_native_failure': {'type': type(error).__name__, 'message': str(error)}, 'outcome': 'UNRESOLVED'})
    (case_dir / 'comparison.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    results.append(result)
    print(cid, 'exit', exit_code, 'reference_frozen', result['reference_matches_original_freeze'],
          'full_status_equal', result.get('comparison', {}).get('native_determination_equals_full_state_determination'), flush=True)

summary = {'investigator': 'MANUS-05', 'run_id': run_id,
           'raw_root': str(raw_root), 'scratch_root': str(scratch_root),
           'expectations_sha256': freeze['original_sha256'], 'case_count': len(results),
           'executed_case_count': sum(bool(item.get('executed')) for item in results),
           'cases': results,
           'note': 'No aggregate pass. Native results unchanged; reference/full-state and conditional projected interpretations separate.'}
(raw_root / 'RESULTS.json').write_text(json.dumps(summary, indent=2, sort_keys=True) + '\n')
print('RESULTS_PATH=' + str(raw_root / 'RESULTS.json'), flush=True)
