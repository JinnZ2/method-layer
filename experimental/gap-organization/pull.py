#!/usr/bin/env python3
"""
pull -- which way the evidence on each gap is leaning.

Status: v0, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Implemented: per-gap counts
by direction, split by lane (AUDITED from search/audit.jsonl vs PROPOSED readings from
search/manual/*/evidence.jsonl) and by read depth; a lean per lane. NOT established: that any
PROPOSED reading is right (no person has audited them); that the lean is a probability of
anything beyond "share of directional evidence pointing toward fill, with a flat prior".

Rules
  lanes never pooled          AUDITED and PROPOSED are reported side by side, never added
  depths never pooled         counts are kept per read depth; the lean line names its depths
  window                      only in_window == true counts; null/false listed, not counted
  directions                  TOWARD_FILL (extent FULL = 1, PARTIAL = 0.5) · CONFIRMS_OPEN = 1 against
                              BOUNDS / ORTHOGONAL / unassessed: listed, not in the lean
  lean                        (toward + 1) / (toward + against + 2)   flat prior, same form as the
                              hypothesis engine's beta in curly-octo-happiness
  INFERENCE route             its own column; never in the lean
  audit mapping               FILLED → TOWARD_FILL FULL · PARTIAL → TOWARD_FILL PARTIAL ·
                              MEASURED_ABSENT → CONFIRMS_OPEN · reject → not counted (listed)

stdlib only.  usage: python3 pull.py [--fill-key K] [--json]   ·   python3 pull.py selftest
"""
import argparse, collections, glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(HERE, "search", "audit.jsonl")
MANUAL = os.path.join(HERE, "search", "manual", "*", "evidence.jsonl")
AUDIT_MAP = {"FILLED": ("TOWARD_FILL", "FULL"), "PARTIAL": ("TOWARD_FILL", "PARTIAL"),
             "MEASURED_ABSENT": ("CONFIRMS_OPEN", None)}

def _jsonl(path):
    if not os.path.exists(path): return []
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]

def load(audit=AUDIT, manual=MANUAL):
    ev = []
    for a in _jsonl(audit):
        d = AUDIT_MAP.get(a.get("decision"))
        ev.append({"lane": "AUDITED", "fill_key": a.get("fill_key"), "id": a.get("candidate_id"),
                   "direction": d[0] if d else None, "extent": d[1] if d else None,
                   "read_depth": a.get("read_depth") or "UNDECLARED", "in_window": True,
                   "route": a.get("route"), "decision": a.get("decision")})
    for p in sorted(glob.glob(manual)):
        for e in _jsonl(p):
            ev.append({"lane": "PROPOSED", "fill_key": e.get("fill_key"), "id": e.get("ev_id"),
                       "direction": e.get("reading_proposed"), "extent": e.get("extent"),
                       "read_depth": e.get("read_depth") or "UNDECLARED", "in_window": e.get("in_window"),
                       "route": e.get("route"), "source_file": os.path.relpath(p, HERE)})
    return ev

def pull(ev):
    out = collections.defaultdict(lambda: {"AUDITED": None, "PROPOSED": None})
    groups = collections.defaultdict(list)
    for e in ev: groups[(e["fill_key"], e["lane"])].append(e)
    for (k, lane), es in groups.items():
        by_depth = collections.defaultdict(lambda: collections.Counter())
        toward = against = 0.0
        listed = []
        for e in es:
            if e["in_window"] is not True:
                listed.append((e["id"], "not counted: in_window " + str(e["in_window"]))); continue
            if e.get("route") == "INFERENCE":
                by_depth[e["read_depth"]]["INFERENCE"] += 1; continue
            d = e["direction"]
            if d == "TOWARD_FILL":
                w = 1.0 if e.get("extent") == "FULL" else 0.5
                toward += w; by_depth[e["read_depth"]]["TOWARD_FILL_" + (e.get("extent") or "PARTIAL")] += 1
            elif d == "CONFIRMS_OPEN":
                against += 1; by_depth[e["read_depth"]]["CONFIRMS_OPEN"] += 1
            else:
                by_depth[e["read_depth"]][d or "UNASSESSED"] += 1
                if e.get("decision") == "reject": listed.append((e["id"], "reject"))
        n = toward + against
        out[k][lane] = {
            "toward": toward, "against": against,
            "lean": round((toward + 1) / (n + 2), 2) if n else None,
            "depths": sorted(by_depth), "by_depth": {d: dict(c) for d, c in by_depth.items()},
            "listed_not_counted": listed,
        }
    return dict(out)

def fmt(res):
    lines = []
    for k in sorted(res):
        lines.append(k)
        for lane in ("AUDITED", "PROPOSED"):
            r = res[k][lane]
            if r is None: lines.append(f"  {lane:8} none"); continue
            lean = "VOID (no directional evidence in window)" if r["lean"] is None else \
                   f'{r["lean"]}  (toward {r["toward"]}, against {r["against"]}; depths {", ".join(r["depths"]) or "-"})'
            lines.append(f"  {lane:8} lean {lean}")
            for d, c in r["by_depth"].items(): lines.append(f"           {d:14} {c}")
            for i, why in r["listed_not_counted"]: lines.append(f"           listed  {i}: {why}")
    return "\n".join(lines)

def selftest():
    ev = [
        {"lane": "PROPOSED", "fill_key": "K", "id": "a", "direction": "TOWARD_FILL", "extent": "FULL", "read_depth": "FULL_TEXT", "in_window": True},
        {"lane": "PROPOSED", "fill_key": "K", "id": "b", "direction": "TOWARD_FILL", "extent": "PARTIAL", "read_depth": "ABSTRACT", "in_window": True},
        {"lane": "PROPOSED", "fill_key": "K", "id": "c", "direction": "CONFIRMS_OPEN", "extent": None, "read_depth": "ABSTRACT", "in_window": True},
        {"lane": "PROPOSED", "fill_key": "K", "id": "d", "direction": "TOWARD_FILL", "extent": "FULL", "read_depth": "SNIPPET", "in_window": False},
        {"lane": "PROPOSED", "fill_key": "K", "id": "e", "direction": "BOUNDS", "extent": None, "read_depth": "PRESS_RELEASE", "in_window": True},
        {"lane": "PROPOSED", "fill_key": "K", "id": "f", "direction": "TOWARD_FILL", "extent": "FULL", "read_depth": "ABSTRACT", "in_window": True, "route": "INFERENCE"},
        {"lane": "AUDITED", "fill_key": "K", "id": "g", "direction": "TOWARD_FILL", "extent": "FULL", "read_depth": "FULL_TEXT", "in_window": True},
        {"lane": "PROPOSED", "fill_key": "J", "id": "h", "direction": "BOUNDS", "extent": None, "read_depth": "ABSTRACT", "in_window": True},
    ]
    r = pull(ev)
    p, a = r["K"]["PROPOSED"], r["K"]["AUDITED"]
    checks = [
        (p["toward"], 1.5), (p["against"], 1.0), (p["lean"], round(2.5 / 4.5, 2)),   # partial = 0.5; flat prior
        (len(p["listed_not_counted"]), 1),                                               # out of window listed
        (p["by_depth"]["ABSTRACT"].get("INFERENCE"), 1),                                 # inference own column
        (p["by_depth"]["PRESS_RELEASE"].get("BOUNDS"), 1),                               # bounds listed, not in lean
        (a["lean"], round(2 / 3, 2)),                                                    # lanes not pooled
        (r["J"]["PROPOSED"]["lean"], None),                                              # only BOUNDS → VOID
    ]
    bad = [(i, g, w) for i, (g, w) in enumerate(checks) if g != w]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed" + (f" {bad}" if bad else ""))
    return 1 if bad else 0

if __name__ == "__main__":
    if sys.argv[1:2] == ["selftest"]: sys.exit(selftest())
    ap = argparse.ArgumentParser(); ap.add_argument("--fill-key"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = pull([e for e in load() if not a.fill_key or e["fill_key"] == a.fill_key])
    print(json.dumps(res, indent=1) if a.json else fmt(res))
