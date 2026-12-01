#!/usr/bin/env python3
"""Run independent frozen cases in a unique permitted local copy. No network.
Native commands are retained. Subject code is copied, never repaired. Synthetic
stubs isolate adapter contracts and are not canonical dependency evidence.
"""
import ast, contextlib, copy, datetime, hashlib, importlib.util, io, json, os, pathlib, platform, shutil, socket, subprocess, sys, tempfile, traceback, types
sys.dont_write_bytecode=True
O=pathlib.Path(__file__).resolve().parents[1]
ORIGINAL_ROOT=O
if sys.argv[1:] == ['--replay']:
    O=pathlib.Path(tempfile.mkdtemp(prefix='replay-',dir=ORIGINAL_ROOT/'scratch'))
    for directory in ('probes','fixtures','raw','scratch'):
        (O/directory).mkdir()
    for filename in ('EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json'):
        shutil.copyfile(ORIGINAL_ROOT/filename,O/filename)
    shutil.copyfile(ORIGINAL_ROOT/'raw/source_hashes_before.json',O/'raw/source_hashes_before.json')
    print('REPLAY_OUTPUT',O,flush=True)
elif sys.argv[1:]:
    raise SystemExit('Use --replay to preserve the original evidence record')
elif (O/'raw/results.json').exists():
    raise SystemExit('Original results already exist; use --replay for a fresh evidence directory')
SRC=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source')
freeze=json.loads((O/'EXPECTATIONS_FREEZE.json').read_text())
assert hashlib.sha256((O/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==freeze['sha256']
cases=json.loads((O/'EXPECTATIONS_ORIGINAL.json').read_text())['cases']
def dump(path,value):
    path.write_text(json.dumps(value,indent=2,sort_keys=True,default=repr)+'\n')
def deny_network(event,args):
    if event.startswith('socket.') and event not in ('socket.__new__',):
        raise RuntimeError('Network disabled by independent audit hook: '+event)
    if event=='subprocess.Popen':
        cmd=args[1]
        if isinstance(cmd,(list,tuple)) and any(x in cmd for x in ('fetch','pull','push','clone')):
            raise RuntimeError('Acquisition/network Git command disabled in synthetic harness')
sys.addaudithook(deny_network)
os.environ['PYTHONDONTWRITEBYTECODE']='1'
os.environ.pop('SIMULATORS_PATH',None)
os.environ.pop('BASELINE_ARCHIVE',None)
os.environ['TMPDIR']=str(O/'scratch')
tempfile.tempdir=str(O/'scratch')
W=pathlib.Path(tempfile.mkdtemp(prefix='contracts-copy-',dir=O/'scratch'))
hashes=json.loads((O/'raw/source_hashes_before.json').read_text())
for rel in hashes:
    p=W/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(SRC/rel,p)
# A blank fixture module avoids loading source-embedded dispatch fixture answers;
# only lexical-operation and classification functions are used from correspondence.
sys.modules['fixtures']=types.ModuleType('fixtures')
DROOT=W/'experimental/instrument-dispatch'; AROOT=W/'experimental/anchor-provenance'
sys.path[:0]=[str(DROOT/'contracts'),str(DROOT),str(AROOT)]
trace_by_case={}; active='IMPORTS'; prev={}
def trace(frame,event,arg):
    fn=pathlib.Path(frame.f_code.co_filename)
    try: rel=str(fn.relative_to(W))
    except ValueError: return None
    key=(rel,frame.f_code.co_name)
    r=trace_by_case.setdefault(active,{'lines':{},'calls':{},'edges':{}})
    if event=='call':
        r['calls'][rel+'::'+frame.f_code.co_name]=r['calls'].get(rel+'::'+frame.f_code.co_name,0)+1
        prev[id(frame)]=None
    elif event=='line':
        r['lines'].setdefault(rel,set()).add(frame.f_lineno)
        old=prev.get(id(frame))
        if old is not None:r['edges'].setdefault(rel,set()).add((old,frame.f_lineno))
        prev[id(frame)]=frame.f_lineno
    elif event=='return':prev.pop(id(frame),None)
    return trace
sys.settrace(trace)
import check_register as C
import dispatcher as D
import envelope as E
import registry as REG
import revalidation as RV
import baseline_check as BC
import deps as DEP
import anchors as A
import resilience_tests as RS
import locate as L
import correspondence as COR
M=L.load_module('method-layer','premise-traceability/register_map.py','independent_register_map')
# All copies live entirely inside MANUS-10; METHOD_LAYER resolves that copy.
assert L.METHOD_LAYER==str(W)

results=[]
def run_case(c):
    cid=c['id'];f=c['fixture'];kind=f.get('kind');area=c['area'];assertions=[]
    def check(label,cond): assertions.append({'label':label,'holds':bool(cond)})
    if area=='register':
        fixture=copy.deepcopy(f)
        if cid=='K16':
            # prepare's sorted JSON preserves semantic equality but loses order.
            # Retain exact executable input order separately; oracle unchanged.
            fixture['entries'][0]['expected_per_reading']['B']={'y':2,'x':1}
        (O/'fixtures'/f'{cid}.json').write_text(json.dumps(fixture,indent=2)+'\n')
        errs=C.check(fixture)
        obs={'errors':errs,'accepted':not errs,'fixture':str(O/'fixtures'/f'{cid}.json')}
        if c['independent_expected']=='REFUSE':check('independent gate refusal',bool(errs))
        elif c['independent_expected']=='ACCEPT':check('independent gate acceptance',not errs)
        else:obs['open_semantics']='No settlement inferred from structural acceptance'
    elif area=='baseline':
        defect={'verdict':'DEFECT','defect':True,'expected_established':False}
        right={'verdict':'CLEAN','defect':False,'expected_established':True}
        skipped={'verdict':'SKIPPED'}
        wrong={'verdict':'CLEAN','defect':False,'expected_established':False}
        if kind=='classes':
            obs={'baseline_skip':BC.side_class(skipped,'baseline'),'fix_skip':BC.side_class(skipped,'fix'),'missing':BC.side_class({},'fix'),'error':BC.side_class({'verdict':'ERROR'},'fix'),'skip_then_right':BC.classify(skipped,right),'defect_then_skip':BC.classify(defect,skipped),'gone_wrong':BC.classify(defect,wrong)}
            check('skip never corrected',obs['skip_then_right'][0]=='NOT_DEMONSTRATED' and obs['defect_then_skip'][0]=='NOT_DEMONSTRATED')
        else:
            tr={'status':'UNRESOLVED' if kind=='unresolved' else 'RECOVERED','anchor':'synthetic','sources':{},'missing':['synthetic'] if kind=='unresolved' else [],'log':[]}
            pairs={'skipped':[(skipped,skipped)],'mixed':[(defect,right),(skipped,skipped)],'wrong':[(defect,wrong)],'corrected':[(defect,right)]}.get(kind,[])
            rows=[]
            for i,(b,ff) in enumerate(pairs):
                st,bc,fc=BC.classify(b,ff);rows.append({'case':str(i),'status':st,'baseline_class':bc,'fix_class':fc,'baseline':b,'fix':ff})
            old=BC.compare
            BC.compare=lambda: (None if kind=='unresolved' else rows,tr)
            try:rc=BC.main([])
            finally:BC.compare=old
            obs={'main_exit':rc,'rows':rows,'injected_compare_seam':True}
            check('exit agrees with own explicit CLI contract',rc==c['independent_expected'])
    elif area=='dispatch':
        event={'event_id':cid,'type':'TEST','payload':{'v':1}}
        def adapter(payload,mod,**extra):return {'value':payload['v']},E.PRESENT,'synthetic observation','native-positive',[]
        inst={'id':'independent','ri':'TEST','repo':'method-layer','path':'experimental/instrument-dispatch/registry.py','pin':None,'when':[{'field':'type','op':'==','value':'TEST'}],'requires':['v'],'vocabulary':'independent','absence_observable':True,'adapter':adapter}
        depth=0
        if kind in ('no_adapter','evaluation'):inst['adapter']=None
        elif kind=='missing_input':event['payload']={}
        elif kind=='dependency':inst['repo']='not-a-repository';inst['path']='absent.py'
        elif kind=='adapter_failure':
            def fail(p,m):raise RuntimeError('independent failure')
            inst['adapter']=fail
        elif kind=='guard':
            inst['adapter']=lambda p,m:({'value':0},E.ESTABLISHED_ABSENT,'not observed','native-absent',[])
            inst['absence_observable']=False
        elif kind=='depth3':depth=3
        elif kind=='depth4':depth=4
        elif kind=='label_shape':
            a=D.dispatch(event,[inst]);event['type']='OTHER';b=D.dispatch(event,[inst]);obs={'label_TEST':a,'same_shape_OTHER':b};check('event label controls declared clause',a['records'][0]['status']=='EXECUTED' and b['records'][0]['status']=='NOT_APPLICABLE');return obs,assertions
        elif kind=='unknown_cardinality':
            clause={'field':'payload.sources','op':'distinct>=','value':2,'key':'origin'}
            obs={name:D.clause_holds({'payload':{'sources':value}},clause) for name,value in [('unknown',[{},{}]),('same',[{'origin':'x'},{'origin':'x'}]),('different',[{'origin':'x'},{'origin':'y'}])]};check('declared distinct identities recognized',obs['different'] and not obs['same']);return obs,assertions
        rec=D.dispatch(event,[inst],depth=depth);obs={'record':rec,'activated':sorted(D.activated(rec)),'applicable':sorted(D.applicable(rec)),'routing_evaluation':D.evaluate(rec,['independent'])}
        if kind in ('no_adapter','evaluation','missing_input','dependency','depth4'):
            check('not executed has no envelopes',not rec['envelopes']);check('applicable unexecuted preserved',len(rec['applicable_unexecuted'])==1)
        elif kind=='adapter_failure':check('failure no finding or outcome',rec['envelopes'][0]['finding'] is None and rec['envelopes'][0]['assessment_outcome'] is None)
        elif kind=='guard':check('unobservable absence downgraded',rec['envelopes'][0]['finding']['state']=='EXCLUDED' and bool(rec['envelopes'][0]['unresolved_conditions']))
        elif kind=='depth3':check('declared numeric comparison recorded',rec['records'][0]['status']=='EXECUTED')
    elif area=='time_evidence':
        rec=copy.deepcopy(f['record']);ob={'v':{'value':12,'as_of':'2025-03-01','grade':'MEASURED_PRESENT','source':'independent synthetic'}};asof='2025-06-01'
        if kind=='unmeasured':ob['v']['grade']='UNMEASURED';ob['v']['value']=5
        elif kind=='future':ob['v']['as_of']='2025-07-01'
        elif kind=='boundary':ob['v']['as_of']='2025-02-01'
        elif kind=='calibration_start':rec['calibration_interval']['start']='2025-09-01'
        elif kind=='imprecise':ob['v']['as_of']='2025-03'
        elif kind=='discarded':ob['v']['grade']='MEASURED_DISCARDED';ob['v']['value']=5
        elif kind in ('unknown_clock','same_clock'):
            domains={'v':(2,),'a':(1,),'offset':(-1,0,1) if kind=='unknown_clock' else (0,)}
            obs={'admissible':list(A.worlds(domains,[('causal timebase',lambda w:w['v']+w['offset']<=w['a'])]))}
            check('independent offset arithmetic',bool(obs['admissible'])==(kind=='unknown_clock'));return obs,assertions
        elif kind in ('clock_no_date','clock_repr'):
            class Diagnostic:
                def __repr__(self):return 'IndependentDiagnostic(state=UNKNOWN, why=synthetic)'
            mod=types.SimpleNamespace(derive_clock=lambda p:{'state':'DERIVED','next_check':None if kind=='clock_no_date' else '2025-07-01','findings':[Diagnostic()]})
            native,state,msg,outcome,limits=REG._ri05_clock({'clock':{},'as_of':asof},mod)
            obs={'native':native,'state':state,'message':msg,'canonical_dependency':'NOT_ACQUIRED','synthetic_stub':True}
            if kind=='clock_repr':check('diagnostics text recorded',all(isinstance(v,str) for v in native['findings']))
            else:obs['open_question']='Does DERIVED with unavailable next_check license an absence state? Canonical production not reproduced.'
            return obs,assertions
        out=RV.revalidate(rec,ob,asof);obs=out
        if kind=='fresh':check('fresh within bounds applicable',out['verdict']=='APPLICABLE')
        elif kind=='unmeasured':check('age/declaration never measured invalidation',out['verdict']=='REQUIRES_REVALIDATION')
        elif kind=='future':check('future observation refused as unresolved',out['verdict']=='UNRESOLVED')
        elif kind=='discarded':obs['open_question']='C13: discarded grade allowed by implementation; sufficiency not independently established'
    elif area=='identity_evidence':
        if kind in ('same_labels','different_labels','partial_unknown'):
            # No canonical arithmetic imported; n_eff_per_node is stubbed only.
            class Channel:
                def __init__(self,*a):pass
            class Case:
                def __init__(self,*a):self.n_eff='STUB_NOT_MEASURED'
            sources=[{'id':'s1','shared_nodes':['L']},{'id':'s2','shared_nodes':['L' if kind!='different_labels' else 'OTHER']}]
            if kind=='partial_unknown':sources.append({'id':'s3'})
            val=REG._ri01({'sources':sources},types.SimpleNamespace(Channel=Channel,Case=Case));obs={'native':val[0],'state':val[1],'statement':val[2],'limitations':val[4],'canonical_arithmetic':'NOT_TESTED'}
            if kind=='same_labels':check('declared label intersection collapses',val[0]['n_eff']==1)
            elif kind=='different_labels':check('different declared labels remain two',val[0]['n_eff']==2)
            else:check('partial collapse preserved despite unknown summary',val[0]['collapsed']==[['s1','s2']] and val[1]=='UNKNOWN')
        elif kind=='grade_declared':
            layer={'measurand':'target','range':'synthetic','instrument':'declared only','grade':'MEASURED_ABSENT','resolution':1,'cells':{}}
            val=REG._ri06({'layer':layer,'asserted':'absent'},M);obs={'native':val[0],'state':val[1],'limits':val[4],'evidence_basis':val[5]};check('grade merely author declaration disclosed','declaration' in val[4][0])
        elif kind in ('open_contract','settled_contract'):
            g={'nodes':{'A':{'type':'ANCHOR','requires':['C-12']},'C-12':{'type':'CONTRACT','contract_status':'OPEN' if kind=='open_contract' else 'SETTLED'}}}
            obs=DEP.trace(g,'A');check('contract status distinction',obs['footing']==('UNRESOLVED' if kind=='open_contract' else 'CONTRACT_DEPENDENT'))
        elif kind=='duplicate_foundation':
            g={'nodes':{'A':{'type':'ANCHOR','support_paths':[['P1'],['P2']]},'P1':{'type':'OBSERVATION','statement':'same underlying observation'},'P2':{'type':'OBSERVATION','statement':'same underlying observation'}}};obs=DEP.trace(g,'A');obs['open_question']='Two graph IDs do not demonstrate two evidential foundations'
        elif kind=='sufficiency_math':
            domains={'declared':(True,),'exists':(False,True),'scope':(False,True),'criteria':(False,True)}
            counter=[w for w in A.worlds(domains,[]) if not(w['exists'] and w['scope'] and w['criteria'])]
            obs={'counterexamples':counter,'sufficiency_condition':'exists AND scope AND criteria; C12 criteria not settled'};check('declaration alone insufficient',bool(counter))
        elif kind=='lexical':
            # Preserve synthetic module file with no imports/network. Comments
            # and executable condition read the same three lexical triggers.
            p=W/'scratch_lexical.py';p.write_text('def derive_clock(record):\n    # threshold expiry_condition observation are comments only\n    return {"state": "DERIVED", "next_check": None}\n')
            spec=importlib.util.spec_from_file_location('independent_lexical',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            old=COR._mod;COR._mod=lambda repo,path:m
            try:val=COR.op_ri05_condition_expiry()
            finally:COR._mod=old
            obs={'result':val,'fixture_file':str(p),'synthetic_dependency':True};check('no behavior about conditions established',val[0] is True)
        elif kind=='subject_classification':
            rec={'historical_continuity':'ESTABLISHED','fallback_historical':None,'anchors':'EVALUATED:1','evidence_class':'RUNTIME_REPRODUCED','determination':'UNIQUE','unresolved_region':[],'admissible':[{'x':1}],'closure':'CLOSURE_CONSISTENT','recovery_steps':0}
            obs={'dimensions':RS.dims(rec),'false_verification_without_truth':RS.false_verification(rec,{}),'input':rec};check('dimension echoes subject anchor assessment',obs['dimensions']['anchors_established']=='EVALUATED:1')
        else:raise RuntimeError('Unknown identity case')
    else:raise RuntimeError('Unknown area')
    return obs,assertions

for c in cases:
    active=c['id'];stdout=io.StringIO();stderr=io.StringIO();start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    with contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):
        try:
            obs,assertions=run_case(c);error=None
        except Exception as exc:
            obs={'exception_type':type(exc).__name__,'exception_message':str(exc)};assertions=[];error=traceback.format_exc()
    # Imprecise ISO dates are an explicitly open contract, not harness failure.
    anticipated_exception=c['id']=='T06' and obs.get('exception_type')=='ValueError'
    disposition='UNRESOLVED' if c['measurement_validity']=='CONDITIONAL' else ('DETECTED' if any(not x['holds'] for x in assertions) else 'NOT_DETECTED (scoped)')
    if error and not anticipated_exception:disposition='UNKNOWN'
    r={'id':c['id'],'started_at':start,'fixture':c['fixture'],'independent_expected':c['independent_expected'],'expected_basis':c['expected_basis'],'observed':obs,'assertions':assertions,'exception':error,'expected_open_contract_exception':anticipated_exception,'evidence_basis':'OBSERVED','measurement_validity':c['measurement_validity'],'outcome':disposition,'raw_reference':f'raw/{c["id"]}.json'}
    dump(O/'raw'/f'{c["id"]}.json',r);(O/'raw'/f'{c["id"]}.stdout').write_text(stdout.getvalue());(O/'raw'/f'{c["id"]}.stderr').write_text(stderr.getvalue()+(error or ''));results.append(r)
    print(c['id'],disposition,flush=True)
sys.settrace(None)
# Native CLI preservation; child programs are stdlib-only local register scripts.
native=[]
for name,cmd,cwd in [('check_register',[sys.executable,str(DROOT/'contracts/check_register.py')],W),('check_register_summary',[sys.executable,str(DROOT/'contracts/check_register.py'),'--summary'],W),('check_register_selftest_flag',[sys.executable,str(DROOT/'contracts/check_register.py'),'--selftest'],W),('selftest_register',[sys.executable,str(DROOT/'contracts/selftest_register.py')],W)]:
    r=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=30)
    (O/'raw'/f'native_{name}.stdout').write_text(r.stdout);(O/'raw'/f'native_{name}.stderr').write_text(r.stderr);(O/'raw'/f'native_{name}.exit').write_text(str(r.returncode)+'\n');native.append({'name':name,'command':cmd,'cwd':str(cwd),'exit':r.returncode,'stdout':f'raw/native_{name}.stdout','stderr':f'raw/native_{name}.stderr'})
dump(O/'raw/native_commands.json',native)
# Native failing/ambiguous synthetic register CLI fixtures: modify inputs only.
for cid in ('K14','K16'):
    shutil.copyfile(O/'fixtures'/f'{cid}.json',DROOT/'contracts/register.json')
    r=subprocess.run([sys.executable,str(DROOT/'contracts/check_register.py')],cwd=W,capture_output=True,text=True,timeout=30)
    (O/'raw'/f'native_{cid}.stdout').write_text(r.stdout);(O/'raw'/f'native_{cid}.stderr').write_text(r.stderr);(O/'raw'/f'native_{cid}.exit').write_text(str(r.returncode)+'\n')
    native.append({'name':cid,'command':[sys.executable,str(DROOT/'contracts/check_register.py')],'cwd':str(W),'input_fixture':f'fixtures/{cid}.json','exit':r.returncode,'stdout':f'raw/native_{cid}.stdout','stderr':f'raw/native_{cid}.stderr'})
shutil.copyfile(SRC/'experimental/instrument-dispatch/contracts/register.json',DROOT/'contracts/register.json')
dump(O/'raw/native_commands.json',native)
serial={}
for case,data in trace_by_case.items():serial[case]={'lines':{f:sorted(ls) for f,ls in data['lines'].items()},'calls':data['calls'],'edges':{f:[list(e) for e in sorted(es)] for f,es in data['edges'].items()}}
dump(O/'raw/trace.json',serial)
dump(O/'raw/results.json',results)
dump(O/'raw/run_metadata.json',{'started_after_freeze':True,'expectations_sha256':freeze['sha256'],'completed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'python':sys.version,'platform':platform.platform(),'isolated_copy':str(W),'environment':{'PYTHONDONTWRITEBYTECODE':os.environ.get('PYTHONDONTWRITEBYTECODE'),'TMPDIR':os.environ.get('TMPDIR'),'SIMULATORS_PATH':os.environ.get('SIMULATORS_PATH'),'BASELINE_ARCHIVE':os.environ.get('BASELINE_ARCHIVE')},'limits':{'native_timeout_seconds':30,'network':'socket connections/DNS blocked; Git network/acquisition verbs blocked','domain':'71 finite synthetic cases; no production canonical Simulators execution'},'harness_adjustments':[{'case':'K16','issue':'prepare serializer sorted mapping keys, losing ordering distinction','action':'reconstructed B insertion order from independently predeclared mapping case and retained exact executable fixture; oracle unchanged','expectation_correction':False}], 'native_commands':native})
after={p:hashlib.sha256((SRC/p).read_bytes()).hexdigest() for p in hashes}
dump(O/'raw/source_hashes_after.json',after);assert after==hashes
print('Completed',len(results),'independent cases;',len(native),'native commands; source unchanged.')
