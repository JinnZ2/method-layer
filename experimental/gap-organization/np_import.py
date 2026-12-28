#!/usr/bin/env python3
"""np_import.py - feed number-provenance registers into the gap register.

Reads audit/number-provenance-2026-12-01/register.json in each checkout under
ROOT and writes one gap row per open register row (FALSE_POSITIVE skipped),
in the gaps_v1 row shape, provenance_mode NATIVE (the registers were written
2026-12-01 by the pass itself). Every row carries the register's own
fill_condition, so all of them can be pulled by `gaps.py pull --has-fill` (finding F1).
The literature loop gap_search.py does not read them: they carry no queries.

  python3 -I np_import.py ROOT OUT.jsonl
  python3 -I np_import.py --selftest
stdlib only, read-only on ROOT.
"""
import hashlib, json, os, sys

REG = "audit/number-provenance-2026-12-01/register.json"
SESSION = "https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ"


def rows_for(repo, reg):
    s = reg.get("summary", {})
    for r in reg.get("rows", []):
        if r.get("candidate_class") == "FALSE_POSITIVE":
            continue
        stmt = (f"{r.get('file')} :: {r.get('json_path')} = {r.get('value')!r} — "
                f"{r.get('candidate_class')}; signals: {', '.join(r.get('signals') or []) or 'none'}")
        key = f"{repo}|{r.get('file')}|{r.get('json_path')}|{r.get('id')}"
        yield {
            "id": "G-" + hashlib.sha256(key.encode()).hexdigest()[:12],
            "repo": repo, "path": REG, "line": None, "commit": (s.get("base_commit") or "")[:7] or None,
            "tier": "A", "source_format": "number_provenance_register",
            "heading": "number provenance: value with no source on record",
            "statement": stmt,
            "native_id": r.get("id"), "native_state": r.get("candidate_class"),
            "native_kind": r.get("kind_hint") or r.get("table"),
            "native_fields": {k: r.get(k) for k in ("evidence_type_claimed", "units", "method",
                              "reference_condition", "boundary", "environment_window", "rationale",
                              "reviewer", "review_outcome") if k in r},
            "fill_condition": r.get("fill_condition"), "fill_condition_source": "register.fill_condition",
            "dedupe_key": key.lower(), "queries": None, "watch": None, "search_state": None,
            "last_searched": None, "hits": None, "opens_next": None, "blocks": None,
            "blocked_by": None, "cluster": None,
            "provenance": {"provenance_mode": "NATIVE", "written_at": s.get("date") or "2026-12-01",
                           "raised_by": "number-provenance pass (scanner)", "model": "Claude Opus 5.5",
                           "session": SESSION, "source_context": f"{repo}:{REG}",
                           "reconstructs": None},
        }


def main(root, out):
    n = 0
    with open(out, "w", encoding="utf-8") as f:
        for d in sorted(os.listdir(root)):
            p = os.path.join(root, d, REG)
            if not os.path.isfile(p):
                continue
            reg = json.load(open(p, encoding="utf-8"))
            repo = (reg.get("summary", {}).get("repo") or d).split("/")[-1]
            for row in rows_for(repo, reg):
                f.write(json.dumps(row, ensure_ascii=False) + "\n"); n += 1
    print(f"{n} rows -> {out}")


def selftest():
    reg = {"summary": {"repo": "JinnZ2/x", "base_commit": "abcdef0123", "date": "2026-12-01"},
           "rows": [{"id": "NP-001", "file": "a.json", "json_path": "k", "value": 0.9,
                     "candidate_class": "UNSOURCED", "signals": [], "fill_condition": "source or VOID"},
                    {"id": "NP-002", "file": "b.json", "json_path": "k", "value": 1.0,
                     "candidate_class": "FALSE_POSITIVE", "signals": [], "fill_condition": "-"}]}
    rows = list(rows_for("x", reg))
    checks = [(len(rows), 1), (rows[0]["fill_condition"], "source or VOID"),
              (rows[0]["provenance"]["provenance_mode"], "NATIVE"), (rows[0]["tier"], "A"),
              (rows[0]["native_id"], "NP-001")]
    bad = [c for c in checks if c[0] != c[1]]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    main(sys.argv[1], sys.argv[2])
