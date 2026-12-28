#!/usr/bin/env python3
"""
default_sweep -- inventory of silent fills across a folder of cloned repos (rerun 2026-11-30).

Status: v1, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Rules: work order
"Default sweep, all JinnZ2 repos" (2026-11-10): INVENTORY ONLY, change no code.
Implemented: static (AST) detection over every .py file; one row per default with
file:line, what is missing, what it becomes, labeled?, category, reach, chain links.
NOT established: runtime reach (static only; no code executed); chains across functions or
files (within one function only); that every default was found (patterns listed below);
that a row is a defect (a row is a fill site, not a finding about its correctness).

Patterns (what is missing -> what it becomes)
  OR_FALLBACK      x or <literal>                        falsy x -> literal
  DICT_GET         d.get(k, <non-None>)                  missing key -> value
  GETATTR          getattr(o, n, <non-None>)             missing attr -> value
  IFEXP_NONE       a if a is not None else <lit> (+ inverse)
  IF_NONE_ASSIGN   if a is None: a = <lit>
  EXCEPT_VALUE     except ...: return/assign <literal>   error -> value     (ERROR-SWALLOW)
  EXCEPT_PASS      except ...: pass                      error -> nothing    (ERROR-SWALLOW)
  PARAM_DEFAULT    def f(p=<bool|str>) / numeric default on a threshold-like name
  CONST_UNSOURCED  UPPER = <number> at module/class level with no comment on or above the line
Categories (work order): VOID->VALUE · SCOPE · INTENT/ASSUMPTION · NUMERIC · ERROR-SWALLOW · OTHER
Labeled: LABELED (comment on/above with a label word) · COMMENT (comment, no label word) · NONE
Reach: VERDICT (feeds a verdict-named target, or a branch that returns a literal) ·
       OUTPUT (reaches a return) · BRANCH (decides an if/while test) · INTERNAL
stdlib only.  usage: python3 default_sweep.py ROOT OUTDIR
"""
import ast, collections, json, os, re, subprocess, sys

VERDICT_RE = re.compile(r"(verdict|status|grade|score|severity|colou?r|decision|result|passe?s?|flag|level|label|"
                        r"in_scope|applies|applicable|valid|ok\b|safe|risk|class|tier|band|state|outcome|finding)", re.I)
SCOPE_RE = re.compile(r"(scope|applies|applicable|in_range|jurisdiction|domain|envelope|covered)", re.I)
INTENT_RE = re.compile(r"(intent|assum|purpose|impact|helpful|harm|good_faith|motive|prefer|expect)", re.I)
THRESH_RE = re.compile(r"(thresh|limit|cutoff|floor|ceiling|min|max|rate|factor|weight|alpha|beta|gamma|tol|bound|cap|grade|penalty|bonus)", re.I)
LABEL_RE = re.compile(r"(default|assum|fallback|source|cite|citation|ref\b|per |from |PROPOSED|UNKNOWN|VOID|placeholder|"
                      r"illustrative|estimate|arbitrary|chosen|heuristic|guess|TODO|unsourced|calibrat|empirical|doi|arxiv)", re.I)
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "site-packages"}

def lit(node):
    return isinstance(node, (ast.Constant, ast.List, ast.Dict, ast.Tuple, ast.Set)) or \
           (isinstance(node, ast.UnaryOp) and isinstance(node.operand, ast.Constant))

def show(node, n=60):
    try: s = ast.unparse(node)
    except Exception: s = "?"
    return s if len(s) <= n else s[:n] + "…"

def is_none(node): return isinstance(node, ast.Constant) and node.value is None

def names_in(node):
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)} | \
           {n.attr for n in ast.walk(node) if isinstance(n, ast.Attribute)}

def label_state(lines, ln):
    here = lines[ln - 1] if 0 < ln <= len(lines) else ""
    above = lines[ln - 2] if ln >= 2 else ""
    com = ""
    if "#" in here: com += here.split("#", 1)[1]
    if above.strip().startswith("#"): com += above
    if not com.strip(): return "NONE"
    return "LABELED" if LABEL_RE.search(com) else "COMMENT"

def category(pattern, key, value_src, target):
    blob = " ".join(str(x) for x in (key, target) if x)
    if pattern in ("EXCEPT_VALUE", "EXCEPT_PASS"): return "ERROR-SWALLOW"
    if pattern == "CONST_UNSOURCED": return "NUMERIC"
    if SCOPE_RE.search(blob): return "SCOPE"
    if INTENT_RE.search(blob) or INTENT_RE.search(str(value_src)): return "INTENT/ASSUMPTION"
    if pattern == "PARAM_DEFAULT" and re.match(r"^-?[\d.]+$", str(value_src)): return "NUMERIC"
    return "VOID->VALUE"

class Scan(ast.NodeVisitor):
    def __init__(self, repo, rel, lines):
        self.repo, self.rel, self.lines = repo, rel, lines
        self.rows, self.func, self.parents = [], None, {}

    def add(self, node, pattern, missing, becomes, key=None, target=None, stmt=None):
        ln = getattr(node, "lineno", 0)
        self.rows.append({
            "repo": self.repo, "path": self.rel, "line": ln, "pattern": pattern,
            "missing": missing, "becomes": becomes, "key": key, "target": target,
            "function": self.func.name if self.func else None,
            "labeled": label_state(self.lines, ln),
            "category": category(pattern, key, becomes, target),
            "_node": node, "_stmt": stmt, "_func": self.func,
        })

    def stmt_of(self, node):
        while node in self.parents and not isinstance(node, ast.stmt):
            node = self.parents[node]
        return node

    def target_of(self, node):
        st = self.stmt_of(node)
        if isinstance(st, ast.Assign) and st.targets:
            t = st.targets[0]
            return t.id if isinstance(t, ast.Name) else (t.attr if isinstance(t, ast.Attribute) else show(t, 30))
        if isinstance(st, (ast.AnnAssign, ast.AugAssign)):
            t = st.target
            return t.id if isinstance(t, ast.Name) else (t.attr if isinstance(t, ast.Attribute) else None)
        return None

    def generic_visit(self, node):
        for c in ast.iter_child_nodes(node): self.parents[c] = node
        super().generic_visit(node)

    def visit_FunctionDef(self, node):
        prev, self.func = self.func, node
        a = node.args
        pos = a.posonlyargs + a.args
        for arg, d in list(zip(pos[len(pos) - len(a.defaults):], a.defaults)) + \
                      [(k, d) for k, d in zip(a.kwonlyargs, a.kw_defaults) if d is not None]:
            if not lit(d) or is_none(d): continue
            v = getattr(d, "value", None)
            if isinstance(v, (bool, str)) or (isinstance(v, (int, float)) and THRESH_RE.search(arg.arg)):
                self.add(d, "PARAM_DEFAULT", f"argument {arg.arg} not passed", show(d), key=arg.arg, target=arg.arg)
        self.generic_visit(node)
        self.func = prev
    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_BoolOp(self, node):
        if isinstance(node.op, ast.Or) and len(node.values) >= 2 and lit(node.values[-1]) and not is_none(node.values[-1]):
            self.add(node, "OR_FALLBACK", f"{show(node.values[0], 40)} falsy", show(node.values[-1]),
                     key=show(node.values[0], 40), target=self.target_of(node), stmt=self.stmt_of(node))
        self.generic_visit(node)

    def visit_Call(self, node):
        f = node.func
        if isinstance(f, ast.Attribute) and f.attr == "get" and len(node.args) == 2 and not is_none(node.args[1]):
            k = show(node.args[0], 40)
            self.add(node, "DICT_GET", f"key {k} absent", show(node.args[1]), key=k,
                     target=self.target_of(node), stmt=self.stmt_of(node))
        elif isinstance(f, ast.Name) and f.id == "getattr" and len(node.args) == 3 and not is_none(node.args[2]):
            k = show(node.args[1], 40)
            self.add(node, "GETATTR", f"attribute {k} absent", show(node.args[2]), key=k,
                     target=self.target_of(node), stmt=self.stmt_of(node))
        self.generic_visit(node)

    def visit_IfExp(self, node):
        t = node.test
        if isinstance(t, ast.Compare) and len(t.ops) == 1 and is_none(t.comparators[0]):
            a = show(t.left, 40)
            fill = node.orelse if isinstance(t.ops[0], ast.IsNot) else node.body if isinstance(t.ops[0], ast.Is) else None
            if fill is not None and not is_none(fill):
                self.add(node, "IFEXP_NONE", f"{a} is None", show(fill), key=a,
                         target=self.target_of(node), stmt=self.stmt_of(node))
        self.generic_visit(node)

    def visit_If(self, node):
        t = node.test
        if isinstance(t, ast.Compare) and len(t.ops) == 1 and isinstance(t.ops[0], ast.Is) and is_none(t.comparators[0]):
            for b in node.body:
                if isinstance(b, ast.Assign) and not is_none(b.value) and \
                   any(show(x) == show(t.left) for x in b.targets):
                    self.add(b, "IF_NONE_ASSIGN", f"{show(t.left, 40)} is None", show(b.value),
                             key=show(t.left, 40), target=show(t.left, 30), stmt=node)
        self.generic_visit(node)

    def visit_ExceptHandler(self, node):
        body = node.body
        if len(body) == 1 and isinstance(body[0], ast.Pass):
            self.add(node, "EXCEPT_PASS", f"error {show(node.type, 30) if node.type else 'any'}", "nothing (skipped)",
                     key=show(node.type, 30) if node.type else "bare", stmt=node)
        else:
            for b in body:
                if isinstance(b, ast.Return) and b.value is not None and lit(b.value):
                    self.add(b, "EXCEPT_VALUE", f"error {show(node.type, 30) if node.type else 'any'}",
                             show(b.value), key="return", target=self.func.name if self.func else None, stmt=node)
                elif isinstance(b, ast.Assign) and lit(b.value):
                    self.add(b, "EXCEPT_VALUE", f"error {show(node.type, 30) if node.type else 'any'}",
                             show(b.value), key=show(b.targets[0], 30), target=show(b.targets[0], 30), stmt=node)
        self.generic_visit(node)

def module_constants(tree, repo, rel, lines):
    out = []
    bodies = [tree.body] + [n.body for n in tree.body if isinstance(n, ast.ClassDef)]
    for body in bodies:
        for st in body:
            if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
                nm = st.targets[0].id
                v = st.value
                num = isinstance(v, ast.Constant) and isinstance(v.value, (int, float)) and not isinstance(v.value, bool) \
                      or (isinstance(v, ast.UnaryOp) and isinstance(v.operand, ast.Constant))
                if nm.isupper() and num and label_state(lines, st.lineno) == "NONE":
                    out.append({"repo": repo, "path": rel, "line": st.lineno, "pattern": "CONST_UNSOURCED",
                                "missing": "source for the constant", "becomes": show(v), "key": nm, "target": nm,
                                "function": None, "labeled": "NONE", "category": "NUMERIC",
                                "_node": st, "_stmt": st, "_func": None})
    return out

def reach(row):
    fn, st, tgt = row["_func"], row["_stmt"], row["target"]
    if row["pattern"] == "CONST_UNSOURCED":
        return "VERDICT" if VERDICT_RE.search(row["key"]) or THRESH_RE.search(row["key"]) else "INTERNAL"
    if fn is None: return "INTERNAL"
    if tgt and VERDICT_RE.search(str(tgt)): return "VERDICT"
    if isinstance(st, ast.Return): return "OUTPUT"
    names = {tgt} if tgt else set()
    level = "INTERNAL"
    for n in ast.walk(fn):
        if isinstance(n, ast.Return) and n.value is not None and names & names_in(n.value): level = "OUTPUT"
        if isinstance(n, ast.If) and names & names_in(n.test):
            if any(isinstance(b, ast.Return) and b.value is not None and lit(b.value) for b in n.body):
                return "VERDICT"
        if isinstance(n, ast.Assign) and names & names_in(n.value):
            for t in n.targets:
                tn = t.id if isinstance(t, ast.Name) else (t.attr if isinstance(t, ast.Attribute) else "")
                if VERDICT_RE.search(tn): return "VERDICT"
    if row["pattern"] == "PARAM_DEFAULT" and VERDICT_RE.search(fn.name): return "VERDICT"
    if level == "INTERNAL" and names and any(isinstance(n, (ast.If, ast.While, ast.IfExp)) and names & names_in(n.test)
                                             for n in ast.walk(fn)):
        return "BRANCH"
    return level

def chains(rows):
    by_func = collections.defaultdict(list)
    for i, r in enumerate(rows):
        if r["_func"] is not None: by_func[id(r["_func"])].append(i)
    links = []
    for idxs in by_func.values():
        for a in idxs:
            ta = rows[a]["target"]
            if not ta: continue
            for b in idxs:
                if a == b: continue
                stb = rows[b]["_stmt"] or rows[b]["_node"]
                if stb is None or rows[b]["line"] <= rows[a]["line"]: continue
                if ta in names_in(stb) and ta != rows[b]["target"]:
                    links.append((a, b))
    return links

def git_head(d):
    try: return subprocess.check_output(["git", "-C", d, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception: return None

def main(root, outdir):
    rows, unreadable, per_repo_files, heads = [], [], collections.Counter(), {}
    repos = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d, ".git")))
    for repo in repos:
        rd = os.path.join(root, repo); heads[repo] = git_head(rd)
        for dp, dns, fns in os.walk(rd):
            dns[:] = [d for d in dns if d not in SKIP_DIRS]
            for fn in fns:
                if not fn.endswith(".py"): continue
                full = os.path.join(dp, fn); rel = os.path.relpath(full, rd)
                per_repo_files[repo] += 1
                try:
                    src = open(full, encoding="utf-8", errors="replace").read()
                    tree = ast.parse(src)
                except Exception as e:
                    unreadable.append(f"{repo}/{rel}: {type(e).__name__}"); continue
                lines = src.splitlines()
                s = Scan(repo, rel, lines); s.visit(tree)
                rows += s.rows + module_constants(tree, repo, rel, lines)
    for r in rows:
        r["reach"] = reach(r)
        r["in_tests"] = bool(re.search(r"(^|/)(tests?|testing)/|(^|/)test_[^/]*\.py$|_test\.py$", r["path"]))
        r["vendored"] = "vendored/" in r["path"] or "/vendor/" in r["path"]
    links = chains(rows)
    feeds = collections.defaultdict(list)
    for a, b in links: feeds[a].append(b)
    for i, r in enumerate(rows):
        r["id"] = f"D-{i:05d}"
    for i, r in enumerate(rows):
        r["feeds"] = [rows[b]["id"] for b in feeds.get(i, [])]
    fed_by = collections.defaultdict(list)
    for a, b in links: fed_by[b].append(rows[a]["id"])
    for i, r in enumerate(rows): r["fed_by"] = fed_by.get(i, [])

    def rank_key(r):
        return ({"VERDICT": 0, "OUTPUT": 1, "BRANCH": 2, "INTERNAL": 3}[r["reach"]],
                {"NONE": 0, "COMMENT": 1, "LABELED": 2}[r["labeled"]],
                -(len(r["feeds"]) + len(r["fed_by"])),
                {"SCOPE": 0, "INTENT/ASSUMPTION": 1, "VOID->VALUE": 2, "ERROR-SWALLOW": 3, "NUMERIC": 4, "OTHER": 5}[r["category"]],
                r["repo"], r["path"], r["line"])
    live = [r for r in rows if not r["in_tests"] and not r["vendored"]]
    live.sort(key=rank_key)
    for k, r in enumerate(live, 1): r["rank"] = k

    os.makedirs(outdir, exist_ok=True)
    keep = ["id", "rank", "repo", "path", "line", "function", "pattern", "missing", "becomes", "labeled", "category",
            "reach", "feeds", "fed_by", "key", "target", "in_tests", "vendored"]
    with open(os.path.join(outdir, "defaults.jsonl"), "w") as f:
        for r in sorted(rows, key=lambda r: r.get("rank") or 10**9):
            f.write(json.dumps({k: r.get(k) for k in keep}, ensure_ascii=False) + "\n")
    chain_rows = [r for r in live if r["feeds"]]
    with open(os.path.join(outdir, "chains.json"), "w") as f:
        json.dump([{"from": r["id"], "where": f'{r["repo"]}/{r["path"]}:{r["line"]}', "target": r["target"],
                    "feeds": r["feeds"]} for r in chain_rows], f, indent=1)
    found = {r["repo"] for r in rows}
    summary = {
        "rules": "work order 2026-11-10 (inventory only)", "run": "2026-11-30", "repos_scanned": len(repos),
        "heads": heads, "py_files": dict(per_repo_files), "rows_total": len(rows),
        "rows_live (not tests, not vendored)": len(live),
        "by_category": collections.Counter(r["category"] for r in live),
        "by_reach": collections.Counter(r["reach"] for r in live),
        "by_labeled": collections.Counter(r["labeled"] for r in live),
        "by_pattern": collections.Counter(r["pattern"] for r in live),
        "verdict_unlabeled": sum(1 for r in live if r["reach"] == "VERDICT" and r["labeled"] == "NONE"),
        "chain_links": len(links),
        "repos_none_found": sorted(set(repos) - found),
        "repos_no_python": sorted(r for r in repos if per_repo_files[r] == 0),
        "files_unparseable": unreadable,
        "by_repo_verdict_unlabeled": collections.Counter(r["repo"] for r in live
                                                         if r["reach"] == "VERDICT" and r["labeled"] == "NONE").most_common(),
    }
    json.dump(summary, open(os.path.join(outdir, "summary.json"), "w"), indent=1, default=dict)
    print(json.dumps({k: summary[k] for k in ("repos_scanned", "rows_total", "rows_live (not tests, not vendored)",
                                              "by_category", "by_reach", "by_labeled", "verdict_unlabeled", "chain_links")},
                     default=dict))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
