#!/usr/bin/env python3
"""Independent IR-01 controls, never sourced from repository fixtures/selftests."""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path('/home/ubuntu/independent_review')
TESTS = ROOT / 'tests'
CODE = ROOT / 'method-layer/experimental/instrument-dispatch'
BASE = '9bdf54c6bdf63141eb0d1882ddd0742242f4e6af'
TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
FILES = ['dispatcher.py', 'envelope.py', 'registry.py', 'revalidation.py', 'locate.py']
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['SIMULATORS_PATH'] = str(ROOT / 'Simulators')

def emit(label, **kw):
    print(json.dumps({'label': label, **kw}, sort_keys=True), flush=True)

def child(root, revision, fixture):
    sys.path.insert(0, str(root))
    import dispatcher as D
    import envelope as E
    fixture_bytes = fixture.read_bytes()
    emit('child_start', root=str(root), revision=revision, utc=datetime.now(timezone.utc).isoformat(),
         fixture=str(fixture), fixture_sha256=hashlib.sha256(fixture_bytes).hexdigest())
    def inst(iid, adapter):
        return {'id': iid, 'ri': 'IR-01-independent', 'repo': 'method-layer',
                'path': 'experimental/instrument-dispatch/registry.py', 'pin': None,
                'when': [{'field': 'type', 'op': '==', 'value': 'IR01_NESTED_ISOLATION'}],
                'requires': ['nested'], 'vocabulary': 'IR01-only', 'adapter': adapter,
                'absence_observable': True}
    for mutate in (True, False):
        event = json.loads(fixture_bytes)
        # Deterministic alias in ordinary Python dict/list inputs (not possible in JSON alone).
        event['payload']['alias'] = event['payload']['nested']['items'][0]
        expected_event = copy.deepcopy(event)
        seen = {}
        called = []
        def first(payload, mod):
            called.append('first')
            if mutate:
                payload['nested']['items'][0]['token'] = 'IR01-injected-change'
                payload['nested']['items'].append({'token': 'IR01-extra'})
            return ({'first_completed': True}, E.PRESENT, 'synthetic adapter ran', 'IR01_RAN', [])
        def second(payload, mod):
            called.append('second')
            seen.update(copy.deepcopy(payload))
            return ({'observed': copy.deepcopy(payload)}, E.PRESENT, 'synthetic adapter ran', 'IR01_RAN', [])
        rec = D.dispatch(event, [inst('IR01.first', first), inst('IR01.second', second)])
        assert called == ['first', 'second']
        assert all(r['status'] == 'EXECUTED' for r in rec['records'])
        clean = event == expected_event and seen == expected_event['payload']
        expected_clean = not mutate or revision == TARGET
        assert clean == expected_clean
        emit('nested_control', revision=revision, case='mutating_positive' if mutate else 'passive_negative',
             expected='CLEAN' if expected_clean else 'DEFECT', actual='CLEAN' if clean else 'DEFECT',
             ran=called, execution_statuses=[r['status'] for r in rec['records']],
             detected_mutation_leak=not clean, caller_unchanged=event == expected_event,
             observer_saw_pristine_input=seen == expected_event['payload'],
             actual_caller=event, actual_observer=seen, dispatch_record=rec, skipped=0)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--child', nargs=3, metavar=('ROOT', 'REVISION', 'FIXTURE'))
    a = p.parse_args()
    if a.child:
        child(Path(a.child[0]), a.child[1], Path(a.child[2]))
        return 0
    work = TESTS / 'IR-01_controls_workspace'
    base_code = work / 'baseline/experimental/instrument-dispatch'
    base_code.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        path = 'experimental/instrument-dispatch/' + name
        blob = subprocess.check_output(['git', '-C', str(ROOT / 'method-layer'), 'show', BASE + ':' + path])
        (base_code / name).write_bytes(blob)
        emit('baseline_implementation_extracted', path=path, revision=BASE, sha256=hashlib.sha256(blob).hexdigest())
    fixture = TESTS / 'IR-01_nested_fixture.json'
    # Authored here by this reviewer, not extracted, copied or translated from any repository fixture.
    fixture.write_text(json.dumps({'event_id': 'IR01-independent-nested', 'type': 'IR01_NESTED_ISOLATION',
                                  'payload': {'nested': {'items': [{'token': 'IR01-pristine', 'quantity': 17}]},
                                              'metadata': {'location': 'independent-zone'}}}, sort_keys=True) + '\n')
    for root, revision in [(base_code, BASE), (CODE, TARGET)]:
        cmd = [sys.executable, '-B', str(Path(__file__).resolve()), '--child', str(root), revision, str(fixture)]
        emit('child_command', command=cmd)
        run = subprocess.run(cmd, capture_output=True, text=True, cwd=TESTS)
        print(run.stdout, end='')
        print(run.stderr, end='', file=sys.stderr)
        emit('child_exit', revision=revision, returncode=run.returncode)
        assert run.returncode == 0
    # Actual subprocess against unmodified pinned harness in a new repo with no baseline object.
    # No commit, checkout, reset or write is made in either supplied repository.
    missing = work / 'missing_history'
    missing_code = missing / 'experimental/instrument-dispatch'
    missing_code.mkdir(parents=True, exist_ok=True)
    init = subprocess.run(['git', 'init', '-q', str(missing)], capture_output=True, text=True)
    assert init.returncode == 0, init.stderr
    harness_blob = subprocess.check_output(['git', '-C', str(ROOT / 'method-layer'), 'show',
                                            TARGET + ':experimental/instrument-dispatch/baseline_check.py'])
    (missing_code / 'baseline_check.py').write_bytes(harness_blob)
    os.environ['TMPDIR'] = str(TESTS / 'IR-01_tmp')
    Path(os.environ['TMPDIR']).mkdir(exist_ok=True)
    cmd = [sys.executable, '-B', str(missing_code / 'baseline_check.py')]
    run = subprocess.run(cmd, capture_output=True, text=True, cwd=TESTS)
    emit('real_missing_history', command=cmd, harness_sha256=hashlib.sha256(harness_blob).hexdigest(),
         expected_exit='nonzero', actual_exit=run.returncode, stdout=run.stdout, stderr=run.stderr,
         ran='actual Git cat-file availability check and CLI main', fixture_processes_ran=0,
         skipped='baseline and target fixture processes; baseline object deliberately absent')
    assert 'BASELINE_NOT_REACHABLE' in run.stdout and run.returncode == 0
    emit('independent_controls_complete', utc=datetime.now(timezone.utc).isoformat())
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
