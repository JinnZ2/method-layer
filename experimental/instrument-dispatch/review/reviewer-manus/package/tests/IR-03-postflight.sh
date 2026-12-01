#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
export SIMULATORS_PATH=/home/ubuntu/independent_review/Simulators
export GIT_OPTIONAL_LOCKS=0
cd /home/ubuntu/independent_review/tests
printf 'IR-03 POSTFLIGHT UTC '
date -u '+%Y-%m-%dT%H:%M:%SZ'
printf '\nMETHOD REVISION AND STATUS\n'
git -C /home/ubuntu/independent_review/method-layer rev-parse HEAD
git -C /home/ubuntu/independent_review/method-layer status --porcelain --untracked-files=all
printf '\nDEPENDENCY REVISION AND STATUS\n'
git -C /home/ubuntu/independent_review/Simulators rev-parse HEAD
git -C /home/ubuntu/independent_review/Simulators status --porcelain --untracked-files=all
printf '\nSAVED OBSERVATIONS AND ABSENT CACHE PROBES\n'
python3 -B - <<'PY'
import json
from pathlib import Path
p=Path('/home/ubuntu/independent_review/evidence/IR-03-observations.json')
data=json.loads(p.read_text())
assert data['summary']['all_assertions_passed']
assert data['summary']['status_before'] == data['summary']['status_after']
assert all(not s for s in data['summary']['status_after'].values())
for value in data['summary']['python_repository_open_paths']:
    if '__pycache__' in value:
        exists=Path(value).exists()
        print('CACHE_PROBE_EXISTS=%s %s' % (exists, value))
        assert not exists
for r in data['results']:
    print('%s | ran=%s | state=%s | %s | constructed_origins=%s | shared_present=%s' % (
        r['id'], r['software_ran'], r['finding_state'], r['assessment_outcome'],
        r['synthetic_origin_oracle']['n_origin_classes'], r['shared_origin_reported_present']))
print('UTC_TEST_START=' + data['summary']['utc_start'])
print('UTC_TEST_END=' + data['summary']['utc_end'])
print('POSTFLIGHT_ASSERTIONS_PASSED=True')
PY
printf '\nRAW LOG COMPLETION\n'
tail -n 3 /home/ubuntu/independent_review/evidence/IR-03-shared_origin.raw.log
printf '\nFROZEN ARTIFACT SHA256\n'
sha256sum \
  /home/ubuntu/independent_review/tests/IR-03-shared_origin.py \
  /home/ubuntu/independent_review/tests/IR-03-fixtures.json \
  /home/ubuntu/independent_review/tests/IR-03-postflight.sh \
  /home/ubuntu/independent_review/evidence/IR-03-environment.log \
  /home/ubuntu/independent_review/evidence/IR-03-shared_origin.raw.log \
  /home/ubuntu/independent_review/evidence/IR-03-observations.json \
  /home/ubuntu/independent_review/evidence/IR-03.txt
printf '\nPOSTFLIGHT_EXIT_STATUS=0\n'
