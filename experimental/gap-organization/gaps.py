#!/usr/bin/env python3
"""
gaps -- pull, sort and add rows in the consolidated gap register.

Status: v0, co-authored, 2026-11-30. Implemented: `pull` (filter + sort over gaps_v1.jsonl,
native.jsonl and gaps_np.jsonl together), `facets` (counts per field, so you can see what to pull by),
`add` (a NATIVE gap row with provenance captured at the moment of writing), `selftest`.
NOT established: that a filter returns every gap of a kind (tier C rows are candidates;
33 repos had no parseable markers); any judgment of a gap's truth or priority. No ranking
is applied unless you name a sort key. stdlib only, no network.

  python3 gaps.py facets
  python3 gaps.py pull --repo Simulators --state unowned --has-fill
  python3 gaps.py pull --model "Opus 5.5" --since 2026-11-01 --sort date --fmt table
  python3 gaps.py pull --text "glacier" --tier A,B --fmt ids
  python3 gaps.py add --repo Simulators --path x/GAPS.md --statement "..." \
      --fill-condition "a dataset where ..." --raised-by "voice, chat 2026-11-30" \
      --model "Claude Opus 5.5" --session "<url>"
"""
import argparse, datetime, hashlib, json, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.environ.get("GAPS_REG", os.path.join(HERE, "gaps_v1.jsonl"))
NATIVE = os.environ.get("GAPS_NATIVE", os.path.join(HERE, "native.jsonl"))
NP = os.environ.get("GAPS_NP", os.path.join(HERE, "gaps_np.jsonl"))   # number-provenance rows (np_import.py)
VOID = None

def load():
    rows = []
    for p in (REG, NATIVE, NP):
        if os.path.exists(p):
            rows += [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
    return rows

def prov_date(r):
    p = r.get("provenance") or {}
    if p.get("provenance_mode") == "NATIVE": return p.get("written_at") or ""
    lo = p.get("line_origin") or {}
    return lo.get("date") or ""

def prov_models(r):
    p = r.get("provenance") or {}
    return p.get("model_from_trailer") or ([p["model"]] if p.get("model") else [])

FACETS = {
    "repo": lambda r: r["repo"],
    "tier": lambda r: r["tier"],
    "format": lambda r: r["source_format"],
    "state": lambda r: (r.get("native_state") or "VOID"),
    "kind": lambda r: (r.get("native_kind") or "VOID")[:40],
    "has_fill": lambda r: bool(r.get("fill_condition")),
    "mode": lambda r: (r.get("provenance") or {}).get("provenance_mode", "VOID"),
    "model": lambda r: ",".join(prov_models(r)) or "VOID",
    "month": lambda r: prov_date(r)[:7] or "VOID",
    "clustered": lambda r: bool(r.get("cluster")),
}

def matches(r, a):
    def inlist(val, spec): return spec is None or str(val) in spec.split(",")
    if not inlist(r["repo"], a.repo): return False
    if not inlist(r["tier"], a.tier): return False
    if a.format and r["source_format"] not in a.format.split(","): return False
    if a.state and (r.get("native_state") or "").lower() != a.state.lower(): return False
    if a.kind and a.kind.lower() not in (r.get("native_kind") or "").lower(): return False
    if a.has_fill and not r.get("fill_condition"): return False
    if a.no_fill and r.get("fill_condition"): return False
    if a.mode and FACETS["mode"](r) != a.mode: return False
    if a.model and not any(a.model.lower() in m.lower() for m in prov_models(r)):
        if not (a.model == "VOID" and not prov_models(r)): return False
    d = prov_date(r)
    if a.since and (not d or d < a.since): return False
    if a.until and (not d or d > a.until): return False
    if a.text and a.text.lower() not in (r["statement"] + " " + (r.get("heading") or "")).lower(): return False
    if a.cluster and r.get("cluster") != a.cluster: return False
    if a.path and a.path not in r["path"]: return False
    return True

def cmd_pull(a):
    rows = [r for r in load() if matches(r, a)]
    keys = {"date": prov_date, "repo": lambda r: (r["repo"], r["path"], r["line"] or 0),
            "tier": lambda r: r["tier"], "state": lambda r: r.get("native_state") or "~"}
    if a.sort: rows.sort(key=keys[a.sort], reverse=a.reverse)
    if a.limit: rows = rows[:a.limit]
    if a.fmt == "jsonl":
        for r in rows: print(json.dumps(r, ensure_ascii=False))
    elif a.fmt == "ids":
        for r in rows: print(r["id"])
    else:
        for r in rows:
            print(f'{r["id"]}  {r["tier"]}  {r["repo"]}/{r["path"]}:{r["line"] or "-"}  '
                  f'{prov_date(r)[:10] or "VOID"}  {",".join(prov_models(r)) or "VOID"}  '
                  f'{(r.get("native_state") or "")[:12]}\n    {r["statement"][:140].replace(chr(10)," ")}')
    print(f"# {len(rows)} rows", file=sys.stderr)

def cmd_facets(a):
    rows = load()
    for name, fn in FACETS.items():
        if a.only and name not in a.only.split(","): continue
        c = collections.Counter(fn(r) for r in rows)
        print(f"== {name}  ({len(c)} values)")
        for v, n in c.most_common(a.top): print(f"  {n:6d}  {v}")

def cmd_add(a):
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    st = a.statement.strip()
    if not st: sys.exit("statement required")
    r = {
        "id": "G-" + hashlib.sha256(f"{a.repo}|{a.path}|{now}|{st[:200]}".encode()).hexdigest()[:12],
        "repo": a.repo, "path": a.path or VOID, "line": a.line or VOID, "commit": VOID,
        "tier": "N", "source_format": "native_add", "heading": a.heading or VOID,
        "statement": st, "native_id": a.native_id or VOID, "native_state": a.state or VOID,
        "native_kind": a.kind or VOID, "native_fields": VOID,
        "fill_condition": a.fill_condition or VOID,
        "fill_condition_source": "written_at_add" if a.fill_condition else VOID,
        "dedupe_key": " ".join(st.lower().split()[:12]), "cluster": VOID,
        "queries": VOID, "watch": VOID, "search_state": VOID, "last_searched": VOID,
        "hits": VOID, "opens_next": VOID, "blocks": VOID, "blocked_by": VOID,
        "provenance": {
            "provenance_mode": "NATIVE",
            "written_at": now,
            "raised_by": a.raised_by or VOID,      # channel/context, never a personal name
            "model": a.model or VOID,
            "session": a.session or VOID,
            "source_context": a.source_context or VOID,
            "reconstructs": a.reconstructs or VOID,  # id of an older row this re-states, if any
        },
    }
    with open(NATIVE, "a", encoding="utf-8") as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(r["id"])

def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    global REG, NATIVE, NP
    REG, NATIVE, NP = (os.path.join(d, x) for x in ("r.jsonl", "n.jsonl", "np.jsonl"))
    base = {"repo": "R", "path": "p.md", "line": 3, "tier": "A", "source_format": "gap_id_block",
            "statement": "glacier loss unowned", "native_state": "unowned", "native_kind": "boundary-artifact",
            "fill_condition": "a code citing it", "cluster": None, "heading": None, "id": "G-1",
            "provenance": {"provenance_mode": "RECONSTRUCTED", "line_origin": {"date": "2026-09-01T00:00:00"},
                           "model_from_trailer": ["Claude Opus 5"]}}
    other = dict(base, id="G-2", repo="S", fill_condition=None, native_state=None, statement="other",
                 provenance={"provenance_mode": "RECONSTRUCTED", "line_origin": None, "model_from_trailer": None})
    open(REG, "w").write(json.dumps(base) + "\n" + json.dumps(other) + "\n")
    p = build_parser()
    def ids(argv):
        a = p.parse_args(["pull"] + argv); return [r["id"] for r in load() if matches(r, a)]
    checks = [
        (ids([]), ["G-1", "G-2"]),
        (ids(["--has-fill"]), ["G-1"]),
        (ids(["--no-fill"]), ["G-2"]),
        (ids(["--state", "UNOWNED"]), ["G-1"]),
        (ids(["--model", "opus 5"]), ["G-1"]),
        (ids(["--model", "VOID"]), ["G-2"]),
        (ids(["--since", "2026-08-01"]), ["G-1"]),
        (ids(["--text", "GLACIER"]), ["G-1"]),
        (ids(["--repo", "S"]), ["G-2"]),
    ]
    a = p.parse_args(["add", "--repo", "R", "--statement", "new gap", "--model", "X"])
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): cmd_add(a)
    nat = [r for r in load() if r["tier"] == "N"]
    checks.append((len(nat), 1))
    checks.append((nat[0]["provenance"]["provenance_mode"], "NATIVE"))
    checks.append((nat[0]["fill_condition"], None))   # empty stays VOID
    bad = [(i, got, want) for i, (got, want) in enumerate(checks) if got != want]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed" + (f" {bad}" if bad else ""))
    return 1 if bad else 0

def build_parser():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="cmd", required=True)
    q = s.add_parser("pull")
    for f in ("repo", "tier", "format", "state", "kind", "mode", "model", "since", "until",
              "text", "cluster", "path"):
        q.add_argument("--" + f)
    q.add_argument("--has-fill", action="store_true"); q.add_argument("--no-fill", action="store_true")
    q.add_argument("--sort", choices=["date", "repo", "tier", "state"])
    q.add_argument("--reverse", action="store_true"); q.add_argument("--limit", type=int)
    q.add_argument("--fmt", choices=["table", "jsonl", "ids"], default="table")
    f = s.add_parser("facets"); f.add_argument("--only"); f.add_argument("--top", type=int, default=20)
    ad = s.add_parser("add")
    for x in ("repo", "path", "heading", "statement", "native-id", "state", "kind", "fill-condition",
              "raised-by", "model", "session", "source-context", "reconstructs"):
        ad.add_argument("--" + x, required=(x in ("repo", "statement")))
    ad.add_argument("--line", type=int)
    s.add_parser("selftest")
    return p

if __name__ == "__main__":
    a = build_parser().parse_args()
    if a.cmd == "selftest": sys.exit(selftest())
    {"pull": cmd_pull, "facets": cmd_facets, "add": cmd_add}[a.cmd](a)
