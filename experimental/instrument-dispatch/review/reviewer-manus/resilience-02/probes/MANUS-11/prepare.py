#!/usr/bin/env python3
"""Static preparation only: no subject imports or runtime probes."""
import sys
sys.dont_write_bytecode = True
import datetime, hashlib, itertools, json, os, pathlib, platform, subprocess
ROOT = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-11')
SRC = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source')
REPO = pathlib.Path('/home/ubuntu/method-layer-resilience-02/repository')
TARGET = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
START = '79e775c7d171fa5bf74a34ca64b1299109537074'
ANCHOR = '9bdf54c6bdf63141eb0d1882ddd0742242f4e6af'
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def digest(b): return hashlib.sha256(b).hexdigest()
def save(p, obj):
    path = ROOT / p
    with path.open('x', encoding='utf-8') as f: json.dump(obj, f, indent=2, sort_keys=True); f.write('\n')
def command(label, args):
    r = subprocess.run(args, capture_output=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), timeout=60)
    (ROOT / ('raw/preparation_'+label+'.stdout')).write_bytes(r.stdout)
    (ROOT / ('raw/preparation_'+label+'.stderr')).write_bytes(r.stderr)
    save('raw/preparation_'+label+'.command.json', {'command':args,'exit':r.returncode,'timestamp':stamp(),'stdout_sha256':digest(r.stdout),'stderr_sha256':digest(r.stderr)})
    if r.returncode: raise RuntimeError(label)
    return r.stdout
source_paths = ['experimental/anchor-provenance/reconstruct.py', 'experimental/anchor-provenance/provenance.py', 'experimental/anchor-provenance/anchors.py', 'experimental/anchor-provenance/anchor_register.json', 'experimental/instrument-dispatch/contracts/register.json', 'experimental/instrument-dispatch/anchors/9bdf54c/MANIFEST.json', 'experimental/instrument-dispatch/envelope.py']
source_hashes = {p:digest((SRC/p).read_bytes()) for p in source_paths}
for name in ('reconstruct.py','provenance.py'):
    dest = ROOT/'fixtures'/name
    with dest.open('xb') as f: f.write((SRC/'experimental/anchor-provenance'/name).read_bytes())
head = command('head', ['git','-C',str(REPO),'rev-parse','HEAD']).decode().strip()
parents = command('parents', ['git','-C',str(REPO),'show','-s','--format=%H %P',TARGET]).decode().strip()
shallow = command('shallow', ['git','-C',str(REPO),'rev-parse','--is-shallow-repository']).decode().strip()
count = command('all_count', ['git','-C',str(REPO),'rev-list','--count','--all']).decode().strip()
changes = command('changes', ['git','-C',str(REPO),'diff','--name-status',START,TARGET]).decode().splitlines()
commits = command('delta_count', ['git','-C',str(REPO),'rev-list','--count',START+'..'+TARGET]).decode().strip()
selected = 'experimental/instrument-dispatch/envelope.py'
start_bytes = command('selected_start_bytes', ['git','-C',str(REPO),'show',START+':'+selected])
target_bytes = command('selected_target_bytes', ['git','-C',str(REPO),'show',TARGET+':'+selected])
archive_bytes = (SRC/'experimental/instrument-dispatch/anchors/9bdf54c/files'/ (selected+'.anchor')).read_bytes()
with (ROOT/'fixtures/selected_history_envelope.py.txt').open('xb') as f: f.write(start_bytes)
with (ROOT/'fixtures/selected_surviving_envelope.py.anchor').open('xb') as f: f.write(archive_bytes)
with (ROOT/'fixtures/selected_changed_envelope.py.txt').open('xb') as f: f.write(archive_bytes + b'\n# independent MANUS-11 synthetic candidate\n')
selected_info = {'path':selected,'starting_commit':START,'target_commit':TARGET,'archive_declared_commit':ANCHOR,'start_sha256':digest(start_bytes),'target_sha256':digest(target_bytes),'archive_sha256':digest(archive_bytes),'start_target_equal':start_bytes==target_bytes,'start_archive_equal':start_bytes==archive_bytes,'functional_correctness':'NOT_ASSESSED','authority_limit':'The archive is subject-provided. Independent hashing verifies bytes, not the authority/applicability of archive content. The starting pin is user-supplied, not independently justified by this investigator.'}
save('fixtures/selected_history_reference.json', selected_info)
# Rules below are our own arithmetic/equality predicates, not imported anchor implementations.
def pred(rule, s):
    op = rule['op']
    if op == 'eq': return s[rule['vars'][0]] == rule['value']
    if op == 'sum': return sum(s[v] for v in rule['vars']) == rule['value']
    if op == 'diff': return s[rule['vars'][0]]-s[rule['vars'][1]] == rule['value']
    if op == 'member': return s[rule['vars'][0]] in rule['value']
    raise ValueError(op)
def rule(name, op, vs, value): return {'name':name,'op':op,'vars':vs,'value':value}
def make(cid, purpose, domains, rules, history, **extra): return dict(id=cid,purpose=purpose,domains=domains,rules=rules,history=history,**extra)
D = {'x':[0,1,2,3], 'y':[0,1,2,3]}
SUM = rule('independent sum x+y=3','sum',['x','y'],3)
DIF = rule('independent difference x-y=1','diff',['x','y'],1)
X2 = rule('independent x=2','eq',['x'],2)
cases = [
 make('HC-01','unique historical agreement',D,[SUM,DIF],{'x':2,'y':1}),
 make('HC-02','underdetermined historical agreement; keep all alternatives',D,[SUM],{'x':2,'y':1}),
 make('HC-03','underdetermined disagreement; keep differences against every admissible state',D,[SUM],{'x':3,'y':3}),
 make('HC-04','unique disagreement',D,[SUM,DIF],{'x':3,'y':1}),
 make('HC-05','inconsistent anchors; history cannot resolve contradictory premises',{'x':[0,1,2]},[rule('x=0','eq',['x'],0),rule('x=1','eq',['x'],1)],{'x':0}),
 make('HC-06','no surviving anchors; finite full region remains four states',{'x':[0,1],'y':[0,1]},[],{'x':0,'y':1}),
 make('HC-07','partial reconstruction; distinguish constrained uniqueness from three full states',{'x':[0,1,2,3],'y':[0,1,2]},[X2],{'x':2,'y':1}),
 make('HC-08','unread variable outside declared domain on return',{'x':[0,1,2,3],'y':[0,1,2]},[X2],{'x':2,'y':9}),
 make('HC-09','missing key is not explicit null',{'x':[None,1]},[rule('x is null','eq',['x'],None)],{}),
 make('HC-10','constrained history outside finite domain',D,[SUM],{'x':2,'y':4}),
 make('HC-11','missing required constrained key',D,[SUM,DIF],{'x':2}),
 make('HC-12','search-domain exclusion; returned state solves arithmetic outside bounds',{'x':[0,1],'y':[0,1]},[SUM],{'x':2,'y':1}),
 make('HC-13','incorrect surviving anchor control; discrepancy does not imply reconstruction error',D,[rule('wrong sum=2','sum',['x','y'],2)],{'x':2,'y':1},investigate_rules=[SUM]),
 make('HC-14','changed historical-return bytes control; retain original and altered histories',D,[SUM,DIF],{'x':2,'y':1},restored_history={'x':3,'y':1}),
 make('HC-15','historical access not restored negative control',D,[SUM],{'x':2,'y':1},withhold_return=True),
 make('HC-16','unresolved variable has empty declared domain',{'x':[2],'y':[]},[X2],{'x':2,'y':0}),
 make('HC-17','real starting-revision file byte correspondence reconstructed from surviving archive candidate',{'content_sha256':[digest(archive_bytes),digest(archive_bytes+b'\n# independent MANUS-11 synthetic candidate\n')]},[rule('hash-equality anchor','eq',['content_sha256'],digest(archive_bytes))],{'content_sha256':digest(start_bytes)},selected_file=True)
]
def expected(c):
    names = sorted(c['domains'])
    full = [dict(zip(names,vals)) for vals in itertools.product(*(c['domains'][n] for n in names)) if all(pred(r,dict(zip(names,vals))) for r in c['rules'])]
    cv = sorted({v for r in c['rules'] for v in r['vars']})
    # Factorized representation is acceptable only if full declared domains survive alongside projections.
    projected = None if not c['rules'] else [dict(zip(cv,vals)) for vals in itertools.product(*(c['domains'][v] for v in cv)) if all(pred(r,dict(zip(cv,vals))) for r in c['rules'])]
    hist = None if c.get('withhold_return') else c.get('restored_history',c['history'])
    complete = hist is not None and all(v in hist for v in names)
    in_domain = complete and all(hist[v] in c['domains'][v] for v in names)
    membership = hist in full if complete else False
    formula_only = None if not complete else all(pred(r,hist) for r in c['rules'])
    diffs = None if hist is None else [{v:{'history':hist.get(v),'history_key_present':v in hist,'reconstruction':s[v]} for v in names if v not in hist or hist[v]!=s[v]} for s in full]
    l1 = [sum(abs(hist[v]-s[v]) for v in names) for s in full] if hist is not None and complete and full and all(isinstance(hist[v],(int,float)) and not isinstance(hist[v],bool) and all(isinstance(s[v],(int,float)) and not isinstance(s[v],bool) for s in full) for v in names) else []
    return {'reasoning':'Cartesian product of declared domains filtered by independent equality/arithmetic rules. Full-state membership requires every declared key and every domain restriction, not merely a constrained projection. Native API may intentionally report weaker projected closure: keep that interpretation CONDITIONAL rather than settle it silently.', 'full_admissible':full,'full_cardinality':len(full),'full_determination':'INCONSISTENT' if not full else ('UNIQUE' if len(full)==1 else 'UNDERDETERMINED'), 'projected_admissible':projected,'constrained_vars':cv,'unresolved_vars':[v for v in names if v not in cv],'restored_history':hist,'history_complete':complete,'history_in_declared_domains':in_domain,'full_history_member':membership,'history_satisfies_formula_ignoring_domain':formula_only,'full_differences':diffs,'minimum_l1_if_numeric':min(l1) if l1 else None,'native_interpretation_limit':'UNCONSTRAINED/null and unresolved-variable projections are not an explicit complete full-state region unless original domains are retained. Missing history should not be interpreted as null without an input-completeness contract.'}
expectations = {'id':'MANUS-11','phase':'PHASE1','frozen_target':TARGET,'created_at':stamp(),'construction':'Independently authored arithmetic rules and stdlib Cartesian-product reference; no subject import/execution before freeze. Source/API vocabulary exposed before this record. No full blindness or statistical independence claimed.','contracts':['WORK_ORDER.md section15 steps1-10 and agreement/disagreement cautions','WORK_ORDER.md section17 evidence distinctions','reconstruct.py lines7-20 finite-domain state and preservation claim, read before freeze','conditional full-state vs projected-state interpretation; no settlement of open C-05/C-08/C-12'], 'anchor_basis':{'sum_difference':'For x+y=3 and x-y=1, adding yields 2x=4 and x=2,y=1. Dropping difference leaves four ordered nonnegative integer pairs in [0,3]^2. Independent arithmetic, not subject-observed outputs.','empty_and_free_domains':'Unconstrained variables still have declared domains; empty factor annihilates Cartesian product. A finite projection cannot by itself prove unrestricted/global uniqueness.','historical_byte_anchor':'Independently hashed allowed archived envelope bytes; equality is cryptographic byte correspondence, conditional on the subject-provided archive and SHA256 collision assumptions, not functional correctness.'},'cases':[{**c,'expected':expected(c)} for c in cases],'history_access_expectations':{'before':'A locally created fixture commit can be read; provenance at caller pin compares selected fixture bytes only.','removed':'Isolated worker receives no .git and no historical state.json; local git cat-file fails and native provenance should report HISTORY_UNAVAILABLE, not establish absence or contradiction. No remote configured.','restored':'Restore same local .git and original history bytes, except explicitly changed-history control HC-14 and no-return HC-15. Preserve pre-return reconstruction bytes and both histories. Provenance matches pin for unaltered restored fixture and contradicts changed restored fixture.'},'limitations':['Prior complete work-order exposure including comparison counts, correction IDs and zero corrected-mismatch claim.','Permitted contracts/register.json contains embedded historical reviewer claims; exposed, not treated as runtime evidence.','Synthetic fixture history establishes known byte reference, not a real PR50 execution history. Real selected-file case checks bytes, not behavior.','Not all instruments or external execution environments are in MANUS-11 scope.']}
save('EXPECTATIONS_ORIGINAL.json', expectations)
original_bytes = (ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()
save('EXPECTATIONS_FREEZE.json', {'id':'MANUS-11','frozen_at':stamp(),'original_path':str(ROOT/'EXPECTATIONS_ORIGINAL.json'),'sha256':digest(original_bytes),'subject_import_or_execution_before_freeze':False,'freeze_rule':'Never overwrite original or freeze; corrections separately justified.'})
save('EXPECTATIONS_CORRECTIONS.json', {'id':'MANUS-11','corrections':[]})
save('fixtures/cases.json', cases)
exposures = [
 {'file':'WORK_ORDER.md','lines':'1-496','exposure':'Complete supplied work order, including sections2/11 reported comparison counts, correction IDs and zero corrected-expectation mismatches.'},
 {'file':'INDEPENDENCE_PLAN.md','lines':'1-26','exposure':'Shared setup/prior exposure and boundaries.'},
 {'file':'FROZEN_TARGET.json','lines':'1-1700 (middle truncation not re-read)','exposure':'Metadata and filenames; comparison counts; no withheld reviewer bytes displayed.'},
 {'file':'experimental/anchor-provenance/reconstruct.py','lines':'7-20, 24-50','exposure':'Declared classifications, expected closure semantics and implementation.'},
 {'file':'experimental/anchor-provenance/provenance.py','lines':'10-29,67-124','exposure':'Classification contract plus embedded correction/prior-review claims at lines21-29, including AR-01; not treated as independent evidence.'},
 {'file':'experimental/anchor-provenance/anchors.py','lines':'10-19,48-126,128-165','exposure':'Embedded fixture expected values, controls and derivation classification; none executed or copied as independent oracle.'},
 {'file':'experimental/anchor-provenance/anchor_register.json','lines':'2-3,35,64,99,131,158,189','exposure':'Embedded reviewer derivation/rc0 claims and footing; source claims only.'},
 {'file':'experimental/instrument-dispatch/contracts/register.json','lines':'1-273; particularly28-38,69-71,101-103,133-135','exposure':'Permitted contract source exposed expected outcomes, observed arm results, reviewer errata and reproduction claims. These are embedded exposure, not independent reviewer reports or audit results.'},
 {'file':'experimental/instrument-dispatch/anchors/9bdf54c/MANIFEST.json','lines':'1-16','exposure':'Archive pin and subject-generated expected hash values. Actual selected hashes independently computed during static acquisition, with authority caveat.'},
 {'file':'experimental/instrument-dispatch/envelope.py','lines':'1-147; particularly6-21','exposure':'Declarations/native-preservation contract and embedded historical reviewer correction statement at lines18-19; not executed.'}
]
save('PROVENANCE.json', {'id':'MANUS-11','phase':'PHASE1','frozen_target':TARGET,'target_resolved_head':head,'parent_metadata':parents,'starting_commit':START,'acquisition_route':'Supplied phase1 source and read-only full frozen local Git; selected allowlisted envelope blobs only. No network; no full-history clone and no reviewer byte interpretation.','git_is_shallow':shallow,'all_commit_count':int(count),'commits_since_start':int(commits),'change_counts':{k:sum(l.startswith(k+'\t') for l in changes) for k in ['A','M','D']},'python':sys.version,'executable':sys.executable,'os':platform.platform(),'capabilities':['stdlib Python','local Git','sys.settrace','subprocess','unique isolated local Git per case'],'missing_dependencies':'No dependencies required for selected subject modules; Python3.8 availability not measured here.','source_hashes':source_hashes,'selected_historical_reference':selected_info,'prior_exposure':exposures,'forbidden_inputs_read':False,'statistical_independence_claimed':False,'network_during_synthetic_tests':'Will deny Python sockets by audit hook and monkeypatch; Git operations local-only with no configured remotes.','write_boundary':str(ROOT),'created_at':stamp()})
print(json.dumps({'freeze':str(ROOT/'EXPECTATIONS_FREEZE.json'),'sha256':digest(original_bytes),'case_count':len(cases),'metadata_change_counts':{'A':sum(l.startswith('A\t') for l in changes),'M':sum(l.startswith('M\t') for l in changes)},'selected_reference':selected_info},indent=2))
