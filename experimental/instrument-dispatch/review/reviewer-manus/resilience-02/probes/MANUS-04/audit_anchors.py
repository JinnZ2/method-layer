#!/usr/bin/env python3
"""Bounded Phase1 probes. Independent expectations are immutable inputs.
All subject imports use a retained unique copy, not the frozen repository.
"""
import sys
sys.dont_write_bytecode = True
import os
import json
import hashlib
import importlib.util
import datetime
import platform
import resource
import dis
import types
from pathlib import Path
from collections import Counter
from independent_model import DOMAINS, FIXTURES, CONTROLS, cartesian, admissible, reference_rule

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = json.loads((ROOT/'EXPECTATIONS_ORIGINAL.json').read_text())
FREEZE = json.loads((ROOT/'EXPECTATIONS_FREEZE.json').read_text())
assert hashlib.sha256((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest() == FREEZE['sha256']
resource.setrlimit(resource.RLIMIT_CPU,(60,60))
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))

def deny_network(event,args):
    if event.startswith('socket.') or event.startswith('http.') or event.startswith('urllib.'):
        raise RuntimeError('Network disabled for synthetic tests: '+event)
sys.addaudithook(deny_network)
SUBJECT = Path((ROOT/'raw/subject_copy_path.txt').read_text().strip())/'anchors.py'
SOURCE_HASH = hashlib.sha256(SUBJECT.read_bytes()).hexdigest()

context = 'BASELINE'
line_counts = Counter()
call_counts = Counter()
branch_counts = Counter()
previous = {}
catalog = {}

# Same-line lambdas need source-column identity, not qualname/line alone.
key_cache={}
def code_key(code):
    if code in key_cache: return key_cache[code]
    columns=[col for ln,endln,col,endcol in code.co_positions() if ln==code.co_firstlineno and col not in (None,0)]
    key_cache[code]=(code.co_qualname,code.co_firstlineno,min(columns) if columns else 0)
    return key_cache[code]

# Stable IDs reference frozen source file, code qualname, line, column and opcode.
def register(code):
    key=code_key(code)
    ins=list(dis.get_instructions(code))
    branches={}
    current_line=code.co_firstlineno
    for i,x in enumerate(ins):
        if x.starts_line is not None: current_line=x.starts_line
        if x.opname=='FOR_ITER' or ('JUMP' in x.opname and ('IF' in x.opname)):
            branches[x.offset]=dict(id=f'MANUS-04-B:{code.co_qualname}:L{code.co_firstlineno}:C{key[2]}:O{x.offset}',function=code.co_qualname,first_line=code.co_firstlineno,source_column=key[2],source_line=current_line,offset=x.offset,opcode=x.opname,target=x.argval,fallthrough=ins[i+1].offset if i+1<len(ins) else None)
    catalog[key]=dict(function_id=f'MANUS-04-FUNC:{code.co_qualname}:L{code.co_firstlineno}:C{key[2]}',function=code.co_qualname,first_line=code.co_firstlineno,source_column=key[2],line_numbers=sorted({ln for _,_,ln in code.co_lines() if ln}),branches=branches)
    for x in code.co_consts:
        if isinstance(x,types.CodeType): register(x)
register(compile(SUBJECT.read_bytes(),str(SUBJECT),'exec'))

def trace(frame,event,arg):
    if frame.f_code.co_filename != str(SUBJECT): return None
    key=code_key(frame.f_code)
    if event=='call':
        frame.f_trace_opcodes=True
        call_counts[(context,*key)]+=1
        previous.pop(id(frame),None)
    elif event=='line': line_counts[(context,*key,frame.f_lineno)]+=1
    elif event=='opcode':
        prev=previous.get(id(frame))
        if prev is not None:
            b=catalog[key]['branches'].get(prev)
            if b:
                nxt=frame.f_lasti
                edge='taken' if nxt==b['target'] else ('fallthrough' if nxt==b['fallthrough'] else 'other')
                branch_counts[(context,*key,prev,edge,nxt)]+=1
        previous[id(frame)]=frame.f_lasti
    elif event=='return': previous.pop(id(frame),None)
    return trace

sys._getframe().f_trace_opcodes=True  # Python 3.12 requires priming before settrace.
sys.settrace(trace)
spec=importlib.util.spec_from_file_location('manus04_isolated_anchors',SUBJECT)
subject=importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)
ANCHORS={a['id']:a for a in subject.ANCHORS}
EXPECT_ANCHORS={a['id']:a for a in EXPECTED['anchors']}
cases=[]

def add(cid,anchor,expected,actual,detail=None,measurement='VALID'):
    row=dict(id=cid,anchor=anchor,expected=expected,actual=actual,expectation_correspondence=(expected==actual),measurement_validity=measurement,evidence_basis='OBSERVED',context=context,raw_reference='raw/probe_results.json#'+cid,detail=detail)
    cases.append(row)
    print(json.dumps(row,sort_keys=True))

for cid, ref in EXPECT_ANCHORS.items():
    A=ANCHORS[cid]
    all_ws=list(cartesian(DOMAINS[cid]))
    ref_ws=ref['admissible_worlds']
    actual_ws=list(subject.worlds(A['domains'],A['axioms']))
    add(cid+'-WORLD-SET',cid,ref_ws,actual_ws,dict(cartesian_world_count=len(all_ws),admissible_world_count=len(ref_ws),note='Exact complete finite world-set comparison, not branch correctness by line count.'))
    singleton_rows=[]
    for w in all_ws:
        p=lambda z,w=w:z==w
        yes=admissible(cid,w)
        actual_consistent=subject.consistent(A['domains'],A['axioms'],p)
        status,cm=subject.rule(A['domains'],A['axioms'],p,lambda z:False)
        expected_status='UNSOUND' if yes else 'SOUND'
        cm_valid=(cm==w) if yes else (cm is None)
        singleton_rows.append(dict(world=w,expected_admissible=yes,actual_consistent=actual_consistent,expected_rule=expected_status,actual_rule=status,countermodel=cm,correspondence=(actual_consistent==yes and status==expected_status and cm_valid)))
    add(cid+'-SINGLETON-EXHAUSTION',cid,True,all(x['correspondence'] for x in singleton_rows),dict(worlds=singleton_rows,scope='All Cartesian singleton predicates; not all possible functions or domains.'))
    for i, ((name,p,c),sf,ef) in enumerate(zip(FIXTURES[cid],A['fixtures'],ref['fixtures']),1):
        # Evaluate subject fixture predicates on all independently admitted worlds.
        # Also evaluate independent fixture predicates through subject solver.
        sp,sc=sf[1],sf[2]
        rstatus,rmodels=reference_rule(ref_ws,sp,sc)
        obs,cm=subject.rule(A['domains'],A['axioms'],p,c) if c is not None else (('ADMITTED' if subject.consistent(A['domains'],A['axioms'],p) else 'EXCLUDED'),None)
        native_obs,native_cm=subject.rule(A['domains'],A['axioms'],sp,sc) if sc is not None else (('ADMITTED' if subject.consistent(A['domains'],A['axioms'],sp) else 'EXCLUDED'),None)
        truth_table_equivalent=all(bool(p(w))==bool(sp(w)) and (c is None or bool(c(w))==bool(sc(w))) for w in all_ws)
        add(ef['id'],cid,ef['expected'],obs,dict(subject_fixture_name=sf[0],subject_predicates_reference_classification=rstatus,subject_native_actual=native_obs,subject_countermodel=native_cm,independent_countermodel=cm,all_reference_evidence=ef['reference_evidence'],predicate_truth_table_equivalent=truth_table_equivalent,premise_world_count=ef['premise_world_count'],countermodel_valid=(cm is None or (cm in ref_ws and p(cm) and not c(cm)))))
    ctrl_obs=subject.consistent(A['domains'],A['axioms'],CONTROLS[cid])
    add(cid+'-CONTROL',cid,ref['must_accept']['expected'],ctrl_obs,dict(witnesses=ref['must_accept']['witnesses']))
    dom=dict(A['domains'])
    extra=A['invalidation'][1]
    if cid=='CA-03': dom['offset']=(-1,0,1); axs=extra
    else: axs=A['axioms']+extra
    ip,ic=A['invalidation'][2:]
    obs= ('ADMITTED' if subject.consistent(dom,axs,ip) else 'EXCLUDED') if ic is None else subject.rule(dom,axs,ip,ic)[0]
    add(cid+'-SOURCE-INVALIDATION',cid,ref['source_invalidation_expected'],obs,dict(description=A['invalidation'][0],note='Status of actual tested rule; not automatic invalidation of the complete anchor relationship.'))

context='EXTENSION'
for x in EXPECTED['extension_cases']:
    cid=x['anchor']; A=ANCHORS[cid]; dom=dict(A['domains']); axs=list(A['axioms']); details={}
    xid=x['id']
    if xid=='CA01-FALSE-NEGATIVE':
        axs=[axs[0],axs[2]]
        p=lambda w:w['performed'] and w['sensitive'] and w['negative'] and w['present']
        obs='ADMITTED' if subject.consistent(dom,axs,p) else 'EXCLUDED'
    elif xid=='CA01-UNTRUTHFUL-SEPARATE':
        axs=axs[:2]; p=lambda w:w['sep_absence'] and w['present']
        obs='ADMITTED' if subject.consistent(dom,axs,p) else 'EXCLUDED'
    elif xid=='CA02-INJECTIVITY-ONLY':
        axs.append(('injectivity only',lambda w:not w['same_label'] or w['same_origin']))
        obs,cm=subject.rule(dom,axs,lambda w:w['same_label'],lambda w:w['same_origin'])
        details['aliasing_remains_admissible']=subject.consistent(dom,axs,lambda w:not w['same_label'] and w['same_origin'])
        details['source_biconditional_aliasing_admissible']=subject.consistent(dom,A['axioms']+A['invalidation'][1],lambda w:not w['same_label'] and w['same_origin'])
    elif xid=='CA03-BOUNDED-OFFSET':
        dom['offset']=(-1,0,1); axs=A['invalidation'][1]
        obs='ADMITTED' if subject.consistent(dom,axs,lambda w:(w['v'],w['a'])==(3,0)) else 'EXCLUDED'
        details['remaining_constraint']='v-a<=1 for existential compatibility with allowed offsets'
    elif xid=='CA03-DATE-INTERVAL':
        pairs=[{'v':.75,'a':.25},{'v':.25,'a':.75}]
        details=dict(equal_observed_interval=[0,1],latent_exact_pairs=[dict(**w,order_compatible=w['v']<=w['a']) for w in pairs],subject_mapping='NOT_TESTED: subject has exact ticks only')
        obs='UNRESOLVED' if len({w['v']<=w['a'] for w in pairs})>1 else 'DETERMINED'
    elif xid=='CA04-INVALIDATION-ORIGINAL-RULE':
        axs+=A['invalidation'][1]
        obs,cm=subject.rule(dom,axs,lambda w:w['down_failed'],lambda w:not w['up_measured'])
        details=dict(countermodel=cm,failure_premise_admissible=subject.consistent(dom,axs,lambda w:w['down_failed']),opposite_rule_status=subject.rule(dom,axs,lambda w:w['down_failed'],lambda w:w['up_measured'])[0])
    elif xid=='CA04-GENUINE-INVALIDATION':
        axs.append(('failure requires no measurement',lambda w:not w['down_failed'] or not w['up_measured']))
        obs,cm=subject.rule(dom,axs,lambda w:w['down_failed'],lambda w:not w['up_measured'])
        details=dict(countermodel=cm,failure_premise_admissible=subject.consistent(dom,axs,lambda w:w['down_failed']))
    elif xid in ('CA06-AUDITED-APPLICABILITY','CA06-AUDITED-SUFFICIENCY'):
        axs+=A['invalidation'][1]
        key='applicable' if xid.endswith('APPLICABILITY') else 'sufficient'
        obs,cm=subject.rule(dom,axs,lambda w:w['declared'],lambda w:w[key])
        details=dict(countermodel=cm,declared_exists_rule=subject.rule(dom,axs,lambda w:w['declared'],lambda w:w['exists'])[0])
    elif xid=='CA06-NECESSARY-NOT-SUFFICIENT':
        axs=[A['axioms'][0],('application necessary conditions',lambda w:not w['applicable'] or (w['exists'] and w['scope_match'])),('sufficiency necessary conditions',lambda w:not w['sufficient'] or (w['applicable'] and w['criteria_met']))]
        obs,cm=subject.rule(dom,axs,lambda w:w['retrieved'] and w['scope_match'] and w['criteria_met'],lambda w:w['sufficient'])
        details=dict(countermodel=cm,note='Conditional alternative reading of needs; does not settle C-12.')
    else: raise ValueError(xid)
    add(xid,cid,x['expected'],obs,dict(description=x['description'],**details),measurement='CONDITIONAL')

context='BASELINE'
for x in EXPECTED['core_cases'][:3]:
    if x['id']=='CORE-EMPTY-DOMAIN': dom={'x':[]}; axs=[]
    elif x['id']=='CORE-EMPTY-VOCABULARY': dom={}; axs=[]
    else: dom={'x':(False,True)}; axs=[('x',lambda w:w['x']),('not x',lambda w:not w['x'])]
    actual=[subject.rule(dom,axs,lambda w:True,lambda w:False)[0],subject.consistent(dom,axs,lambda w:True)]
    add(x['id'],None,x['expected'],actual,dict(worlds=list(subject.worlds(dom,axs)),description=x['description']))
add('RUN-QUIET',None,0,subject.run(verbose=False),'Nonmutated source, quiet mode; result is fixture agreement only.')

# Changes confined to in-memory objects in the isolated local copy. Restore per case.
context='SYNTHETIC_FAILURE'
for x in EXPECTED['core_cases'][4:7]:
    A=ANCHORS['CA-05']
    old_f,old_c,old_i=A['fixtures'],A['controls'],A['invalidation']
    try:
        if x['id']=='RUN-FIXTURE-FAILURE': A['fixtures']=old_f+[('synthetic impossible implication',lambda w:True,lambda w:False,'SOUND')]
        elif x['id']=='RUN-CONTROL-FAILURE': A['controls']=old_c+[('synthetic impossible control',lambda w:False)]
        else: A['invalidation']=('synthetic unchanged four-state universe',[],lambda w:w['out']!='bad',lambda w:w['out']=='expected')
        actual=subject.run(verbose=True)
        add(x['id'],'CA-05',x['expected'],actual,x['description'])
    finally: A['fixtures'],A['controls'],A['invalidation']=old_f,old_c,old_i
sys.settrace(None)

# Persist complete evidence and static branch catalog including explicitly unobserved edges.
functions=[]
for key,c in catalog.items():
    f=dict(id=c['function_id'],file='experimental/anchor-provenance/anchors.py',function=c['function'],first_line=c['first_line'],source_column=c['source_column'],source_lines=c['line_numbers'])
    f['call_or_generator_resume_counts']={ctx:call_counts[(ctx,*key)] for ctx in ['BASELINE','EXTENSION','SYNTHETIC_FAILURE']}
    f['line_counts']={ctx:{str(ln):line_counts[(ctx,*key,ln)] for ln in c['line_numbers'] if line_counts[(ctx,*key,ln)]} for ctx in ['BASELINE','EXTENSION','SYNTHETIC_FAILURE']}
    f['branches']=[]
    for offset,b in c['branches'].items():
        r=dict(b)
        r['actual_edges']=[dict(context=ctx,edge=edge,next_opcode=nxt,count=n) for (ctx,q,first,col,o,edge,nxt),n in branch_counts.items() if (q,first,col,o)==(*key,offset)]
        r['baseline_untested_edges']=[edge for edge in ['taken','fallthrough'] if not any(t['context']=='BASELINE' and t['edge']==edge for t in r['actual_edges'])]
        f['branches'].append(r)
    f['baseline_unexecuted_lines']=[ln for ln in c['line_numbers'] if not line_counts[('BASELINE',*key,ln)]]
    functions.append(f)
coverage=dict(investigator='MANUS-04',frozen_sha=EXPECTED['frozen_sha'],source_sha256=SOURCE_HASH,measurement='CPython 3.12 opcode tracing of original code in isolated copy; branch taken/fallthrough is literal jump edge, not truthfulness/semantic correctness.',raw_reference='raw/probe_trace.json',functions=functions,limits=['Generator resume counts are not distinct function invocations.','Clearing opcode history at yield/return means cross-yield transitions are not measured.','Bytecode offsets specific to available Python 3.12; persistent identifiers also include frozen SHA and source locations.','Native CLI main true arm measured in separate native runner, not this function trace.','Lambda/probe callbacks created by investigator are not subject code coverage.','No aggregate coverage percentage or aggregate pass designation.'],explicit_untested_regions=['PR50 callers and mapping to actual evidence/classifications','Physical clock and date parsing behavior','Python 3.8 and other unavailable runtimes','All possible malformed arbitrary domain/predicate inputs','Semantic branches for actual external scope and criteria judgments'])
result=dict(investigator='MANUS-04',frozen_sha=EXPECTED['frozen_sha'],started_after_freeze=True,completed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),environment=dict(python=sys.version,executable=sys.executable,platform=platform.platform(),dont_write_bytecode=sys.dont_write_bytecode,PYTHONDONTWRITEBYTECODE=os.environ.get('PYTHONDONTWRITEBYTECODE'),network='Python audit hook denies socket/http/urllib events; no network calls made',cpu_limit_seconds=60,address_space_limit_bytes=1024**3),subject_copy=str(SUBJECT),subject_sha256=SOURCE_HASH,expectations_sha256=FREEZE['sha256'],cases=cases,executed_case_count=len(cases),unexpected_cases=[r['id'] for r in cases if not r['expectation_correspondence']])
(ROOT/'raw/probe_results.json').write_text(json.dumps(result,indent=2)+'\n')
(ROOT/'raw/probe_trace.json').write_text(json.dumps(coverage,indent=2)+'\n')
(ROOT/'COVERAGE_REGISTER.json').write_text(json.dumps(coverage,indent=2)+'\n')
assert hashlib.sha256((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==FREEZE['sha256']
assert hashlib.sha256(SUBJECT.read_bytes()).hexdigest()==SOURCE_HASH
print(json.dumps(dict(executed_case_count=len(cases),unexpected_cases=result['unexpected_cases'],subject_sha256_unchanged=True,expectations_sha256_unchanged=True)))
sys.exit(1 if result['unexpected_cases'] else 0)
