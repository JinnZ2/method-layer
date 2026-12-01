#!/usr/bin/env python3
"""Offline Phase1 acquisition-route study. No subject implementation repairs."""
import ast
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tarfile
import time

sys.dont_write_bytecode = True
BASE = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-09')
INPUT = pathlib.Path('/home/ubuntu/method-layer-resilience-02')
SHA = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
START = '79e775c7d171fa5bf74a34ca64b1299109537074'
PIN = '9bdf54c6bdf63141eb0d1882ddd0742242f4e6af'
D = 'experimental/instrument-dispatch'
A = 'experimental/anchor-provenance'
RAW = BASE / 'raw'
SCRATCH = BASE / 'scratch'
NATIVE = '/usr/bin/git'
records = []


def write_json(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, indent=2, sort_keys=True) + '\n')


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


baseenv = dict(os.environ)
for k in ('SIMULATORS_PATH', 'BASELINE_ARCHIVE', 'GIT_DIR', 'GIT_WORK_TREE', 'GIT_CONFIG_COUNT'):
    baseenv.pop(k, None)
baseenv.update(PYTHONDONTWRITEBYTECODE='1', GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', GIT_CONFIG_NOSYSTEM='1', TMPDIR=str(SCRATCH / 'tmp'), HOME=str(SCRATCH / 'home'), GIT_TERMINAL_PROMPT='0')
(SCRATCH / 'tmp').mkdir(exist_ok=True)
(SCRATCH / 'home').mkdir(exist_ok=True)


def command(cid, argv, cwd=None, runtime=False, timeout=180):
    folder = RAW / cid
    folder.mkdir(parents=True, exist_ok=False)
    env = dict(baseenv)
    if runtime:
        env.update(MANUS09_GUARD='1', PYTHONPATH=str(BASE / 'probes'), PATH=str(BASE / 'probes') + os.pathsep + env.get('PATH', ''), MANUS09_TRACE_PREFIX=str(folder / 'trace'), MANUS09_GIT_LOG=str(folder / 'git_calls.jsonl'))
    t = time.monotonic()
    rec = {'id': cid, 'argv': [str(x) for x in argv], 'cwd': str(cwd or BASE), 'started_at': now(), 'runtime_probe': runtime, 'timeout_seconds': timeout, 'guard': 'Python socket denial and local-only Git wrapper' if runtime else 'local acquisition only', 'environment_overrides': {k: env.get(k) for k in ('PYTHONDONTWRITEBYTECODE', 'PYTHONPATH', 'PATH', 'TMPDIR', 'HOME', 'GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM', 'GIT_CONFIG_NOSYSTEM', 'GIT_TERMINAL_PROMPT', 'MANUS09_GUARD', 'MANUS09_TRACE_PREFIX', 'MANUS09_GIT_LOG')}}
    try:
        r = subprocess.run(rec['argv'], cwd=rec['cwd'], env=env, capture_output=True, timeout=timeout)
        out, err, code = r.stdout, r.stderr, r.returncode
        rec['timed_out'] = False
    except subprocess.TimeoutExpired as e:
        out, err, code = e.stdout or b'', e.stderr or b'', None
        rec['timed_out'] = True
    (folder / 'stdout').write_bytes(out)
    (folder / 'stderr').write_bytes(err)
    rec.update(exit_code=code, elapsed_seconds=time.monotonic() - t, finished_at=now(), stdout_path=str(folder / 'stdout'), stderr_path=str(folder / 'stderr'), stdout_sha256=hashlib.sha256(out).hexdigest(), stderr_sha256=hashlib.sha256(err).hexdigest())
    write_json(folder / 'command.json', rec)
    records.append(rec)
    print('%s exit=%s elapsed=%.3fs' % (cid, code, rec['elapsed_seconds']), flush=True)
    return code, out, err


def git(cid, root, *args):
    return command(cid, [NATIVE, '-C', str(root)] + list(args))


def sparse(root, paths, cid):
    git(cid + '-sparse-init', root, 'sparse-checkout', 'init', '--no-cone')
    (root / '.git/info/sparse-checkout').write_text(''.join('/' + p + '\n' for p in paths))
    git(cid + '-checkout', root, 'checkout', '-q', '--detach', SHA)


def clone(cid, src, root, shallow=False):
    args = [NATIVE, 'clone', '--no-checkout', '--no-hardlinks']
    if shallow:
        args += ['--depth', '1', '--branch', 'manus09-frozen']
    args += [str(src), str(root)]
    rc, _, _ = command(cid + '-clone', args)
    if rc: raise RuntimeError('clone failure ' + cid)
    sparse(root, allow, cid)


freeze = json.loads((BASE / 'EXPECTATIONS_FREEZE.json').read_text())
if freeze['sha256'] != hashlib.sha256((BASE / 'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest():
    raise RuntimeError('Original expectations changed after freeze')
manifest = json.loads((INPUT / 'FROZEN_TARGET.json').read_text())
allow = manifest['phase1_included_paths']
assert len(allow) == len(set(allow))
assert all('reviewer-' not in x and '/fixtures/ar_expected' not in x and '/samples/' not in x for x in allow)
write_json(BASE / 'fixtures/allowlist.json', allow)
expect = json.loads((BASE / 'EXPECTATIONS_ORIGINAL.json').read_text())
write_json(BASE / 'fixtures/deps_reference.json', expect['operation_expectations']['deps_reference_fixture']['graph'])
(BASE / 'probes/git').chmod(0o755)
seed = SCRATCH / 'seed-full'
rc, _, _ = command('ACQ-seed-clone', [NATIVE, 'clone', '--no-checkout', '--no-hardlinks', str(INPUT / 'full-history.bundle'), str(seed)])
if rc: raise RuntimeError('bundle acquisition failed')
git('ACQ-bundle-verify', seed, 'bundle', 'verify', str(INPUT / 'full-history.bundle'))
git('ACQ-seed-pin-ref', seed, 'update-ref', 'refs/heads/manus09-frozen', SHA)
# No subject file is imported at acquisition stage. Only allowlisted files materialized.
sparse(seed, allow, 'ACQ-seed')
comparison = {}
for tag, target in [('frozen', SHA), ('parent', manifest['frozen_target_parents'][0])]:
    _, out, _ = git('META-' + tag + '-difference', seed, 'diff', '--name-status', START, target)
    lines = out.decode().splitlines()
    _, rev, _ = git('META-' + tag + '-commits', seed, 'rev-list', '--count', START + '..' + target)
    comparison[tag] = {'target': target, 'commits_since_start': int(rev), 'added_files': sum(x.startswith('A\t') for x in lines), 'modified_files': sum(x.startswith('M\t') for x in lines), 'deleted_files': sum(x.startswith('D\t') for x in lines), 'metadata_only': True}
_, parentbytes, _ = git('META-parent-commit', seed, 'rev-list', '--parents', '-n', '1', SHA)
comparison['target_parents'] = parentbytes.decode().split()[1:]
write_json(RAW / 'independent_comparison.json', comparison)

routes = {}
for rid, label in [('R1', 'full'), ('R2', 'shallow'), ('R7', 'offline-full')]:
    root = SCRATCH / (rid + '-' + label)
    clone('ACQ-' + rid, ('file://' + str(seed)) if rid == 'R2' else seed, root, rid == 'R2')
    routes[rid] = root
rawroot = SCRATCH / 'R3-raw-equivalent'
rawroot.mkdir()
raw_hashes = {}
for n, rel in enumerate(allow):
    # Whitelisted source bytes only; no reviewer or official expected fixture content.
    rc, b, _ = git('ACQ-R3-file-%03d' % n, seed, 'show', SHA + ':' + rel)
    if rc: raise RuntimeError('raw source unavailable ' + rel)
    p = rawroot / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    raw_hashes[rel] = hashlib.sha256(b).hexdigest()
routes['R3'] = rawroot
archive = BASE / 'fixtures/phase1-frozen-archive.tar'
command('ACQ-R4-archive', [NATIVE, '-C', str(seed), 'archive', '--format=tar', '--output=' + str(archive), SHA] + allow)
archroot = SCRATCH / 'R4-archive-only'
archroot.mkdir()
with tarfile.open(archive) as t:
    for m in t.getmembers():
        if m.isfile():
            if m.name not in allow or '..' in pathlib.PurePosixPath(m.name).parts: raise RuntimeError('archive member outside allowlist')
            b = t.extractfile(m).read()
            p = archroot / m.name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
routes['R4'] = archroot
source = SCRATCH / 'R5-source-only'
source.mkdir()
for rel in allow:
    if rel.startswith(A + '/'):
        p = source / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(rawroot / rel, p)
routes['R5'] = source
partial = SCRATCH / 'R6-partial'
shutil.copytree(rawroot, partial)
(partial / (A + '/deps.py')).unlink()
(partial / 'premise-traceability/register_map.py').unlink()
routes['R6'] = partial

acquisition = {}
for rid, root in sorted(routes.items()):
    inventory = {}
    for rel in allow:
        p = root / rel
        inventory[rel] = {'acquired': p.is_file(), 'accessible': p.is_file(), 'independently_discovered': p.is_file(), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None}
    md = {'root': str(root), 'route': next(x for x in expect['routes'] if x['id'] == rid), 'inventory': inventory, 'acquired_allowlisted_files': sum(x['acquired'] for x in inventory.values()), 'phase1_withheld_paths': manifest['phase1_withheld_or_unincluded_paths'], 'withholding_is_not_evidence_absence': True}
    if (root / '.git').exists():
        for key, argv in [('head', ('rev-parse', 'HEAD')), ('shallow', ('rev-parse', '--is-shallow-repository')), ('all_commits', ('rev-list', '--all', '--count')), ('target_ancestors', ('rev-list', SHA, '--count'))]:
            _, b, _ = git('META-' + rid + '-' + key, root, *argv)
            md[key] = b.decode().strip()
        rc, _, _ = git('META-' + rid + '-baseline-object', root, 'cat-file', '-e', PIN + '^{commit}')
        md['baseline_object_available'] = rc == 0
        rc, _, _ = git('META-' + rid + '-starting-object', root, 'cat-file', '-e', START + '^{commit}')
        md['starting_object_available'] = rc == 0
        rc, _, _ = git('META-' + rid + '-ancestry', root, 'merge-base', '--is-ancestor', PIN, SHA)
        md['baseline_ancestry_exit'] = rc
    else:
        md.update(head=None, shallow=None, baseline_object_available=False, starting_object_available=False, baseline_ancestry_exit=None)
    acquisition[rid] = md
write_json(RAW / 'acquisition_initial.json', acquisition)
write_json(RAW / 'acquired_source_hashes.json', raw_hashes)

# Kernel control is recorded; do not claim namespace isolation if unavailable.
command('CONTROL-kernel-netns', ['unshare', '-Urn', '/usr/bin/true'])
command('CONTROL-network-denied', [sys.executable, str(BASE / 'probes/operation_adapter.py'), 'network_control'], runtime=True)
command('CONTROL-git-fetch-denied', ['git', '-C', str(routes['R7']), 'fetch', 'origin', PIN], runtime=True)

case_registry = []
for rid, root in sorted(routes.items()):
    if rid == 'R5':
        for op in ('anchors', 'navigation', 'provenance', 'deps', 'reconstruct', 'resilience_main', 'mutation_check', 'trace_baseline', 'baseline_check', 'selftest', 'pr50_probes'):
            case_registry.append({'id': rid + '-' + op, 'route': rid, 'operation': op, 'outcome': 'NOT_TESTED', 'runtime': 'NOT_EXECUTED', 'reason': 'Source-only mode: static source/AST inspection only; no subject import or runtime probe of this tree.'})
        continue
    ops = {
        'anchors': [sys.executable, str(root / (A + '/anchors.py'))],
        'navigation': [sys.executable, str(root / (A + '/check_entry.py')), str(root)],
        'provenance': [sys.executable, str(root / (A + '/provenance.py')), '--repo', str(root), '--files-root', str(root / (D + '/anchors/9bdf54c/files')), '--manifest', D + '/anchors/9bdf54c/MANIFEST.json', '--pin', PIN, '--suffix', '.anchor'],
        'deps': [sys.executable, str(root / (A + '/deps.py')), str(BASE / 'fixtures/deps_reference.json')],
        'reconstruct': [sys.executable, str(BASE / 'probes/operation_adapter.py'), 'reconstruct', str(root)],
        'resilience_main': [sys.executable, str(root / (A + '/resilience_tests.py'))],
        'mutation_check': [sys.executable, str(root / (A + '/mutation_check.py'))],
        'trace_baseline': [sys.executable, str(root / (D + '/trace_baseline.py'))],
        'baseline_check': [sys.executable, str(root / (D + '/baseline_check.py'))],
        'selftest': [sys.executable, str(root / (D + '/selftest.py'))]
    }
    if rid in ('R1', 'R2', 'R7'):
        ops['pr50_probes'] = [sys.executable, str(root / (A + '/pr50_probes.py')), str(root)]
    else:
        case_registry.append({'id': rid + '-pr50_probes', 'route': rid, 'operation': 'pr50_probes', 'outcome': 'NOT_TESTED', 'reason': 'Native instrument requires a local Git checkout; this route has no Git object database.'})
    for op, argv in ops.items():
        cid = rid + '-' + op
        if op == 'deps' and not (root / (A + '/deps.py')).is_file():
            case_registry.append({'id': cid, 'route': rid, 'operation': op, 'outcome': 'NOT_TESTED', 'reason': 'deps.py deliberately NOT_ACQUIRED; no executable subject source available.'})
            continue
        rc, out, err = command(cid, argv, root, runtime=True)
        case_registry.append({'id': cid, 'route': rid, 'operation': op, 'executed': True, 'exit_code': rc, 'raw_directory': str(RAW / cid), 'stdout_sha256': hashlib.sha256(out).hexdigest(), 'completed': rc is not None, 'timed_out': rc is None, 'interpretation': 'Availability/observed behavior only; native internal expectations are not an independent correctness oracle.'})

# Distinguish acquiring pin objects from establishing complete historical ancestry.
r2 = routes['R2']
git('RECOVERY-R2-local-baseline-fetch', r2, 'fetch', '--depth', '1', str(seed), PIN)
rc, out, err = command('R2-recovered-provenance', [sys.executable, str(r2 / (A + '/provenance.py')), '--repo', str(r2), '--files-root', str(r2 / (D + '/anchors/9bdf54c/files')), '--manifest', D + '/anchors/9bdf54c/MANIFEST.json', '--pin', PIN, '--suffix', '.anchor'], r2, runtime=True)
case_registry.append({'id': 'R2-recovered-provenance', 'route': 'R2', 'operation': 'provenance_after_local_acquisition', 'executed': True, 'exit_code': rc, 'raw_directory': str(RAW / 'R2-recovered-provenance')})
git('RECOVERY-R2-ancestry-after-fetch', r2, 'merge-base', '--is-ancestor', PIN, SHA)
# No missing Python dependency repair or publication is performed.
write_json(RAW / 'case_registry.json', case_registry)
write_json(RAW / 'commands_index.json', records)
write_json(RAW / 'postflight.json', {'finished_at': now(), 'expectations_sha256': hashlib.sha256((BASE / 'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest(), 'freeze_matches': freeze['sha256'] == hashlib.sha256((BASE / 'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest(), 'probe_count_executed': sum(bool(x.get('executed')) for x in case_registry), 'runtime_commands_including_controls': sum(x['runtime_probe'] for x in records), 'no_phase2': True, 'writes_root': str(BASE)})
print('Completed bounded acquisition-route execution.', flush=True)
