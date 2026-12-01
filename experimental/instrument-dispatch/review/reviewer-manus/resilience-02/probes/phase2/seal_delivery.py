#!/usr/bin/env python3
import hashlib,json,pathlib,shutil
from datetime import datetime,timezone
ROOT=pathlib.Path('/home/ubuntu/method-layer-resilience-02');P=ROOT/'package';S=ROOT/'phase2-scratch'
def dump(p,x):p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
for name in ['finalize.final.stdout','finalize.final.stderr','finalize.final.exit','checksums.final.stdout','checksums.final.stderr','checksums.final.exit']:
 shutil.copyfile(S/name,P/'raw/phase2'/name)
shutil.copyfile(pathlib.Path(__file__),P/'probes/phase2/seal_delivery.py')
terminal=pathlib.Path('/home/ubuntu/terminal_full_output/2026-12-01_15-03-10_145746_413.txt')
if terminal.exists():shutil.copyfile(terminal,P/'raw/phase2/delivery_path_attempt.terminal.txt')
addition='The first final-validation attempt also incorrectly treated two deliberately malformed JSON stimuli as invalid package records and compared a captured-in-progress administrative stdout hash. Its original errors/output are preserved in `raw/phase2/package_validation.initial.json` and `finalize.initial.*`; the corrected validator retains malformed stimuli unchanged and checks the completed administrative output. One subsequent administrative copy attempt used a wrong relative scratch path and raised FileNotFoundError before making changes; that terminal record is retained separately. These are packaging-validation/path corrections, not subject/oracle repairs.'
for name in ['REPORT.md','PROVENANCE.md']:
 f=P/name;t=f.read_text()
 if 'The first final-validation attempt also incorrectly' not in t:
  if name=='REPORT.md':t=t.replace('None was relabeled as a subject defect, erased, or counted as successful intended coverage.',addition+' None was relabeled as a subject defect, erased, or counted as successful intended coverage.')
  else:t=t.replace('No implementation, reviewer record or frozen baseline was edited.',addition+'\n\nNo implementation, reviewer record or frozen baseline was edited.')
 f.write_text(t)
c=json.loads((P/'COVERAGE_REGISTER.json').read_text());c['inventory_types']=list(dict.fromkeys(c['inventory_types']));dump(P/'COVERAGE_REGISTER.json',c)
attempts=json.loads((P/'raw/phase2/PACKAGING_ATTEMPTS.json').read_text());attempts['initial_final_validation']={'record':'package_validation.initial.json','output':'finalize.initial.stdout','cause':'Validator false alarms for deliberate malformed fixtures and in-progress administrative stdout hash; original stimuli unchanged'};attempts['delivery_path_attempt']={'record':'delivery_path_attempt.terminal.txt','error':'FileNotFoundError for relative finalize.final.stdout path','classification':'INVALID_INVESTIGATOR_ADMINISTRATIVE_ATTEMPT','originals_changed':False};dump(P/'raw/phase2/PACKAGING_ATTEMPTS.json',attempts)
dump(P/'metadata/DELIVERY.json',{'assembled_at':datetime.now(timezone.utc).isoformat(),'frozen_sha':'dbb7fbf4e576b0556e215f27c0a57ca7a714f050','completed_areas':12,'phase1_job_failures':[],'package_path':str(P),'proposed_repository_destination':'experimental/instrument-dispatch/review/reviewer-manus/resilience-02/','published':False,'committed':False,'merged':False,'status':'HOLD MERGE','validation':'Integrity/format/reference checks only, not aggregate pass','frozen_source_postflight':'Clean frozen HEAD/hashes in raw/phase2/package_validation.json','finding_count':113,'function_and_implicit_region_count':144,'conditional_control_region_count':197,'initial_packaging_errors_preserved':True,'unavailable_or_failed_subject_measurements':'Retained as originally NOT_TESTED/INVALID/CONDITIONAL; packaging does not convert them'})
files=sorted(x for x in P.rglob('*') if x.is_file() and x!=P/'SHA256SUMS')
(P/'SHA256SUMS').write_text(''.join(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+x.relative_to(P).as_posix()+'\n' for x in files))
print(json.dumps({'package':str(P),'files_hashed':len(files),'report':str(P/'REPORT.md')}))
