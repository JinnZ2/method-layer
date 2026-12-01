#!/usr/bin/env python3
"""prov_probes -- RESILIENCE-02 PPX-04/PPX-09/PPX-13 probes of provenance.py.
Own synthetic layout (data/, pkg/<p7>/) so results do not depend on resilience_tests.build().
Expected values were written into EXPECT before the first run. Stdlib + git CLI, no network.
    AP_DIR=<path to experimental/anchor-provenance> python3 prov_probes.py
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.environ["AP_DIR"]); import provenance as P
def sh(a, cwd=None, env=None):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True, env=env); return r.returncode, r.stdout.strip()
def W(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(b if isinstance(b, bytes) else b.encode())
def H(b): return hashlib.sha256(b).hexdigest()
def world(attrs=None):
    w = tempfile.mkdtemp(prefix="r02-pv-"); sh(["git","init","-q",w])
    for k,v in (("user.email","r@example.invalid"),("user.name","r"),("core.autocrlf","false")): sh(["git","-C",w,"config",k,v])
    if attrs: W(os.path.join(w,".gitattributes"), attrs)
    W(os.path.join(w,"data/a.txt"),"one\ntwo\n"); W(os.path.join(w,"data/b.txt"),"three\n")
    sh(["git","-C",w,"add","-A"]); sh(["git","-C",w,"commit","-q","-m","C0"]); c0 = sh(["git","-C",w,"rev-parse","HEAD"])[1]
    files = {}
    for rel in ("data/a.txt","data/b.txt"):
        b = sh(["git","-C",w,"cat-file","blob","%s:%s"%(c0,rel)])[1].encode()+b"\n"  # LF bytes from object
        b = subprocess.run(["git","-C",w,"cat-file","blob","%s:%s"%(c0,rel)],capture_output=True).stdout
        files[rel] = H(b); W(os.path.join(w,"pkg",c0[:7],"files",rel+".anchor"), b)
    W(os.path.join(w,"pkg",c0[:7],"MANIFEST.json"), json.dumps({"anchor_commit":c0,"files":files},indent=1))
    sh(["git","-C",w,"add","-A"]); sh(["git","-C",w,"commit","-q","-m","C1 pkg"]); c1 = sh(["git","-C",w,"rev-parse","HEAD"])[1]
    return w, c0, c1
def man(w,c0): return os.path.join("pkg",c0[:7],"MANIFEST.json")
def fr(w,c0): return os.path.join(w,"pkg",c0[:7],"files")
def run(w,c0,pin,**k):
    a = P.assess(w, k.pop("files_root",fr(w,c0)), k.pop("manifest",man(w,c0)), pin=pin, suffix=k.pop("suffix",".anchor"), **k)
    return {x:a.get(x) for x in ("navigation","local_agreement","historical_continuity","pin_source","notes")}
OBS = {}
def case(cid, fn):
    try: OBS[cid] = fn()
    except Exception as e: OBS[cid] = {"exception": type(e).__name__ + ": " + str(e)[:120]}
def pv01():
    w,c0,c1 = world(); W(os.path.join(fr(w,c0),"data/a.txt.anchor"),"one\nTWO\n"); return run(w,c0,c0)
def pv02():
    w,c0,c1 = world(); mp=os.path.join(w,man(w,c0)); m=json.load(open(mp)); m["files"]["data/a.txt"]="0"*64; json.dump(m,open(mp,"w")); return run(w,c0,c0)
def pv03():
    w,c0,c1 = world(); f=os.path.join(fr(w,c0),"data/a.txt.anchor"); W(f,"one\nTWO\n")
    mp=os.path.join(w,man(w,c0)); m=json.load(open(mp)); m["files"]["data/a.txt"]=H(open(f,"rb").read()); json.dump(m,open(mp,"w")); return run(w,c0,c0)
def pv04():
    # complete local package substituted: a new repo whose own history carries the altered bytes
    w,c0,c1 = world(); shutil.rmtree(os.path.join(w,".git")); W(os.path.join(w,"data/a.txt"),"one\nTWO\n")
    sh(["git","init","-q",w]); [sh(["git","-C",w,"config",k,v]) for k,v in (("user.email","f@example.invalid"),("user.name","f"))]
    shutil.rmtree(os.path.join(w,"pkg")); sh(["git","-C",w,"add","-A"]); sh(["git","-C",w,"commit","-q","-m","forged C0"]); f0=sh(["git","-C",w,"rev-parse","HEAD"])[1]
    b=open(os.path.join(w,"data/a.txt"),"rb").read(); b2=open(os.path.join(w,"data/b.txt"),"rb").read()
    W(os.path.join(w,"pkg",f0[:7],"files/data/a.txt.anchor"),b); W(os.path.join(w,"pkg",f0[:7],"files/data/b.txt.anchor"),b2)
    W(os.path.join(w,"pkg",f0[:7],"MANIFEST.json"),json.dumps({"anchor_commit":f0,"files":{"data/a.txt":H(b),"data/b.txt":H(b2)}}))
    return {"forged_pin_from_package": run(w,f0,f0), "authentic_external_pin": run(w,f0,c0)}
def pv05():
    w,c0,c1 = world(); r1 = run(w,c0,c1)  # wrong pin, same bytes at those paths
    W(os.path.join(w,"data/a.txt"),"one\nchanged\n"); sh(["git","-C",w,"commit","-qam","C2"]); c2=sh(["git","-C",w,"rev-parse","HEAD"])[1]
    return {"wrong_pin_same_bytes": r1, "wrong_pin_different_bytes": run(w,c0,c2)}
def pv06():
    w,c0,c1 = world(); mp=os.path.join(w,man(w,c0)); m=json.load(open(mp)); m["anchor_commit"]=c1; json.dump(m,open(mp,"w"))
    r = run(w,c0,c0); r["conflict_reported"] = any("conflict" in n.lower() or "differ" in n.lower() for n in r["notes"]); return r
def pv07():
    w,c0,c1 = world(); W(os.path.join(w,"x.txt"),"later\n"); sh(["git","-C",w,"add","-A"]); sh(["git","-C",w,"commit","-qm","C2"])
    s = tempfile.mkdtemp(prefix="r02-shallow-"); shutil.rmtree(s); sh(["git","clone","-q","--depth","1","file://"+w,s])
    p = tempfile.mkdtemp(prefix="r02-partial-"); shutil.rmtree(p); rc,_=sh(["git","clone","-q","--filter=blob:none","--no-checkout","file://"+w,p])
    sh(["git","-C",p,"checkout","-q","HEAD"]) if rc==0 else None
    sh(["git","-C",p,"remote","remove","origin"]) if rc==0 else None
    return {"shallow_depth1": run(s,c0,c0,files_root=fr(s,c0)), "partial_blobless_offline": run(p,c0,c0,files_root=fr(p,c0)) if rc==0 else "clone_failed"}
def pv09():
    w,c0,c1 = world(); return {"pin_HEAD": run(w,c0,"HEAD"), "pin_short7": run(w,c0,c0[:7]), "pin_tree_object": run(w,c0,sh(["git","-C",w,"rev-parse",c0+"^{tree}"])[1])}
def pv11():
    w,c0,c1 = world(); mp=os.path.join(w,man(w,c0)); m=json.load(open(mp)); del m["files"]["data/b.txt"]; json.dump(m,open(mp,"w"))
    W(os.path.join(fr(w,c0),"data/b.txt.anchor"),"tampered unregistered\n"); return run(w,c0,c0)
def pv12():
    w,c0,c1 = world(); mp=os.path.join(w,man(w,c0)); json.dump({"anchor_commit":c0,"files":{}},open(mp,"w")); return run(w,c0,c0)
def pv13():
    w,c0,c1 = world(); mp=os.path.join(w,man(w,c0)); json.dump({"anchor_commit":c0,"files":["data/a.txt"]},open(mp,"w")); return run(w,c0,c0)
def pv14():
    w,c0,c1 = world(); open(os.path.join(w,man(w,c0)),"w").write("{not json"); return run(w,c0,c0)
def pv15():
    w,c0,c1 = world(); src=os.path.join(w,"pkg",c0[:7])
    for d in ("zz/moved","aa/moved"):
        shutil.copytree(src, os.path.join(w,d,c0[:7]))
    W(os.path.join(w,"aa/moved",c0[:7],"files/data/a.txt.anchor"),"one\nTWO\n")
    shutil.rmtree(src); _,mp,_ = P.locate_manifest(w, man(w,c0), (), want_anchor=c0)
    found = os.path.relpath(mp,w); r = run(w,c0,c0,manifest=found,files_root=os.path.join(os.path.dirname(mp),"files"))
    r["chosen"]=found; r["candidates"]=2; r["multiple_reported"]=any("multiple" in n.lower() for n in r["notes"]); return r
def pv16():
    w,c0,c1 = world(); src=os.path.join(w,"pkg",c0[:7]); dst=os.path.join(w,"elsewhere",c0[:7]); shutil.move(src,dst)
    mp=os.path.join(dst,"MANIFEST.json"); m=json.load(open(mp)); m["anchor_commit"]=c0[:7]+"0"*33; json.dump(m,open(mp,"w"))
    st,p,_ = P.locate_manifest(w, man(w,c0), (), want_anchor=c0); return {"navigation": st, "accepted_anchor_prefix_only": p is not None}
def pv17():
    w,c0,c1 = world(); env=dict(os.environ); real=P._git
    old = os.environ["PATH"]; os.environ["PATH"]="/nonexistent"
    try: r = run(w,c0,c0)
    finally: os.environ["PATH"]=old
    return r
def pv18():
    o,c0,c1 = world(); inner=os.path.join(o,"sub"); shutil.copytree(os.path.join(o,"pkg"),os.path.join(inner,"pkg"))
    return run(inner,c0,c0,files_root=os.path.join(inner,"pkg",c0[:7],"files"))
def pv19():
    w,c0,c1 = world(attrs="*.txt text eol=crlf\n")
    for f in ("data/a.txt","data/b.txt"): os.remove(os.path.join(w,f))
    sh(["git","-C",w,"checkout","-q","--","data"])
    crlf = b"\r\n" in open(os.path.join(w,"data/a.txt"),"rb").read()
    r = P.assess(w, os.path.join(w,"data"), "<no manifest>", pin=c0, path_prefix="data/", fallback_tree=True)
    return {"working_copy_has_crlf": crlf, "fallback_historical": r["historical_continuity"], "status_clean": sh(["git","-C",w,"status","--porcelain","data"])[1]==""}
def pv20():
    w,c0,c1 = world(); W(os.path.join(w,"data/c_added_later.txt"),"unregistered\n"); W(os.path.join(w,"data/b.txt"),"three\n")
    r1 = P.assess(w, os.path.join(w,"data"), "<no manifest>", pin=c0, path_prefix="data/", fallback_tree=True)["historical_continuity"]
    os.remove(os.path.join(w,"data/b.txt"))
    r2 = P.assess(w, os.path.join(w,"data"), "<no manifest>", pin=c0, path_prefix="data/", fallback_tree=True)["historical_continuity"]
    return {"extra_file_added": r1, "registered_file_deleted": r2}
def pv21():
    w,c0,c1 = world(); r = run(w,c0,c0); return r
if __name__ == "__main__":
  for cid,fn in sorted(dict(PV01=pv01,PV02=pv02,PV03=pv03,PV04=pv04,PV05=pv05,PV06=pv06,PV07=pv07,PV09=pv09,PV11=pv11,PV12=pv12,PV13=pv13,PV14=pv14,PV15=pv15,PV16=pv16,PV17=pv17,PV18=pv18,PV19=pv19,PV20=pv20,PV21_control=pv21).items()): case(cid,fn)
  print(json.dumps(OBS, indent=1, sort_keys=True))
