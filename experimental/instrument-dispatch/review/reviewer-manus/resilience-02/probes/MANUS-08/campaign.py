#!/usr/bin/env python3
"""Reproducible MANUS-08 campaign. No subject import; subprocess execution uses execute_case.py."""
import sys
sys.dont_write_bytecode = True
import os, json, pathlib, hashlib, shutil, subprocess, datetime, tempfile
BASE=pathlib.Path(__file__).resolve().parents[1]
SOURCE=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
EXPECT=json.loads((BASE/'EXPECTATIONS_ORIGINAL.json').read_text())
FREEZE=json.loads((BASE/'EXPECTATIONS_FREEZE.json').read_text())
assert hashlib.sha256((BASE/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==FREEZE['sha256']
os.environ['PYTHONDONTWRITEBYTECODE']='1'
FILES=['provenance.py','deps.py','reconstruct.py','resilience_tests.py','mutation_check.py','pr50_probes.py','anchors.py']
original_hashes={f:hashlib.sha256((SOURCE/f).read_bytes()).hexdigest() for f in FILES}
CAMPAIGN=pathlib.Path(tempfile.mkdtemp(prefix='campaign-',dir=BASE/'scratch'))
mutations={
 'M01':('provenance.py',[('return out','out["historical_continuity"] = "ESTABLISHED"; return out')]),
 'M02':('provenance.py', [('m = json.load(open(mpath, encoding="utf-8")); files = m["files"]','m = json.load(open(mpath, encoding="utf-8")); files = m["files"]; pin = m.get("anchor_commit") or m.get("anchor")')]),
 'M03':('provenance.py', [('out["per_file"][rel] = {"local": "FILE_MISSING"}; la = "FILE_MISSING" if la == "AGREE" else la; continue','out["per_file"][rel] = {"local": "AGREE"}; continue'),('rec["history"] = "COPY_MISSING"; hist = "INCOMPLETE" if hist == "ESTABLISHED" else hist; continue','rec["history"] = "MATCH"; continue')]),
 'M04':('deps.py',[('reached, cycle = _reach(g, a)','reached, cycle = _reach(g, a); cycle = None')]),
 'M05':('deps.py',[('"independent_paths": len(groups)','"independent_paths": len(paths)')]),
 'M06':('reconstruct.py',[('    det = "INCONSISTENT"','    adm = adm[:1]\n    det = "INCONSISTENT"')]),
 'M07':('deps.py',[('"unresolved": sorted(unresolved), "footing": foot','"unresolved": [], "footing": "GROUNDED" if foot == "UNRESOLVED" else foot')]),
 'M08':('pr50_probes.py',[('def bc(w):\n','def bc(w):\n    return 0, ["BASELINE_MATCH (execution suppressed)"]\n')]),
 'M09':('resilience_tests.py',[('    total_bad = 0','    expected = {t: {k: (v if k in ("shared_contains", "min_nav_attempts") else obs.get(t, {}).get(k)) for k, v in fs.items()} for t, fs in expected.items() if t != "status"}\n    total_bad = 0')]),
 'M10':('resilience_tests.py',[('    for k, v in exp.items():','    for k, v in exp.items():\n        if k == "unresolved_region": continue')])}
records=[]; changes=[]

def capture(argv,cwd=None,timeout=180):
    r=subprocess.run(argv,cwd=cwd,capture_output=True,text=True,timeout=timeout,env=os.environ.copy())
    return {'argv':[str(v) for v in argv],'cwd':str(cwd or BASE),'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr}

def setup(name,mutation=None,fixture='independent_ar_expected'):
    root=CAMPAIGN/name; root.mkdir()
    for f in FILES: shutil.copyfile(SOURCE/f,root/f)
    (root/'fixtures').mkdir(); (root/'tmp').mkdir()
    shutil.copyfile(BASE/'fixtures'/f'{fixture}.json',root/'fixtures/ar_expected.json')
    # No corrections file: all comparator expectations independently frozen before runtime.
    if mutation:
        file,replacements=mutations[mutation]; p=root/file; before=p.read_text(); after=before
        for old,new in replacements:
            assert old in after,(mutation,old)
            after=after.replace(old,new)
        p.write_text(after)
        changes.append({'id':mutation,'variant':name,'file':file,'source_sha256':hashlib.sha256(before.encode()).hexdigest(),'mutant_sha256':hashlib.sha256(after.encode()).hexdigest(),'replacements':[{'old':o,'new':n} for o,n in replacements],'copy':str(root)})
    # Self-contained synthetic source for pr50's original top-level CLI. Real PIN deliberately unavailable.
    world=root/'pr50-world'; world.mkdir()
    marker=root/'baseline-invocations.jsonl'
    d=world/'experimental/instrument-dispatch'; (d/'anchors/9bdf54c/files/experimental/instrument-dispatch').mkdir(parents=True)
    (d/'dispatcher.py').write_text('# synthetic PR50-shaped dispatcher; no correctness claim\n')
    (d/'anchors/9bdf54c/files/experimental/instrument-dispatch/dispatcher.py.anchor').write_bytes((d/'dispatcher.py').read_bytes())
    stub="import json, pathlib\np=pathlib.Path("+repr(str(marker))+")\nwith p.open('a') as f: f.write(json.dumps({'invoked':True,'cwd':str(pathlib.Path.cwd())})+'\\n')\nprint('BASELINE_MATCH synthetic execution sentinel')\n"
    (d/'baseline_check.py').write_text(stub)
    cmds=[]
    for args in [('init','-q'),('config','user.email','m08@example.invalid'),('config','user.name','MANUS08'),('add','-A'),('commit','-q','-m','synthetic baseline')]:
        cmds.append(capture(['git','-C',str(world),*args]))
        assert cmds[-1]['exit']==0
    pin=capture(['git','-C',str(world),'rev-parse','HEAD']); cmds.append(pin)
    manifest={'anchor_commit':pin['stdout'].strip(),'files':{'experimental/instrument-dispatch/dispatcher.py':hashlib.sha256((d/'dispatcher.py').read_bytes()).hexdigest()}}
    (d/'anchors/9bdf54c/MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
    for args in [('add','-A'),('commit','-q','-m','synthetic archive')]:
        cmds.append(capture(['git','-C',str(world),*args])); assert cmds[-1]['exit']==0
    (BASE/'raw'/f'{name}-setup.json').write_text(json.dumps(cmds,indent=2)+'\n')
    return root,marker

def run(name,root,mode,mutation=None,fixture='independent_ar_expected'):
    raw=BASE/'raw'/f'{name}-{mode}'
    argv=[sys.executable,str(BASE/'probes/execute_case.py'),str(root),mode,str(raw)]
    start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    rec=capture(argv,cwd=BASE)
    (raw.with_suffix('.stdout.txt')).write_text(rec.pop('stdout'))
    (raw.with_suffix('.stderr.txt')).write_text(rec.pop('stderr'))
    rec.update(id=name+'-'+mode,variant=name,mutation=mutation,mode=mode,fixture=fixture,started_at_utc=start,finished_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),stdout=str(raw.with_suffix('.stdout.txt')),stderr=str(raw.with_suffix('.stderr.txt')),commands=str(raw.with_suffix('.commands.json')),trace=str(raw.with_suffix('.trace.json')))
    if mode=='independent':
        result=json.loads(raw.with_suffix('.result.json').read_text()) if raw.with_suffix('.result.json').exists() else None
        rec['independent_mismatch_count']=None if result is None else result['mismatch_count']
        rec['result_path']=str(raw.with_suffix('.result.json')) if result else None
    if mode=='pr50':
        marker=root/'baseline-invocations.jsonl'; rec['baseline_invocations']=len(marker.read_text().splitlines()) if marker.exists() else 0
        rec['invocation_marker']=str(marker)
    (raw.with_suffix('.execution.json')).write_text(json.dumps(rec,indent=2)+'\n')
    records.append(rec)
    print(rec['id'], 'exit',rec['exit'], 'own mismatches',rec.get('independent_mismatch_count'), 'invocations',rec.get('baseline_invocations'),flush=True)

control,marker=setup('CONTROL')
for mode in ('independent','resilience','mutation','pr50'): run('CONTROL',control,mode)
for mid in mutations:
    root,marker=setup(mid,mid)
    for mode in ('independent','resilience','mutation','pr50'): run(mid,root,mode,mid)
# Incorrect expectation controls establish whether a native nonzero is obtainable without source defects.
for label,fixture,mut in [('NEG_EXPECT_CONTROL','wrong_expected',None),('NEG_UNRESOLVED_CONTROL','wrong_unresolved',None),('M09_CHALLENGE','wrong_expected','M09'),('M10_CHALLENGE','wrong_unresolved','M10')]:
    root,marker=setup(label,mut,fixture)
    run(label,root,'resilience',mut,fixture)
final_hashes={f:hashlib.sha256((SOURCE/f).read_bytes()).hexdigest() for f in FILES}
assert final_hashes==original_hashes
out={'campaign_root':str(CAMPAIGN),'started_after_freeze':FREEZE,'source_hashes_before':original_hashes,'source_hashes_after':final_hashes,'source_unchanged':True,'mutations':changes,'executions':records,'limits':{'per_outer_execution_timeout_seconds':180,'native_pr50_subprocess_timeout_seconds':900,'native_provenance_subprocess_timeout_seconds':60,'network':'Python socket denied; subprocess executable and git network-command allowlist enforced','dependencies':'Python stdlib and local Git; no installation'},'note':'All copies and temporary Git worlds retained under unique campaign root. Original native harnesses may delete their ephemeral worlds; subprocess transcripts and inputs remain retained.'}
(BASE/'raw/campaign.json').write_text(json.dumps(out,indent=2)+'\n')
print('Campaign complete:',len(records),'outer executions',flush=True)
