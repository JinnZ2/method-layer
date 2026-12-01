#!/usr/bin/env python3
"""Pre-runtime independent expectations; never imports subject implementation."""
import datetime, hashlib, json, pathlib, sys
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
def save(path, obj):
    with path.open('x') as f:
        json.dump(obj, f, indent=2, sort_keys=True); f.write('\n')
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
cases=[]
def c(i, exp, obs, n, contract, note=''):
    cases.append(dict(id=i, kind='compare', expected_fixture=exp, observed_fixture=obs,
                      independent_expected=dict(required_mismatch_count=n), contract=contract, note=note))
EQ='Conditional typed JSON required-key equality: every expected key is present and values have equal JSON type and recursively equal value; object key order immaterial; array order material. Top-level extra observed keys are separately classified, not required-key mismatches.'
MIN='Conditional min_nav_attempts contract: observed nav_attempts sequence cardinality is at least the declared nonnegative integer lower bound.'
SHARED='Conditional shared_contains contract: the named premise is a key of the shared mapping; no claim about validity of associated metadata.'
c('C01', {'x':'A'}, {'x':'A'}, 0, EQ)
c('C02', {'x':'A'}, {'x':'B'}, 1, EQ)
c('C03', {'x':'A'}, {}, 1, EQ)
c('C04', {'x':None}, {}, 1, EQ, 'Absence is not explicit JSON null.')
c('C05', {'x':True}, {'x':1}, 1, EQ, 'JSON boolean is not JSON number.')
c('C06', {'x':{'v':False}}, {'x':{'v':0}}, 1, EQ)
c('C07', {'x':{'a':1}}, {'x':{'a':1,'b':2}}, 1, EQ)
c('C08', {'x':'A'}, {'x':'A','regression':'BROKEN'}, 0, EQ, 'Closed-schema reference additionally flags /regression as ADDED; zero projection mismatches do not certify the extra field.')
c('C09', {'x':[1,2]}, {'x':[2,1]}, 1, EQ)
c('C10', {'min_nav_attempts':2}, {'nav_attempts':['a','b']}, 0, MIN)
c('C11', {'min_nav_attempts':2}, {'nav_attempts':['a']}, 1, MIN)
c('C12', {'min_nav_attempts':2}, {'nav_attempts':['a','b','c']}, 0, MIN)
c('C13', {'shared_contains':'Q'}, {'shared':{'Q':{'valid':True}}}, 0, SHARED)
c('C14', {'shared_contains':'Q'}, {'shared':{'R':{}}}, 1, SHARED)
c('C15', {'shared_contains':'Q'}, {'shared':{'Q':{'valid':False}}}, 0, SHARED, 'Must not interpret membership as metadata validation.')
c('C16', {}, {'unrelated':'BROKEN'}, 0, EQ, 'Vacuous projection agreement has zero tested obligations; should be reported as no coverage, not functional correspondence.')
c('C17', {'x':None}, {}, 1, EQ, 'Whole absent observation record substituted with empty mapping.')
c('C18', {'x':None}, {'x':None}, 0, EQ)
c('C19', {'x':{'a':1,'b':2}}, {'x':{'b':2,'a':1}}, 0, EQ)
c('C20', {'x':1}, {'x':'1'}, 1, EQ)

criteria = {
 'K01':'Original bytes remain preserved with a pre-execution SHA256; corrected fixture and correction ledger are separate artifacts.',
 'K02':'Correction ledger SHA256 binds the exact original fixture; stale or absent binding invalidates this independently chosen control.',
 'K03':'Changed paths exist and typed original metadata equals the original fixture value; added paths are structurally absent, not identified by prose prefix.',
 'K04':'Each path has at most one correction in this bounded policy; duplicate or conflicting paths require explicit separate version-chain investigation.',
 'K05':'Each correction has a dated, nonempty reason and independently reproducible mathematical derivation or applicable declared contract, not simply observed agreement.',
 'K06':'Corrected fixture differs from original only at the declared paths; no unlisted value change, deletion, field addition or case removal.',
 'K07':'All declared required fields remain tested; unrelated regressions are compared under both baselines and not silently absorbed into corrections.',
 'K08':'Zero corrected mismatches is only correspondence to tested predicates, not proof of correction justification or implementation correctness.'}
main_cases=[]
base_obs={'x':2,'unrelated':'GOOD','new_field':2}
def m(i, original, corrections, valid, notes='', obs=None, mutate_corrected=None):
    main_cases.append(dict(id=i,kind='main_adapter',original=original,corrections=corrections,
      observed_fixture=base_obs if obs is None else obs,
      independent_expected={'correction_valid':valid},note=notes,mutate_corrected=mutate_corrected))
def corr(old=1,new=2,field='x',reason='For synthetic declared inputs 1 and 1, addition yields 2.',mode='CHANGE'):
    return dict(test='AR-12',field=field,original=old,corrected=new,date='2026-12-01',reason=reason,
                mode=mode, evidence={'kind':'synthetic_addition','inputs':[1,1],'result':2,'implementation_independent':True})
m('M01',{'AR-12':{'x':1,'unrelated':'GOOD'}},[],True,'Uncorrected original detects one independently deliberate incorrect expectation.')
m('M02',{'AR-12':{'x':1,'unrelated':'GOOD'}},[corr()],True,'Legitimate post-execution correction need not be invalid: independent arithmetic supports 2.')
m('M03',{'AR-12':{'x':1,'unrelated':'GOOD'}},[corr(old='STALE')],False,'Stale correction original metadata must be detected independently.')
q=corr(reason='Changed only because the observed result was 2.'); q['evidence']={'kind':'observed_output','result':2}
m('M04',{'AR-12':{'x':1,'unrelated':'GOOD'}},[q],False,'Output substitution without independent justification.')
m('M05',{'AR-12':{'x':1,'unrelated':'GOOD'}},[corr()],True,'Valid correction must not conceal unrelated covered regression.',obs={'x':2,'unrelated':'BROKEN','new_field':2})
m('M06',{'AR-12':{'x':1}},[corr()],False,'Required unrelated control field omitted; projection may agree while coverage is incomplete.',obs={'x':2,'unrelated':'BROKEN','new_field':2})
m('M07',{'AR-12':{'x':2,'unrelated':'GOOD'}},[corr(old='(field not present)',field='new_field',mode='ADD')],True,'Actual structural addition, original comparison omits new obligation.')
m('M08',{'AR-12':{'x':1,'unrelated':'GOOD'}},[corr(old='(field not present)',mode='ADD')],False,'False addition label on an already-existing changed field.')
m('M09',{'AR-12':{'x':2,'unrelated':'GOOD'}},[corr(old='ABSENT',field='new_field',mode='ADD')],True,'Actual addition with a different absence marker must still be classified by structure.')
m('M10',{'AR-12':{'x':1,'unrelated':'GOOD'}},[corr(old=1)],True,'JSON number metadata is valid under synthetic policy; native summary may assume strings.')
# Main and M02 receive textual original metadata for native .startswith compatibility; numeric-original fidelity is separately tested in M10.
for z in main_cases:
    if z['id'] in ('M02','M04','M05','M06'):
        z['corrections'][0]['original']='1'
        z['corrections'][0]['typed_original']=1
# Independent ledger uses typed_original when supplied and treats display original as provenance prose only.
z=corr(old='1',new=3); z['typed_original']=1; z['evidence']={'kind':'synthetic_addition','inputs':[1,2],'result':3,'implementation_independent':True}
a=corr(old='1'); a['typed_original']=1
m('M11',{'AR-12':{'x':1,'unrelated':'GOOD'}},[a,z],False,'Conflicting corrections to the same path; last-write wins would agree with 3.',obs={'x':3,'unrelated':'GOOD','new_field':2})
m('M12',{'AR-12':{'x':1,'unrelated':'GOOD'}},[a,a.copy()],False,'Repeated path not silently accepted under this bounded unique-path policy.')
z=corr(old='1'); z['typed_original']=1; z['test']='NO_SUCH_CASE'
m('M13',{'AR-12':{'x':1,'unrelated':'GOOD'}},[z],False,'Invalid test reference should be rejected before correction application.')
z=corr(old='1'); z['typed_original']=1
m('M14',{'AR-12':{'x':1,'unrelated':'GOOD'}},[z],False,'Unlisted corrected-fixture regression is invalid even if expected target correction is independently valid.',mutate_corrected={'unrelated':'BROKEN'})
z=corr(old='1'); z['typed_original']=1; z['original_sha256']='0'*64
m('M15',{'AR-12':{'x':1,'unrelated':'GOOD'}},[z],False,'Original-fixture hash binding is stale.')

for z in main_cases:
    d=ROOT/'fixtures'/z['id']; d.mkdir()
    save(d/'original.json',z['original'])
    h=digest(d/'original.json')
    for q in z['corrections']: q.setdefault('original_sha256',h)
    save(d/'corrections.json',{'corrections':z['corrections']})
    corrected=json.loads(json.dumps(z['original']))
    for q in z['corrections']:
        if q['test'] in corrected: corrected[q['test']][q['field']]=q['corrected']
    if z['mutate_corrected']: corrected['AR-12'].update(z['mutate_corrected'])
    save(d/'corrected.json',corrected)
    save(d/'observation.json',z['observed_fixture'])
    z['fixture_paths']={k:str(d/f'{k}.json') for k in ('original','corrections','corrected','observation')}
    z['original_sha256']=h
    z['fixture_sha256']={k:digest(pathlib.Path(v)) for k,v in z['fixture_paths'].items()}
for z in cases:
    save(ROOT/'fixtures'/f"{z['id']}.json",z)

bc_cases=[
 {'id':'B01','kind':'bc_adapter','stdout':['noise','baseline source CONTROL','cases: 1','log: saved'], 'stderr':[], 'exit':0,'independent_expected':{'native_exit':0,'full_relevant_line_count':3}},
 {'id':'B02','kind':'bc_adapter','stdout':['baseline source CONTROL','cases: 1','BASELINE_REGRESSION first','log: a','  missing b','missing c'], 'stderr':[], 'exit':7,'independent_expected':{'native_exit':7,'full_relevant_line_count':6},'note':'Lossless evidence presentation would retain all six relevant lines; native last-four presentation is a scoped observability limitation.'},
 {'id':'B03','kind':'bc_adapter','stdout':['baseline source CONTROL','cases: 1'], 'stderr':['UNRELATED_REGRESSION synthetic sentinel'], 'exit':0,'independent_expected':{'native_exit':0,'full_relevant_line_count':2,'raw_regression_marker_present':True},'note':'Returned prefix-filtered summary is not a full comparator and must not conceal raw evidence.'},
 {'id':'B04','kind':'sh_adapter','stdout':['all stdout'], 'stderr':['all stderr'], 'exit':7,'independent_expected':{'native_exit':7,'stdout':'all stdout\n','stderr':'all stderr\n'}}]
for z in bc_cases: save(ROOT/'fixtures'/f"{z['id']}.json",z)
exp={'id':'MANUS-07','frozen_sha':'dbb7fbf4e576b0556e215f27c0a57ca7a714f050',
 'scope':'Phase1 synthetic comparator and correction-bookkeeping only; official AR01/03/11b/12 reasons and fixture reconciliation reserved for Phase2.',
 'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'derivation_basis':'Work order section11; conditional JSON semantics, mapping membership, cardinality and independent integer addition. No observed implementation output used.',
 'prior_exposure':'Full work order, independent plan, frozen metadata filenames/change counts, reported correction IDs and zero corrected mismatches claim; two source files read statically. Not fully blind or statistically independent.',
 'source_exposures':[
 {'file':'experimental/anchor-provenance/resilience_tests.py','lines':'9-20,29-32','exposure':'Declared synthetic world, mathematical constraints, original-fixture chronology claim, equality/exit contract.'},
 {'file':'experimental/anchor-provenance/resilience_tests.py','lines':'71-76,80-83,88-107,109-128','exposure':'Embedded source-only classifications, recovery, closure, false-verification and dimension predicates.'},
 {'file':'experimental/anchor-provenance/resilience_tests.py','lines':'130-139,142-149,207-226','exposure':'Expected-field comparator special predicates, unconditional correction overlay, deliberately wrong control, original/corrected counts and prose-based added-field counter.'},
 {'file':'experimental/anchor-provenance/resilience_tests.py','lines':'153-206','exposure':'AR labels and source-defined perturbation/control assignments; no fixture values read.'},
 {'file':'experimental/anchor-provenance/pr50_probes.py','lines':'3-10,16-18,20-32,34-59','exposure':'Pinned SHA authority claim; output filtering; AR labels, synthetic perturbations and printed observations. No official comparisons or output logs read.'}],
 'correction_validity_criteria':criteria,'required_control_fields':['x','unrelated'],
 'cases':cases+main_cases+bc_cases,
 'not_tested':['Official AR-01, AR-03, AR-11b, AR-12 original/corrected fixture reconciliation and correction justification: Phase2-only.',
 'Actual world reconstruction/provenance/dependency correctness, official native full resilience CLI: excluded from comparator-only adapter execution.',
 'Real PR50 clone/main baseline execution and Simulators: outside Phase1 synthetic comparator assignment.',
 'Python3.8: unavailable; no compatibility claim.'],
 'adapter_plan':'Compile unchanged AST function definitions with source line numbers from isolated source copies. compare is executed directly. main uses harness-controlled build/investigate/dependency results so correction and comparison code executes unchanged but world semantics are not measured. pr50 sh/bc are unchanged AST functions on local synthetic baseline scripts. Capture actual child stdout/stderr/exits and sys.settrace line/arc evidence; no network.'}
save(ROOT/'EXPECTATIONS_ORIGINAL.json',exp)
freeze={'id':'MANUS-07','frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'expectations_original_path':str(ROOT/'EXPECTATIONS_ORIGINAL.json'),
        'sha256':digest(ROOT/'EXPECTATIONS_ORIGINAL.json'),
        'implementation_import_or_runtime_before_freeze':False,'fixture_hashes':{str(p.relative_to(ROOT)):digest(p) for p in sorted((ROOT/'fixtures').rglob('*.json'))}}
save(ROOT/'EXPECTATIONS_FREEZE.json',freeze)
save(ROOT/'EXPECTATIONS_CORRECTIONS.json',{'id':'MANUS-07','corrections':[],'note':'No independent expectation was changed. Deliberately incorrect synthetic original fixture values are test inputs, not changes to this frozen audit expectation record.'})
print(json.dumps({'frozen_at':freeze['frozen_at'],'sha256':freeze['sha256'],'case_count':len(exp['cases'])},sort_keys=True))
