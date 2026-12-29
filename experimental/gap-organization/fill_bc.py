#!/usr/bin/env python3
"""
fill_bc -- TEMPLATE fill records for tier B and C gap rows.

Status: v0, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Machine-drafted, one
template over ~5,000 rows: every record is PROPOSED and fill_status TEMPLATE. Implemented:
triage (NOISE / DUPLICATE / LIVE), a route per row from keywords in its own text, English
queries from the row's rarest terms. NOT established: a measurand for any row (left VOID;
the verbatim first sentence is carried as measurand_source, which is the gap as written,
not a measurand); that a route is right (keyword rule, listed in ROUTE_RULES); any
non-English term (none written: languages VOID). These records are NOT read by the weekly
loop (they live in fill_conditions_bc.jsonl, not fill_conditions.jsonl): promoting a row
means writing its measurand and moving it, which is a person's or a model's reading.

Routes (first rule that matches the row's statement + heading, else STUDY)
  INTERNAL   work inside the repos: build, run, wire, test, implement, refactor, port, NOT_RUN
             -> no outside search fills it; listed for the repo's own to-do
  WATCH      standard, code, regulation, mandate, policy, agency, guideline, certification
  LOOKUP     date, year, version, current, latest, last updated
  ASSEMBLY   combine, join, bridge, couple, integrate, cross-domain, link between
  REANALYSIS existing data, re-run on, reanaly, already measured, dataset exists
  STUDY      default: measure, count, observe
Triage
  NOISE      statement under 25 characters, or mostly code/paths
  DUPLICATE  same dedupe cluster as an earlier LIVE row (points to it)
Readings (bc_readings.jsonl, written by a reader, keyed by dedupe_key, applied on every build,
never overwritten by the template):
  READ                             measurand / routes / counts_as_fill written; fill_status READ
  SAME_WORDING_DIFFERENT_SUBJECT   the wording repeats but each row is its own gap: not collapsed
                                   into one; the template measurand applies per row
  NOT_A_GAP / NOT_AN_OPEN_GAP      triage set to that, with the reason
stdlib only.  usage: python3 fill_bc.py gaps_v1.jsonl fill_conditions_bc.jsonl
"""
import collections, json, math, re, sys

VOID = None
DRAFTED = {"by": "Claude Opus 5.5 (co-authored), fill_bc.py template", "date": "2026-11-30",
           "status": "PROPOSED", "fill_status": "TEMPLATE"}
ROUTE_RULES = [
    ("INTERNAL", r"\b(build|built|implement|wire|wiring|refactor|port(ed)?|selftest|unit ?test|test file|"
                 r"not[_ ]run|not[_ ]built|todo|stub|placeholder|rename|merge|ci\b|regenerat)"),
    ("WATCH", r"\b(standard|code[s]? \(|building code|regulat|mandate|policy|agency|guideline|certif|statute|law\b)"),
    ("LOOKUP", r"\b(date|dated|year|version|current|latest|last updated|undated)\b"),
    ("ASSEMBLY", r"\b(combin|join|bridg|coupl|integrat|cross-domain|link(ed|s)? between|assembl)"),
    ("REANALYSIS", r"\b(existing data|re-?run on|reanaly|already measured|dataset exists|data exists)"),
]
STOP = set("""a an the of to in on for and or but not no is are was were be been being it its this that these those
with as by at from into than then so such can could would should may might must will shall do does did done have has had
we you they he she i our your their there here what which who whom whose when where why how all any each every some
more most other same only own very just also too both either neither yet still about over under again further once
if else while because until between through during before after above below up down out off nothing none one two
three gap gaps open question questions unknown unknowns limitation limitations future work established whether""".split())
CODEY = re.compile(r"[{}();=<>\[\]_/\\]|\.py\b|\bdef\b|\bimport\b")

TAKEN_OUT = "[taken out"   # a row whose text was removed keeps its id; the marker gives no query words

def words(s):
    if s.startswith(TAKEN_OUT): return []
    return [w for w in re.findall(r"[a-z][a-z\-]{2,}", s.lower()) if w not in STOP]

def route(text):
    t = text.lower()
    for name, rx in ROUTE_RULES:
        if re.search(rx, t): return name
    return "STUDY"

def first_sentence(s):
    s = s.strip().split("\n")[0] if "\n" in s.strip() and len(s.strip().split("\n")[0]) > 25 else s.strip()
    m = re.match(r"(.{25,220}?[.;:!?])(\s|$)", s)
    return (m.group(1) if m else s[:220]).strip()

def load_readings(path):
    import os
    if not os.path.exists(path): return {}
    return {r["dedupe_key"]: r for r in (json.loads(l) for l in open(path, encoding="utf-8") if l.strip())}

def apply_reading(rec, rd):
    kind = rd["reading"]
    rec["reading"] = {"kind": kind, "why": rd.get("why"), "by": rd["drafted"]}
    if kind in ("NOT_A_GAP", "NOT_AN_OPEN_GAP"):
        rec.update(triage=kind, routes=VOID, queries_en=VOID, duplicate_of=VOID)
        return rec
    if kind == "SAME_WORDING_DIFFERENT_SUBJECT":
        rec.update(triage="LIVE", duplicate_of=VOID)
    for f in ("routes", "measurand", "scope", "counts_as_fill", "negative_fill", "queries_en",
              "source_test", "source_falsifier", "source", "source_note", "claim", "donor"):
        if f in rd and rd[f] is not None: rec[f] = rd[f]
    rec["drafted"] = dict(rec["drafted"], fill_status="READ", status="PROPOSED", by=rd["drafted"]["by"])
    return rec

def build(rows, readings=None):
    readings = readings or {}
    bc = [r for r in rows if r["tier"] in ("B", "C")]
    df = collections.Counter()
    for r in bc: df.update(set(words(r["statement"] + " " + (r.get("heading") or ""))))
    n = max(len(bc), 1)
    seen_cluster = {}
    out = []
    for r in bc:
        st = r["statement"]
        code_share = len(CODEY.findall(st)) / max(len(st.split()), 1)
        triage, dup_of = "LIVE", VOID
        if len(st.strip()) < 25: triage = "NOISE"
        elif code_share > 0.5: triage = "NOISE"
        elif r.get("cluster"):
            if r["cluster"] in seen_cluster: triage, dup_of = "DUPLICATE", seen_cluster[r["cluster"]]
            else: seen_cluster[r["cluster"]] = r["id"]
        text = st + " " + (r.get("heading") or "")
        ws = words(st)
        ranked = sorted(set(ws), key=lambda w: (df[w] if df[w] else n, w))  # rarest first
        terms = [w for w in ranked if df[w] <= n * 0.05][:6] or ranked[:4]
        rt = route(text) if triage == "LIVE" else VOID
        out.append({
            "fill_key": r["id"], "applies_to": [r["id"]], "repo": r["repo"],
            "where": f'{r["repo"]}/{r["path"]}:{r["line"] or "-"}', "tier": r["tier"],
            "triage": triage, "duplicate_of": dup_of, "drafted": DRAFTED,
            "measurand": VOID, "measurand_source": first_sentence(st) if triage == "LIVE" else VOID,
            "scope": VOID, "counts_as_fill": VOID, "negative_fill": VOID,
            "routes": ([rt] + ([] if rt == "INTERNAL" else ["INFERENCE"])) if rt else VOID,
            "queries_en": ([" ".join(terms)] if terms and rt not in (None, "INTERNAL") else VOID),
            "term_sets": VOID, "languages": VOID, "inference": VOID,
            "loop_eligible": False,
        })
        rd = readings.get(r.get("dedupe_key"))
        if rd: apply_reading(out[-1], rd)
    return out

if __name__ == "__main__":
    import os
    rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
    recs = build(rows, load_readings(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bc_readings.jsonl")))
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    live = [r for r in recs if r["triage"] == "LIVE"]
    print(json.dumps({"records": len(recs), "read": sum(1 for r in recs if r["drafted"].get("fill_status") == "READ"),
                      "triage": collections.Counter(r["triage"] for r in recs),
                      "route (LIVE)": collections.Counter(r["routes"][0] for r in live),
                      "searchable (LIVE, not INTERNAL)": sum(1 for r in live if r["routes"][0] != "INTERNAL")}))
