#!/usr/bin/env python3
import hashlib
import json
from pathlib import Path
import subprocess
from datetime import datetime, timezone

ROOT = Path('/home/ubuntu/independent_review')
TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
BASE = '9bdf54c6bdf63141eb0d1882ddd0742242f4e6af'
SIM = 'b40dfdee8ee70310c62b712d8c2dc5c172c3f30e'
ML_FILES = ['experimental/instrument-dispatch/' + name for name in
            ['WORK_ORDER.md', 'baseline_check.py', 'corrective_cases.py', 'dispatcher.py',
             'envelope.py', 'registry.py', 'revalidation.py', 'locate.py']]
ML_FILES += ['premise-traceability/register_map.py']

def blob(repo, rev, path):
    return subprocess.run(['git', '-C', str(ROOT / repo), 'show', rev + ':' + path], capture_output=True)

def hash_bytes(raw):
    return hashlib.sha256(raw).hexdigest()

print('IR-01 pinned source and evidence manifest UTC ' + datetime.now(timezone.utc).isoformat())
for repo, revision, files in [('method-layer', TARGET, ML_FILES),
                               ('method-layer', BASE, ML_FILES),
                               ('Simulators', SIM, ['effective-redundancy-audit/effective_redundancy.py'])]:
    for path in files:
        result = blob(repo, revision, path)
        if result.returncode:
            print(json.dumps({'repo': repo, 'revision': revision, 'path': path, 'state': 'ABSENT_AT_REVISION'}))
            continue
        raw = result.stdout
        on_disk = (ROOT / repo / path).read_bytes()
        equal = on_disk == raw
        if revision in (TARGET, SIM):
            assert equal, (repo, path, 'working file differs from pin')
        print(json.dumps({'repo': repo, 'revision': revision, 'path': path, 'sha256': hash_bytes(raw),
                          'bytes': len(raw), 'working_file_equal': equal}, sort_keys=True))
order_path = 'experimental/instrument-dispatch/review/REVIEW_ORDER_2.md'
order_rev = 'cb900b5a26ff06b6c7febf4a9b37fd64e0139854'
order = blob('method-layer', order_rev, order_path)
assert order.returncode == 0
print(json.dumps({'repo': 'method-layer', 'revision': order_rev, 'path': order_path, 'sha256': hash_bytes(order.stdout)}))
for path in sorted(list((ROOT / 'tests').glob('IR-01_*.py')) +
                   [ROOT / 'tests/IR-01_nested_fixture.json'] +
                   list((ROOT / 'evidence').glob('IR-01_*.log')) +
                   [ROOT / 'evidence/baseline.log', ROOT / 'evidence/selftest.log']):
    print(json.dumps({'artifact': str(path), 'sha256': hash_bytes(path.read_bytes())}, sort_keys=True))
for repo, expected in [('method-layer', TARGET), ('Simulators', SIM)]:
    head = subprocess.check_output(['git', '-C', str(ROOT / repo), 'rev-parse', 'HEAD'], text=True).strip()
    status = subprocess.check_output(['git', '-C', str(ROOT / repo), 'status', '--porcelain'], text=True)
    assert head == expected and not status, (repo, head, status)
    print(json.dumps({'repo': repo, 'head': head, 'git_status_porcelain': status}, sort_keys=True))
print('IR-01 manifest complete; source working files equal pinned blobs and both repository status outputs empty.')
