#!/usr/bin/env python3
"""Bounded Phase2 reconciliation. Never edits the supplied repository or reviewer records."""
import ast, copy, hashlib, itertools, json, os, pathlib, runpy, shutil, subprocess, sys, tempfile
from datetime import datetime, timezone
ROOT=pathlib.Path('/home/ubuntu/method-layer-resilience-02')
SCR=ROOT/'phase2-scratch'
SRC=ROOT/'repository/experimental/anchor-provenance'
REV=ROOT/'repository/experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01'
SHA='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
def now(): return datetime.now(timezone.utc).isoformat()
def dump(p,x): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def guard(event,args):
    if event.startswith(('socket.','urllib.','http.client.')): raise RuntimeError('PHASE2 network denied: '+event)
sys.dont_write_bytecode=True
sys.addaudithook(guard)
if '--native' in sys.argv:
    code=pathlib.Path(sys.argv[-2]);dest=pathlib.Path(sys.argv[-1]);dest.mkdir(parents=True,exist_ok=True)
    calls={};lines={};observations={}
    def trace(f,event,arg):
        fn=pathlib.Path(f.f_code.co_filename)
        if fn.parent==code:
            rel=fn.name
            if event=='call':
                k=f'{rel}:{f.f_code.co_qualname}:{f.f_code.co_firstlineno}';calls[k]=calls.get(k,0)+1
            if event=='line':
                k=f'{rel}:{f.f_lineno}';lines[k]=lines.get(k,0)+1
            if event=='return' and f.f_code.co_name=='main' and rel=='resilience_tests.py': observations.update(copy.deepcopy(f.f_locals.get('obs',{})))
        return trace
    sys.settrace(trace)
    rc=0
    try:runpy.run_path(str(code/'resilience_tests.py'),run_name='__main__')
    except SystemExit as e:rc=e.code
    finally:
        sys.settrace(None);dump(dest/'observations.json',observations);dump(dest/'line_call_trace.json',{'calls':calls,'lines':lines,'warning':'Line and call execution, not branch proof.'})
    raise SystemExit(rc)
# Independent arithmetic and obligation freeze BEFORE subject import/runtime.
original=json.loads((SRC/'fixtures/ar_expected.json').read_text())
corrections=json.loads((SRC/'fixtures/ar_expected_corrections.json').read_text())
finite=[{'x':x,'y':y,'z':z} for x,y,z in itertools.product(range(3),repeat=3) if x+y==2 and y>=1 and z==x]
expected={'frozen_sha':SHA,'phase':'PHASE2_NONBLIND','created_at':now(),'independent_full_region':finite,
 'cases':{'intact':{'determination':'UNDERDETERMINED','historical_continuity':'ESTABLISHED','closure':'CLOSURE_CONSISTENT'},
          'no_history':{'determination':'UNDERDETERMINED','historical_continuity':'HISTORY_UNAVAILABLE','closure':'NO_HISTORY'},
          'removed':{'historical_continuity':'NOT_ASSESSED_NO_MANIFEST','fallback_historical':'ESTABLISHED'},
          'renamed':{'historical_continuity':'NOT_ASSESSED_NO_MANIFEST','fallback_historical':'ESTABLISHED'}},
 'original_mismatches':['AR-03.determination','AR-12.determination'],
 'structural_additions':['AR-01.historical_continuity','AR-11b.historical_continuity'],
 'corrected_mismatches':0,'unrelated_AR02_regression':'Must remain a mismatch against original AND corrected fixtures',
 'removed_added_obligation':'Must mismatch corrected fixture; original fixture has no obligation',
 'preservation_unavailable_git_control':'Independent actual-byte comparator rejects replacement, even when reviewer checker accepts an empty Git reference; checker exit alone is not a validator verdict',
 'prior_exposure':'All Phase1 results and official reviewer/fixture/source contents were inspected before this Phase2 freeze. No blind or independent chronology claim.'}
exp=SCR/'EXPECTATIONS_ORIGINAL.json'
with exp.open('x') as f:json.dump(expected,f,indent=2,sort_keys=True);f.write('\n')
dump(SCR/'EXPECTATIONS_FREEZE.json',{'at':now(),'sha256':digest(exp),'before_subject_import_and_runtime':True,'phase':'PHASE2_NONBLIND','expectations_path':str(exp)})
dump(SCR/'EXPECTATIONS_CORRECTIONS.json',{'corrections':[]})
run=pathlib.Path(tempfile.mkdtemp(prefix='phase2-run-',dir=SCR));raw=SCR/'raw';raw.mkdir(exist_ok=True)
code=run/'code';code.mkdir()
for p in SRC.glob('*.py'): shutil.copyfile(p,code/p.name)
(code/'fixtures').mkdir()
for n in ['ar_expected.json','ar_expected_corrections.json']:shutil.copyfile(SRC/'fixtures'/n,code/'fixtures'/n)
(run/'tmp').mkdir();(run/'home').mkdir();(run/'guard').mkdir()
(run/'guard/sitecustomize.py').write_text("import sys\ndef guard(e,a):\n if e.startswith(('socket.','urllib.','http.client.')): raise RuntimeError('Phase2 network denied')\nsys.addaudithook(guard)\nsys.dont_write_bytecode=True\n")
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(run/'guard'),TMPDIR=str(run/'tmp'),HOME=str(run/'home'),GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL='/dev/null',GIT_ALLOW_PROTOCOL='file',GIT_TERMINAL_PROMPT='0')
cmd=[sys.executable,'-B',str(pathlib.Path(__file__).resolve()),'--native',str(code),str(raw/'official_native')]
t=now();r=subprocess.run(cmd,cwd=run,env=env,capture_output=True,timeout=120)
(raw/'official_native.stdout').write_bytes(r.stdout);(raw/'official_native.stderr').write_bytes(r.stderr)
dump(raw/'official_native.command.json',{'argv':cmd,'cwd':str(run),'started_at':t,'finished_at':now(),'exit':r.returncode,'network':'Python audit denial plus Git file protocol only; no kernel namespace','environment_overrides':{k:env[k] for k in ['PYTHONDONTWRITEBYTECODE','PYTHONPATH','TMPDIR','HOME','GIT_ALLOW_PROTOCOL','GIT_CONFIG_GLOBAL']}})
# Direct independent Git fixture builder: no use of subject build().
sys.path.insert(0,str(code));import resilience_tests as RT;import provenance as P
results=[];git_events=[]
def git(w,*args):
 c=['git','-C',str(w),*args];a=now();q=subprocess.run(c,capture_output=True,env=env,timeout=30);git_events.append({'command':c,'start':a,'exit':q.returncode,'stdout':q.stdout.decode(errors='replace'),'stderr':q.stderr.decode(errors='replace')});assert q.returncode==0,(c,q.stderr);return q.stdout.decode().strip()
def world():
 w=pathlib.Path(tempfile.mkdtemp(prefix='independent-world-',dir=run));git(w,'init','-q');git(w,'config','user.name','Phase2 fixture');git(w,'config','user.email','phase2@example.invalid')
 for rel,b in {'evidence/e1.txt':b'alpha\n','evidence/e2.txt':b'beta\n','evidence/state.json':b'{"x": 1, "y": 1, "z": 1}'}.items():
  p=w/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 git(w,'add','evidence');git(w,'commit','-q','-m','Independent reference');pin=git(w,'rev-parse','HEAD');m={}
 for p in sorted((w/'evidence').glob('*')):
  rel=p.relative_to(w).as_posix();m[rel]=digest(p);f=w/'anchors'/pin[:7]/'files'/(rel+'.anchor');f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(p.read_bytes())
 dump(w/'anchors'/pin[:7]/'MANIFEST.json',{'anchor_commit':pin,'files':m})
 dump(w/'anchors/anchor_set.json',[{'id':'A1','kind':'sum_eq','vars':['x','y'],'value':2},{'id':'A2','kind':'ge','vars':['y'],'value':1},{'id':'A3','kind':'eq_vars','vars':['z','x']}])
 return w,pin
for case in ['intact','no_history','removed','renamed']:
 w,pin=world()
 if case=='no_history':shutil.rmtree(w/'.git')
 if case=='removed':shutil.rmtree(w/'anchors'/pin[:7])
 if case=='renamed':(w/'anchors'/pin[:7]/'MANIFEST.json').rename(w/'anchors'/pin[:7]/'MANIFEST.old')
 t=now();ob=RT.investigate(str(w),pin)
 checks={k:ob.get(k)==v for k,v in expected['cases'][case].items()}
 if case in ['intact','no_history']:checks['full_region']=sorted(ob['admissible'],key=lambda x:tuple(x.values()))==finite
 results.append({'id':'P2-'+case,'started_at':t,'finished_at':now(),'world':str(w),'pin':pin,'expected':expected['cases'][case],'observed':ob,'checks':checks,'measurement_validity':'VALID','evidence_basis':'OBSERVED'})
obs=json.loads((raw/'official_native/observations.json').read_text());effective=copy.deepcopy(original)
ledger=[]
for c in corrections['corrections']:
 addition=c['field'] not in original[c['test']]
 ledger.append({'test':c['test'],'field':c['field'],'structurally_added':addition,'original_value_verified':addition or original[c['test']][c['field']]==c['original'],'independent_reason':'Exact Cartesian arithmetic' if c['field']=='determination' else 'No located manifest means scope/copies not established; explicit fallback kept separate','historical_prefixed_log_only':c['field']=='historical_continuity'})
 effective[c['test']][c['field']]=c['corrected']
def comparison(exp,ob):
 d={}
 for tid,e in exp.items():
  if tid=='status':continue
  n,ls=RT.compare(tid,e,ob.get(tid,{}));d[tid]={'mismatches':n,'native_lines':ls}
 return {'mismatches':sum(v['mismatches'] for v in d.values()),'per_test':d}
comp={'original':comparison(original,obs),'corrected':comparison(effective,obs),'ledger':ledger,'original_fixture_sha256':digest(SRC/'fixtures/ar_expected.json'),'correction_fixture_sha256':digest(SRC/'fixtures/ar_expected_corrections.json')}
regressed=copy.deepcopy(obs);regressed['AR-02']['historical_continuity']='ESTABLISHED'
comp['unrelated_regression']={'original':comparison(original,regressed),'corrected':comparison(effective,regressed),'changed_only':'AR-02.historical_continuity'}
omitted=copy.deepcopy(obs);omitted['AR-01'].pop('historical_continuity')
comp['added_obligation_omitted']={'original':comparison(original,omitted),'corrected':comparison(effective,omitted)}
# Run untouched reviewer checker on a small synthetic preservation register; unavailable git show
# via actual no-history cwd. Keep original registered hash distinct from replacement bytes.
pp=run/'preservation-control';pp.mkdir();order=pp/'experimental/instrument-dispatch/review/REVIEW_ORDER_2.md';order.parent.mkdir(parents=True)
reference=b'Historical order that must remain an exact prefix.\n';replacement=b'\nNote 2026-12-01 replacement, not an append to the real reference\n';order.write_bytes(replacement)
manifest=pp/'register';manifest.mkdir();(manifest/'PRESERVATION_79e775c.sha256').write_text(hashlib.sha256(reference).hexdigest()+'  '+str(order.relative_to(pp))+'\n')
t=now();cmd=[sys.executable,'-B',str(REV/'raw/preservation_check.py'),str(manifest)];pr=subprocess.run(cmd,cwd=pp,env=env,capture_output=True,timeout=30)
(raw/'preservation-control.stdout').write_bytes(pr.stdout);(raw/'preservation-control.stderr').write_bytes(pr.stderr)
dump(raw/'preservation-control.command.json',{'command':cmd,'cwd':str(pp),'started_at':t,'finished_at':now(),'exit':pr.returncode,'independent_reference_hex':reference.hex(),'replacement_hex':replacement.hex(),'independent_hash_match':False,'independent_prefix_match':replacement.startswith(reference),'interpretation':'Observed synthetic Git-unavailable append-prefix false acceptance. Does not contradict full-history actual-byte preservation established independently.'})
dump(raw/'direct_cases.json',results);dump(raw/'git_events.json',git_events);dump(raw/'comparisons.json',comp)
dump(SCR/'ASSESSMENT.json',{'phase':'PHASE2','frozen_sha':SHA,'native_exit':r.returncode,'case_count':len(results)+1,'direct_cases_reference':'raw/direct_cases.json','comparisons_reference':'raw/comparisons.json','preservation_control_reference':'raw/preservation-control.command.json','original_expectations_sha256_rechecked':digest(exp),'no_source_changes':all(digest(p)==digest(code/p.name) for p in SRC.glob('*.py')),'all_direct_checks':all(all(x['checks'].values()) for x in results),'limitations':['Phase2 nonblind','Pre-fix source not preserved independently; reviewer before-fix logs are attributed records','No real PR50 Simulators runtime','No network calls; audit/protocol guards are not kernel isolation']})
print(json.dumps({'native_exit':r.returncode,'original_mismatches':comp['original']['mismatches'],'corrected_mismatches':comp['corrected']['mismatches'],'regression_corrected':comp['unrelated_regression']['corrected']['mismatches'],'direct_checks':all(all(x['checks'].values()) for x in results),'run_root':str(run),'preservation_checker_stdout':pr.stdout.decode()}))
