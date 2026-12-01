#!/usr/bin/env python3
import hashlib,json,os,pathlib,shlex,shutil,signal,subprocess,sys,time
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12'); S=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
f=json.loads((B/'EXPECTATIONS_CORRECTIONS_UPDATED_FREEZE.json').read_text());assert f['sha256']==hashlib.sha256((B/'EXPECTATIONS_CORRECTIONS.json').read_bytes()).hexdigest()
supp=json.loads((B/'EXPECTATIONS_SUPPLEMENTAL.json').read_text())['cases'];rs=[]
for i,line in [(4,26),(5,41)]:
 c=dict(supp[i-1],id='M12-R%02d'%i,checkpoint_line=line,corrected_from=supp[i-1]['id']);W=B/'scratch'/c['id'];W.mkdir(exist_ok=False);(W/'code').mkdir();(W/'tmp').mkdir();(W/'home').mkdir()
 for p in S.glob('*.py'):shutil.copy2(p,W/'code'/p.name)
 E=os.environ.copy();E.update(PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(B/'probes/network_guard'),TMPDIR=str(W/'tmp'),HOME=str(W/'home'),GIT_ALLOW_PROTOCOL='file',GIT_CONFIG_GLOBAL='/dev/null',GIT_CONFIG_NOSYSTEM='1',GIT_TERMINAL_PROMPT='0',M12_CORRECTED_CHECKPOINT=str(line));E.pop('SIMULATORS_PATH',None)
 cmd=[sys.executable,str(B/'probes/retry_worker.py'),str(i),str(W)];start=time.monotonic();sent=False
 with (W/'worker.stdout').open('wb') as out,(W/'worker.stderr').open('wb') as err:
  p=subprocess.Popen(cmd,cwd=W,env=E,stdout=out,stderr=err,start_new_session=True)
  deadline=time.monotonic()+4
  while time.monotonic()<deadline and p.poll() is None and not (W/'ready').exists():time.sleep(.01)
  if (W/'ready').exists() and p.poll() is None:os.killpg(p.pid,signal.SIGINT);sent=True
  try:rc=p.wait(timeout=8)
  except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);rc=p.wait()
 r=dict(c,execution={'command':cmd,'shell_command':shlex.join(cmd),'cwd':str(W),'environment':E,'returncode':rc,'sigint_sent':sent,'timed_out':False,'elapsed_seconds':time.monotonic()-start,'stdout':str(W/'worker.stdout'),'stderr':str(W/'worker.stderr')},trace_reference=str(W/'trace.json'),subprocess_reference=str(W/'subprocess_events.json'))
 (W/'case.json').write_text(json.dumps(c,indent=2)+'\n');(W/'worker.command.json').write_text(json.dumps(r['execution'],indent=2)+'\n');(W/'worker.exit').write_text(str(rc)+'\n');(B/'raw'/(c['id']+'.json')).write_text(json.dumps(r,indent=2)+'\n');(B/'fixtures'/(c['id']+'.json')).write_text(json.dumps({'case':c,'retained_fixture_root':str(W)},indent=2)+'\n');rs.append(r);print(c['id'],'SIGINT',sent,'rc',rc,flush=True)
(B/'raw/retry_results.json').write_text(json.dumps(rs,indent=2)+'\n')
