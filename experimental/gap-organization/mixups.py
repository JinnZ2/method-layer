#!/usr/bin/env python3
"""
mixups -- the weekly search's own mix-ups, kept as a test: can a check tell a wrong word from a
strange place?

Status: v0, co-authored (Claude with JinnZ2), 2026-12-31. Implemented: 24 real rows of the weekly runs
(fixtures/gap_mixups/items.jsonl), each with the query that pulled it, the sense that was wanted, the
sense that was there, and a label; a run of the search's own offline stage over them; three plain
checks scored against the labels; a scorer for anyone else's answers. NOT established: the labels
(one reader, Claude, at the read depth written on each row, no full text); that 24 rows stand for
the rest; any check that separates the kinds. stdlib only.

  WORD_ONLY    same word, a different thing in the world       cascada: a waterfall, not a chain of hazards
  SAME_SHAPE   another field, but the relation is there        a drug's side effect treated with a second drug
  REAL_LINK    the right meaning where nobody was looking      a frog losing its marsh to silt
  DIRECT       the right meaning in the expected place         aftershocks of a named earthquake (control)
  CANT_TELL    the part read does not settle it                "cascade threat", never explained

What it is for. A check that only compares words throws SAME_SHAPE and REAL_LINK out together with
WORD_ONLY. So the thing to measure is a pair: how many WORD_ONLY it holds back, and how many of the
other kinds it holds back with them. Held back never means dropped: the row stays readable, with its reason.

  python3 mixups.py questions               the 24 rows without labels, to answer
  python3 mixups.py score ANSWERS.jsonl     {"n": 1, "label": "..."} per line, against the labels
  python3 mixups.py checks                  three plain checks, scored
  python3 mixups.py selftest
The labels sit in the same public file as the rows. An answer from someone who could open it is not blind.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gap_search as g

ITEMS = os.path.join(HERE, "fixtures", "gap_mixups", "items.jsonl")
LABELS = ("WORD_ONLY", "SAME_SHAPE", "REAL_LINK", "DIRECT", "CANT_TELL")
ASKED = ("n", "title", "excerpt", "query", "lang", "sense_wanted")

def load(path=ITEMS):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]

def text(it): return it["title"] + " . " + it["excerpt"]

# ------------------------------------------------------------------ three plain checks: KEEP | HOLD
def near(it):
    """KEEP if the query's words stand together somewhere: a stretch no longer than the query + 1 word"""
    want = [t for _, t in g.terms_of(it["query"])]
    toks = re.findall(r"[^\W_]+", g.norm(text(it)))
    span = len(it["query"].split()) + 1
    return "KEEP" if any(all(g.word_hit(t, set(toks[i:i + span])) for t in want) for i in range(len(toks))) else "HOLD"

def in_title(it):
    """KEEP if every query word is in the title"""
    return "KEEP" if g.match(it["query"], it["title"])[0] else "HOLD"

def gate(it):
    """what the scope gate said when the row was found, for its best gap; it never ran on non-English rows"""
    said = set(it["tool_said"].values())
    return "NOT_APPLIED" if said == {"NOT_APPLIED_CROSS_LANGUAGE"} else "HOLD" if said == {"TERM_ONLY"} else "KEEP"

CHECKS = {"words stand together": near, "words in the title": in_title, "scope gate (as run)": gate}

def score_checks(items):
    out = {}
    for name, f in CHECKS.items():
        t = out[name] = {k: {"KEEP": 0, "HOLD": 0, "NOT_APPLIED": 0} for k in LABELS}
        for it in items: t[it["label"]][f(it)] += 1
    return out

def separates(t):
    """a check separates the kinds when it holds every WORD_ONLY row and keeps every row that carries the
    meaning. CANT_TELL rows count for neither side."""
    good = [t[k] for k in ("SAME_SHAPE", "REAL_LINK", "DIRECT")]
    return t["WORD_ONLY"]["KEEP"] == t["WORD_ONLY"]["NOT_APPLIED"] == 0 and all(x["HOLD"] == x["NOT_APPLIED"] == 0 for x in good)

# ------------------------------------------------------------------ the search itself, run over the rows
def through_the_search(items, workdir):
    """each row as one saved OpenAlex answer to its own query → the real offline stage. Returns
    n → (file it ended in, row)"""
    snap = os.path.join(workdir, "snapshots"); os.makedirs(os.path.join(snap, "openalex"))
    recs = [{"fill_key": f"MIX-{it['n']:02d}", "applies_to": ["X"], "languages": [it["lang"]], "term_sets": ["t"],
             "native_terms": {"t": {it["lang"]: [it["query"]]}}, "queries_en": [], "measurand": it["sense_wanted"],
             "scope": "", "native_terms_status": "VERIFY_NATIVE", "routes": ["STUDY"]} for it in items]
    by_q = {}
    for it in items: by_q.setdefault((it["lang"], it["query"]), []).append(it)
    entries = []
    for (lang, q), its in sorted(by_q.items()):
        body = json.dumps({"meta": {"count": len(its)}, "results": [
            {"id": it["work"], "doi": it["work"] if it["work"].startswith("10.") else None, "title": it["title"],
             "abstract_inverted_index": {w: [i for i, x in enumerate(it["excerpt"].split()) if x == w] for w in set(it["excerpt"].split())},
             "publication_date": it["run"], "language": lang, "type": "article"} for it in its]}, ensure_ascii=False).encode()
        k = g.qid("openalex", lang, q); f = f"openalex/{k}.json"
        with open(os.path.join(snap, f), "wb") as fh: fh.write(body)
        entries.append({"qid": k, "source": "openalex", "lang": lang, "text": q, "kinds": ["native_terms.t"], "state": "SAVED",
                        "fill_keys": [r["fill_key"] for r in recs if r["native_terms"]["t"] == {lang: [q]}], "file": f, "sha256": g.sha(body)})
    with open(os.path.join(snap, "manifest.json"), "w", encoding="utf-8") as fh:
        fh.write(g.dumps({"since": "2026-11-01", "until": "2026-12-31", "openalex": "RUN", "entries": entries}))
    out = os.path.join(workdir, "out"); g.offline(recs, snap, out)
    L = lambda n: json.load(open(os.path.join(out, n), encoding="utf-8"))
    rows = {}
    for name, rs in (("candidates.json", L("candidates.json")["candidates"]), ("seen_again.json", L("seen_again.json")["rows"]),
                     ("term_only.json", [dict(r, work={"key": r["work"]}) for r in L("term_only.json")["rows"]])):
        for r in rs: rows[(r["fill_key"], r["work"]["key"])] = (name, r)
    return {it["n"]: rows.get((f"MIX-{it['n']:02d}", it["work"])) for it in items}

def score(items, answers):
    a = {x["n"]: x.get("label") for x in answers}
    table = {k: {} for k in LABELS}
    for it in items:
        got = a.get(it["n"], "VOID"); got = got if got in LABELS else "VOID"
        table[it["label"]][got] = table[it["label"]].get(got, 0) + 1
    ok = sum(1 for it in items if a.get(it["n"]) == it["label"])
    meaning = [it for it in items if it["label"] in ("SAME_SHAPE", "REAL_LINK", "DIRECT")]
    return {"agree": ok, "of": len(items), "label → answer": table,
            "meaning thrown out as WORD_ONLY": [it["n"] for it in meaning if a.get(it["n"]) == "WORD_ONLY"],
            "WORD_ONLY let through": [it["n"] for it in items if it["label"] == "WORD_ONLY" and a.get(it["n"]) in ("SAME_SHAPE", "REAL_LINK", "DIRECT")],
            "note": "agreement with one reader's labels, not correctness; report the two lists, not the total alone"}

def table(items):
    res = score_checks(items); L = [f"{'check':22} " + " ".join(f"{k:>12}" for k in LABELS) + "   separates"]
    for name, t in res.items():
        cell = lambda x: f"{x['KEEP']}/{sum(x.values())}" + (f" ({x['NOT_APPLIED']} n/a)" if x["NOT_APPLIED"] else "")
        L.append(f"{name:22} " + " ".join(f"{cell(t[k]):>12}" for k in LABELS) + f"   {'yes' if separates(t) else 'NO'}")
    return "\n".join(["kept / all, per kind"] + L)

def selftest():
    import tempfile, shutil
    items = load(); checks = []
    def ck(n, got, want): checks.append((n, got, want))
    ck("numbered 1..n, once each", [it["n"] for it in items], list(range(1, len(items) + 1)))
    ck("known labels only", {it["label"] for it in items} <= set(LABELS), True)
    ck("every kind is there", {it["label"] for it in items}, set(LABELS))
    ck("read depth said, never FULL_TEXT", {it["read_depth"] for it in items} <= {"ABSTRACT", "SNIPPET"}, True)
    ck("an empty excerpt is a SNIPPET, and only that", [it["n"] for it in items if (it["excerpt"] == "") != (it["read_depth"] == "SNIPPET")], [])
    ck("the search still pulls every row", [it["n"] for it in items if not g.match(it["query"], text(it))[0]], [])
    d = tempfile.mkdtemp()
    try: found = through_the_search(items, d)
    finally: shutil.rmtree(d, ignore_errors=True)
    ck("no row is dropped silently: each is in a file the reader can open", [n for n, r in found.items() if r is None], [])
    ck("no candidate row claims its sense was checked", sorted({r[1]["sense"]["state"] for r in found.values() if r and r[0] != "term_only.json"}), ["NOT_CHECKED"])
    ck("other-language rows stay candidates, marked as without a scope check",
       [it["n"] for it in items if it["lang"] != "en" and (found[it["n"]][0], found[it["n"]][1]["sense"]["scope_gate_applied"]) != ("candidates.json", False)], [])
    # the recorded limit: when a check is written that separates the kinds, this line fails and wants the news
    ck("LIMIT: none of the plain checks separates the kinds", [n for n, t in score_checks(items).items() if separates(t)], [])
    perfect = {k: {"KEEP": 0 if k == "WORD_ONLY" else 1, "HOLD": 1 if k == "WORD_ONLY" else 0, "NOT_APPLIED": 0} for k in LABELS}
    ck("separates() can say yes", separates(perfect), True)
    s = score(items, [{"n": it["n"], "label": it["label"]} for it in items])
    ck("score: full agreement", (s["agree"], s["meaning thrown out as WORD_ONLY"], s["WORD_ONLY let through"]), (len(items), [], []))
    s = score(items, [{"n": it["n"], "label": "WORD_ONLY"} for it in items])
    ck("score: throwing everything out shows what went with it", len(s["meaning thrown out as WORD_ONLY"]),
       sum(it["label"] in ("SAME_SHAPE", "REAL_LINK", "DIRECT") for it in items))
    ck("score: a missing answer is VOID, not wrong by guess", score(items, [])["label → answer"]["DIRECT"], {"VOID": sum(it["label"] == "DIRECT" for it in items)})
    bad = [c for c in checks if c[1] != c[2]]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed" + "".join(f"\n  FAIL {n}: got {a!r} want {b!r}" for n, a, b in bad))
    return 1 if bad else 0

def main(argv):
    cmd = argv[0] if argv else ""
    if cmd == "selftest": return selftest()
    if cmd == "checks": print(table(load())); return 0
    if cmd == "questions":
        for it in load(): print(json.dumps({k: it[k] for k in ASKED}, ensure_ascii=False))
        return 0
    if cmd == "score" and len(argv) == 2: print(json.dumps(score(load(), load(argv[1])), ensure_ascii=False, indent=1)); return 0
    print(__doc__); return 2

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
