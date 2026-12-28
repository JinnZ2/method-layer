#!/usr/bin/env python3
"""
gap_consolidate -- harvest marked gaps from a folder of cloned repos into one register.

Status: v0, co-authored, 2026-11-30. Read-only over the repos. Implemented: harvest
from structured registers (tier A), gap documents (tier B), inline GAP headings and
"Not established" status clauses (tier C). Excluded: the register's own folders (SELF_PATHS). NOT established: that every gap was found
(marker conventions vary; unmatched patterns are counted, not parsed), that any row is
a real gap (a row records a MARK, not a finding), or whether any gap is filled.

Rules carried from the repos:
  - statement is verbatim (trimmed to a window, never reworded)
  - empty field = VOID, never dropped
  - native fields kept as found; nothing renamed in place
  - fill_condition copied only from a field the source itself states
    (closure_condition / ENTRY_POINT / venue_check); else VOID
  - search state starts VOID; no row is ever auto-promoted to FILLED

stdlib only.  usage: python3 gap_consolidate.py ROOT OUTDIR
"""
import hashlib, json, os, re, subprocess, sys, collections

VOID = None
WIN = 900  # verbatim window, chars

def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:12]

def commit(repo_dir):
    try:
        return subprocess.check_output(["git", "-C", repo_dir, "rev-parse", "--short", "HEAD"],
                                       text=True).strip()
    except Exception:
        return VOID

def row(repo, path, line, tier, fmt, statement, **kw):
    st = statement.strip()
    r = {
        "id": "G-" + sha(f"{repo}|{path}|{line}|{st[:200]}"),
        "repo": repo, "path": path, "line": line, "commit": VOID,
        "tier": tier, "source_format": fmt,
        "heading": kw.get("heading", VOID),
        "statement": st[:WIN] + (" …[trimmed]" if len(st) > WIN else ""),
        "native_id": kw.get("native_id", VOID),
        "native_state": kw.get("native_state", VOID),
        "native_kind": kw.get("native_kind", VOID),
        "native_fields": kw.get("native_fields", VOID),
        "fill_condition": kw.get("fill_condition", VOID),
        "fill_condition_source": kw.get("fill_condition_source", VOID),
        "dedupe_key": " ".join(re.findall(r"[a-z0-9]+", st.lower())[:12]) or VOID,
        # search loop slots -- all VOID at harvest
        "queries": VOID, "watch": VOID, "search_state": VOID,
        "last_searched": VOID, "hits": VOID, "opens_next": VOID,
        "blocks": VOID, "blocked_by": VOID,
    }
    return r

# ---------------------------------------------------------------- tier A
def parse_jsonl_register(repo, rel, full):
    out = []
    with open(full, encoding="utf-8", errors="replace") as f:
        for i, ln in enumerate(f, 1):
            ln = ln.strip()
            if not ln: continue
            try: d = json.loads(ln)
            except Exception: continue
            stmt = d.get("quantity") or d.get("statement") or d.get("gap") or json.dumps(d)[:WIN]
            fc = d.get("closure_condition")
            out.append(row(repo, rel, i, "A", "jsonl_register", stmt,
                           native_id=d.get("id"), native_state=d.get("status") or d.get("state"),
                           native_kind=d.get("type"), native_fields=d,
                           fill_condition=fc, fill_condition_source="closure_condition" if fc else VOID))
    return out

def parse_curly_registry(repo, rel, full):
    d = json.load(open(full, encoding="utf-8"))
    out = []
    for key, g in d.get("gaps", {}).items():
        stmt = f"[{g.get('topic')}] {g.get('label')}"
        out.append(row(repo, rel, VOID, "A", "hypothesis_engine_registry", stmt,
                       native_id=g.get("id"), native_state="standing" if g.get("standing") else "not_standing",
                       native_kind=g.get("kind"), native_fields=g))
    return out

def parse_no_fit(repo, rel, full):
    d = json.load(open(full, encoding="utf-8"))
    out = []
    for i, o in enumerate(d.get("occurrences", []), 1):
        stmt = o.get("observed_structure") or o.get("structure") or json.dumps(o)[:WIN]
        if not isinstance(stmt, str): stmt = json.dumps(stmt)
        out.append(row(repo, rel, VOID, "A", "no_fit_log", stmt,
                       native_id=o.get("id", f"occ{i}"), native_state=o.get("state"),
                       native_fields=o))
    return out

GAPID_RE = re.compile(r"^\s*GAP_ID\s+(\S+)")
KNOWN_FIELDS = "GAP_ID|DOMAIN|STATE|WHAT_EXISTS|WHAT_IS_MISSING|ENTRY_POINT|KIND|NOTE|QUESTION|WHY UNRUN|WHY_UNRUN|SCOPE|WORKED CASE|WORKED_CASE|MECHANISM"
FIELD_RE = re.compile(r"^\s*(%s)\s+(.*)$" % KNOWN_FIELDS)

def parse_gapid_blocks(repo, rel, full, lines):
    out, i = [], 0
    while i < len(lines):
        m = GAPID_RE.match(lines[i])
        if not m or m.group(1).lower() in ("stable", "identifier"): i += 1; continue
        start, fields, cur = i + 1, {"GAP_ID": m.group(1)}, None
        i += 1
        while (i < len(lines) and not GAPID_RE.match(lines[i]) and lines[i].strip() != "---"
               and not lines[i].lstrip().startswith(("```", "#"))):
            fm = FIELD_RE.match(lines[i])
            if fm:
                cur = fm.group(1); fields[cur] = fm.group(2).strip()
            elif cur and lines[i].strip():
                fields[cur] += " " + lines[i].strip()
            i += 1
        stmt = fields.get("WHAT_IS_MISSING") or fields.get("QUESTION") or json.dumps(fields)
        ep = fields.get("ENTRY_POINT")
        out.append(row(repo, rel, start, "A", "gap_id_block", stmt,
                       native_id=fields["GAP_ID"], native_state=fields.get("STATE"),
                       native_kind=fields.get("KIND"), native_fields=fields,
                       fill_condition=ep, fill_condition_source="ENTRY_POINT" if ep else VOID))
    return out

# ---------------------------------------------------------------- tier B
STATE_WORDS = re.compile(r"\b(OPEN|OWNER|UNDETERMINED|UNRESOLVED|UNTESTED|UNMEASURED|VOID|NO_FIT|BLOCKED|PENDING)\b")
HEAD_RE = re.compile(r"^(#{2,6})\s+(.*)")

def parse_gap_doc(repo, rel, full, lines, todo=False, tables_only=False):
    out = []
    # table rows carrying a state word
    for n, ln in enumerate(lines, 1):
        if ln.lstrip().startswith("|") and not re.match(r"^\s*\|[\s:\-|]+\|\s*$", ln):
            m = STATE_WORDS.search(ln.rsplit("|", 2)[-2] if ln.count("|") >= 3 else ln)
            if m:
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                out.append(row(repo, rel, n, "B", "table_row", " | ".join(cells),
                               native_id=cells[0] if cells else VOID, native_state=m.group(1)))
    if out or tables_only: return out
    # unchecked todo items
    if todo:
        for n, ln in enumerate(lines, 1):
            if re.match(r"^\s*[-*]\s+\[ \]\s+", ln):
                out.append(row(repo, rel, n, "B", "todo_unchecked", re.sub(r"^\s*[-*]\s+\[ \]\s+", "", ln),
                               native_state="unchecked"))
        if out: return out
    # heading sections
    heads = [(n, m.group(2)) for n, ln in enumerate(lines, 1) for m in [HEAD_RE.match(ln)] if m]
    for k, (n, h) in enumerate(heads):
        end = heads[k + 1][0] - 1 if k + 1 < len(heads) else len(lines)
        body = "\n".join(lines[n:end]).strip()
        if not body: continue
        if re.search(r"^(contents|status|license|how to|usage|schema|reading rule|protocols?)\b", h, re.I):
            continue
        out.append(row(repo, rel, n, "B", "heading_section", f"{h}\n{body}", heading=h,
                       native_state=(STATE_WORDS.search(h + " " + body[:300]) or [None, None])[1]))
    return out

# ---------------------------------------------------------------- tier C
OQ_HEAD = re.compile(r"^#{1,6}\s+.*\b(open questions?|known gaps?|gaps?|unknowns?|limitations?|not (yet )?established|what is not known|unresolved|future work|untested)\b", re.I)
INLINE_GAP = re.compile(r"^#{1,6}\s+GAP\b[:\s-]")
NOT_EST = re.compile(r"(?:\*\*)?not established(?:\*\*)?\s*[:\-—]\s*(.+)", re.I)

def parse_inline(repo, rel, lines):
    out = []
    for n, ln in enumerate(lines, 1):
        if INLINE_GAP.match(ln):
            body = " ".join(l.strip() for l in lines[n:n + 8] if l.strip() and not l.startswith("#"))
            out.append(row(repo, rel, n, "C", "inline_gap_heading", ln.lstrip("# ") + "\n" + body,
                           heading=ln.lstrip("# ")))
        if OQ_HEAD.match(ln) and not INLINE_GAP.match(ln):
            lvl = len(ln) - len(ln.lstrip("#"))
            body = []
            for l in lines[n:]:
                hm = HEAD_RE.match(l) or re.match(r"^(#)\s", l)
                if hm and len(l) - len(l.lstrip("#")) <= lvl: break
                body.append(l)
            items = [b for b in body if re.match(r"^\s*([-*]|\d+[.)])\s+", b)]
            if items:
                for b in items:
                    out.append(row(repo, rel, n, "C", "open_question_item",
                                   re.sub(r"^\s*([-*]|\d+[.)])\s+", "", b), heading=ln.lstrip("# ")))
            elif "\n".join(body).strip():
                out.append(row(repo, rel, n, "C", "open_question_section",
                               ln.lstrip("# ") + "\n" + "\n".join(body).strip(), heading=ln.lstrip("# ")))
        m = NOT_EST.search(ln)
        if m and len(m.group(1)) > 15:
            out.append(row(repo, rel, n, "C", "not_established_clause", m.group(1)))
    return out

# ---------------------------------------------------------------- driver
GAP_DOC_NAME = re.compile(r"(GAPS?|OPEN_QUESTIONS|OPEN_ITEMS|UNKNOWNS|KNOWN_RED|COLLISIONS|ADDENDUM)[^/]*\.md$", re.I)
TODO_NAME = re.compile(r"^to-?do[^/]*\.md$", re.I)
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
# The register's own folders are not harvested (2026-11-30 rerun): its search reports and
# docs restate gaps it already holds, and harvesting them would read the register's own
# output back in as new gaps -- 378 rows on the first rerun, 368 from one weekly report.
SELF_PATHS = (("method-layer", "experimental/gap-organization/"),
              ("method-layer", "experimental/default-sweep/"))

def main(root, outdir):
    rows, scanned, unmatched = [], collections.Counter(), collections.Counter()
    skipped = []
    for repo in sorted(os.listdir(root)):
        rdir = os.path.join(root, repo)
        if not os.path.isdir(os.path.join(rdir, ".git")): continue
        c = commit(rdir); before = len(rows)
        for dp, dns, fns in os.walk(rdir):
            dns[:] = [d for d in dns if d not in SKIP_DIRS]
            for fn in fns:
                full = os.path.join(dp, fn); rel = os.path.relpath(full, rdir)
                if any(repo == r0 and rel.startswith(p0) for r0, p0 in SELF_PATHS):
                    continue
                try:
                    if fn.lower() == "register.jsonl" and re.search(r"gap[-_]register", dp):
                        rows += parse_jsonl_register(repo, rel, full); continue
                    if fn == "gap_registry.json":
                        rows += parse_curly_registry(repo, rel, full); continue
                    if fn == "no_fit_log.json":
                        rows += parse_no_fit(repo, rel, full); continue
                    if not fn.endswith((".md", ".txt")): continue
                    lines = open(full, encoding="utf-8", errors="replace").read().splitlines()
                    scanned[repo] += 1
                    got = parse_gapid_blocks(repo, rel, full, lines)
                    if got: rows += got; continue
                    if GAP_DOC_NAME.search(fn) or TODO_NAME.match(fn) or "/gaps/" in "/" + rel:
                        got = parse_gap_doc(repo, rel, full, lines, todo=bool(TODO_NAME.match(fn)),
                                            tables_only=bool(re.search(r"addendum", fn, re.I)))
                        if got: rows += got
                        else: skipped.append(f"{repo}/{rel}: gap-named file, no entries parsed")
                        continue
                    rows += parse_inline(repo, rel, lines)
                    txt = "\n".join(lines)
                    for w in ("UNDECLARED", "UNMEASURED", "UNTESTED", "VOID", "UNKNOWN"):
                        unmatched[w] += len(re.findall(r"\b%s\b" % w, txt))
                except Exception as e:
                    skipped.append(f"{repo}/{rel}: {type(e).__name__}: {e}")
        for r in rows[before:]: r["commit"] = c

    # cross-repo clusters on identical dedupe key (PROPOSED only)
    by_key = collections.defaultdict(list)
    for r in rows:
        if r["dedupe_key"]: by_key[r["dedupe_key"]].append(r["id"])
    clusters = {k: v for k, v in by_key.items() if len(v) > 1}
    for r in rows:
        v = clusters.get(r["dedupe_key"])
        r["cluster"] = sha(r["dedupe_key"]) if v else VOID

    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "gaps.jsonl"), "w") as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    summary = {
        "status": "v0 harvest; rows are marks, not findings; search slots VOID",
        "rows": len(rows),
        "by_tier": collections.Counter(r["tier"] for r in rows),
        "by_format": collections.Counter(r["source_format"] for r in rows),
        "by_repo": collections.Counter(r["repo"] for r in rows).most_common(),
        "with_fill_condition": sum(1 for r in rows if r["fill_condition"]),
        "identical_key_clusters": len(clusters),
        "repos_with_zero_rows": sorted(set(os.listdir(root)) - {r["repo"] for r in rows} - {"_tool", "_out"}),
        "unparsed_marker_tokens_in_other_md": unmatched,
        "skipped": skipped,
    }
    json.dump(summary, open(os.path.join(outdir, "summary.json"), "w"), indent=1, default=dict)
    print(json.dumps({k: summary[k] for k in ("rows", "by_tier", "by_format", "with_fill_condition",
                                               "identical_key_clusters")}, default=dict))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
