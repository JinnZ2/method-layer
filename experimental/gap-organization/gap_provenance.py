#!/usr/bin/env python3
"""
gap_provenance -- add a RECONSTRUCTED provenance block to harvested gap rows.

Status: v0, co-authored, 2026-11-30. Implemented: per row, two git anchors read from
full history -- the commit that last set this exact line's text (git blame) and the
commit that first added the file -- with commit date, Co-Authored-By model trailer and
Claude-Session trailer when present. NOT established: who or what first wrote the gap
(blame shows the last change to the line's text, not the idea's origin); the prompt,
session or model when no trailer exists (VOID, not guessed); anything before the repo
existed. Author names are not copied (name-removal rule); the commit hash is the link.

Rows written from now on are expected to carry provenance_mode NATIVE (see SCHEMA.md);
every row this script touches is RECONSTRUCTED.

stdlib only.  usage: python3 gap_provenance.py ROOT IN.jsonl OUT.jsonl
"""
import json, os, re, subprocess, sys, collections

VOID = None
METHOD = "gap_provenance.py v0 (git blame --line-porcelain + git log --diff-filter=A), 2026-11-30"
TRAILER = re.compile(r"^(Co-Authored-By|Co-authored-by|Claude-Session|Generated-By|Model):\s*(.+)$", re.M)

def git(repo, *args):
    try:
        return subprocess.check_output(["git", "-C", repo] + list(args), text=True,
                                       stderr=subprocess.DEVNULL, errors="replace")
    except subprocess.CalledProcessError:
        return None

_commit_cache = {}
def commit_info(repo, sha):
    key = (repo, sha)
    if key in _commit_cache: return _commit_cache[key]
    raw = git(repo, "show", "-s", "--format=%cI%x00%B", sha)
    if raw is None:
        info = {"commit": sha, "date": VOID, "models": VOID, "sessions": VOID, "subject": VOID}
    else:
        date, body = raw.split("\x00", 1)
        tr = TRAILER.findall(body)
        models = sorted({re.sub(r"\s*<[^>]*>", "", v).strip() for k, v in tr if k.lower() in ("co-authored-by", "generated-by", "model")})
        sessions = sorted({v.strip() for k, v in tr if k == "Claude-Session"})
        info = {"commit": sha[:12], "date": date.strip(), "models": models or VOID,
                "sessions": sessions or VOID, "subject": body.strip().splitlines()[0][:160] if body.strip() else VOID}
    _commit_cache[key] = info
    return info

_blame_cache = {}
def blame(repo, path):
    key = (repo, path)
    if key in _blame_cache: return _blame_cache[key]
    raw = git(repo, "blame", "--line-porcelain", "HEAD", "--", path)
    lines = {}
    if raw:
        cur, n = None, None
        for ln in raw.splitlines():
            m = re.match(r"^([0-9a-f]{40}) \d+ (\d+)", ln)
            if m: cur, n = m.group(1), int(m.group(2)); lines[n] = cur
    _blame_cache[key] = lines
    return lines

_first_cache = {}
def file_first(repo, path):
    key = (repo, path)
    if key not in _first_cache:
        out = git(repo, "log", "--follow", "--diff-filter=A", "--format=%H", "--", path)
        shas = out.split() if out else []
        _first_cache[key] = shas[-1] if shas else None
    return _first_cache[key]

def main(root, src, dst):
    stats = collections.Counter()
    with open(src) as f, open(dst, "w") as o:
        for ln in f:
            r = json.loads(ln)
            rd = os.path.join(root, r["repo"])
            missing = []
            line_c = None
            if r["line"]:
                line_c = blame(rd, r["path"]).get(r["line"])
            if not line_c: missing.append("line_origin (no line number, or blame empty)")
            first_c = file_first(rd, r["path"])
            if not first_c: missing.append("file_first_commit")
            lo = commit_info(rd, line_c) if line_c else VOID
            ff = commit_info(rd, first_c) if first_c else VOID
            models = (lo or {}).get("models") or VOID
            if not models: missing.append("model (no Co-Authored-By trailer on the line-origin commit)")
            missing += ["prompt/session context (not in git)", "who raised the gap (blame = last text change)"]
            r["provenance"] = {
                "provenance_mode": "RECONSTRUCTED",
                "method": METHOD,
                "harvested_at_commit": r.get("commit"),
                "line_origin": lo,          # last change to this exact line's text
                "file_first": ff,           # commit that first added the file
                "model_from_trailer": models,
                "native_dates": {k: r["native_fields"][k] for k in ("first_seen", "last_seen")
                                 if isinstance(r.get("native_fields"), dict) and k in r["native_fields"]} or VOID,
                "not_recoverable": missing,
            }
            stats["rows"] += 1
            stats["line_origin_found"] += bool(lo)
            stats["model_trailer_found"] += bool(models)
            o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps(stats))

if __name__ == "__main__":
    main(*sys.argv[1:4])
