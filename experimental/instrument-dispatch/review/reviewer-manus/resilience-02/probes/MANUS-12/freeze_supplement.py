#!/usr/bin/env python3
import datetime,hashlib,json,pathlib,sys
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12')
cases=[]
checkpoint={'anchors':139,'check_entry':22,'deps':64,'mutation_check':24,'pr50_probes':40,'provenance':97,'reconstruct':34,'resilience_tests':156}
original=json.loads((B/'EXPECTATIONS_ORIGINAL.json').read_text())
for t,l in checkpoint.items():
    base=next(c['id'] for c in original['cases'] if c['target']==t and c['action']==('api_control' if t=='reconstruct' else 'native_control'))
    cases.append({'id':'M12-S%02d'%(len(cases)+1),'target':t,'action':'mid_interrupt','category':'interrupted_execution','base_case':base,'checkpoint_line':l,'checkpoint_occurrence':2 if t=='reconstruct' else 1,'expected':{'policy':'Real SIGINT after an operational target checkpoint: nonzero or explicit incomplete; no complete result. Previous stdout or internal partial results may not survive; report that distinction.'},'measurement_validity':'CONDITIONAL','expectation_basis':'PROCESS_SIGNAL_SEMANTICS_WITH_INSTRUMENTED_CHECKPOINT'})
for t in ['provenance','mutation_check','pr50_probes','resilience_tests']:
    base=next(c['id'] for c in original['cases'] if c['target']==t and c['action']=='native_control')
    cases.append({'id':'M12-S%02d'%(len(cases)+1),'target':t,'action':'real_stall','category':'subprocess_failures','base_case':base,'expected':{'policy':'Independent external git executable sleeps 30s. External 2s supervisor must terminate incomplete process group; do not call it native timeout handling. Record native requested timeout and child execution.'},'measurement_validity':'CONDITIONAL','expectation_basis':'EXTERNAL_SUPERVISOR_BOUND'})
cases.append({'id':'M12-S13','target':'anchors','action':'partial_callback','category':'partial_results','base_case':'M12-005','expected':{'policy':'Predicate accepts first world then raises on second; no complete SOUND/UNSOUND result may be emitted. Preserve trace showing first and second calls.'},'measurement_validity':'VALID','expectation_basis':'FINITE_ENUMERATION_COMPLETENESS'})
cases.append({'id':'M12-S14','target':'resilience_tests','action':'missing_expected','category':'missing_dependencies','base_case':'M12-088','expected':{'policy':'Missing independent fixture file must not produce completed success.'},'measurement_validity':'VALID','expectation_basis':'DECLARED_EXPECTATION_FILE_DEPENDENCY'})
cases.append({'id':'M12-S15','target':'resilience_tests','action':'missing_constraint_fields','category':'missing_required_fields','base_case':'M12-088','expected':{'policy':'Constraint {} lacks kind/vars/id; reject or propagate input error, never complete admissible result.'},'measurement_validity':'CONDITIONAL','expectation_basis':'DECLARED_CONSTRAINT_SCHEMA'})
cases.append({'id':'M12-S16','target':'provenance','action':'unexpected_subprocess_exception','category':'unexpected_exceptions','base_case':'M12-063','expected':{'policy':'Unexpected RuntimeError from subprocess dependency must not produce historical verification; classify exception propagation separately from normal HISTORY_UNAVAILABLE.'},'measurement_validity':'CONDITIONAL','expectation_basis':'CONDITIONAL_FAILURE_POLICY'})
x={'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'frozen_sha':original['frozen_sha'],'cases':cases,'reason':'Strengthen initially early interrupts and injected timeout coverage; original M12-009 consumed one iterator value but itertools.product eagerly consumes pools, so it did NOT establish partially yielded worlds. Original retained; supplement tests a second-world callback failure.'}
p=B/'EXPECTATIONS_SUPPLEMENTAL.json'
with p.open('x') as f: json.dump(x,f,indent=2); f.write('\n')
with (B/'EXPECTATIONS_SUPPLEMENTAL_FREEZE.json').open('x') as f: json.dump({'frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'expectations_path':str(p),'before_supplement_runtime':True},f,indent=2);f.write('\n')
print('Frozen 16 supplemental cases')
