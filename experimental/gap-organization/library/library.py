#!/usr/bin/env python3
"""
library -- every study a search pulls, kept and read for gems across domains.

Status: v0, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Principle (operator):
pulling a study costs energy, so nothing pulled is waste; the library keeps every pulled
work, whether it filled its gap or not, and is read to pull out gems of information across
many domains. Implemented: catalog.jsonl, one entry per distinct work, built from every
search run (candidates.json + term_only.json) and every manual pass (evidence.jsonl), with
the gaps that pulled it, the possible ways of recycling (reuse.py), and gem slots.
Rebuilding refreshes the catalog fields and NEVER touches a filled gem or a reader note.
NOT established: any gem (all slots start empty); that a listed recycling route is right.

Entry
  lib_id · key (doi / url / title) · title · url · date · language · sources · first_seen
  pulled_for[]          {fill_key, as: CANDIDATE | TERM_ONLY | MANUAL, read_depth}
  possible_recycling[]  from search/reuse/<run>.json: other gaps it could feed, with reason
  gems[]                written by a reader (person or model), kept across rebuilds:
                        {lens, domain, gem, quote, location, read_depth, tag, by, date, feeds[]}
  lenses_read[]         which lenses a reader has run on it (an unread lens is not "no gem")
  reader_notes          free text, kept across rebuilds
stdlib only.   python3 library.py build   ·   python3 library.py stats   ·   python3 library.py selftest
"""
import glob, hashlib, json, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
GO = os.path.dirname(HERE)
CAT = os.path.join(HERE, "catalog.jsonl")
KEEP = ("gems", "lenses_read", "reader_notes")          # reader-owned; a rebuild never touches these
LENSES = ["goal", "prevention", "safety", "security", "formulation", "how-to-utilize",
          "what is absent here", "mechanism (shape, not topic)", "instrument / measurement",
          "scope (who, where, when it holds)"]
DEPTH = {"SNIPPET": 1, "SNIPPET (title only)": 1, "PRESS_RELEASE": 2, "ABSTRACT": 3, "FULL_TEXT": 4}

def norm_key(doi=None, url=None, title=None):
    if doi: return "doi:" + doi.lower().strip()
    if url:
        u = url.lower().strip()
        if "doi.org/" in u: return "doi:" + u.split("doi.org/", 1)[1]
        return "url:" + u
    return "title:" + " ".join((title or "").lower().split())

def lib_id(key): return "L-" + hashlib.sha256(key.encode()).hexdigest()[:12]

def collect(go=GO):
    items = []
    for run in sorted(glob.glob(os.path.join(go, "search", "weekly", "*"))):
        name = os.path.basename(run)
        p = os.path.join(run, "candidates.json")
        if os.path.exists(p):
            for c in json.load(open(p, encoding="utf-8")).get("candidates", []):
                w = c.get("work") or {}
                items.append({"key": norm_key(w.get("doi"), w.get("url"), w.get("title")), "title": w.get("title"),
                              "url": w.get("url"), "date": w.get("date"), "language": w.get("language"),
                              "sources": c.get("sources") or [], "run": name,
                              "pull": {"fill_key": c.get("fill_key"), "as": "CANDIDATE",
                                       "read_depth": c.get("read_depth")}})
        p = os.path.join(run, "term_only.json")
        if os.path.exists(p):
            for r in json.load(open(p, encoding="utf-8")).get("rows", []):
                doi = r.get("work") if (r.get("work") or "").startswith("10.") else None
                items.append({"key": norm_key(doi, r.get("url"), r.get("title")), "title": r.get("title"),
                              "url": r.get("url"), "date": None, "language": None, "sources": [], "run": name,
                              "pull": {"fill_key": r.get("fill_key"), "as": "TERM_ONLY", "read_depth": "SNIPPET"}})
    for p in sorted(glob.glob(os.path.join(go, "search", "manual", "*", "evidence.jsonl"))):
        name = os.path.basename(os.path.dirname(p))
        for l in open(p, encoding="utf-8"):
            if not l.strip(): continue
            e = json.loads(l)
            items.append({"key": norm_key(None, e.get("url"), e.get("title")), "title": e.get("title"),
                          "url": e.get("url"), "date": e.get("date"), "language": e.get("lang"),
                          "sources": ["manual"], "run": name,
                          "pull": {"fill_key": e.get("fill_key"), "as": "MANUAL", "read_depth": e.get("read_depth")}})
    recyc = collections.defaultdict(list)
    for p in sorted(glob.glob(os.path.join(go, "search", "reuse", "*.json"))):
        for r in json.load(open(p, encoding="utf-8")).get("rows", []):
            w = r.get("work") or ""
            k = norm_key(w if w.startswith("10.") else None, r.get("url"), r.get("title"))
            for f in r.get("possible_recycling", []):
                if f["fill_key"] not in [x["fill_key"] for x in recyc[k]]:
                    recyc[k].append({"fill_key": f["fill_key"], "tier": f.get("tier"),
                                     "reason": f.get("phrase") or f.get("shared")})
    return items, recyc

def build(old, items, recyc):
    lib = collections.OrderedDict()
    for it in items:
        k = it["key"]
        e = lib.get(k)
        if e is None:
            e = lib[k] = {"lib_id": lib_id(k), "key": k, "title": it["title"], "url": it["url"],
                          "date": it["date"], "language": it["language"], "sources": [],
                          "first_seen": it["run"], "pulled_for": [], "possible_recycling": [],
                          "gems": [], "lenses_read": [], "reader_notes": None}
        for f in ("title", "url", "date", "language"):
            if not e[f] and it[f]: e[f] = it[f]
        for s in it["sources"]:
            if s not in e["sources"]: e["sources"].append(s)
        if it["pull"] not in e["pulled_for"]: e["pulled_for"].append(it["pull"])
    for k, e in lib.items():
        e["possible_recycling"] = recyc.get(k, [])
        e["max_read_depth"] = max((p.get("read_depth") or "SNIPPET" for p in e["pulled_for"]),
                                  key=lambda d: DEPTH.get(d, 0))
        if k in old:
            for f in KEEP: e[f] = old[k].get(f, e[f])
    for k, e in old.items():                 # never drop an entry a reader has worked on
        if k not in lib and (e.get("gems") or e.get("lenses_read") or e.get("reader_notes")):
            lib[k] = dict(e, note_kept="no longer produced by any run; kept because a reader worked on it")
    return list(lib.values())

def load(path=CAT):
    if not os.path.exists(path): return {}
    return {e["key"]: e for e in (json.loads(l) for l in open(path, encoding="utf-8") if l.strip())}

def stats(entries):
    return {"entries": len(entries),
            "pulled_as": collections.Counter(p["as"] for e in entries for p in e["pulled_for"]),
            "with_possible_recycling": sum(1 for e in entries if e["possible_recycling"]),
            "with_gems": sum(1 for e in entries if e["gems"]),
            "lenses_read_total": sum(len(e["lenses_read"]) for e in entries),
            "max_read_depth": collections.Counter(e["max_read_depth"] for e in entries)}

def selftest():
    items = [
        {"key": "doi:10.1/a", "title": "A", "url": None, "date": "2026-11-01", "language": "en", "sources": ["crossref"],
         "run": "r1", "pull": {"fill_key": "K1", "as": "CANDIDATE", "read_depth": "ABSTRACT"}},
        {"key": "doi:10.1/a", "title": "A", "url": "https://doi.org/10.1/a", "date": None, "language": None,
         "sources": ["hal"], "run": "r2", "pull": {"fill_key": "K2", "as": "TERM_ONLY", "read_depth": "SNIPPET"}},
        {"key": "title:b", "title": "B", "url": None, "date": None, "language": None, "sources": [], "run": "r1",
         "pull": {"fill_key": "K1", "as": "TERM_ONLY", "read_depth": "SNIPPET"}}]
    old = {"doi:10.1/a": {"gems": [{"lens": "prevention", "gem": "x"}], "lenses_read": ["prevention"], "reader_notes": "n"},
           "title:gone": {"key": "title:gone", "gems": [{"lens": "goal", "gem": "y"}], "lenses_read": [], "reader_notes": None}}
    out = {e["key"]: e for e in build(old, items, {"title:b": [{"fill_key": "K9", "tier": "A", "reason": ["w1", "w2"]}]})}
    checks = [
        (len(out), 3),                                                    # 2 works + 1 kept for its gem
        (len(out["doi:10.1/a"]["pulled_for"]), 2),                       # both runs' pulls kept on one entry
        (out["doi:10.1/a"]["sources"], ["crossref", "hal"]),
        (out["doi:10.1/a"]["gems"][0]["gem"], "x"),                      # a rebuild never touches a gem
        (out["doi:10.1/a"]["url"], "https://doi.org/10.1/a"),            # missing field filled from a later pull
        (out["doi:10.1/a"]["max_read_depth"], "ABSTRACT"),
        (out["title:b"]["possible_recycling"][0]["fill_key"], "K9"),
        ("note_kept" in out["title:gone"], True),                        # worked-on entry never dropped
        (norm_key(None, "https://doi.org/10.5/X"), "doi:10.5/x"),        # doi url and doi agree
    ]
    bad = [(i, g, w) for i, (g, w) in enumerate(checks) if g != w]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed" + (f" {bad}" if bad else ""))
    return 1 if bad else 0

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "selftest": sys.exit(selftest())
    if cmd == "stats": print(json.dumps(stats(list(load().values())), default=dict, indent=1)); sys.exit(0)
    items, recyc = collect()
    entries = build(load(), items, recyc)
    with open(CAT, "w", encoding="utf-8") as f:
        for e in entries: f.write(json.dumps(e, ensure_ascii=False) + "\n")
    print(json.dumps(stats(entries), default=dict))
