#!/usr/bin/env python3
"""MANUS-01 Phase1. Protected blobs are only compared/hashed, never rendered.
Usage: PYTHONDONTWRITEBYTECODE=1 python3 probes/audit_preservation.py
All writes restricted to own output root; no subject repairs or reviewer execution.
"""
import sys
sys.dont_write_bytecode = True
import ast
import collections
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import resource
import shutil
import stat
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parents[1]
REPO = BASE / 'repository'
SOURCE = BASE / 'phase1-source'
START = '79e775c7d171fa5bf74a34ca64b1299109537074'
TARGET = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
ORDER = 'experimental/instrument-dispatch/review/REVIEW_ORDER_2.md'
REGISTER = 'experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/PRESERVATION_79e775c.sha256'
SCOPE_PREFIXES = ['experimental/instrument-dispatch/' + s + '/' for s in ('anchors', 'contracts', 'review')]
GIT_ALLOWED = {'rev-parse', 'rev-list', 'ls-tree', 'cat-file', 'diff', 'status', 'bundle', 'init', 'add', 'write-tree', 'commit-tree', 'update-ref', 'hash-object', '--version'}
NATIVE_RUN = subprocess.run
RAW = ROOT / 'raw'
RUN_ID = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
RUN_RAW = RAW / RUN_ID
RUN_RAW.mkdir()
CMD_INDEX = 0
ACTIVE_CASE = 'initialization'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
        f.write('\n')


def network_guard(event, args):
    if event.startswith('socket.') and event not in ('socket.__new__',):
        raise RuntimeError('No-network audit: denied ' + event)


sys.addaudithook(network_guard)
os.environ.update({'PYTHONDONTWRITEBYTECODE': '1', 'GIT_OPTIONAL_LOCKS': '0', 'GIT_TERMINAL_PROMPT': '0', 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_PAGER': 'cat', 'TMPDIR': str(ROOT / 'scratch')})
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def native(command, *, opaque_stdout=False, **kwargs):
    """Retain native outputs; protected blob stdout retained only as hash/length."""
    global CMD_INDEX
    if not isinstance(command, list) or command[0] != 'git' or kwargs.get('shell'):
        raise RuntimeError('Non-local Git command denied')
    sub = command[3] if command[1:2] == ['-C'] else command[1]
    if sub not in GIT_ALLOWED:
        raise RuntimeError('Git operation outside allowlist: ' + sub)
    # Only read-only operations permitted against supplied repository.
    cwd_repo = Path(command[2]).resolve() if command[1:2] == ['-C'] else Path(kwargs.get('cwd', ROOT)).resolve()
    if cwd_repo == REPO.resolve() and sub in {'init', 'add', 'write-tree', 'commit-tree', 'update-ref', 'hash-object'}:
        raise RuntimeError('Attempted frozen repository write denied')
    CMD_INDEX += 1
    tag = '%05d' % CMD_INDEX
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    kwargs.setdefault('capture_output', True)
    kwargs.setdefault('timeout', 60)
    try:
        result = NATIVE_RUN(command, **kwargs)
    except BaseException as exc:
        dump(RUN_RAW / (tag + '.command.json'), {'command':command,'case':ACTIVE_CASE,'started_at':started,'exception':repr(exc)})
        raise
    so = result.stdout.encode() if isinstance(result.stdout, str) else result.stdout
    se = result.stderr.encode() if isinstance(result.stderr, str) else result.stderr
    (RUN_RAW / (tag + '.stderr')).write_bytes(se)
    if opaque_stdout:
        dump(RUN_RAW / (tag + '.stdout.opaque.json'), {'bytes':len(so),'sha256':digest(so),'redaction_reason':'Protected Git blob bytes must not be displayed/interpreted; no blob payload retained.'})
    else:
        (RUN_RAW / (tag + '.stdout')).write_bytes(so)
    inp = kwargs.get('input')
    if inp is not None:
        ib = inp.encode() if isinstance(inp, str) else inp
        # Inputs are object IDs or synthetic text, never protected blobs.
        (RUN_RAW / (tag + '.stdin')).write_bytes(ib)
    dump(RUN_RAW / (tag + '.command.json'), {'command':command,'case':ACTIVE_CASE,'started_at':started,'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'cwd':str(cwd_repo),'timeout_seconds':kwargs['timeout'],'returncode':result.returncode,'stdout_bytes':len(so),'stderr_bytes':len(se),'stdout_sha256':digest(so),'stdout_opaque':opaque_stdout})
    return result


# Also capture Git subprocesses invoked by the allowed subject instrument.
subprocess.run = native


def git(repo, *args, input=None, opaque=False):
    result = native(['git', '-C', str(repo)] + list(args), input=input, opaque_stdout=opaque)
    if result.returncode:
        raise RuntimeError('Git failed: %s (exit %d)' % (args, result.returncode))
    return result.stdout


def tree(commit):
    raw = git(REPO, 'ls-tree', '-rz', '--full-tree', commit)
    entries = {}
    for line in raw.split(b'\0'):
        if not line:
            continue
        info, path = line.split(b'\t', 1)
        mode, typ, oid = info.split(b' ')
        entries[os.fsdecode(path)] = {'mode':mode.decode(), 'type':typ.decode(), 'oid':oid.decode()}
    return entries


def opaque_blobs(oids):
    """Parse native length framing only; content remains bytes, never decoded."""
    unique = sorted(set(oids))
    raw = git(REPO, 'cat-file', '--batch', input=('\n'.join(unique) + '\n').encode(), opaque=True)
    pos = 0
    objects = {}
    for oid in unique:
        end = raw.index(b'\n', pos)
        hdr = raw[pos:end].split(b' ')
        if hdr[:2] != [oid.encode(), b'blob']:
            raise RuntimeError('Unexpected opaque object type')
        size = int(hdr[2])
        pos = end + 1
        objects[oid] = raw[pos:pos + size]
        pos += size
        if raw[pos:pos + 1] != b'\n':
            raise RuntimeError('Invalid object framing')
        pos += 1
    if pos != len(raw):
        raise RuntimeError('Unparsed batch data')
    return objects


def main():
    global ACTIVE_CASE
    frozen_expectation = json.loads((ROOT / 'EXPECTATIONS_FREEZE.json').read_text())
    assert digest((ROOT / 'EXPECTATIONS_ORIGINAL.json').read_bytes()) == frozen_expectation['sha256']
    begin = datetime.datetime.now(datetime.timezone.utc).isoformat()
    ACTIVE_CASE = 'HP-01'
    resolved = git(REPO, 'rev-parse', 'HEAD').decode().strip()
    assert resolved == TARGET
    parent = git(REPO, 'rev-list', '--parents', '-n', '1', TARGET).decode().strip().split()
    chain = git(REPO, 'rev-list', '--reverse', START + '..' + TARGET).decode().splitlines()
    metadata = {'resolved_HEAD':resolved,'parents':parent[1:],'commits_since_start':chain,'is_shallow':git(REPO,'rev-parse','--is-shallow-repository').decode().strip(),'all_commit_count':int(git(REPO,'rev-list','--all','--count')),'target_ancestor_count':int(git(REPO,'rev-list','--count',TARGET)),'changes':[]}
    for commit in chain:
        names = git(REPO, 'diff', '--name-status', '--no-renames', START, commit).decode().splitlines()
        counts = collections.Counter(line.split('\t')[0] for line in names)
        nums = git(REPO, 'diff', '--numstat', '--no-renames', START, commit).decode().splitlines()
        metadata['changes'].append({'commit':commit,'commits_since_start':int(git(REPO,'rev-list','--count',START+'..'+commit)),'counts':dict(counts),'name_status':names,'numstat':nums})
    git(REPO, 'bundle', 'verify', str(BASE / 'full-history.bundle'))
    dump(RUN_RAW / 'history_metadata.json', metadata)
    ACTIVE_CASE = 'HP-02-to-HP-09-and-HP-13'
    starting = tree(START)
    target = tree(TARGET)
    for ent in list(starting.values()) + list(target.values()):
        if ent['type'] != 'blob':
            raise RuntimeError('Non-blob tracked object requires reassessment')
    objects = opaque_blobs([e['oid'] for e in starting.values()] + [e['oid'] for e in target.values()])
    supplied = (BASE / 'PRESERVATION_REGISTER_METADATA.sha256').read_bytes()
    original_register = objects[target[REGISTER]['oid']]
    # Original register bytes themselves are not displayed/parsed; permitted metadata is parsed.
    register_meta = {'supplied_sha256':digest(supplied),'frozen_register_sha256':digest(original_register),'actual_byte_equal':supplied == original_register,'record_count':0,'duplicates':[],'syntax_errors':[],'historical_hash_disagreements':[],'missing_at_start':[]}
    registered = {}
    for n, line in enumerate(supplied.decode('utf-8').splitlines(), 1):
        m = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        if not m:
            register_meta['syntax_errors'].append(n)
            continue
        h, p = m.groups()
        if p in registered:
            register_meta['duplicates'].append(p)
        registered[p] = {'sha256':h,'metadata_line':n}
        if p not in starting:
            register_meta['missing_at_start'].append(p)
        elif digest(objects[starting[p]['oid']]) != h:
            register_meta['historical_hash_disagreements'].append(p)
    register_meta['record_count'] = len(registered)
    dump(RUN_RAW / 'register_metadata_integrity.json', register_meta)
    rows = []
    for p, s in sorted(starting.items()):
        old = objects[s['oid']]
        t = target.get(p)
        new = objects[t['oid']] if t else None
        equal = old == new if new is not None else False
        row = {'path':p,'registered':p in registered,'metadata_line':registered.get(p,{}).get('metadata_line'),'starting_git_oid':s['oid'],'frozen_git_oid':t['oid'] if t else None,'starting_sha256':digest(old),'frozen_sha256':digest(new) if new is not None else None,'starting_size':len(old),'frozen_size':len(new) if new is not None else None,'actual_bytes_equal':equal,'starting_mode':s['mode'],'frozen_mode':t['mode'] if t else None,'authorized_append_only_file':p == ORDER}
        if p == ORDER and new is not None:
            row['exact_prefix_preserved'] = new.startswith(old)
            row['appended_bytes'] = len(new) - len(old)
            suffix = new[len(old):] if new.startswith(old) else b''
            row['suffix_sha256'] = digest(suffix)
            row['suffix_newline_count'] = suffix.count(b'\n')
            row['starting_newline_count'] = old.count(b'\n')
            row['frozen_newline_count'] = new.count(b'\n')
        rows.append(row)
    dump(RUN_RAW / 'all_starting_byte_comparison.json', rows)
    dump(RUN_RAW / 'registered_byte_comparison.json', [r for r in rows if r['registered']])
    candidate = {p for p in starting if any(p.startswith(pre) for pre in SCOPE_PREFIXES)}
    scope = {'scope_status':'CONDITIONAL inferred candidate; authoritative reviewer declaration withheld','candidate_prefixes':SCOPE_PREFIXES,'candidate_count':len(candidate),'registered_count':len(registered),'candidate_unregistered':sorted(candidate-set(registered)),'registered_outside_candidate':sorted(set(registered)-candidate),'all_starting_count':len(starting),'unregistered_starting_count':len(set(starting)-set(registered)),'unregistered_starting_paths':sorted(set(starting)-set(registered))}
    dump(RUN_RAW / 'scope_completeness.json', scope)
    groups = {}
    for s in ('review','anchors','contracts'):
        pref = 'experimental/instrument-dispatch/' + s + '/'
        rs = [r for r in rows if r['path'].startswith(pref)]
        groups[s] = {'count':len(rs),'registered_count':sum(r['registered'] for r in rs),'exact_byte_equal':sum(r['actual_bytes_equal'] for r in rs),'not_equal_paths':[r['path'] for r in rs if not r['actual_bytes_equal']],'mode_changes':[r['path'] for r in rs if r['starting_mode'] != r['frozen_mode']]}
    # These classifications derive only from filenames; content not parsed.
    names = [r for r in rows if r['path'].startswith('experimental/instrument-dispatch/review/') and any(w in r['path'].lower() for w in ('expected','fixture','out_', 'results', 'sample', 'frozen'))]
    expected_paths = {'classification':'Filename-only candidates, not semantic identification; all starting review paths are independently checked regardless of names','candidate_count':len(names),'candidate_records':names,'ar_expected_absent_at_start':all(p not in starting for p in ('experimental/anchor-provenance/fixtures/ar_expected.json','experimental/anchor-provenance/fixtures/ar_expected_corrections.json')),'official_ar_fixture_contents_read':False}
    dump(RUN_RAW / 'opaque_expected_result_candidates.json', expected_paths)
    dump(RUN_RAW / 'preservation_groups.json', groups)
    worktree = []
    for p, e in sorted(target.items()):
        path = REPO / p
        if path.is_symlink():
            content = os.fsencode(os.readlink(path))
        elif path.is_file():
            content = path.read_bytes()
        else:
            content = None
        worktree.append({'path':p,'frozen_git_sha256':digest(objects[e['oid']]),'worktree_sha256':digest(content) if content is not None else None,'actual_bytes_equal':content == objects[e['oid']],'git_mode':e['mode'],'worktree_executable':bool(path.stat().st_mode & stat.S_IXUSR) if path.exists() else None})
    dump(RUN_RAW / 'frozen_worktree_integrity.json', worktree)
    git(REPO,'status','--porcelain=v1','--untracked-files=all')
    del objects
    synthetic = synthetic_cases()
    result = {'run_id':RUN_ID,'began_at':begin,'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'expectations_freeze':frozen_expectation,'history':metadata,'register':register_meta,'groups':groups,'scope':scope,'all_starting_count':len(rows),'all_starting_equal_count':sum(r['actual_bytes_equal'] for r in rows),'all_starting_differing_paths':[r['path'] for r in rows if not r['actual_bytes_equal']],'append_only':[r for r in rows if r['path']==ORDER][0],'working_tree_count':len(worktree),'working_tree_mismatch_paths':[r['path'] for r in worktree if not r['actual_bytes_equal']],'original_expectation_candidate_count':len(names),'synthetic':synthetic,'original_reviewer_checker':{'outcome':'NOT_TESTED','reason':'Phase1 prohibits protected reviewer raw checker source/import/runtime'},'protected_blob_handling':'Raw byte payload never decoded, printed or retained; SHA256/length/Git OIDs/equality only','environment':{'python':sys.version,'executable':sys.executable,'platform':sys.platform,'uname':list(os.uname()),'git_version':git(REPO,'--version').decode().strip(),'available_python_38':shutil.which('python3.8'),'cwd':str(ROOT),'PYTHONDONTWRITEBYTECODE':os.environ['PYTHONDONTWRITEBYTECODE'],'sys_dont_write_bytecode':sys.dont_write_bytecode,'network_controls':'Python socket audit denial and Git command allowlist; no Git network commands/remotes; subject uses only local Git','core_limit':list(resource.getrlimit(resource.RLIMIT_CORE)),'subprocess_timeout_seconds':60,'synthetic_tmpdir':str(ROOT/'scratch'),'dependencies':'Python stdlib and local Git; no installation','limitations':'No OS network namespace isolation; no unavailable Python runtime substituted'}}
    dump(RUN_RAW / 'results.json',result)
    dump(ROOT / ('RUN_POINTER_' + RUN_ID + '.json'),{'run_raw':str(RUN_RAW),'results':str(RUN_RAW/'results.json')})
    print(json.dumps({'run_id':RUN_ID,'raw_directory':str(RUN_RAW),'registered':len(registered),'groups':groups,'candidate_scope_omissions':scope['candidate_unregistered'],'all_starting_count':len(rows),'all_starting_differing_paths':result['all_starting_differing_paths'],'working_tree_mismatch_count':len(result['working_tree_mismatch_paths']),'synthetic_case_names':[r['id'] for r in synthetic]},indent=2))


def manifest_comparator(root, registered):
    return {p: ('MISSING' if not (root/p).is_file() else 'MATCH' if digest((root/p).read_bytes())==h else 'MISMATCH') for p,h in registered.items()}


def full_tree_reference(repo, pin):
    paths = git(repo,'ls-tree','-r','--name-only',pin).decode().splitlines()
    states = {}
    for p in paths:
        old = git(repo,'cat-file','blob',pin+':'+p,opaque=True)
        new = (repo/p).read_bytes() if (repo/p).is_file() else None
        states[p] = 'MATCH' if old==new else 'MISSING' if new is None else 'MISMATCH'
    return states


def synthetic_cases():
    global ACTIVE_CASE
    source = SOURCE/'experimental/anchor-provenance/provenance.py'
    copy = ROOT/'fixtures'/RUN_ID/'provenance_frozen.py'
    copy.parent.mkdir(exist_ok=True)
    copy.write_bytes(source.read_bytes())
    parsed = ast.parse(source.read_text())
    dump(RUN_RAW/'subject_source_integrity.json',{'source_path':str(source),'copy_path':str(copy),'sha256':digest(source.read_bytes()),'copy_equal':copy.read_bytes()==source.read_bytes()})
    spec = importlib.util.spec_from_file_location('manus01_frozen_provenance',copy)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    commands_before = CMD_INDEX
    root = Path(tempfile.mkdtemp(prefix='synthetic-',dir=ROOT/'scratch'))
    ACTIVE_CASE = 'HP-10-synthetic-setup'
    git(root,'init','--quiet')
    a = b'registered original\n'
    b = b'unregistered original\n'
    (root/'a').write_bytes(a)
    (root/'b').write_bytes(b)
    git(root,'add','--','a','b')
    tree_oid = git(root,'write-tree').decode().strip()
    env = os.environ.copy()
    env.update({'GIT_AUTHOR_NAME':'Synthetic MANUS-01','GIT_AUTHOR_EMAIL':'synthetic@example.invalid','GIT_COMMITTER_NAME':'Synthetic MANUS-01','GIT_COMMITTER_EMAIL':'synthetic@example.invalid','GIT_AUTHOR_DATE':'2000-01-01T00:00:00Z','GIT_COMMITTER_DATE':'2000-01-01T00:00:00Z'})
    commit = native(['git','-C',str(root),'commit-tree',tree_oid],input=b'independent synthetic baseline\n',env=env).stdout.decode().strip()
    git(root,'update-ref','refs/heads/synthetic',commit)
    reg = {'a':digest(a)}
    manifest = {'files':reg}
    (root/'MANIFEST.json').write_text(json.dumps(manifest)+'\n')
    dump(ROOT/'fixtures'/RUN_ID/'synthetic_specification.json',{'repo':str(root),'commit':commit,'a_bytes_utf8':a.decode(),'b_bytes_utf8':b.decode(),'manifest':manifest,'mutation_bytes_utf8':'altered\n','original_expected':'manifest-only detects a; independent full-tree detects a and b; incomplete manifest coverage never independently proves complete preservation'})
    trace_records = {}
    cases = []
    states = [('SYN-01-control',a,b,False),('SYN-02-registered-alteration',b'altered\n',b,False),('SYN-03-unregistered-alteration',a,b'altered\n',False),('SYN-04-unregistered-delete',a,None,False),('SYN-05-explicit-full-tree-after-manifest-removal',a,b'altered\n',True)]
    for case_id, av, bv, fallback in states:
        ACTIVE_CASE = case_id
        (root/'a').write_bytes(av)
        if bv is None:
            (root/'b').unlink(missing_ok=True)
        else:
            (root/'b').write_bytes(bv)
        if fallback:
            (root/'MANIFEST.json').unlink()
        comp = manifest_comparator(root,reg)
        reference = full_tree_reference(root,commit)
        calls = collections.Counter()
        lines = collections.Counter()
        arcs = collections.Counter()
        last = {}
        def tracer(frame,event,arg):
            if frame.f_code.co_filename != str(copy):
                return tracer
            if event=='call':
                calls[frame.f_code.co_name]+=1
            elif event=='line':
                line = frame.f_lineno
                lines[line]+=1
                key=id(frame)
                if key in last:
                    arcs[(last[key],line)]+=1
                last[key]=line
            elif event=='return':
                key=id(frame)
                if key in last:
                    arcs[(last.pop(key),-frame.f_code.co_firstlineno)]+=1
            return tracer
        sys.settrace(tracer)
        try:
            subject = module.assess(str(root),str(root),'MANIFEST.json',pin=commit,fallback_tree=fallback)
        finally:
            sys.settrace(None)
        trace_records[case_id]={'function_calls':dict(calls),'executed_lines':dict(lines),'line_arcs':[{'from':fr,'to':to,'count':c} for (fr,to),c in sorted(arcs.items())],'interpretation':'Actual per-frame Python line transitions only; not all semantic branches or same-line outcomes.'}
        record = {'id':case_id,'registered_comparison':comp,'independent_full_tree_reference':reference,'subject_output':subject,'fallback_tree':fallback,'subject_exit_semantics':'Function returns dictionary; no CLI exit measured in this call'}
        if case_id=='SYN-01-control':
            independently_expected={'manifest':{'a':'MATCH'},'full_tree':{'a':'MATCH','b':'MATCH'}}
        elif case_id=='SYN-02-registered-alteration':
            independently_expected={'manifest':{'a':'MISMATCH'},'full_tree':{'a':'MISMATCH','b':'MATCH'}}
        elif case_id=='SYN-04-unregistered-delete':
            independently_expected={'manifest':{'a':'MATCH'},'full_tree':{'a':'MATCH','b':'MISSING'}}
        else:
            independently_expected={'manifest':{'a':'MATCH'},'full_tree':{'a':'MATCH','b':'MISMATCH'}}
        record['independent_expected']=independently_expected
        record['reference_corresponds_to_independent_expected']=comp==independently_expected['manifest'] and reference==independently_expected['full_tree']
        cases.append(record)
    dump(RUN_RAW/'synthetic_results.json',cases)
    dump(RUN_RAW/'subject_trace.json',trace_records)
    functions = [{'id':'MANUS-01-PROV-F-'+n.name,'function':n.name,'source_lines':[n.lineno,n.end_lineno],'calls_by_case':{k:v['function_calls'].get(n.name,0) for k,v in trace_records.items()},'executed':any(v['function_calls'].get(n.name,0)>0 for v in trace_records.values())} for n in parsed.body if isinstance(n,ast.FunctionDef)]
    all_arcs={(x['from'],x['to']) for v in trace_records.values() for x in v['line_arcs']}
    branches=[]
    for n in ast.walk(parsed):
        if not isinstance(n,(ast.If,ast.For,ast.Try,ast.IfExp,ast.BoolOp,ast.comprehension)):
            continue
        if not hasattr(n,'lineno'):
            continue
        bid='MANUS-01-PROV-B-%03d-%s'%(n.lineno,type(n).__name__)
        evidence=[{'case':k,'arcs':[x for x in v['line_arcs'] if x['from']==n.lineno]} for k,v in trace_records.items() if any(x['from']==n.lineno for x in v['line_arcs'])]
        details={'id':bid,'node_type':type(n).__name__,'source_lines':[n.lineno,n.end_lineno],'actual_line_transition_evidence':evidence,'coverage_status':'LINE_TRANSITIONS_ONLY' if evidence else 'NOT_TESTED','limit':'Line transitions do not prove same-line branch/short-circuit semantics.'}
        if isinstance(n,ast.If):
            true_line=n.body[0].lineno
            false_line=n.orelse[0].lineno if n.orelse else None
            details['true_entry_line']=true_line
            details['false_entry_line']=false_line
            details['true_distinct_line_evidenced']=(n.lineno,true_line) in all_arcs if true_line!=n.lineno else None
            details['false_distinct_line_evidenced']=(n.lineno,false_line) in all_arcs if false_line is not None and false_line!=n.lineno else None
            details['false_without_else_or_same_line']='NOT_ASSESSED; see raw transitions and per-case outputs'
        branches.append(details)
    dump(RUN_RAW/'subject_coverage_measured.json',{'source_file':'experimental/anchor-provenance/provenance.py','source_sha256':digest(source.read_bytes()),'functions':functions,'branches':branches,'trace_path':str(RUN_RAW/'subject_trace.json'),'untested_semantics':['alternative/search navigation','malformed manifest','missing external pin','unavailable pinned commit','absent historical path','missing registered copy','different suffix/path_prefix','all CLI behavior','exception/timeout branches','many BoolOp/IfExp short circuits'],'reviewer_checker_coverage':'NOT_TESTED: protected reviewer raw source; no source lines guessed'})
    return cases


if __name__ == '__main__':
    main()
