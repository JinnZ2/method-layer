#!/usr/bin/env python3
"""Independent fixture/oracle construction; no subject imports. Run once only."""
import copy, datetime, hashlib, json, pathlib, sys
sys.dont_write_bytecode = True
O = pathlib.Path(__file__).resolve().parents[1]
if (O/'EXPECTATIONS_ORIGINAL.json').exists() or (O/'EXPECTATIONS_FREEZE.json').exists():
    raise SystemExit('Original/freeze exists; never overwrite')
def save(p, value):
    (O/p).write_text(json.dumps(value, indent=2, sort_keys=True)+'\n')
base = dict(id='INDEPENDENT', reviewer_ids='none', question='synthetic question', obligation_quote=None, obligation_source=None, readings=[], discriminating_fixture=None, expected_per_reading=None, status='OPEN', chosen_reading=None, basis_for_choice=None, expiry_condition=None, notes=[])
settled = dict(base, status='SETTLED', readings=[{'id':'A','text':'reading A'},{'id':'B','text':'reading B'}], discriminating_fixture='independent local fixture', expected_per_reading={'A':'negative','B':'positive'}, obligation_quote='conditional synthetic obligation', obligation_source='independent fixture', chosen_reading='A', basis_for_choice='independent mathematical consequence', expiry_condition='reopen if premise changes')
cases=[]
def case(cid, area, fixture, oracle, basis, validity='VALID'):
    cases.append(dict(id=cid, area=area, fixture=fixture, independent_expected=oracle, expected_basis=basis, measurement_validity=validity))
S='check_register.py docstring lines 7-15, register.json rule line 5; this is structural correspondence, not proof of settlement'
case('K01','register',{'entries':[base]},'ACCEPT',S)
for field in base:
    e=copy.deepcopy(base); del e[field]
    case('K02-'+field,'register',{'entries':[e]},'REFUSE',S)
case('K03','register',{'entries':[base,base]},'REFUSE','A register identifies entries by persistent unique IDs; explicit checker duplicate rule')
case('K04','register',{'entries':[dict(base,status='INVALID')]},'REFUSE',S)
case('K05','register',{'entries':[settled]},'ACCEPT',S)
case('K06','register',{'entries':[dict(settled,status='BRANCHED',chosen_reading=None,basis_for_choice=None,obligation_quote=None,obligation_source=None,expiry_condition=None)]},'ACCEPT',S)
for cid, changes in [('K07',{'readings':[{'id':'A','text':'a'}],'expected_per_reading':{'A':'negative'}}),('K08',{'discriminating_fixture':None}),('K09',{'expected_per_reading':{'A':'negative'}}),('K10',{'expected_per_reading':{'A':'negative','B':'negative'}}),('K12',{'chosen_reading':'C'}),('K13',{'basis_for_choice':'reviewer majority'})]:
    case(cid,'register',{'entries':[dict(settled,**changes)]},'REFUSE',S)
for field in ['obligation_quote','obligation_source','chosen_reading','basis_for_choice','expiry_condition']:
    case('K11-'+field,'register',{'entries':[dict(settled,**{field:None})]},'REFUSE',S)
case('K14','register',{'entries':[dict(settled,expected_per_reading={'A':None,'B':'positive'})]},'REFUSE','BRANCHED/SETTLED require an expected outcome for each reading; null is explicitly void, not an outcome')
case('K15','register',{'entries':[dict(settled,expected_per_reading={'A':'','B':'positive'})]},'CONDITIONAL','An empty string may be an intentional output or an omitted expectation; preserve open distinction','CONDITIONAL')
case('K16','register',{'entries':[dict(settled,expected_per_reading={'A':{'x':1,'y':2},'B':{'y':2,'x':1}})]},'REFUSE','JSON objects are unordered mappings: reordering identical keys and values does not discriminate outcomes')
case('K17','register',{'entries':[dict(settled,basis_for_choice='all reviewers voted for A')]},'CONDITIONAL','Never by reviewer majority is semantic, but structural gate explicitly searches the word majority; no inference of closure','CONDITIONAL')
case('K18','register',{'entries':[settled]},'CONDITIONAL','No chronological witness is in the schema; acceptance cannot establish expectations preceded execution','CONDITIONAL')
for cid,kind,expected in [('B01','unresolved',3),('B02','skipped',1),('B03','mixed',1),('B04','wrong',1),('B05','corrected',0)]:
    case(cid,'baseline',{'kind':kind},expected,'baseline_check.py lines 28-29: exit 0 every case CORRECTED; exit 1 some case not demonstrated; 3 unresolved. C02 remains OPEN: do not impose this on other CLIs')
case('B06','baseline',{'kind':'classes'},'SKIP_NEVER_CORRECTED','baseline_check.py lines 17-21, 60-71; non-execution not correction')
for cid,kind in [('D01','no_adapter'),('D02','missing_input'),('D03','dependency'),('D04','adapter_failure'),('D05','guard'),('D06','depth3'),('D07','depth4'),('D08','evaluation'),('D09','label_shape'),('D10','unknown_cardinality')]:
    case(cid,'dispatch',{'kind':kind},'DECLARED_OR_CONDITIONAL','dispatcher.py lines 11-28, 36-38, 214-238; C02/C03/C09/C10/C11/C16 remain OPEN. No finding or outcome should be manufactured when not run. Depth meaning and routing vs activation are recorded, not settled','CONDITIONAL' if cid in ('D06','D07','D08','D09','D10') else 'VALID')
rec = dict(assumption_id='T',category='environmental_conditions',original_formulation='independent threshold assumption',calibration_interval={'start':'2025-01-01','end':'2025-12-31'},last_verified={'date':'2025-02-01','conditions':{}},evidence=[],dependents=['calc'],expiry_conditions=[{'variable':'v','op':'<','threshold':10,'basis':'synthetic mathematics'}])
for cid,kind in [('T01','fresh'),('T02','unmeasured'),('T03','future'),('T04','boundary'),('T05','calibration_start'),('T06','imprecise'),('T07','discarded'),('T08','unknown_clock'),('T09','same_clock'),('T10','clock_no_date'),('T11','clock_repr')]:
    case(cid,'time_evidence',{'kind':kind,'record':rec},'DECLARED_OR_CONDITIONAL','revalidation.py lines 12-14, 32-44; conditional truthful source/grade and shared ISO date timebase. Unknown-offset math: recorded v=2,a=1 permits actual v<=a with offset=-1 but not offset=0. C07/C08/C12/C13/C15 not settled','CONDITIONAL' if cid in ('T04','T05','T06','T07','T08','T10','T11') else 'VALID')
for cid,kind in [('I01','same_labels'),('I02','different_labels'),('I03','partial_unknown'),('I04','grade_declared'),('I05','open_contract'),('I06','settled_contract'),('I07','duplicate_foundation'),('I08','sufficiency_math'),('I09','lexical'),('I10','subject_classification')]:
    case(cid,'identity_evidence',{'kind':kind},'DECLARED_OR_CONDITIONAL','C05/C06/C12/C14/C16 stay OPEN; identity labels cannot alone establish origin, and declarations cannot establish evidence existence/sufficiency. Adapter and classifier observations are scoped to synthetic stubs/local code, not missing canonical Simulators','CONDITIONAL')
expect={'investigator':'MANUS-10','frozen_sha':'dbb7fbf4e576b0556e215f27c0a57ca7a714f050','phase':1,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'oracle_policy':'Declared contracts/mathematics, or conditional alternatives; no observed-output-derived oracle. Detailed semantic assertions in harness must implement these descriptions, not settle OPEN entries.','prior_exposure':['Complete work order including comparison counts, AR correction identifiers, zero corrected-mismatch claim','Permitted implementation source, contract status/readings/expected fields and embedded historical choices','No withheld reports, logs, official ar_expected fixtures/corrections, or other Phase1 outputs read'],'cases':cases,'limitations':['Source-exposed expectations compromise blindness; procedural separation is not statistical independence','Canonical Simulators repository not acquired; stub interfaces are conditional','Python 3.8 not available; current Python only']}
save('EXPECTATIONS_ORIGINAL.json',expect)
sha=hashlib.sha256((O/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()
save('EXPECTATIONS_FREEZE.json',{'investigator':'MANUS-10','frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'expectations_file':str(O/'EXPECTATIONS_ORIGINAL.json'),'sha256':sha,'subject_import_or_runtime_before_freeze':False,'method':'stdlib static fixture construction; original exclusively created with existence guard'})
save('fixtures/independent_cases.json',cases)
save('EXPECTATIONS_CORRECTIONS.json',{'corrections':[]})
print('FROZEN',sha,'cases',len(cases))
