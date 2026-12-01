#!/usr/bin/env python3
import os,pathlib,sys
sys.dont_write_bytecode=True
p=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12/probes/supplement_worker_initial.py')
s=p.read_text().replace("W=pathlib.Path(sys.argv[2]); code=W/'code';", "C['checkpoint_line']=int(os.environ['M12_CORRECTED_CHECKPOINT'])\nW=pathlib.Path(sys.argv[2]); code=W/'code';",1)
exec(compile(s,str(p),'exec'),globals())
