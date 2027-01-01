#!/usr/bin/env python3
"""
check_entry -- does a checkout contain what ai_entry.json says it contains?

Status: PROPOSED, Perplexity RESILIENCE-01, 2026-12-01. CC0. Stdlib only, no network.
Navigation check only. PATH_OK / CHECKSUM_OK say a file is where the entry point says and has the
listed bytes. They do not say the file is correct, and a MISSING path does not say the evidence
does not exist elsewhere. Exit 0 if every listed path exists and every listed checksum matches.
Note: checksums are 'at_draft'; a later target may change a file legitimately, which reads
CHECKSUM_DIFFERS and must be explained against the handoff, not repaired.
"""
import hashlib, json, os, sys
root = sys.argv[1] if len(sys.argv) > 1 else "."
j = json.load(open(os.path.join(root, "experimental/instrument-dispatch/ai_entry.json")))
bad = 0
for p in j["minimum_acquisition_set"]:
    if p.startswith("Simulators"): print("SKIPPED_EXTERNAL", p); continue
    ok = os.path.exists(os.path.join(root, p)); bad += not ok
    print("PATH_OK" if ok else "MISSING", p)
sums = dict(j["expected_checksums_at_draft"])
sums.update({k: v["sha256"] for k, v in j["manifests"].items()})
# 2026-12-28: later rounds add their own dated block; the draft values stay in the file unchanged
sums.update(j.get("expected_checksums_2026-12-28", {}).get("files", {}))
for p, want in sorted(sums.items()):
    f = os.path.join(root, p)
    if not os.path.exists(f): print("MISSING", p); bad += 1; continue
    got = hashlib.sha256(open(f, "rb").read()).hexdigest()
    print("CHECKSUM_OK" if got == want else "CHECKSUM_DIFFERS expected %s observed %s" % (want, got), p); bad += got != want
print("navigation problems: %d (this is not an evidence verdict)" % bad)
sys.exit(0 if bad == 0 else 1)
