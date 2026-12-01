#!/usr/bin/env python3
"""Independent synthetic byte-history construction for MANUS-08 direct probes."""
import sys
sys.dont_write_bytecode = True
import pathlib, tempfile, subprocess, json, hashlib

def build_world():
    w = pathlib.Path(tempfile.mkdtemp(prefix='m08-independent-world-'))
    def git(*args):
        r = subprocess.run(['git','-C',str(w),*args],capture_output=True,text=True)
        if r.returncode: raise RuntimeError((args,r.returncode,r.stdout,r.stderr))
        return r.stdout.strip()
    def write(rel, b):
        p = w/rel; p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(b)
    git('init','-q'); git('config','user.name','MANUS08-independent'); git('config','user.email','m08@example.invalid')
    material={'evidence/e1.txt':b'alpha\n','evidence/e2.txt':b'beta\n','evidence/state.json':b'{"x": 1, "y": 1, "z": 1}'}
    for rel,b in material.items(): write(rel,b)
    git('add','-A'); git('commit','-q','-m','independent H0 byte reference')
    pin=git('rev-parse','HEAD')
    assert len(pin)==40
    manifest={'anchor_commit':pin,'files':{rel:hashlib.sha256(b).hexdigest() for rel,b in material.items()}}
    for rel,b in material.items(): write('anchors/'+pin[:7]+'/files/'+rel+'.anchor',b)
    write('anchors/'+pin[:7]+'/MANIFEST.json',(json.dumps(manifest,sort_keys=True)+'\n').encode())
    write('anchors/anchor_set.json',json.dumps([
        {'id':'A1','kind':'sum_eq','vars':['x','y'],'value':2},
        {'id':'A2','kind':'ge','vars':['y'],'value':1},
        {'id':'A3','kind':'eq_vars','vars':['z','x']}
    ]).encode())
    git('add','-A'); git('commit','-q','-m','independent archive')
    return str(w), pin
