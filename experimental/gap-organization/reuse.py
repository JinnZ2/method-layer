#!/usr/bin/env python3
"""
reuse -- recycle what a search pulled and did not use: which OTHER gaps could it feed?

Status: v0, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Principle (operator,
2026-11-30): every pull cost energy; an out-of-scope result is not waste, it is a
measurement whose use has not been found yet -- read it for what it can feed.
Implemented: for every TERM_ONLY row and every candidate an audit REJECTED in a run folder,
match its title against every other gap's query vocabulary (fill_conditions.jsonl, plus
LIVE non-INTERNAL rows of fill_conditions_bc.jsonl) and list the gaps it could feed, with
the shared words shown as the reason. NOT established: that any listed work bears on any
listed gap (title words only, read depth SNIPPET); relevance is not ranked beyond the
declared score. A reuse row is a CANDIDATE for its target gap at most, never FILLED; the
audit decides, as for any candidate.

Match rule (declared)
  vocab       per gap: words of queries_en + English term-set terms (tier A) or queries_en (B/C)
  weight      idf over gap vocabularies: log(N_gaps / gaps containing the word)
  rare        a word in at most max(2, 1% of gaps) gap vocabularies AND in at most 2% of the
              pulled titles of the run; a phrase match needs 2+ words (one word changes
              sense across fields: lignin "liquefaction" is not soil liquefaction) (rare among gaps is not rare in the literature:
              "large language" is in few gap rows and hundreds of titles)
  possible_recycling  >= 2 shared RARE words, or a whole query phrase in the title; the gap the work
              was pulled for is excluded; top 5 by summed idf of the shared words
stdlib only.
  python3 reuse.py RUN_DIR [--audit search/audit.jsonl] [--out search/reuse/<run>.json]
  python3 reuse.py selftest
"""
import argparse, collections, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = 5
STOP = set("""a an the of to in on for and or but not no is are was were be been it its this that with as by at from into
than then so such can may will have has had we our their there what which who when where why how all any each more most
other same only also both via using use used based new study analysis approach model models data results effect effects
case review toward towards under over between among within without after before during""".split())

def words(s):
    return [w for w in re.findall(r"[a-z][a-z\-]{2,}", (s or "").lower()) if w not in STOP]

def gap_vocab(fill_a, fill_bc):
    vocab, phrases, tier = {}, {}, {}
    for r in fill_a:
        k = r["fill_key"]
        qs = [q for q in (r.get("queries_en") or []) if q]
        for s in (r.get("native_terms") or {}).values():
            qs += [q for q in s.get("en", []) if q]
        vocab[k] = set(w for q in qs for w in words(q)); phrases[k] = [q.lower() for q in qs if " " in q.strip()]
        tier[k] = "A"
    for r in fill_bc:
        if r.get("triage") != "LIVE" or not r.get("queries_en"): continue
        k = r["fill_key"]
        vocab[k] = set(w for q in r["queries_en"] for w in words(q)); phrases[k] = []
        tier[k] = r.get("tier")
    df = collections.Counter(w for v in vocab.values() for w in v)
    n = max(len(vocab), 1)
    idf = {w: math.log(n / c) for w, c in df.items()}
    rare = {w for w, c in df.items() if c <= max(2, 0.01 * n)}
    return vocab, phrases, tier, (idf, rare)

def possible_recycling(title, pulled_for, vocab, phrases, tier, weights, common=frozenset()):
    idf, rare = weights
    tw = set(words(title)); tl = (title or "").lower(); out = []
    for k, v in vocab.items():
        if k == pulled_for: continue
        shared = sorted(tw & v)
        score = round(sum(idf.get(w, 0) for w in shared), 2)
        phrase = next((p for p in phrases.get(k, []) if p in tl), None)
        if phrase or len([w for w in shared if w in rare and w not in common]) >= 2:
            out.append({"fill_key": k, "tier": tier.get(k), "shared": shared, "phrase": phrase, "score": score})
    out.sort(key=lambda x: (-(x["phrase"] is not None), -x["score"], x["fill_key"]))
    return out[:TOP]

def pulled_items(run_dir, audit_path):
    items = []
    p = os.path.join(run_dir, "term_only.json")
    if os.path.exists(p):
        for r in json.load(open(p, encoding="utf-8")).get("rows", []):
            items.append({"work": r.get("work"), "url": r.get("url"), "title": r.get("title"),
                          "pulled_for": r.get("fill_key"), "why_not_used": "TERM_ONLY"})
    rej = {}
    if audit_path and os.path.exists(audit_path):
        for l in open(audit_path, encoding="utf-8"):
            try: a = json.loads(l)
            except ValueError: continue
            if a.get("decision") == "reject": rej[a.get("candidate_id")] = a.get("reason")
    p = os.path.join(run_dir, "candidates.json")
    if os.path.exists(p) and rej:
        for c in json.load(open(p, encoding="utf-8")).get("candidates", []):
            if c.get("candidate_id") in rej:
                w = c.get("work") or {}
                items.append({"work": (w.get("key") or w.get("doi") or w.get("url")) if isinstance(w, dict) else w,
                              "url": w.get("url") if isinstance(w, dict) else None,
                              "title": w.get("title") if isinstance(w, dict) else None,
                              "pulled_for": c.get("fill_key"),
                              "why_not_used": "AUDIT_REJECT: " + str(rej[c["candidate_id"]])})
    return items

def run(run_dir, fill_a, fill_bc, audit_path=None):
    vocab, phrases, tier, idf = gap_vocab(fill_a, fill_bc)
    rows, seen = [], set()
    items = pulled_items(run_dir, audit_path)
    tdf = collections.Counter(w for it in items for w in set(words(it["title"])))
    common = frozenset(w for w, c in tdf.items() if c > 0.02 * max(len(items), 1))
    by_work = collections.OrderedDict()
    for it in items:                       # one row per work; every gap that pulled it is kept
        w = by_work.setdefault(it["work"] or it["title"], dict(it, pulled_for=[], why_not_used=[]))
        if it["pulled_for"] not in w["pulled_for"]:
            w["pulled_for"].append(it["pulled_for"]); w["why_not_used"].append(it["why_not_used"])
    for it in by_work.values():
        feeds = []
        for f in possible_recycling(it["title"], None, vocab, phrases, tier, idf, common):
            if f["fill_key"] not in it["pulled_for"]: feeds.append(f)
        rows.append(dict(it, measured=it["title"], read_depth="SNIPPET (title only)",
                         possible_recycling=feeds, state="REUSE_CANDIDATE" if feeds else "NO_REUSE_FOUND"))
    fed = collections.Counter(f["fill_key"] for r in rows for f in r["possible_recycling"])
    return {"status": "PROPOSED; title-word matches only, read depth SNIPPET; a reuse row is at most a "
                      "CANDIDATE for its target gap, the audit decides",
            "tool": "reuse.py v0", "run": os.path.basename(os.path.normpath(run_dir)),
            "match_rule": {"min_shared_rare": 2, "rare": "df <= max(2, 1% of gaps)", "top": TOP, "phrase_match": True},
            "counts": {"pulled_not_used_rows": len(items), "distinct_works": len(rows),
                       "with_reuse": sum(1 for r in rows if r["possible_recycling"]),
                       "gaps_fed": len(fed), "fed_by_tier": collections.Counter(tier.get(k) for k in fed)},
            "gaps_most_fed": fed.most_common(15), "rows": rows}

def selftest():
    fa = [{"fill_key": "A1", "queries_en": ["reservoir sedimentation storage loss"], "native_terms": {}},
          {"fill_key": "A2", "queries_en": ["glacier subglacial water pressure"], "native_terms": {}},
          {"fill_key": "A3", "queries_en": ["mediation coercion consent"], "native_terms": {}}]
    fb = [{"fill_key": "B1", "triage": "LIVE", "tier": "B", "queries_en": ["sediment reservoir dredging"]},
          {"fill_key": "B2", "triage": "DUPLICATE", "tier": "B", "queries_en": ["reservoir storage"]}]
    v, p, t, idf = gap_vocab(fa, fb)
    checks = []
    f = possible_recycling("Reservoir sedimentation reduces storage in dams", "A3", v, p, t, idf)
    checks.append(("A1" in [x["fill_key"] for x in f], True))                    # feeds another gap
    checks.append(("B2" in v, False))                                            # DUPLICATE rows not used
    f2 = possible_recycling("Reservoir sedimentation storage loss in Kansas", "A1", v, p, t, idf)
    checks.append(("A1" in [x["fill_key"] for x in f2], False))                  # own gap excluded
    f3 = possible_recycling("Vaccine syringe supply chain", "A1", v, p, t, idf)
    checks.append((f3, []))                                                      # no shared words, no reuse
    f4 = possible_recycling("Glacier retreat in Peru", "A3", v, p, t, idf)
    checks.append(([x["fill_key"] for x in f4], []))                             # one shared word is not enough
    f5 = possible_recycling("Reservoir sedimentation reduces storage in dams", "A3", v, p, t, idf,
                    frozenset({"reservoir", "sedimentation", "storage"}))
    checks.append(("A1" in [x["fill_key"] for x in f5], False))                  # words common in titles don't count
    bad = [(i, g, w) for i, (g, w) in enumerate(checks) if g != w]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed" + (f" {bad}" if bad else ""))
    return 1 if bad else 0

if __name__ == "__main__":
    if sys.argv[1:2] == ["selftest"]: sys.exit(selftest())
    ap = argparse.ArgumentParser(); ap.add_argument("run_dir")
    ap.add_argument("--audit", default=os.path.join(HERE, "search", "audit.jsonl")); ap.add_argument("--out")
    a = ap.parse_args()
    load = lambda f: [json.loads(l) for l in open(os.path.join(HERE, f), encoding="utf-8") if l.strip()] \
        if os.path.exists(os.path.join(HERE, f)) else []
    res = run(a.run_dir, load("fill_conditions.jsonl"), load("fill_conditions_bc.jsonl"), a.audit)
    out = a.out or os.path.join(HERE, "search", "reuse", res["run"] + ".json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=dict)
    print(json.dumps({"out": os.path.relpath(out, HERE), **res["counts"]}, default=dict))
