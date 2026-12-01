#!/usr/bin/env python3
"""entry_probes -- PPX-09 navigation cases for check_entry.py on copies of the frozen tree.
Expected (written before run): NE01 missing ai_entry.json -> traceback rc 1 (not a classified result);
NE02 renamed -> same; NE03 stale checksum -> CHECKSUM_DIFFERS rc 1; NE04 relocated evidence -> MISSING (double count);
NE05 intact evidence, broken navigation entry path -> MISSING rc 1; NE06 extra undeclared file -> not reported (rc 0)."""
import json, os, shutil, subprocess, sys, tempfile
SRC = sys.argv[1]; CE = os.path.join(SRC, "experimental/anchor-provenance/check_entry.py"); AE = "experimental/instrument-dispatch/ai_entry.json"
def cp():
    w = tempfile.mkdtemp(prefix="r02-ne-"); d = os.path.join(w, "t")
    shutil.copytree(SRC, d, ignore=shutil.ignore_patterns(".git")); return d
def run(d):
    r = subprocess.run([sys.executable, CE, d], capture_output=True, text=True)
    lines = (r.stdout + r.stderr).splitlines()
    return {"rc": r.returncode, "traceback": "Traceback" in r.stderr, "summary": [l for l in lines if l.startswith(("MISSING","CHECKSUM_DIFFERS","navigation problems","FileNotFound"))][:6]}
out = {}
d = cp(); os.remove(os.path.join(d, AE)); out["NE01_missing_entry"] = run(d)
d = cp(); os.rename(os.path.join(d, AE), os.path.join(d, AE + ".old")); out["NE02_renamed_entry"] = run(d)
d = cp(); open(os.path.join(d, "experimental/instrument-dispatch/README.md"), "a").write("\n"); out["NE03_stale_checksum"] = run(d)
d = cp(); shutil.move(os.path.join(d, "experimental/instrument-dispatch/dispatcher.py"), os.path.join(d, "dispatcher.py")); out["NE04_relocated_evidence"] = run(d)
d = cp(); j = json.load(open(os.path.join(d, AE))); j["minimum_acquisition_set"] = [p.replace("instrument-dispatch/", "instrument_dispatch/") for p in j["minimum_acquisition_set"]]
json.dump(j, open(os.path.join(d, AE), "w")); r = run(d); out["NE05_broken_navigation_intact_evidence"] = {"rc": r["rc"], "n_missing": sum(1 for l in subprocess.run([sys.executable, CE, d], capture_output=True, text=True).stdout.splitlines() if l.startswith("MISSING"))}
d = cp(); open(os.path.join(d, "experimental/instrument-dispatch/UNDECLARED.py"), "w").write("x=1\n"); out["NE06_extra_file"] = run(d)
j = json.load(open(os.path.join(SRC, AE)))
out["entry_selfcheck"] = {"ai_entry_lists_own_checksum": AE in j.get("expected_checksums_at_draft", {}),
    "anchor_provenance_in_acquisition_set": any("anchor-provenance" in p for p in j["minimum_acquisition_set"]),
    "keys": sorted(j)}
print(json.dumps(out, indent=1, sort_keys=True))
