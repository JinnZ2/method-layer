#!/usr/bin/env python3
"""Run real dispatcher CLI and inspect JSON serialization without modifying repos."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['SIMULATORS_PATH'] = '/home/ubuntu/independent_review/Simulators'
sys.dont_write_bytecode = True
HERE = '/home/ubuntu/independent_review/method-layer/experimental/instrument-dispatch'
sys.path.insert(0, HERE)
import envelope as E
ROOT = Path('/home/ubuntu/independent_review/evidence')
results = json.loads((ROOT / 'IR-05_results.json').read_text())
case = next(c for c in results['cases'] if c['case_id'] == 'IR-05-05-reval-clock-boundary')
fixture = Path('/home/ubuntu/independent_review/tests/IR-05_cli_reval_clock.json')
fixture.write_text(json.dumps(case['event'], indent=2) + '\n')
command = ['python3', '-B', HERE + '/dispatcher.py', str(fixture)]
print('UTC', datetime.datetime.now(datetime.timezone.utc).isoformat())
print('EXACT_COMMAND', 'PYTHONDONTWRITEBYTECODE=1 SIMULATORS_PATH=/home/ubuntu/independent_review/Simulators ' + ' '.join(command))
run = subprocess.run(command, text=True, capture_output=True, env=os.environ.copy())
(ROOT / 'IR-05_cli_stdout.json').write_text(run.stdout)
(ROOT / 'IR-05_cli_stderr.log').write_text(run.stderr)
print('EXIT_CODE', run.returncode)
print('COMPLETE_STDOUT_BEGIN\n' + run.stdout + 'COMPLETE_STDOUT_END')
print('COMPLETE_STDERR_BEGIN\n' + run.stderr + 'COMPLETE_STDERR_END')
assert run.returncode == 0
rec = json.loads(run.stdout)
env = next(e for e in rec['envelopes'] if e['instrument_id'] == 'ri05.assumption_revalidation')
embedded = env['native_output']['clock']['findings'][0]
print('CLI_EMBEDDED_FINDING_TYPE', type(embedded).__name__)
print('CLI_EMBEDDED_FINDING_VALUE', repr(embedded))
print('CLI_NATIVE_INTACT', E.native_intact(env))
print('CLI_EVIDENCE_PROVENANCE', json.dumps(env['evidence_provenance']))
print('CLI_INSTRUMENT_VERSION', env['instrument_version'])
print('CLI_FINAL_STATE', env['finding']['state'])
assert isinstance(embedded, str)
assert embedded.startswith('FRAME_UNREGISTERED[clock.time_constant.units]')
assert E.native_intact(env)
print('CLI_EXPECTATIONS_MET True (serialization behavior, not methodological validation)')
print('SCRIPT_SHA256', hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
