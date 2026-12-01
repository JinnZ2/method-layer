#!/usr/bin/env python3
"""IR-01: run the real comparison and independent verdict/availability controls."""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ROOT = Path('/home/ubuntu/independent_review')
CODE = ROOT / 'method-layer/experimental/instrument-dispatch'
TESTS = ROOT / 'tests'
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['SIMULATORS_PATH'] = str(ROOT / 'Simulators')
os.environ['TMPDIR'] = str(TESTS / 'IR-01_tmp')
Path(os.environ['TMPDIR']).mkdir(exist_ok=True)
tempfile.tempdir = os.environ['TMPDIR']
sys.path.insert(0, str(CODE))
spec = importlib.util.spec_from_file_location('ir01_baseline_check', CODE / 'baseline_check.py')
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

def emit(label, **items):
    print(json.dumps({'label': label, **items}, sort_keys=True), flush=True)

def git_blob(repo, revision, path):
    return subprocess.check_output(['git', '-C', str(ROOT / repo), 'show', revision + ':' + path])

emit('environment', utc=datetime.now(timezone.utc).isoformat(), python=sys.version, executable=sys.executable,
     cwd=os.getcwd(), simulators_path=os.environ['SIMULATORS_PATH'], dontwrite=os.environ['PYTHONDONTWRITEBYTECODE'])
target = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
fixture_path = 'experimental/instrument-dispatch/corrective_cases.py'
expected_bytes = git_blob('method-layer', target, fixture_path)
assert (CODE / 'corrective_cases.py').read_bytes() == expected_bytes
original_cases = B._cases
trace = []

def traced_cases(script_dir):
    p = Path(script_dir) / 'corrective_cases.py'
    before = p.read_bytes()
    assert before == expected_bytes, 'fixture file bytes differ from pinned target'
    result = original_cases(script_dir)
    assert p.read_bytes() == before, 'fixture file changed during execution'
    entry = {'side': 'target' if Path(script_dir) == CODE else 'baseline',
             'root': script_dir, 'script': str(p), 'fixture_bytes': len(before),
             'fixture_sha256': hashlib.sha256(before).hexdigest(), 'equal_pinned_target': True,
             'command': [sys.executable, str(p), '--root', script_dir],
             'exit_status': 0, 'case_count': len(result),
             'verdict_counts': {v: sum(x['verdict'] == v for x in result.values()) for v in ['DEFECT', 'CLEAN', 'SKIPPED', 'ERROR']}}
    trace.append(entry)
    emit('fixture_execution', **entry)
    # Retain only verdict and observation operational output, never fixture prose.
    return result

B._cases = traced_cases
rows = B.compare()
assert rows is not None
emit('comparison_rows', rows=rows)
assert len(trace) == 2 and {x['side'] for x in trace} == {'baseline', 'target'}
assert len({x['fixture_sha256'] for x in trace}) == 1
assert len(rows) == 9 and all(r['status'] == 'CORRECTED' for r in rows)
emit('real_comparison_summary', corrected=9, skipped=0, not_demonstrated=0,
     ran='two fixture processes completed exit 0', detected='nine DEFECT-to-CLEAN verdict changes; not a global correctness claim')

# Independent harness controls: fixture data are synthetic verdict records, not copied fixtures.
def synthetic(verdict):
    return {'independent.control': {'verdict': verdict, 'observed': 'IR-01 synthetic verdict only'}}

control_pairs = [
    ('positive_DEFECT_CLEAN', 'DEFECT', 'CLEAN', 'CORRECTED'),
    ('negative_CLEAN_CLEAN', 'CLEAN', 'CLEAN', 'NOT_DEMONSTRATED'),
    ('negative_DEFECT_DEFECT', 'DEFECT', 'DEFECT', 'NOT_DEMONSTRATED'),
    ('negative_CLEAN_DEFECT', 'CLEAN', 'DEFECT', 'NOT_DEMONSTRATED'),
    ('negative_ERROR_CLEAN', 'ERROR', 'CLEAN', 'NOT_DEMONSTRATED'),
    ('skip_not_correction', 'SKIPPED', 'CLEAN', 'SKIPPED'),
]
# Avoid extracting repo content repeatedly for pure predicate controls.
original_extract = B.extract
original_copy = B.shutil.copy
B.extract = lambda tmp: True
B.shutil.copy = lambda *args: None
for label, baseline, fix, expected in control_pairs:
    B._cases = lambda d, b=baseline, f=fix: synthetic(f if Path(d) == CODE else b)
    result = B.compare()
    assert result[0]['status'].startswith(expected)
    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        code = B.main([])
    emit('independent_comparison_control', name=label, baseline=baseline, target=fix,
         expected=expected, actual=result[0]['status'], cli_exit=code, cli_output=capture.getvalue(),
         ran=True, detected_expected=True, skipped=(expected == 'SKIPPED'))

# Governing order: missing baseline is a failure to reproduce, not a pass.
B.extract = lambda tmp: False
B._cases = lambda d: (_ for _ in ()).throw(AssertionError('must not run when extraction fails'))
capture = io.StringIO()
with contextlib.redirect_stdout(capture):
    missing_code = B.main([])
emit('independent_unreachable_control', expected_exit='nonzero', actual_exit=missing_code,
     cli_output=capture.getvalue(), ran='availability branch and CLI main ran',
     detected='failure text printed; exit code does not signal failure', fixture_processes_ran=0,
     skipped='both sides because extraction was deliberately forced unavailable')
assert missing_code == 0, 'observed implementation no longer exhibits exit-zero defect'
B.extract = original_extract
B.shutil.copy = original_copy
B._cases = original_cases
emit('audit_complete', utc=datetime.now(timezone.utc).isoformat(), repository_changes='none performed')
