import hashlib, subprocess, sys, os
R=sys.argv[1]; ok=0; bad=[]
for line in open(os.path.join(R,"PRESERVATION_79e775c.sha256")):
    h,p=line.rstrip("\n").split("  ",1)
    if not os.path.exists(p): bad.append("MISSING "+p); continue
    b=open(p,"rb").read()
    if hashlib.sha256(b).hexdigest()==h: ok+=1; continue
    orig=subprocess.run(["git","show","79e775c:"+p],capture_output=True).stdout
    if p.endswith("REVIEW_ORDER_2.md") and b.startswith(orig) and b[len(orig):].startswith(b"\nNote 2026-12-01"):
        print("APPEND_ONLY_OK", p, "(original bytes are an exact prefix; appended a dated note)"); ok+=1
    else: bad.append("CHANGED "+p)
print("unchanged or append-only: %d   problems: %d" % (ok,len(bad))); [print(x) for x in bad]
print("HEAD", subprocess.run(["git","rev-parse","HEAD"],capture_output=True,text=True).stdout.strip())
