#!/usr/bin/env python3
"""
trace_baseline -- recover the anchor (baseline) bytes when the anchor commit is
not reachable, tethered to a hash manifest. Register entry C-01.

Status: v0, co-authored (Claude Opus 5.5 with Kavik), 2026-12-01. CC0. Stdlib only
(plus the git CLI where present).

Glacier rule (missing-wand protocol): stay tied to the last verified point;
search outward on a tether; rebuild only between verified points. The verified
points are anchors/<commit>/MANIFEST.json -- one sha256 per baseline file,
written once from git at the anchor commit and never regenerated here. Every
recovered file must hash-match its manifest entry, whatever source it came
from, so sources can be mixed file by file without mixing trust.

Sources, tried in order, per file:
  1 GIT_LOCAL     `git show <anchor>:<path>` in this clone
  2 GIT_FETCH     `git fetch --depth 1 origin <anchor>`, then 1 again
  3 ARCHIVE       any file, or zip member, under anchors/ and review/ (and any
                  path in $BASELINE_ARCHIVE, os.pathsep-separated) whose bytes
                  hash to the manifest entry; names are not trusted, only hashes

Outcomes (never a silent pass):
  RECOVERED    every manifest file found and verified; each file's source is reported
  UNRESOLVED   one or more files not found by any source; the missing files and
               every source tried are listed; baseline_check exits 3
A bad match (right name, wrong bytes) is rejected and logged, not used.

    python3 trace_baseline.py            report where each baseline file comes from
"""
import hashlib
import json
import os
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ANCHOR = "9bdf54c6bdf63141eb0d1882ddd0742242f4e6af"
MANIFEST = os.path.join(HERE, "anchors", ANCHOR[:7], "MANIFEST.json")
ARCHIVE_ROOTS = [os.path.join(HERE, "anchors"), os.path.join(HERE, "review")]

RECOVERED, UNRESOLVED = "RECOVERED", "UNRESOLVED"


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def manifest():
    """The tether. None when the manifest itself is missing or unreadable: with no
    verified points there is nothing to rebuild between (found by selftest_trace
    arm 5, which first crashed here with exit 1 -- read as 'not demonstrated')."""
    try:
        return json.load(open(MANIFEST, encoding="utf-8"))["files"]
    except (OSError, ValueError, KeyError):
        return None


def _git(repo, *args, timeout=60):
    try:
        return subprocess.run(["git", "-C", repo] + list(args), capture_output=True,
                              timeout=timeout)
    except Exception:
        return None


def _from_git(repo, want, got, log, tag):
    r = _git(repo, "cat-file", "-e", ANCHOR + "^{commit}")
    if r is None or r.returncode != 0:
        log.append("%s: anchor commit not in clone" % tag)
        return
    for path, h in want.items():
        if path in got:
            continue
        b = _git(repo, "show", "%s:%s" % (ANCHOR, path))
        if b is None or b.returncode != 0:
            continue
        if _sha(b.stdout) == h:
            got[path] = (b.stdout, tag)
        else:
            log.append("%s: %s hash mismatch, rejected" % (tag, path))


def _archive_index(roots):
    """sha256 -> (bytes, where). Walks files and zip members; trusts no name."""
    idx = {}
    for root in roots:
        if not os.path.isdir(root):
            continue
        for dp, _, fs in os.walk(root):
            for f in fs:
                p = os.path.join(dp, f)
                try:
                    b = open(p, "rb").read()
                except OSError:
                    continue
                idx.setdefault(_sha(b), (b, os.path.relpath(p, REPO)))
                if f.endswith(".zip"):
                    try:
                        z = zipfile.ZipFile(p)
                        for n in z.namelist():
                            if n.endswith("/"):
                                continue
                            mb = z.read(n)
                            idx.setdefault(_sha(mb), (mb, "%s!%s" % (os.path.relpath(p, REPO), n)))
                    except Exception:
                        continue
    return idx


def trace(repo=REPO, roots=None, try_fetch=True):
    want = manifest()
    if want is None:
        return {"status": UNRESOLVED, "anchor": ANCHOR, "sources": {},
                "missing": ["<anchor manifest %s>" % os.path.relpath(MANIFEST, REPO)],
                "log": ["no anchor manifest: no verified points to rebuild between"],
                "_bytes": {}}
    got, log = {}, []
    _from_git(repo, want, got, log, "GIT_LOCAL")
    if len(got) < len(want) and try_fetch:
        r = _git(repo, "fetch", "--depth", "1", "origin", ANCHOR, timeout=120)
        if r is not None and r.returncode == 0:
            _from_git(repo, want, got, log, "GIT_FETCH")
        else:
            log.append("GIT_FETCH: fetch failed or no remote")
    if len(got) < len(want):
        extra = [p for p in os.environ.get("BASELINE_ARCHIVE", "").split(os.pathsep) if p]
        idx = _archive_index((roots if roots is not None else ARCHIVE_ROOTS) + extra)
        for path, h in want.items():
            if path not in got and h in idx:
                b, where = idx[h]
                got[path] = (b, "ARCHIVE " + where)
        if len(got) < len(want):
            log.append("ARCHIVE: searched %d roots, %d distinct blobs"
                       % (len((roots if roots is not None else ARCHIVE_ROOTS) + extra), len(idx)))
    missing = sorted(set(want) - set(got))
    return {"status": RECOVERED if not missing else UNRESOLVED,
            "anchor": ANCHOR, "sources": {p: got[p][1] for p in sorted(got)},
            "missing": missing, "log": log, "_bytes": {p: got[p][0] for p in got}}


def materialize(result, dest):
    for path, b in result["_bytes"].items():
        p = os.path.join(dest, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(b)


def render(result):
    lines = ["anchor %s  %s" % (result["anchor"][:12], result["status"])]
    for p, s in result["sources"].items():
        lines.append("  %-50s %s" % (p, s))
    for p in result["missing"]:
        lines.append("  %-50s MISSING" % p)
    lines += ["  log: " + x for x in result["log"]]
    return "\n".join(lines)


def main(argv):
    if argv and argv[0] == "--selftest":
        print("checks live in selftest_trace.py")
        return 2
    r = trace()
    print(render(r))
    return 0 if r["status"] == RECOVERED else 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
