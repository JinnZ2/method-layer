#!/usr/bin/env python3
"""prov_probes_b -- discriminating follow-up for PV19/PV20 (fallback hijacked by manifest search).
Expectations (written before run): with pkg/ removed, PV19b CRLF checkout -> CONTRADICTED (eol filter);
PV20b extra file -> ESTABLISHED, deleted registered file -> INCOMPLETE. PV20c: pkg/ present, inspect per_file to show the cause."""
import os, sys, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import prov_probes as Q
P = Q.P; out = {}
w,c0,c1 = Q.world(attrs="*.txt text eol=crlf\n"); shutil.rmtree(os.path.join(w,"pkg"))
for f in ("data/a.txt","data/b.txt"): os.remove(os.path.join(w,f))
Q.sh(["git","-C",w,"checkout","-q","--","data"])
r = P.assess(w, os.path.join(w,"data"), "<no manifest>", pin=c0, path_prefix="data/", fallback_tree=True)
out["PV19b"] = {"crlf": b"\r\n" in open(os.path.join(w,"data/a.txt"),"rb").read(), "hist": r["historical_continuity"], "per_file": r["per_file"], "navigation": r["navigation"]}
w,c0,c1 = Q.world(); shutil.rmtree(os.path.join(w,"pkg")); Q.W(os.path.join(w,"data/c_added_later.txt"),"x\n")
r1 = P.assess(w, os.path.join(w,"data"), "<no manifest>", pin=c0, path_prefix="data/", fallback_tree=True)
os.remove(os.path.join(w,"data/b.txt"))
r2 = P.assess(w, os.path.join(w,"data"), "<no manifest>", pin=c0, path_prefix="data/", fallback_tree=True)
out["PV20b"] = {"extra_file_added": r1["historical_continuity"], "deleted": r2["historical_continuity"], "per_file_deleted": r2["per_file"]}
w,c0,c1 = Q.world()
r = P.assess(w, os.path.join(w,"data"), "<no manifest>", pin=c0, path_prefix="data/", fallback_tree=True)
out["PV20c_cause"] = {k: r[k] for k in ("navigation","local_agreement","historical_continuity","per_file","notes")}
print(json.dumps(out, indent=1, sort_keys=True))
