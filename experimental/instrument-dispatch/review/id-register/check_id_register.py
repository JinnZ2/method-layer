#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""check_id_register -- checks MUTATION_BEHAVIOUR_REGISTER.json against both source records.

Status: PROPOSED, Perplexity, 2026-12-02. Stdlib + git CLI. Read-only.

    python3 check_id_register.py [REPO]      (REPO defaults to the enclosing git checkout)

Sources are read from git objects, never from the working tree:
  perplexity/R02  934a6b1:<reviewer-perplexity/resilience-02/MUTATION_REGISTER.json>
  kimi/R02        189ad4d:<reviewer-kimi/resilience-02-received/OKComputer_Shared_attachments.zip>,
                  zip sha256 checked, then reviewer-kimi/resilience-02/MUTATION_REGISTER.json inside it
Fetch both branches first (perplexity/resilience-02-review, perplexity/instrument-dispatch/kimi-r02-zip).

Checks: every source id mapped exactly once; recorded outcome equals the source outcome;
MB ids unique and consecutive; MB ids not used anywhere else in the tree at HEAD.
Prints derived counts. Exit 0 all checks pass, 1 a check failed, 3 a source unavailable
(NOT_RUN: an unread source is not a pass).

Note 2026-12-02 (ID-NOTE-07; gap found by Claude, pasted by the user): the MB-id scan reads
HEAD only, and the register JSON is read from the working tree, so an uncommitted or staged
"MB-05" passed. Now the first line names the scanned commit, and if `git status --porcelain`
is non-empty (staged, unstaged or untracked) the checker prints "working tree dirty: not
assessed" and exits 3 before any check. Exit 3 here is an absence, not a pass or a fail.
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, "MUTATION_BEHAVIOUR_REGISTER.json")
PPLX = ("934a6b1557fafc63eb35e845c9e5a625fa9d8e3f",
        "experimental/instrument-dispatch/review/reviewer-perplexity/resilience-02/MUTATION_REGISTER.json")
KIMI = ("189ad4db2a4fef103f55f2e1a6248983cc085879",
        "experimental/instrument-dispatch/review/reviewer-kimi/resilience-02-received/OKComputer_Shared_attachments.zip",
        "reviewer-kimi/resilience-02/MUTATION_REGISTER.json")


def git_bytes(repo, *a):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True)
    return r.returncode, r.stdout


def main(argv):
    repo = argv[1] if len(argv) > 1 else HERE
    reg = json.load(open(REG, encoding="utf-8"))
    fails, lines = [], []

    rc, top = git_bytes(repo, "rev-parse", "--show-toplevel")
    top = top.decode().strip()
    rc, head = git_bytes(top, "rev-parse", "HEAD")
    print("scanned commit:", head.decode().strip() if rc == 0 else "NONE")
    rc, dirty = git_bytes(top, "status", "--porcelain")
    if rc or dirty.strip():
        n = len(dirty.decode().splitlines())
        print("working tree dirty: not assessed (%d path(s) in git status --porcelain)" % n)
        return 3

    rc, raw = git_bytes(repo, "show", "%s:%s" % PPLX)
    if rc:
        print("NOT_RUN perplexity/R02 source not in local objects:", PPLX[0][:7]); return 3
    p = json.loads(raw)
    src = {"perplexity/R02/" + k: v[1].split()[0] for k, v in p["mutations"].items()}

    rc, raw = git_bytes(repo, "show", "%s:%s" % KIMI[:2])
    if rc:
        print("NOT_RUN kimi/R02 zip not in local objects:", KIMI[0][:7]); return 3
    zsha = hashlib.sha256(raw).hexdigest()
    lines.append("kimi zip sha256 %s %s" % (zsha, "MATCH" if zsha == reg["sources"]["kimi/R02"]["zip_sha256"] else "MISMATCH"))
    if zsha != reg["sources"]["kimi/R02"]["zip_sha256"]:
        fails.append("kimi zip sha256 differs from register")
    k = json.loads(zipfile.ZipFile(io.BytesIO(raw)).read(KIMI[2]))
    for r in k["results"]:
        lid = r["id"].split()[0]
        src["kimi/R02/" + lid] = "CLEAN" if r.get("verdict") == "MATCH" and lid == "MU-00" else r["observed"]

    mapped = {}
    for c in reg["controls"]:
        mapped.setdefault(c["alias"], []).append(("control", c["outcome"]))
    mbs = [b["mb"] for b in reg["behaviours"]]
    for b in reg["behaviours"]:
        for m in b["members"]:
            mapped.setdefault(m["alias"], []).append((b["mb"], m["outcome"]))

    for alias, out in sorted(src.items()):
        got = mapped.get(alias, [])
        if len(got) != 1:
            fails.append("%s mapped %d times" % (alias, len(got))); continue
        if got[0][1] != out:
            fails.append("%s outcome %s in register, %s in source" % (alias, got[0][1], out))
    for alias in sorted(set(mapped) - set(src)):
        fails.append("%s in register but not in any source" % alias)
    want = ["MB-%02d" % i for i in range(1, len(mbs) + 1)]
    if mbs != want:
        fails.append("MB ids not unique and consecutive")
    pat = "|".join(re.escape(x) for x in mbs)
    # Fixed 2026-12-02 (ID-NOTE-06): pathspecs were relative to this directory, so the scan
    # covered only id-register/ and excluded nothing. Now run from the repository top level.
    rc, hits = git_bytes(top, "grep", "-l", "-w", "-E", pat, "HEAD", "--", ".",
                         ":(exclude)experimental/instrument-dispatch/review/id-register")
    hits = hits.decode().split()
    if hits:
        fails.append("MB id(s) also used in: " + ", ".join(hits[:5]))

    agents = lambda b: {m["alias"].split("/")[0] for m in b["members"]}
    shared = [b for b in reg["behaviours"] if len(agents(b)) > 1]
    agree = [b for b in shared if len({m["outcome"] for m in b["members"]}) == 1]
    esc = [b["mb"] for b in reg["behaviours"] if any(m["outcome"] == "ESCAPED" for m in b["members"])]
    lines.append("source ids: perplexity/R02 %d, kimi/R02 %d (controls included)" %
                 (sum(a.startswith("perplexity/") for a in src), sum(a.startswith("kimi/") for a in src)))
    lines.append("behaviours: %d; tested by both agents: %d (%s); same outcome in both: %d" %
                 (len(mbs), len(shared), " ".join(b["mb"] for b in shared), len(agree)))
    lines.append("behaviours with an escape in either battery: %d (%s)" % (len(esc), " ".join(esc)))
    for x in lines:
        print(x)
    print("FAIL" if fails else "PASS", "(register consistency only; not a detection or review verdict)")
    for f in fails:
        print(" -", f)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
