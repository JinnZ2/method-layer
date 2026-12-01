#!/usr/bin/env python3
import datetime,hashlib,json,os,pathlib,resource,shlex,shutil,signal,subprocess,sys,time
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12'); S=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
F=json.loads((B/'EXPECTATIONS_SUPPLEMENTAL_FREEZE.json').read_text()); assert F['sha256']==hashlib.sha256((B/'EXPECTATIONS_SUPPLEMENTAL.json').read_bytes()).hexdigest()
cases=json.loads((B/'EXPECTATIONS_SUPPLEMENTAL.json').read_text())['cases']; result=[]
def limits():resource.setrlimit(resource.RLIMIT_CPU,(8,8));resource.setrlimit(resource.RLIMIT_AS,(536870912,536870912))
for i,c in enumerate(cases,1):
 W=B/'scratch'/c['id'];W.mkdir(exist_ok=False);(W/'code').mkdir();(W/'tmp').mkdir();(W/'home').mkdir()
 for p in S.glob('*.py'):shutil.copy2(p,W/'code'/p.name)
 E=os.environ.copy();E.update(PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(B/'probes/network_guard'),TMPDIR=str(W/'tmp'),HOME=str(W/'home'),GIT_ALLOW_PROTOCOL='file',GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL='/dev/null',GIT_TERMINAL_PROMPT='0',LC_ALL='C.UTF-8');E.pop('SIMULATORS_PATH',None)
 cmd=[sys.executable,str(B/'probes/supplement_worker.py'),str(i),str(W)]; start=time.monotonic();timeout=False;sent=False
 with (W/'worker.stdout').open('wb') as out,(W/'worker.stderr').open('wb') as err:
  p=subprocess.Popen(cmd,cwd=W,env=E,stdout=out,stderr=err,start_new_session=True,preexec_fn=limits)
  if c['action']=='mid_interrupt':
   deadline=time.monotonic()+3
   while time.monotonic()<deadline and p.poll() is None and not (W/'ready').exists():time.sleep(.01)
   if (W/'ready').exists() and p.poll() is None:os.killpg(p.pid,signal.SIGINT);sent=True
  try:rc=p.wait(timeout=max(.1,(2 if c['action']=='real_stall' else 12)-(time.monotonic()-start)))
  except subprocess.TimeoutExpired:timeout=True;os.killpg(p.pid,signal.SIGKILL);rc=p.wait()
 r=dict(c,execution={'command':cmd,'shell_command':shlex.join(cmd),'cwd':str(W),'environment':E,'returncode':rc,'timed_out':timeout,'sigint_sent':sent,'elapsed_seconds':time.monotonic()-start,'stdout':str(W/'worker.stdout'),'stderr':str(W/'worker.stderr')},trace_reference=str(W/'trace.json'),subprocess_reference=str(W/'subprocess_events.json'))
 (W/'worker.command.json').write_text(json.dumps(r['execution'],indent=2)+'\n');(W/'worker.exit').write_text(str(rc)+'\n');(W/'case.json').write_text(json.dumps(c,indent=2)+'\n')
 (B/'raw'/(c['id']+'.json')).write_text(json.dumps(r,indent=2)+'\n');(B/'fixtures'/(c['id']+'.json')).write_text(json.dumps({'case':c,'retained_fixture_root':str(W),'construction_script':str(B/'probes/supplement_worker.py')},indent=2)+'\n')
 result.append(r); print(c['id'],c['target'],c['action'],'rc',rc,'timeout',timeout,'SIGINT',sent,flush=True)
(B/'raw/supplement_results.json').write_text(json.dumps(result,indent=2)+'\n')
