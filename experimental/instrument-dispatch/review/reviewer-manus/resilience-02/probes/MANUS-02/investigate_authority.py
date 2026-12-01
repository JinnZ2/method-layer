#!/usr/bin/env python3
"""MANUS-02 bounded independent provenance exercise. Python stdlib-only.
Reproduction: PYTHONDONTWRITEBYTECODE=1 python3 -B probes/investigate_authority.py
Every run creates unique retained scratch repositories; original expectations
and freeze are immutable. Subject source is only copied, never repaired.
"""
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance/provenance.py')
FROZEN = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
A_BYTES = {'artifact.txt': b'original artifact\n', 'other.txt': b'stable companion\n'}
B_BYTES = dict(A_BYTES, **{'artifact.txt': b'altered artifact\n'})
expectations_bytes = (ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()
freeze = json.loads((ROOT/'EXPECTATIONS_FREEZE.json').read_text())
assert hashlib.sha256(expectations_bytes).hexdigest() == freeze['sha256'], 'original freeze changed'
expectations = json.loads(expectations_bytes)
RUN = pathlib.Path(tempfile.mkdtemp(prefix='authority-',dir=ROOT/'scratch'))
RUN_ID = RUN.name
RAW = ROOT/'raw'/RUN_ID
RAW.mkdir()
FIX = ROOT/'fixtures'/RUN_ID
FIX.mkdir()
SUBJECT = RUN/'provenance.py'
shutil.copyfile(SOURCE, SUBJECT)
source_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
assert source_hash == hashlib.sha256(SUBJECT.read_bytes()).hexdigest()
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0', LC_ALL='C', LANG='C', TZ='UTC', GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', GIT_ALLOW_PROTOCOL='', GIT_TERMINAL_PROMPT='0', GIT_AUTHOR_NAME='MANUS-02 synthetic investigator', GIT_AUTHOR_EMAIL='manus02@example.invalid', GIT_COMMITTER_NAME='MANUS-02 synthetic investigator', GIT_COMMITTER_EMAIL='manus02@example.invalid', GIT_AUTHOR_DATE='2026-01-01T00:00:00+0000', GIT_COMMITTER_DATE='2026-01-01T00:00:00+0000')
git_log = []
def execute(cmd, cwd, timeout=30):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    try:
        p = subprocess.run(cmd, cwd=str(cwd), env=ENV, capture_output=True, timeout=timeout)
        return {'command':cmd,'cwd':str(cwd),'started_at_utc':started,'ended_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':p.returncode,'stdout':p.stdout.decode('utf-8','replace'),'stderr':p.stderr.decode('utf-8','replace'),'timeout':False}
    except subprocess.TimeoutExpired as e:
        return {'command':cmd,'cwd':str(cwd),'started_at_utc':started,'exit_code':None,'stdout':(e.stdout or b'').decode('utf-8','replace'),'stderr':(e.stderr or b'').decode('utf-8','replace'),'timeout':True}
def git(repo,*args, expected=0):
    rec=execute(['git','-C',str(repo),*args],ROOT)
    git_log.append(rec)
    if rec['exit_code'] != expected:
        raise RuntimeError('synthetic Git fixture failure: '+json.dumps(rec))
    return rec['stdout'].strip()
def save(path,obj):
    path.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def populate(directory,bytes_map):
    for rel,data in bytes_map.items():
        p=directory/rel; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(data)
def make_repo(case):
    repo=RUN/case/'repo'; repo.mkdir(parents=True)
    git(repo,'init','--object-format=sha1','--initial-branch=main')
    git(repo,'config','core.hooksPath','/dev/null')
    git(repo,'config','protocol.allow','never')
    populate(repo,A_BYTES)
    git(repo,'add','--','artifact.txt','other.txt'); git(repo,'commit','--no-gpg-sign','-m','independently declared baseline A')
    a=git(repo,'rev-parse','HEAD')
    # This separately owned baseline declaration precedes any alteration.
    reference=FIX/(case+'.external-reference.json')
    save(reference,{'role':'independently fixed synthetic baseline','pin':a,'selected_paths':list(A_BYTES),'bytes':{k:v.decode() for k,v in A_BYTES.items()},'source':'investigator-authored fixture, not manifest','declared_before_alteration':True})
    populate(repo,B_BYTES)
    git(repo,'add','--','artifact.txt'); git(repo,'commit','--no-gpg-sign','-m','alteration B')
    b=git(repo,'rev-parse','HEAD')
    populate(repo,A_BYTES); (repo/'marker.txt').write_bytes(b'different history and scope\n')
    git(repo,'add','--','artifact.txt','marker.txt'); git(repo,'commit','--no-gpg-sign','-m','same selected bytes but different baseline S')
    s=git(repo,'rev-parse','HEAD')
    return repo, {'A':a,'B':b,'S':s}, reference
results=[]
try:
    for case in expectations['cases']:
        cid=case['id']
        repo,pins,reference=make_repo(cid)
        copies=RUN/cid/'copies'; copies.mkdir()
        manifest_bytes=dict(A_BYTES); copy_bytes=dict(A_BYTES); manifest_anchor=pins['A']; pin=pins['A']; exists=True; malformed=False; fallback=False
        if cid in ('A01','A03','A06b','A06c','A08a','A08b','A03-subset'):
            copy_bytes=dict(B_BYTES)
        if cid in ('A02','A03','A06b','A06c','A08a','A08b'):
            manifest_bytes=dict(B_BYTES); manifest_anchor=pins['B']
        if cid=='A04a': pin=pins['B']
        if cid=='A04b': pin=pins['S']
        if cid in ('A05a','A05b','A08b'): pin=None
        if cid=='A05b': manifest_anchor=None
        if cid=='A06a': manifest_anchor=pins['B']
        if cid in ('A06b','A08a'): pin=pins['B']
        if cid=='A03-subset': manifest_bytes={'other.txt':A_BYTES['other.txt']}
        if cid=='SUP-01': del copy_bytes['artifact.txt']
        if cid=='SUP-02': manifest_bytes['ghost.txt']=b'ghost\n'
        if cid in ('SUP-03','SUP-04'): exists=False
        if cid=='SUP-04': fallback=True
        if cid=='SUP-05': malformed=True
        if cid=='A07':
            absent=RUN/cid/'unavailable-repo'; absent.mkdir()
            git(absent,'init','--object-format=sha1','--initial-branch=main')
            git(absent,'config','protocol.allow','never')
            repo=absent
        populate(copies,copy_bytes)
        manifest={'files':{k:hashlib.sha256(v).hexdigest() for k,v in manifest_bytes.items()}}
        if manifest_anchor: manifest['anchor']=manifest_anchor
        if exists:
            (repo/'MANIFEST.json').write_text('{ not valid json\n' if malformed else json.dumps(manifest,indent=2)+'\n')
        if cid=='A08a':
            # Deliberate laundering of provenance: only editable in-tree origin.
            pin=json.loads((repo/'MANIFEST.json').read_text())['anchor']
        authority_notes={'independent_baseline':pins['A'],'offered_pin':pin,'manifest_anchor':manifest_anchor,'pin_origins':'in-tree manifest only' if cid=='A08a' else 'investigator-owned outside-tree record','competing_external_pins':[pins['A'],pins['B']] if cid in ('A06b','A06c') else []}
        save(FIX/(cid+'.fixture.json'),{'case':case,'repo':str(repo),'copies':str(copies),'pins':pins,'external_reference':str(reference),'manifest':manifest if exists and not malformed else None,'copy_bytes':{k:v.decode() for k,v in copy_bytes.items()},'authority':authority_notes})
        api_args={'repo':str(repo),'files_root':str(copies),'manifest_primary':'MANIFEST.json','pin':pin,'fallback_tree':fallback}
        cli_args=['--repo',str(repo),'--files-root',str(copies),'--manifest','MANIFEST.json']
        if cid=='A06b': cli_args += ['--pin',pins['A'],'--pin',pins['B']]
        elif cid=='A06c': cli_args += ['--pin',pins['B'],'--pin',pins['A']]
        elif pin: cli_args += ['--pin',pin]
        if fallback: cli_args += ['--fallback-tree']
        case_results=[]
        for mode in ('api','cli'):
            # API accepts exactly one selected pin. Conflict is meaningfully
            # exercised by the unmodified native CLI, not this reduced API call.
            request_path=FIX/(cid+'.'+mode+'.request.json')
            trace_path=RAW/(cid+'.'+mode+'.trace.json')
            request={'source':str(SUBJECT),'mode':mode,'api_args':api_args,'cli_args':cli_args,'trace_path':str(trace_path)}
            save(request_path,request)
            cmd=[sys.executable,'-B',str(ROOT/'probes/run_subject.py'),str(request_path)]
            rec=execute(cmd,ROOT,timeout=60)
            (RAW/(cid+'.'+mode+'.stdout')).write_text(rec.pop('stdout'))
            (RAW/(cid+'.'+mode+'.stderr')).write_text(rec.pop('stderr'))
            rec['stdout_path']=str(RAW/(cid+'.'+mode+'.stdout')); rec['stderr_path']=str(RAW/(cid+'.'+mode+'.stderr')); rec['trace_path']=str(trace_path)
            save(RAW/(cid+'.'+mode+'.command.json'),rec)
            try:
                output=json.loads(pathlib.Path(rec['stdout_path']).read_text())
                mismatch={k:{'independent_expected':v,'actual':output.get(k)} for k,v in case['expected'].items() if output.get(k)!=v}
            except (ValueError,OSError):
                output=None; mismatch={'parse_or_runtime':'no usable result'}
            case_results.append({'mode':mode,'execution':rec,'observed':output,'label_mismatches':mismatch,'conflict_api_reduced_to_single_pin':cid in ('A06b','A06c') and mode=='api'})
        # Independently fixed bytes, not subject/Git observations, decide actual
        # correspondence to each symbolic reference and full collection scope.
        reference_bytes={'A':A_BYTES,'B':B_BYTES,'S':A_BYTES}
        correspondence={name:{rel:('MATCH' if copy_bytes.get(rel)==data else 'COPY_MISSING' if rel not in copy_bytes else 'MISMATCH') for rel,data in wanted.items()} for name,wanted in reference_bytes.items()}
        results.append({'case_id':cid,'section6':case['section6'],'expected_record':case,'fixture_path':str(FIX/(cid+'.fixture.json')),'independent_byte_correspondence':correspondence,'executions':case_results})
        print(cid+': '+', '.join(x['mode']+' '+str(x['execution']['exit_code'])+' '+str((x['observed'] or {}).get('historical_continuity')) for x in case_results),flush=True)
finally:
    save(RAW/'fixture_git_commands.json',git_log)
    save(RAW/'harness_environment.json',{'python':sys.version,'executable':sys.executable,'platform':sys.platform,'environment_overrides':{k:ENV[k] for k in ('PYTHONDONTWRITEBYTECODE','PYTHONHASHSEED','LC_ALL','LANG','TZ','GIT_CONFIG_NOSYSTEM','GIT_CONFIG_GLOBAL','GIT_CONFIG_SYSTEM','GIT_ALLOW_PROTOCOL','GIT_TERMINAL_PROMPT','GIT_AUTHOR_DATE','GIT_COMMITTER_DATE')},'network':'No network requested. Git has no remotes; protocols disabled; subject subprocess/socket audit denies network and non-object Git commands. Fixture setup uses only local init/config/add/commit/rev-parse.','subject_source_sha256':source_hash,'run_root':str(RUN),'freeze_sha256_rechecked':freeze['sha256'],'retained_scratch':True,'runtime_limits':'per subject CPU 15s, address space 512MiB, file size 32MiB, wall 60s; setup command wall30s'})
    save(RAW/'results.json',{'id':'MANUS-02','frozen_sha':FROZEN,'run_id':RUN_ID,'case_count':len(results),'results':results})
    (ROOT/'raw'/'LATEST_RUN.txt').write_text(str(RAW)+'\n')
    print('Preserved run: '+str(RAW),flush=True)
