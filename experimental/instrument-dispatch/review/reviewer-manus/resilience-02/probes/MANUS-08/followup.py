#!/usr/bin/env python3
import sys
sys.dont_write_bytecode=True
import pathlib,json,subprocess,os,datetime,shutil,hashlib
B=pathlib.Path(__file__).resolve().parents[1]
C=json.loads((B/'raw/campaign.json').read_text())
root=pathlib.Path(C['campaign_root'])
records=[]
def execute(label,copy,mode,mutation=None):
    raw=B/'raw'/label
    cmd=[sys.executable,str(B/'probes/execute_case.py'),str(copy),mode,str(raw)]
    env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1'
    start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    r=subprocess.run(cmd,capture_output=True,text=True,cwd=B,env=env,timeout=180)
    raw.with_suffix('.stdout.txt').write_text(r.stdout);raw.with_suffix('.stderr.txt').write_text(r.stderr)
    d={'id':label,'variant':copy.name,'mutation':mutation,'mode':mode,'argv':cmd,'cwd':str(B),'started_at_utc':start,'finished_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit':r.returncode,'stdout':str(raw.with_suffix('.stdout.txt')),'stderr':str(raw.with_suffix('.stderr.txt')),'commands':str(raw.with_suffix('.commands.json')),'trace':str(raw.with_suffix('.trace.json')),'independent_fixture_builder':'probes/independent_world.py'}
    if mode=='independent':
        result=json.loads(raw.with_suffix('.result.json').read_text());d['result_path']=str(raw.with_suffix('.result.json'));d['independent_mismatch_count']=result['mismatch_count']
    raw.with_suffix('.execution.json').write_text(json.dumps(d,indent=2)+'\n')
    records.append(d);print(label,r.returncode,d.get('independent_mismatch_count'),flush=True)
for variant in ['CONTROL']+[f'M{i:02}' for i in range(1,11)]:
    execute('INDEPENDENT_WORLD-'+variant,root/variant,'independent',None if variant=='CONTROL' else variant)
# M09 primary campaign preserved the independent original snapshot and therefore printed orig_bad=1.
# More complete mutation overwrites BOTH effective and in-memory original expected dictionaries.
# External EXPECTATIONS_ORIGINAL.json and negative fixture bytes are never changed.
copy=root/'M09_BOTH_CHALLENGE';copy.mkdir()
for p in (root/'M09_CHALLENGE').glob('*.py'):shutil.copyfile(p,copy/p.name)
shutil.copytree(root/'M09_CHALLENGE/fixtures',copy/'fixtures');(copy/'tmp').mkdir()
p=copy/'resilience_tests.py';before=p.read_text()
old='    total_bad = 0';new='    original = json.loads(json.dumps(expected))\n    total_bad = 0'
assert old in before;p.write_text(before.replace(old,new))
change={'id':'M09_BOTH','defect_class':'replace_expected_with_observed','file':'resilience_tests.py','copy':str(copy),'further_replacement':{'old':old,'new':new},'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'expectation_basis':'Frozen M09 mismatch contract also applies to replacement of both in-memory snapshots. This is an additional mutation variant, not an expectation correction.'}
execute('M09_BOTH_CHALLENGE-resilience',copy,'resilience','M09_BOTH')
(B/'raw/followup.json').write_text(json.dumps({'executions':records,'additional_mutation':change,'probe_revision':'execute_case.py v3 independent Git fixture builder; v1/v2 and original campaign retained'},indent=2)+'\n')
