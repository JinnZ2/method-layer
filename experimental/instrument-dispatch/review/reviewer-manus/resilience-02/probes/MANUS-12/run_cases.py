#!/usr/bin/env python3
import datetime, hashlib, json, os, pathlib, platform, resource, shlex, shutil, signal, subprocess, sys, time
sys.dont_write_bytecode=True
BASE=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12')
SRC=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
FREEZE=json.loads((BASE/'EXPECTATIONS_FREEZE.json').read_text())
assert hashlib.sha256((BASE/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==FREEZE['sha256']
EXPECT=json.loads((BASE/'EXPECTATIONS_ORIGINAL.json').read_text()); cases=EXPECT['cases']
GUARD=BASE/'probes/network_guard'; GUARD.mkdir(exist_ok=True)
(GUARD/'sitecustomize.py').write_text('import socket,sys\nsys.dont_write_bytecode=True\ndef denied(*a,**k): raise OSError("MANUS-12 network denied")\nsocket.create_connection=denied\nsocket.socket.connect=denied\nsocket.socket.connect_ex=denied\n')
env=os.environ.copy(); env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(GUARD),GIT_ALLOW_PROTOCOL='file',GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL='/dev/null',GIT_TERMINAL_PROMPT='0',LC_ALL='C.UTF-8'); env.pop('SIMULATORS_PATH',None)
provenance={'id':'MANUS-12','frozen_sha':EXPECT['frozen_sha'],'frozen_parents':['d7009efa285d16213b697de2a996ce2ed1de05ad'],'starting_sha':'79e775c7d171fa5bf74a34ca64b1299109537074','source_acquisition':'Supplied source-only frozen view; authorized parent full local Git history, used read-only metadata/source byte checks only. No reviewer bytes interpreted.','available_history':{'full_git':True,'starting_to_frozen_commits':3,'added':38,'modified':1,'deleted':0,'reported_two_commits_32_added':'Corresponds to prior intermediate d7009ef, not final frozen SHA.'},'python':sys.version,'python_executable':sys.executable,'os':platform.platform(),'python3_8':shutil.which('python3.8'),'compatibility_declarations':[{'file':'experimental/instrument-dispatch/AI_ENTRY.md','line':76,'text':'python3 >= 3.8 (standard library only), git CLI'},{'file':'experimental/instrument-dispatch/ai_entry.json','line':113,'text':'python3 >= 3.8 (standard library only)'},{'file':'experimental/instrument-dispatch/README.md','line':132,'text':'Stdlib only, no network at runtime, parses under 3.9, CC0.'}],'prior_exposure':EXPECT['exposures'],'independence':EXPECT['independence'],'execution_limits':{'wall_seconds':12,'cpu_seconds':8,'address_space_bytes':536870912,'all_temporary_dirs':str(BASE/'scratch'),'no_network':'socket denied in Python incl children via sitecustomize; Git allowed file protocol only; no synthetic remote network URLs','subprocess_group_kill':'SIGKILL on external supervisor timeout','interrupt':'SIGINT process group after trace checkpoint; instrumented early line stall, not every phase'},'source_hashes':{},'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'withheld_materials':'Official AR fixtures/corrections, reviewer reports/conclusions/raw results and other investigators outputs not read. No Phase2.'}
for p in SRC.glob('*.py'):
    rel='experimental/anchor-provenance/'+p.name
    git=subprocess.run(['git','-C','/home/ubuntu/method-layer-resilience-02/repository','show',EXPECT['frozen_sha']+':'+rel],capture_output=True,timeout=5)
    h=hashlib.sha256(p.read_bytes()).hexdigest(); provenance['source_hashes'][rel]={'sha256':h,'git_frozen_blob_sha256':hashlib.sha256(git.stdout).hexdigest(),'equal':git.returncode==0 and git.stdout==p.read_bytes()}
(BASE/'PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')

def limits():
    resource.setrlimit(resource.RLIMIT_CPU,(8,8)); resource.setrlimit(resource.RLIMIT_AS,(536870912,536870912)); os.umask(0o077)

def run(cmd,W,E,prefix,interrupt=False):
    started=datetime.datetime.now(datetime.timezone.utc).isoformat(); start=time.monotonic(); timedout=False; sent=False
    with (W/(prefix+'.stdout')).open('wb') as out, (W/(prefix+'.stderr')).open('wb') as err:
        p=subprocess.Popen(cmd,cwd=W,env=E,stdout=out,stderr=err,start_new_session=True,preexec_fn=limits)
        if interrupt:
            deadline=time.monotonic()+2
            while time.monotonic()<deadline and p.poll() is None and not (W/'ready').exists(): time.sleep(.01)
            if (W/'ready').exists() and p.poll() is None: os.killpg(p.pid,signal.SIGINT); sent=True
        try: rc=p.wait(timeout=max(.1,12-(time.monotonic()-start)))
        except subprocess.TimeoutExpired: timedout=True; os.killpg(p.pid,signal.SIGKILL); rc=p.wait()
    meta={'command':cmd,'shell_command':shlex.join(cmd),'cwd':str(W),'environment':E,'start_at':started,'elapsed_seconds':time.monotonic()-start,'returncode':rc,'timed_out':timedout,'sigint_sent':sent,'stdout':str(W/(prefix+'.stdout')),'stderr':str(W/(prefix+'.stderr')),'limits':provenance['execution_limits']}
    (W/(prefix+'.command.json')).write_text(json.dumps(meta,indent=2)+'\n'); (W/(prefix+'.exit')).write_text(str(rc)+'\n')
    return meta
results=[]
for c in cases:
    W=BASE/'scratch'/c['id']; W.mkdir(exist_ok=False); (W/'code').mkdir()
    for p in SRC.glob('*.py'): shutil.copy2(p,W/'code'/p.name)
    (W/'case.json').write_text(json.dumps(c,indent=2)+'\n'); E=env.copy(); E['TMPDIR']=str(W/'tmp'); (W/'tmp').mkdir(); E['HOME']=str(W/'home'); (W/'home').mkdir()
    r=run([sys.executable,str(BASE/'probes/worker.py'),str(int(c['id'].split('-')[1])),str(W)],W,E,'worker',c['action']=='interrupt')
    native=None
    if c['action']=='native_control':
        cmd=[sys.executable,str(W/'code'/(c['target']+'.py'))]
        if c['target']=='check_entry': cmd+=[str(W/'input')]
        if c['target']=='deps': cmd+=[str(W/'input/g.json')]
        if c['target']=='provenance':
            pin=subprocess.run(['git','-C',str(W/'input'),'rev-parse','HEAD'],capture_output=True,text=True,timeout=5).stdout.strip()
            cmd+=['--repo',str(W/'input'),'--files-root',str(W/'input/copies'),'--manifest','MANIFEST.json','--pin',pin]
        if c['target']=='pr50_probes': cmd+=[str(W/'input')]
        native=run(cmd,W,E,'native')
    entry=dict(c,execution=r,native_control=native,trace_reference=str(W/'trace.json'),subprocess_reference=str(W/'subprocess_events.json'))
    results.append(entry)
    # raw persistent pointers plus native outputs kept without transformation
    (BASE/'raw'/(c['id']+'.json')).write_text(json.dumps(entry,indent=2)+'\n')
    (BASE/'fixtures'/(c['id']+'.json')).write_text(json.dumps({'case':c,'retained_fixture_root':str(W),'construction_script':str(BASE/'probes/worker.py')},indent=2)+'\n')
    print('%s %-18s %-23s rc=%s%s' % (c['id'],c['target'],c['action'],r['returncode'],' TIMEOUT' if r['timed_out'] else ''),flush=True)
(BASE/'raw/results.json').write_text(json.dumps(results,indent=2)+'\n')
print('Finished %d cases plus %d direct native controls' % (len(results),sum(x['native_control'] is not None for x in results)),flush=True)
