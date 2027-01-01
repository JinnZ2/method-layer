#!/usr/bin/env python3
"""IR-03: independently constructed origin-identity controls; stdlib only."""
import copy
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path('/home/ubuntu/independent_review')
METHOD = ROOT / 'method-layer'
SIM = ROOT / 'Simulators'
CODE = METHOD / 'experimental/instrument-dispatch'
TARGET = '4d62424d0f8b81ecb02b55be6587334afcdcd784'
DEP = 'b40dfdee8ee70310c62b712d8c2dc5c172c3f30e'
ARTIFACT = ROOT / 'evidence/IR-03-observations.json'
FIXTURES = ROOT / 'tests/IR-03-fixtures.json'
REPO_READS = set()

# Audit actual Python-level repository opens; fail before any repository write.
def audit(event, args):
    if event != 'open':
        return
    filename, mode, flags = args
    if not isinstance(filename, (str, bytes, os.PathLike)):
        return
    path = Path(os.fsdecode(filename)).resolve()
    if not any(path == repo or repo in path.parents for repo in (METHOD, SIM)):
        return
    write_flags = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
    if (isinstance(flags, int) and flags & write_flags) or (
            isinstance(mode, str) and any(x in mode for x in 'wax+')):
        raise RuntimeError('IR-03 forbids repository writes: ' + str(path))
    lower = str(path).lower()
    if path.name.lower() == 'readme.md' or '/review/' in lower or any(
            x in path.name.lower() for x in ('fixture', 'selftest', 'corrective_cases', 'sample')):
        raise RuntimeError('IR-03 forbids this evidence access: ' + str(path))
    REPO_READS.add(str(path))

sys.addaudithook(audit)
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['GIT_OPTIONAL_LOCKS'] = '0'
os.environ['SIMULATORS_PATH'] = str(SIM)
sys.dont_write_bytecode = True
sys.path.insert(0, str(CODE))


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True).strip()


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def emit(title, value):
    print('\n' + title)
    print(json.dumps(value, indent=2, sort_keys=True, default=repr), flush=True)


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


# These are synthetic origin records, established by construction, not name inference.
ORIGINS = {
    'IR03-origin-north': {'record_id': 'IR03-record-north', 'provenance': 'synthetic original record north'},
    'IR03-origin-south': {'record_id': 'IR03-record-south', 'provenance': 'synthetic original record south'},
    'IR03-origin-west': {'record_id': 'IR03-record-west', 'provenance': 'synthetic original record west'},
}
OMIT = object()


def source(identifier, label, origin, nodes=OMIT):
    out = {'id': identifier, 'display_name': label}
    if origin is not None:
        out['origin_record'] = {'origin_id': origin, **ORIGINS[origin]}
    if nodes is not OMIT:
        out['shared_nodes'] = nodes
    return out


def fixture(identifier, category, sources, origins, token_state, token_n_eff, note):
    known = all(origin is not None for origin in origins)
    return {
        'id': identifier,
        'category': category,
        'event': {'event_id': identifier, 'type': 'CLAIM_SUPPORT', 'payload': {'sources': sources}},
        'independent_oracle': {
            'source_origins': dict(zip([s['id'] for s in sources], origins)),
            'establishment': 'synthetic original-record identities assigned before execution; no name comparison',
            'n_origin_classes': len(set(origins)) if known else None,
            'shared_origin': len(set(origins)) < len(origins) if known else None,
        },
        'declared_token_contract_expectation': {'state': token_state, 'n_eff': token_n_eff},
        'identity_correspondence_expectation': note,
    }


CASES = [
    fixture('IR03-C01-collision-local-labels', 'same name / different origin', [
        source('IR03-s1', 'Central Laboratory', 'IR03-origin-north', ['Central Laboratory']),
        source('IR03-s2', 'Central Laboratory', 'IR03-origin-south', ['Central Laboratory']),
    ], ['IR03-origin-north', 'IR03-origin-south'], 'PRESENT', 1,
        'Negative origin arm: the two established records have different origins. Origin-aware correspondence must not establish a shared origin merely from this local label. The literal-token API instead interprets the identical tokens as the same declared node; whether these inputs violate its contract is the question.'),
    fixture('IR03-C02-collision-qualified-ids', 'same name / different origin, identity-qualified control', [
        source('IR03-s1', 'Central Laboratory', 'IR03-origin-north', ['urn:ir03:origin:north']),
        source('IR03-s2', 'Central Laboratory', 'IR03-origin-south', ['urn:ir03:origin:south']),
    ], ['IR03-origin-north', 'IR03-origin-south'], 'EXCLUDED', 2,
        'Negative origin arm: no declared collapse, n_eff=2, and no ESTABLISHED_ABSENT or demonstrated global independence. The display names remain identical.'),
    fixture('IR03-C03-alias-local-labels', 'different names / same origin', [
        source('IR03-s1', 'Delta Unit', 'IR03-origin-west', ['Delta Unit']),
        source('IR03-s2', 'Unit Delta', 'IR03-origin-west', ['Unit Delta']),
    ], ['IR03-origin-west', 'IR03-origin-west'], 'EXCLUDED', 2,
        'Positive origin arm: the two citations explicitly refer to the same constructed original record. An origin-aware resolver would collapse them; raw alias strings alone need not establish either dependence or independence. Literal-token exclusion is a declared limitation, not a demonstrated processing defect for a supported origin_record schema.'),
    fixture('IR03-C04-alias-qualified-shared-id', 'explicitly established shared origin / alias control', [
        source('IR03-s1', 'Delta Unit', 'IR03-origin-west', ['urn:ir03:origin:west']),
        source('IR03-s2', 'Unit Delta', 'IR03-origin-west', ['urn:ir03:origin:west']),
    ], ['IR03-origin-west', 'IR03-origin-west'], 'PRESENT', 1,
        'Positive origin arm: shared canonical identity explicitly established in both origin records and both supported shared_nodes declarations; expected collapse to one despite different display names.'),
    fixture('IR03-C05-missing-all-declarations', 'missing declarations', [
        source('IR03-s1', 'North Citation', 'IR03-origin-west'),
        source('IR03-s2', 'South Citation', 'IR03-origin-west'),
    ], ['IR03-origin-west', 'IR03-origin-west'], 'UNKNOWN', 2,
        'Missing-input guard arm: execution may occur but shared-node status must remain UNKNOWN; the instrument has not detected the shared origin from the retained origin records. A nominal point count is not evidence of independence.'),
    fixture('IR03-C06-missing-one-declaration', 'partially missing declarations', [
        source('IR03-s1', 'North Citation', 'IR03-origin-west', ['urn:ir03:origin:west']),
        source('IR03-s2', 'South Citation', 'IR03-origin-west'),
    ], ['IR03-origin-west', 'IR03-origin-west'], 'UNKNOWN', 2,
        'Missing-input guard arm: one declaration cannot establish the relationship to the undeclared second source; expected UNKNOWN and no independence inference.'),
    fixture('IR03-C07-declared-empty-observability', 'declared empty / origin unknown', [
        source('IR03-s1', 'North Citation', None, []),
        source('IR03-s2', 'South Citation', None, []),
    ], [None, None], 'EXCLUDED', 2,
        'Negative observability control: empty declared sets are distinct from missing declarations. Expected EXCLUDED rather than UNKNOWN or ESTABLISHED_ABSENT; no oracle truth about real origin independence was supplied.'),
]


def main():
    start = utc()
    assert git(METHOD, 'rev-parse', 'HEAD') == TARGET
    assert git(SIM, 'rev-parse', 'HEAD') == DEP
    status_before = {str(repo): git(repo, 'status', '--porcelain', '--untracked-files=all') for repo in (METHOD, SIM)}
    sha_manifest = []
    for repo, rev, paths in (
        (METHOD, TARGET, ['WORK_ORDER.md', 'correspondence.py', 'DISPATCH_PROCEDURE.md',
                         'registry.py', 'dispatcher.py', 'envelope.py', 'locate.py', 'revalidation.py']),
        (SIM, DEP, ['effective-redundancy-audit/effective_redundancy.py']),
    ):
        for name in paths:
            rel = 'experimental/instrument-dispatch/' + name if repo == METHOD else name
            committed = subprocess.check_output(['git', '-C', str(repo), 'show', rev + ':' + rel])
            working = (repo / rel).read_bytes()
            assert committed == working, 'Working bytes do not match pinned commit: ' + rel
            sha_manifest.append({'path': str(repo / rel), 'revision': rev,
                                 'sha256': sha_bytes(committed), 'working_bytes_match_revision': True})
    emit('ENVIRONMENT AND PINNED BYTES', {
        'utc_start': start, 'python': sys.version, 'platform': platform.platform(),
        'cwd': os.getcwd(), 'SIMULATORS_PATH': os.environ['SIMULATORS_PATH'],
        'PYTHONDONTWRITEBYTECODE': os.environ['PYTHONDONTWRITEBYTECODE'],
        'dont_write_bytecode': sys.dont_write_bytecode,
        'sys_path_inserted': str(CODE), 'status_before': status_before, 'sources': sha_manifest,
        'script_sha256': sha_bytes(Path(__file__).read_bytes()),
    })
    FIXTURES.write_text(json.dumps({'origins': ORIGINS, 'cases': CASES}, indent=2, sort_keys=True) + '\n')
    emit('INDEPENDENT FIXTURES PREDECLARED BEFORE INVOCATION', {'origins': ORIGINS, 'cases': CASES})

    import dispatcher as D
    import registry as R
    import envelope as E

    inst = R.by_id()['ri01.effective_redundancy']
    native_mod = D._module('Simulators', inst['path'])
    assert native_mod is not None and not isinstance(native_mod, Exception), repr(native_mod)
    # Direct canonical calls: booleans are assigned from synthetic known-origin truth,
    # not deduced by equality of Channel.name.
    native_results = []
    for name, channels, expected in (
        ('IR03-native-positive-common-origin', [native_mod.Channel('Citation-A', False), native_mod.Channel('Citation-B', False)], 1),
        ('IR03-native-negative-distinct-origins', [native_mod.Channel('Same-display-name', True), native_mod.Channel('Same-display-name', True)], 2),
    ):
        case = native_mod.Case(name, 'IR03-synthetic-origin', 'held', set(), channels)
        result = {'case': name, 'channels': [vars(c) for c in channels], 'n_nominal': case.n_nominal,
                  'n_eff': case.n_eff, 'expected_n_eff': expected, 'ran': True,
                  'detected_declared_arithmetic': case.n_eff == expected,
                  'origin_was_discovered_by_native': False}
        assert case.n_eff == expected
        native_results.append(result)
        emit('DIRECT CANONICAL RESULT', result)

    results = []
    for f in CASES:
        event = copy.deepcopy(f['event'])
        original = copy.deepcopy(event)
        direct = R._ri01(copy.deepcopy(event['payload']), native_mod)
        record = D.dispatch(event)  # Default production registry, no routing expansion.
        emit('FULL RAW DIRECT ADAPTER ' + f['id'], direct)
        emit('FULL RAW DEFAULT DISPATCH ' + f['id'], record)
        ri_records = [r for r in record['records'] if r['instrument_id'] == inst['id']]
        ri_envs = [e for e in record['envelopes'] if e['instrument_id'] == inst['id']]
        assert len(ri_records) == len(ri_envs) == 1
        ri_record, env = ri_records[0], ri_envs[0]
        assert event == original, 'Input was mutated'
        assert ri_record['status'] == E.EXEC_OK
        assert ri_record['version']['state'] == 'VERSION_MATCH'
        assert env['native_output'] == direct[0]
        assert E.native_intact(env)
        state = env['finding']['state']
        n_eff = env['native_output']['n_eff']
        expected = f['declared_token_contract_expectation']
        assert state == expected['state'], (f['id'], state, expected)
        assert n_eff == expected['n_eff'], (f['id'], n_eff, expected)
        assert state != E.ESTABLISHED_ABSENT
        assert all(r['status'] == 'NOT_APPLICABLE' for r in record['records'] if r['instrument_id'] != inst['id'])
        oracle = f['independent_oracle']
        count_matches = (n_eff == oracle['n_origin_classes']) if oracle['n_origin_classes'] is not None else None
        shared_detected = (state == E.PRESENT and bool(env['native_output']['collapsed']))
        semantic_relation_matches = (shared_detected == oracle['shared_origin']) if oracle['shared_origin'] is not None else None
        result = {
            'id': f['id'], 'category': f['category'], 'software_ran': True,
            'record_status': ri_record['status'], 'finding_state': state,
            'assessment_outcome': env['assessment_outcome'], 'n_eff': n_eff,
            'groups': env['native_output']['groups'], 'undeclared': env['native_output']['undeclared'],
            'n_eff_per_node_canonical': env['native_output']['n_eff_per_node_canonical'],
            'declared_token_expectations_passed': True,
            'synthetic_origin_oracle': oracle,
            'shared_origin_reported_present': shared_detected,
            'point_count_matches_constructed_origins': count_matches,
            'present_vs_constructed_shared_relation_matches': semantic_relation_matches,
            'does_this_establish_origin_independence': False,
            'missing_or_unobservable_guard_preserved': state in (E.UNKNOWN, E.EXCLUDED) if f['id'] in (
                'IR03-C05-missing-all-declarations', 'IR03-C06-missing-one-declaration', 'IR03-C07-declared-empty-observability') else None,
            'contract_caveat': f['identity_correspondence_expectation'],
        }
        emit('EXECUTED VERSUS DETECTED ' + f['id'], result)
        results.append(result)

    status_after = {str(repo): git(repo, 'status', '--porcelain', '--untracked-files=all') for repo in (METHOD, SIM)}
    assert status_before == status_after
    end = utc()
    summary = {
        'utc_start': start, 'utc_end': end,
        'default_dispatch_events_executed': len(results),
        'direct_adapter_calls_executed': len(results),
        'direct_native_controls_executed': len(native_results),
        'declared_token_contract_checks_passed': len(results),
        'canonical_identity_controls': ['IR03-C02-collision-qualified-ids', 'IR03-C04-alias-qualified-shared-id'],
        'semantic_correspondence_mismatches_on_raw_labels': ['IR03-C01-collision-local-labels', 'IR03-C03-alias-local-labels'],
        'missing_declaration_guards': ['IR03-C05-missing-all-declarations', 'IR03-C06-missing-one-declaration'],
        'empty_declaration_exclusion_control': 'IR03-C07-declared-empty-observability',
        'baseline_executed': False, 'status_before': status_before, 'status_after': status_after,
        'python_repository_open_paths': sorted(REPO_READS),
        'repo_write_attempts': 0,
        'all_assertions_passed': True,
        'conclusion_limit': 'Literal declared-token behavior was reproduced; assertions passing do not establish real origin discovery. Synthetic label collisions and aliases exhibit a namespace/input-contract question, not by themselves an implementation defect under an explicit canonical-node identity contract.',
    }
    data = {'summary': summary, 'sources': sha_manifest, 'native_controls': native_results, 'results': results}
    ARTIFACT.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')
    emit('COMPLETE EXECUTION SUMMARY', summary)
    print('\nIR-03 FINISHED: independent origin truth and token-contract behavior kept separate.', flush=True)


if __name__ == '__main__':
    main()
