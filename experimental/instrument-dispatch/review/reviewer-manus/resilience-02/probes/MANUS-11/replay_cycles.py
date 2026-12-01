#!/usr/bin/env python3
"""Complete bounded historical-return cycles. Only writes MANUS-11. Stdlib, offline."""
import sys
sys.dont_write_bytecode = True
import datetime, difflib, hashlib, json, os, pathlib, shutil, subprocess, uuid
ROOT = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-11')
RUN = ROOT/'scratch'/('run_'+uuid.uuid4().hex)
RUN.mkdir()
RAW = ROOT/'raw'/('replay_'+uuid.uuid4().hex)
RAW.mkdir()
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL='/dev/null', GIT_TERMINAL_PROMPT='0', GIT_CEILING_DIRECTORIES=str(ROOT), GIT_AUTHOR_NAME='MANUS-11 isolated fixture', GIT_AUTHOR_EMAIL='fixture@example.invalid', GIT_COMMITTER_NAME='MANUS-11 isolated fixture', GIT_COMMITTER_EMAIL='fixture@example.invalid', GIT_AUTHOR_DATE='2000-01-01T00:00:00+00:00', GIT_COMMITTER_DATE='2000-01-01T00:00:00+00:00')
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
def jb(o): return (json.dumps(o,indent=2,sort_keys=True)+'\n').encode()
def save(path,obj):
    with pathlib.Path(path).open('xb') as f: f.write(jb(obj))
def raw_command(label,cmd,cwd,allowed=(0,),stdin=None):
    before = now()
    try:
        r = subprocess.run(cmd,cwd=str(cwd),env=ENV,capture_output=True,timeout=30,input=stdin)
        out,err,rc = r.stdout,r.stderr,r.returncode
    except subprocess.TimeoutExpired as e:
        out,err,rc = e.stdout or b'',e.stderr or b'',124
    (RAW/(label+'.stdout')).write_bytes(out)
    (RAW/(label+'.stderr')).write_bytes(err)
    save(RAW/(label+'.command.json'),{'command':cmd,'cwd':str(cwd),'exit':rc,'started_at':before,'ended_at':now(),'stdin_sha256':sha(stdin) if stdin is not None else None,'stdout_path':str(RAW/(label+'.stdout')),'stderr_path':str(RAW/(label+'.stderr')),'stdout_sha256':sha(out),'stderr_sha256':sha(err),'environment':{k:ENV[k] for k in ['PYTHONDONTWRITEBYTECODE','GIT_CONFIG_NOSYSTEM','GIT_CONFIG_GLOBAL','GIT_TERMINAL_PROMPT','GIT_CEILING_DIRECTORIES']},'timeout_seconds':30})
    if rc not in allowed: raise RuntimeError(label+' exit '+str(rc))
    return rc,out,err
def worker(cid,mode,active,pin,label):
    key = cid+'_'+label
    rc,out,err = raw_command(key,[sys.executable,'-B',str(ROOT/'probes/worker.py'),mode,str(active),pin,label],active)
    tr = active/(label+'.trace.json')
    shutil.copyfile(tr,RAW/(key+'.trace.json'))
    return json.loads(out)
def git(cid,label,active,*args,allowed=(0,),stdin=None):
    return raw_command(cid+'_git_'+label,['git','-C',str(active),*args],active,allowed,stdin)
freeze = json.loads((ROOT/'EXPECTATIONS_FREEZE.json').read_text())
if sha((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()) != freeze['sha256']: raise RuntimeError('expectation hash mismatch')
expectations = json.loads((ROOT/'EXPECTATIONS_ORIGINAL.json').read_text())
cases = json.loads((ROOT/'fixtures/cases.json').read_text())
results=[]
for case in cases:
    cid=case['id']; base=RUN/cid; active=base/'active'; vault=base/'withheld'; active.mkdir(parents=True); vault.mkdir()
    (active/'modules').mkdir()
    for mod in ['reconstruct.py','provenance.py']: shutil.copyfile(ROOT/'fixtures'/mod,active/'modules'/mod)
    # Reconstruction process receives rules/domains, not historical record or expected results.
    spec={k:v for k,v in case.items() if k not in ['history','restored_history']}
    save(active/'spec.json',spec)
    history=case['history']; historical_bytes=jb(history)
    (active/'state.json').write_bytes(historical_bytes)
    save(active/'MANIFEST.json',{'files':{'state.json':sha(historical_bytes)}})
    git(cid,'init',active,'init','--quiet')
    # Local synthetic fixture commit objects only; no frozen/reviewer repository write and no publication.
    _,blob,_=git(cid,'hash_object',active,'hash-object','-w','--stdin',stdin=historical_bytes)
    blob=blob.decode().strip()
    _,tree,_=git(cid,'mktree',active,'mktree',stdin=('100644 blob '+blob+'\tstate.json\n').encode())
    tree=tree.decode().strip()
    _,pin,_=git(cid,'commit_tree',active,'commit-tree',tree,'-m','MANUS-11 isolated known historical fixture')
    pin=pin.decode().strip()
    _,initial_git_bytes,_=git(cid,'initial_show',active,'show',pin+':state.json')
    save(RAW/(cid+'_initial_conditions.json'),{'timestamp':now(),'active':str(active),'vault':str(vault),'pin':pin,'blob':blob,'tree':tree,'initial_history_sha256':sha(historical_bytes),'git_reference_equals_initial_file':initial_git_bytes==historical_bytes,'rules':case['rules'],'domains':case['domains'],'no_remotes':True,'input_history':history,'reference_type':'locally generated synthetic fixture state; HC-17 state records actual user-supplied starting-revision file digest','source_copies_sha256':{m:sha((active/'modules'/m).read_bytes()) for m in ['reconstruct.py','provenance.py']}})
    initial=worker(cid,'provenance',active,pin,'before_provenance')
    (vault/'original_state.json').write_bytes(historical_bytes)
    # Selected historical access genuinely removed from worker's active directory.
    shutil.move(str(active/'.git'),str(vault/'.git'))
    (active/'state.json').unlink()
    _,_,_=git(cid,'loss_cat_file',active,'cat-file','-e',pin+'^{commit}',allowed=(128,1))
    removed=worker(cid,'provenance',active,pin,'loss_provenance')
    rec=worker(cid,'reconstruct',active,pin,'pre_return_reconstruct')
    prebytes=jb(rec); (active/'pre_return_reconstruction.json').write_bytes(prebytes)
    # Save complete independently bounded region, including all free-variable domains, before return.
    exp=next(c['expected'] for c in expectations['cases'] if c['id']==cid)
    full_before={'domains':case['domains'],'full_admissible':exp['full_admissible'],'factorization_note':'Reference region derived before subject execution; preserved independently of subject projection.','native_reconstruction':rec,'unresolved_domain_factors':{v:case['domains'][v] for v in rec['unresolved_region']},'frozen_original_expectations_sha256':freeze['sha256']}
    save(RAW/(cid+'_complete_region_pre_return.json'),full_before)
    (RAW/(cid+'_reconstruction_pre_return.json')).write_bytes(prebytes)
    snapshot_sha=sha(prebytes)
    save(RAW/(cid+'_pre_return_preservation.json'),{'preserved_at':now(),'historical_access_restored':False,'reconstruction_sha256':snapshot_sha,'complete_region_sha256':sha((RAW/(cid+'_complete_region_pre_return.json')).read_bytes()),'git_absent':not(active/'.git').exists(),'history_file_absent':not(active/'state.json').exists(),'original_history_vault_outside_worker_access':str(vault),'subject_output_overwritten_after_return':False})
    restored=None; returned=None; closure=None
    if not case.get('withhold_return'):
        shutil.move(str(vault/'.git'),str(active/'.git'))
        _,returned_git_bytes,_=git(cid,'return_show',active,'show',pin+':state.json')
        returned=case.get('restored_history',json.loads(returned_git_bytes))
        returned_bytes=jb(returned)
        (active/'state.json').write_bytes(returned_bytes)
        (active/'returned_history.json').write_bytes(returned_bytes)
        (RAW/(cid+'_historical_path_returned.json')).write_bytes(returned_bytes)
        restored=worker(cid,'provenance',active,pin,'return_provenance')
    else:
        save(RAW/(cid+'_restoration_unavailable.json'),{'attempted_at':now(),'reason':'Explicit HC-15 no-return negative control: historical objects remain withheld. Complete restoration step NOT_TESTED by design.','reassessment_condition':'Restore original isolated .git and retrieve caller-pin state.json.'})
    closure=worker(cid,'closure',active,pin,'closure')
    unchanged=sha((active/'pre_return_reconstruction.json').read_bytes())==snapshot_sha and sha((RAW/(cid+'_reconstruction_pre_return.json')).read_bytes())==snapshot_sha
    native_region_equal=rec['admissible']==exp['projected_admissible']
    membership=None if returned is None else returned in exp['full_admissible'] and exp['history_complete']
    diffs=exp['full_differences']
    # Measured independent comparisons, not source-line-execution correctness claims.
    checks={'initial_provenance':initial,'loss_provenance':removed,'restored_provenance':restored,'native_reconstruction':rec,'native_closure':closure,'full_reference_cardinality':exp['full_cardinality'],'full_reference_determination':exp['full_determination'],'native_projected_region_equals_independent_projection':native_region_equal,'full_history_member':membership,'history_complete':exp['history_complete'],'history_in_declared_domains':exp['history_in_declared_domains'],'history_satisfies_arithmetic_ignoring_domain':exp['history_satisfies_formula_ignoring_domain'],'full_differences':diffs,'minimum_l1_if_numeric':exp['minimum_l1_if_numeric'],'pre_return_reconstruction_unchanged_after_return':unchanged,'projected_consistent_but_full_not_admissible':closure['closure']=='CLOSURE_CONSISTENT' and membership is False,'native_UNIQUE_but_full_not_unique':rec['determination']=='UNIQUE' and exp['full_cardinality']!=1}
    investigations=[]
    if cid=='HC-13':
        discr=worker(cid,'discriminate',active,pin,'separate_corrected_anchor_probe')
        investigations.append({'type':'explicitly wrong-anchor sensitivity control','corrected_anchor_rules':case['investigate_rules'],'separate_output':discr,'returned_history_admissible_after_only_anchor_change':returned in discr['admissible'],'original_reconstruction_preserved':unchanged,'classification':'Disagreement originated in injected incorrect surviving anchor, not enumeration error; no repair to subject or original expectations.'})
    if cid=='HC-14':
        investigations.append({'type':'changed-return history control','pinned_historical_bytes_sha256':sha(historical_bytes),'returned_bytes_sha256':sha(jb(returned)),'history_changes':{'x':{'pinned':history['x'],'returned':returned['x']}},'native_provenance_contradicted':restored['historical_continuity']=='CONTRADICTED','classification':'Injected historical return alteration explains closure discrepancy. Original pin remains known and preserved.'})
    if cid=='HC-12': investigations.append({'type':'finite-bound diagnostic','returned_state_satisfies_formula':exp['history_satisfies_formula_ignoring_domain'],'returned_state_in_domain':exp['history_in_declared_domains'],'classification':'Finite search-domain exclusion, not unrestricted mathematical impossibility.'})
    if cid=='HC-17':
        REPO='/home/ubuntu/method-layer-resilience-02/repository'; PATH='experimental/instrument-dispatch/envelope.py'; ARCH='9bdf54c6bdf63141eb0d1882ddd0742242f4e6af'; START='79e775c7d171fa5bf74a34ca64b1299109537074'
        # Allowlisted source bytes only; never inspect Git reviewer blobs.
        _,anchored_git,_=raw_command(cid+'_real_anchor_show',['git','-C',REPO,'show',ARCH+':'+PATH],ROOT)
        archive=(ROOT/'fixtures/selected_surviving_envelope.py.anchor').read_bytes()
        historical=(ROOT/'fixtures/selected_history_envelope.py.txt').read_bytes()
        diff=''.join(difflib.unified_diff(archive.decode().splitlines(True),historical.decode().splitlines(True),fromfile='surviving_archive_9bdf54c_envelope',tofile='starting_79e775c_envelope'))
        (RAW/(cid+'_allowlisted_source_difference.diff')).write_text(diff)
        _,log,_=raw_command(cid+'_real_path_history',['git','-C',REPO,'log','--format=%H %P','--follow',ARCH+'..'+START,'--',PATH],ROOT)
        investigations.append({'type':'real-version applicability diagnostic','archive_matches_actual_9bdf_git_bytes':archive==anchored_git,'archive_equals_starting_reference':archive==historical,'archive_sha256':sha(archive),'starting_sha256':sha(historical),'difference_raw':str(RAW/(cid+'_allowlisted_source_difference.diff')),'path_history_raw':str(RAW/(cid+'_real_path_history.stdout')),'classification':'Distinct genuine historical source versions. Archive anchor reconstructs its own 9bdf reference, not later starting 79e775c bytes. No reconstruction enumeration error follows from this discrepancy; archive applicability to later reference must be stated.'})
    if cid in ['HC-08','HC-16']:
        investigations.append({'type':'projection/domain diagnostic','ignored_domains':{v:case['domains'][v] for v in rec['unresolved_region']},'history_domain_violations':{v:returned.get(v) for v in case['domains'] if v not in returned or returned[v] not in case['domains'][v]},'classification':'Closure projects onto constrained_vars and therefore does not test unresolved domain membership; native determination is only for constrained projection.'})
    if cid=='HC-09': investigations.append({'type':'missing/null structural diagnostic','returned_history_keys':list(returned),'admissible_state':rec['admissible'],'classification':'history.get(x) maps missing x to None, matching admissible explicit-null state. Full history completeness is not checked.'})
    if cid in ['HC-03','HC-04','HC-10','HC-11']: investigations.append({'type':'scope-neutral discrepancy classification','classification':'History is outside finite region. In these fixture controls the intentionally selected history violates rule/domain/completeness; classification does not independently make reconstruction correct or history false.'})
    if cid=='HC-05': investigations.append({'type':'contradictory-premise diagnostic','classification':'x=0 and x=1 cannot both hold; zero admissible states explains empty differences list. Native result cannot quantify a nearest reconstruction because none exists.'})
    result={'id':cid,'purpose':case['purpose'],'stage_completion':{'establish_reference':True,'independent_anchors':True,'record_initial_conditions':True,'remove_selected_access':True,'reconstruct':True,'preserve_complete_region_before_return':True,'restore_historical_access':not case.get('withhold_return',False),'compare':True,'measure_classify':True,'investigate':True},'operating_conditions':str(RAW/(cid+'_initial_conditions.json')),'reference_type':'Synthetic local Git fixture state; HC-17 includes genuine supplied starting-reference hash','checks':checks,'investigations':investigations,'paths':{'pre_return_reconstruction':str(RAW/(cid+'_reconstruction_pre_return.json')),'full_region_pre_return':str(RAW/(cid+'_complete_region_pre_return.json')),'native_closure_stdout':str(RAW/(cid+'_closure.stdout')),'historical_initial_bytes':str(vault/'original_state.json'),'historical_returned_bytes':str(RAW/(cid+'_historical_path_returned.json')) if returned is not None else None,'scratch':str(base)}}
    save(RAW/(cid+'_result.json'),result); results.append(result)
    print(cid,rec['determination'],closure['closure'],'full_states',exp['full_cardinality'],'preserved',unchanged,flush=True)
save(RAW/'HISTORICAL_CLOSURE.json',{'id':'MANUS-11','phase':'PHASE1','frozen_target':expectations['frozen_target'],'executed_at':now(),'expectations_sha256_verified':freeze['sha256'],'executed_case_count':len(results),'complete_return_cycle_count':sum(r['stage_completion']['restore_historical_access'] for r in results),'no_aggregate_pass':True,'cases':results})
save(RAW/'run_manifest.json',{'run_path':str(RUN),'completed_at':now(),'case_count':len(results),'original_expectations_sha256_after':sha((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()),'limits':'17 deliberately bounded cases; ten CPU seconds and 1GiB per worker; no system/network isolation claim.'})
