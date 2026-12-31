#!/usr/bin/env python3
"""
gap_search -- the weekly search loop over fill_conditions.jsonl (README "Next" item 2).

Status: v0, co-authored (Perplexity Computer), 2026-11-30. Implemented: fetch from keyless
APIs with raw snapshots + sha256, offline match into CANDIDATE rows, per-run search log,
audit report, watch-list state. NOT established: that any CANDIDATE bears on its gap (the
match is lexical, title + abstract only); that a language with no candidates has none
(VERIFY_NATIVE terms → UNSEARCHED-RELIABLY); that any gap is filled. stdlib only.

  python3 gap_search.py fetch   --out search/weekly/2026-11-30 [--since D --until D] [--only KEY,..]
  python3 gap_search.py offline --snapshots DIR/snapshots --out DIR2 [--runs-dir search/weekly]
  python3 gap_search.py restore --run search/weekly/2026-11-30 [--ref origin/gap-search-snapshots]
  python3 gap_search.py selftest

Snapshots (2026-11-30 decision): raw response bytes are NOT committed to main. Each run folder
on main keeps snapshots/manifest.json (sha256 of every raw response) and all outputs; the raw
files live on the orphan branch `gap-search-snapshots` under <run folder name>/ (one commit
per run) and in the Actions artifact (90 days). `restore` copies them back from that branch
into <run>/snapshots/, refusing unless the branch manifest is byte-identical to the committed
one and every file's sha256 matches; then `offline --snapshots <run>/snapshots` replays.

Stages. Only `fetch` touches the network; `offline` reproduces the same bytes from snapshots.

 1 PLAN     one job per unique (source, language, text), deduped across fill records:
              queries_en                      → en sources
              native_terms[set][en]           → en sources
              native_terms[set][lang], lang in record.languages → native sources for lang
            en sources:     Crossref, Europe PMC, arXiv, OpenAlex*
            native sources: Crossref (no language filter), OpenAlex* (language filter),
                            J-STAGE (ja), HAL (fr)
            * OpenAlex runs only with OPENALEX_API_KEY (or --openalex-anonymous). Without it,
              OpenAlex is listed per record as NOT_SEARCHED_BY_LOOP, not silently dropped.
              With it (enabled on user approval 2026-11-30): key sent only as Authorization:
              Bearer, redacted from anything written; free preflight GET /rate-limit gives
              activation + remaining budget; per-run cap min($0.80, remaining) / $0.001 per
              request (all passes); native-language jobs first, language:<lang> filter;
              serial <= 5/s (<= 1/s for > 5 boolean operators); 429 waits Retry-After;
              403 (key_not_activated) or a daily-budget 429 stops OpenAlex and every unsent
              job is NOT_RUN with the reason, never an empty result. If preflight shows the
              day already spent (below one request's cost — a second run the same UTC day),
              jobs are NOT_RUN with OPENALEX_DAY_BUDGET_EXHAUSTED (2026-12-31, issue #70);
              gap_search_finisher.yml resumes such a run on a fresh day. --openalex-cap-usd
              lowers a run's cap (manual runs: 0.20). search/openalex_day_ledger.jsonl records
              one line per run so a day's spend stays queryable (`gap_search.py ledger`).
 2 FETCH    raw response bytes saved to snapshots/<source>/<qid>.<ext> with sha256 in
            manifest.json BEFORE parsing. Polite: User-Agent (+ mailto from GAP_SEARCH_MAILTO,
            header only, never stored), per-source spacing, 3 attempts, timeout. A job that
            still fails is NOT_RUN and the run exits 3 after everything is written.
 3 MATCH    a returned item is a hit for a job only if every term of the job's text occurs in
            title + abstract (rule ALL_TERMS: CJK/kana/hangul parts by substring, other parts by
            word prefix). Window applied by the API, or offline where the API can't (J-STAGE).
            Scope gate (AI_ENTRY §3 query = terms × measurand × scope): an English hit also needs
            >= 3 of the record's distinctive anchor words (queries_en + measurand + scope, minus
            generic words, minus forms of the job's own terms, in <= 3 records' anchor sets);
            the exact title of a queries_en passes; non-English hits: NOT_APPLIED (anchors are
            English). Gate failures are TERM_ONLY rows in term_only.json: kept, not candidates.
            Removed: NO_MATCH (counted), OUT_OF_WINDOW, SEEN_IN_EARLIER_RUN (same fill_key +
            work in an earlier run folder dated before `until`). Same work from two sources
            → one candidate, both sources listed.
 4 REPORT   candidates.json (state CANDIDATE only, audit slot empty), search_log.json (per
            record: langs, sources, venues searched / NOT_SEARCHED_BY_LOOP, counts, window),
            report.md (candidates per gap for audit), pr_body.md (short), watch_list.json,
            term_only.json.

Rules kept from AI_ENTRY.md §5 / SCHEMA.md:
  read depth is SNIPPET (title only) or ABSTRACT; ceiling CANDIDATE. FULL_TEXT is never claimed.
  nothing found  → searched {langs, venues, date}; gap stays OPEN; never "no evidence exists".
  VERIFY_NATIVE language with no candidate → UNSEARCHED-RELIABLY.
  INFERENCE is not run by this loop; it proposes only (AI_ENTRY §4) → LEFT_TO_READER.
  negative_fill is never evaluated here; MEASURED_ABSENT is an audit decision.
  this script never writes FILLED / PARTIAL / reject / MEASURED_ABSENT. Audit decisions are
  read from search/audit.jsonl (written by a person); FILLED rows' opens_next → watch_list.json.
"""
import argparse, gzip, hashlib, html, json, os, re, sys, threading, time, unicodedata
import urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
FILL = os.path.join(HERE, "fill_conditions.jsonl")
AUDIT = os.path.join(HERE, "search", "audit.jsonl")
RUNS = os.path.join(HERE, "search", "weekly")
VOID = None
VERSION = "gap_search v0 2026-11-30"
WINDOW_DAYS = 14          # same overlap pattern as LID weekly intake: weekly runs overlap 7 days
PAGE = 25
ATTEMPTS = 4
TIMEOUT = 60
AUDIT_DECISIONS = ("FILLED", "PARTIAL", "reject", "MEASURED_ABSENT")

def sha(b): return hashlib.sha256(b).hexdigest()
def dumps(o): return json.dumps(o, ensure_ascii=False, indent=1, sort_keys=True) + "\n"

# ------------------------------------------------------------------ sources
def _w(since, until): return since.replace("-", ""), until.replace("-", "")

def url_crossref(text, lang, since, until):
    return "https://api.crossref.org/works?" + urllib.parse.urlencode({
        "query.bibliographic": text, "rows": PAGE,
        "filter": f"from-created-date:{since},until-created-date:{until}",
        "select": "DOI,title,original-title,abstract,created,issued,URL,type"})

def url_europepmc(text, lang, since, until):
    return "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({
        "query": f"({text}) AND FIRST_IDATE:[{since} TO {until}]", "format": "json",
        "resultType": "core", "pageSize": PAGE})

def url_arxiv(text, lang, since, until):
    s, u = _w(since, until)
    toks = [t for t in re.findall(r"[\w\-]+", text) if t.lower() not in STOP]
    q = " AND ".join(f"all:{t}" for t in toks) or f"all:{text}"
    return "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({
        "search_query": f"({q}) AND submittedDate:[{s}0000 TO {u}2359]",
        "start": 0, "max_results": PAGE})

def url_openalex(text, lang, since, until):
    t = text.replace(",", " ").replace("|", " ")
    f = f"title_and_abstract.search:{t},from_publication_date:{since},to_publication_date:{until}"
    if lang != "en": f += f",language:{lang}"
    return "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "filter": f, "per-page": PAGE,
        "select": "id,doi,title,display_name,language,publication_date,abstract_inverted_index,type"})

def url_jstage(text, lang, since, until):
    return "https://api.jstage.jst.go.jp/searchapi/do?" + urllib.parse.urlencode({
        "service": 3, "keyword": text, "pubyearfrom": since[:4], "pubyearto": until[:4], "count": PAGE})

def url_hal(text, lang, since, until):
    return "https://api.archives-ouvertes.fr/search/?" + urllib.parse.urlencode({
        "q": text, "rows": PAGE, "wt": "json",
        "fq": f"submittedDate_tdate:[{since}T00:00:00Z TO {until}T23:59:59Z]",
        "fl": "docid,halId_s,uri_s,doiId_s,title_s,abstract_s,language_s,submittedDate_s,docType_s"})

def _strip(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
def _dp(d):
    p = ((d or {}).get("date-parts") or [[None]])[0]
    return "-".join(f"{x:02d}" if i else str(x) for i, x in enumerate(p) if x is not None) or VOID

def parse_crossref(b):
    m = json.loads(b)["message"]; out = []
    for it in m.get("items", []):
        title = " ".join(it.get("title") or []) or " ".join(it.get("original-title") or [])
        doi = (it.get("DOI") or "").lower() or VOID
        out.append({"id": doi, "doi": doi, "url": it.get("URL") or (f"https://doi.org/{doi}" if doi else VOID),
                    "title": _strip(title), "abstract": _strip(it.get("abstract")),
                    "date": (it.get("created") or {}).get("date-time", "")[:10] or _dp(it.get("issued")),
                    "language": VOID, "type": it.get("type") or VOID})
    return out, m.get("total-results")

def parse_europepmc(b):
    d = json.loads(b); out = []
    for r in d.get("resultList", {}).get("result", []):
        doi = (r.get("doi") or "").lower() or VOID
        rid = f'{r.get("source")}:{r.get("id")}'
        url = f"https://doi.org/{doi}" if doi else f'https://europepmc.org/article/{r.get("source")}/{r.get("id")}'
        lang = r.get("language")
        out.append({"id": doi or rid, "doi": doi, "url": url, "title": _strip(r.get("title")),
                    "abstract": _strip(r.get("abstractText")),
                    "date": r.get("firstIndexDate") or r.get("firstPublicationDate") or VOID,
                    "language": lang if lang else VOID,
                    "type": ",".join((r.get("pubTypeList") or {}).get("pubType") or []) or VOID})
    return out, d.get("hitCount")

ATOM = "{http://www.w3.org/2005/Atom}"
def parse_arxiv(b):
    root = ET.fromstring(b); out = []
    tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    for e in root.findall(ATOM + "entry"):
        aid = (e.findtext(ATOM + "id") or "").strip()
        doi = e.findtext("{http://arxiv.org/schemas/atom}doi")
        out.append({"id": (doi or "").lower() or aid, "doi": (doi or "").lower() or VOID, "url": aid,
                    "title": _strip(e.findtext(ATOM + "title")), "abstract": _strip(e.findtext(ATOM + "summary")),
                    "date": (e.findtext(ATOM + "published") or "")[:10] or VOID,
                    "language": VOID, "type": "preprint"})
    return out, int(tot.text) if tot is not None and tot.text else VOID

def _inv(ii):
    if not ii: return ""
    pos = sorted((p, w) for w, ps in ii.items() for p in ps)
    return " ".join(w for _, w in pos)

def parse_openalex(b):
    d = json.loads(b); out = []
    for w in d.get("results", []):
        doi = (w.get("doi") or "").replace("https://doi.org/", "").lower() or VOID
        out.append({"id": doi or w.get("id"), "doi": doi, "url": w.get("doi") or w.get("id"),
                    "title": _strip(w.get("title") or w.get("display_name")),
                    "abstract": _strip(_inv(w.get("abstract_inverted_index"))),
                    "date": w.get("publication_date") or VOID, "language": w.get("language") or VOID,
                    "type": w.get("type") or VOID})
    return out, (d.get("meta") or {}).get("count")

def parse_jstage(b):
    root = ET.fromstring(b); out = []
    tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    for e in root.findall(ATOM + "entry"):
        t_ja = e.findtext(f"{ATOM}article_title/{ATOM}ja") or ""
        t_en = e.findtext(f"{ATOM}article_title/{ATOM}en") or ""
        doi = (e.findtext("{http://prismstandard.org/namespaces/basic/2.0/}doi") or "").lower()
        link = e.findtext(f"{ATOM}article_link/{ATOM}ja") or e.findtext(f"{ATOM}article_link/{ATOM}en") or e.findtext(ATOM + "id")
        out.append({"id": doi or (link or "").strip(), "doi": doi or VOID, "url": (link or "").strip() or VOID,
                    "title": _strip(" / ".join(x for x in (t_ja, t_en) if x.strip())), "abstract": "",
                    "date": (e.findtext(ATOM + "updated") or "")[:10] or VOID,
                    "language": "ja" if t_ja.strip() else VOID, "type": "article",
                    "date_kind": "jstage_entry_updated"})
    return out, int(tot.text) if tot is not None and tot.text and tot.text.strip().isdigit() else VOID

def parse_hal(b):
    d = json.loads(b)["response"]; out = []
    for r in d.get("docs", []):
        doi = (r.get("doiId_s") or "").lower()
        ab = r.get("abstract_s"); ab = " ".join(ab) if isinstance(ab, list) else (ab or "")
        ti = r.get("title_s"); ti = " / ".join(ti) if isinstance(ti, list) else (ti or "")
        lg = r.get("language_s"); lg = lg[0] if isinstance(lg, list) and lg else (lg or VOID)
        out.append({"id": doi or r.get("halId_s") or str(r.get("docid")), "doi": doi or VOID,
                    "url": r.get("uri_s") or VOID, "title": _strip(ti), "abstract": _strip(ab),
                    "date": (r.get("submittedDate_s") or "")[:10] or VOID, "language": lg,
                    "type": r.get("docType_s") or VOID})
    return out, d.get("numFound")

SOURCES = {
    #  name        url builder      parser          ext     spacing s  langs   venue string it covers
    "crossref":  (url_crossref,   parse_crossref,  "json", 1.0,  "any", VOID),
    "europepmc": (url_europepmc,  parse_europepmc, "json", 0.25, "en",  VOID),
    "arxiv":     (url_arxiv,      parse_arxiv,     "xml",  4.0,  "en",  VOID),
    "openalex":  (url_openalex,   parse_openalex,  "json", 0.2,  "any", "OpenAlex (multilingual metadata)"),
    "jstage":    (url_jstage,     parse_jstage,    "xml",  1.0,  "ja",  "J-STAGE"),
    "hal":       (url_hal,        parse_hal,       "json", 0.5,  "fr",  "HAL"),
}
WORKERS = {"europepmc": 5}   # Europe PMC answers in 5-20 s; Crossref's public pool allows 1 concurrent
WINDOW_BY = {"crossref": "API from/until-created-date", "europepmc": "API FIRST_IDATE",
             "arxiv": "API submittedDate", "openalex": "API publication_date (created_date is a paid filter)",
             "jstage": "OFFLINE on entry <updated> (API takes years only)", "hal": "API submittedDate_tdate"}
NO_API_REASON = {
    "CORE": "API needs a key", "BASE": "API needs IP registration",
    "Google Scholar with language filter": "no API; terms of service",
    "CiNii Research": "OpenSearch needs an appid", "KCI": "API needs a key",
    "OpenAlex (multilingual metadata)": "no OPENALEX_API_KEY; anonymous budget is shared per IP "
                                        "(refused from the test sandbox 2026-11-30)",
}
def no_api_reason(v): return NO_API_REASON.get(v, "venue has no keyless API")

# OpenAlex (enabled on user approval 2026-11-30). Free key: $1/day budget; a /works request with
# title_and_abstract.search is costed here as a "search" ($0.001, the conservative of the two published
# costs); /rate-limit is free. Per-second limit with a free key is 30 (2 for > 5 boolean operators):
# this loop runs OpenAlex serially at <= 5/s, <= 1/s for broad boolean text.
OPENALEX_RATE_URL = "https://api.openalex.org/rate-limit"
OPENALEX_COST_USD = 0.001
OPENALEX_RUN_CAP_USD = 0.80          # per run, below the $1/day free budget (leaves 0.20 for other use)
OPENALEX_HALT_429 = ("daily", "budget", "quota", "insufficient", "credits")   # 429 reasons that won't heal today
# 2026-12-31 (method-layer issue #70): on 2026-12-03 a manual run ($0.547) and the ~26 h late
# scheduled run ($0.453) split the $1 day exactly, and the scheduled run's resume pass prefetched
# /rate-limit showing $0 → "OPENALEX_BUDGET_CAP: cap 0", which hid the real cause. Two changes:
# a distinct reason when preflight already shows the day spent (below the cost of one request),
# and a day ledger (search/openalex_day_ledger.jsonl, one line per run) so what a UTC day spent
# is recorded even when the final manifest drops the budget block (resume-with-nothing-left bug,
# see fetch()). /rate-limit stays the live truth; the ledger is the record.
DAY_EXHAUSTED_REASON = "OPENALEX_DAY_BUDGET_EXHAUSTED"

BREAKER = 3      # consecutive failed jobs (after all attempts) that stop a source for the pass
PACE_MAX = 4.0   # seconds between OpenAlex requests at most, after repeated 429s

def redact(x, key):
    return x.replace(key, "[REDACTED]") if key and isinstance(x, str) else x

def broad_boolean(text): return len(re.findall(r"\b(?:AND|OR|NOT)\b", text)) > 5

def http_error_reason(ex):
    """HTTPError → short reason incl. the API's own code/reason (OpenAlex: key_not_activated, ...)"""
    detail = ""
    try:
        b = ex.read(4000) if hasattr(ex, "read") else b""
        d = json.loads(b) if b else {}
        if isinstance(d, dict):
            detail = " ".join(str(d[k]) for k in ("code", "reason") if d.get(k)) or str(d.get("error") or "")
            if d.get("message") and not detail: detail = str(d["message"])[:160]
    except Exception:
        pass
    return f"HTTPError {ex.code}: {ex.reason}" + (f" [{detail}]" if detail else "")

def openalex_preflight(key, getter, headers, cap_usd=None):
    """free GET /rate-limit: activation + remaining budget → request cap for this run. Key never returned.

    cap_usd: per-run cap override (workflow_dispatch passes a lower one so a manual run cannot
    eat the weekly scheduled run's budget; default OPENALEX_RUN_CAP_USD).
    Sets day_exhausted=True when the day's remaining budget is below the cost of one request
    (a second run the same UTC day spent it) — fetch() then NOT_RUNs OpenAlex with
    OPENALEX_DAY_BUDGET_EXHAUSTED instead of the misleading per-run-cap message."""
    out = {"cap_usd": OPENALEX_RUN_CAP_USD if cap_usd is None else cap_usd, "cost_per_request_usd": OPENALEX_COST_USD}
    try:
        d = json.loads(getter(OPENALEX_RATE_URL, headers))
        rl = d.get("rate_limit") or {}
        rem = rl.get("daily_remaining_usd")
        cost = (rl.get("endpoint_costs_usd") or {}).get("search")
        if isinstance(cost, (int, float)) and cost > 0: out["cost_per_request_usd"] = max(OPENALEX_COST_USD, cost)
        out.update(state="OK", daily_remaining_usd=rem, daily_budget_usd=rl.get("daily_budget_usd"))
        if isinstance(rem, (int, float)):
            out["cap_usd"] = round(max(0.0, min(out["cap_usd"], rem)), 4)
            out["day_exhausted"] = rem < out["cost_per_request_usd"]
    except urllib.error.HTTPError as ex:
        r = http_error_reason(ex)
        out.update(state="REFUSED" if ex.code in (401, 403) else "ERROR", error=redact(r, key))
    except Exception as ex:
        out.update(state="ERROR", error=redact(f"{type(ex).__name__}: {ex}"[:300], key))
    out["cap_requests"] = int(round(out["cap_usd"] / out["cost_per_request_usd"], 6))
    if out["state"] == "REFUSED": out["cap_requests"] = 0
    return out

def sources_for(lang, openalex):
    out = [s for s, spec in SOURCES.items() if spec[4] in ("any", lang)]
    return [s for s in out if s != "openalex" or openalex]

# ------------------------------------------------------------------ matching
STOP = set("""a an and are as at be by for from in into is it of on or the to with without vs via per
than that this these those over under within between across after before during its their not no
der die das und oder von zu mit im den des ein eine la le les de des du et en el los las y del por
para con il di e da""".split())
CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\uf900-\ufaff]")
WORD = re.compile(r"[^\W_]+(?:[-'][^\W_]+)*", re.U)

def norm(s): return unicodedata.normalize("NFKC", s or "").lower()

def terms_of(text):
    """the parts a hit must contain: CJK parts whole, other words ≥3 chars minus stopwords"""
    out = []
    for part in norm(text).split():
        if CJK.search(part):
            out.append(("SUB", part)); continue
        for w in WORD.findall(part):
            for x in w.split("-"):
                if len(x) >= 3 and x not in STOP: out.append(("WORD", x))
    seen = set(); res = []
    for t in out:
        if t not in seen: seen.add(t); res.append(t)
    return res

def word_hit(tok, words):
    if len(tok) <= 4:
        b = tok[:-1] if tok.endswith("s") and len(tok) > 3 else tok
        return any(w in (b, b + "s", b + "es") for w in words)
    L = max(5, len(tok) - 3)
    return any(w.startswith(tok[:L]) for w in words)

def match(text, hay):
    h = norm(hay); words = set(re.findall(r"[^\W_]+", h))
    terms = terms_of(text)
    if not terms: return False, []
    found = [t for k, t in terms if (t in h if k == "SUB" else word_hit(t, words))]
    return len(found) == len(terms), found

STRENGTHS = ("PHRASE_IN_TITLE", "ALL_IN_TITLE", "PHRASE_IN_ABSTRACT", "ALL_IN_TITLE_PLUS_ABSTRACT")
def strength(text, title, abstract):
    """declared sort key for the report (not a judgment of relevance)"""
    ph = " ".join(norm(text).split()); t = " ".join(norm(title).split())
    if ph and ph in t: return STRENGTHS[0]
    if match(text, title)[0]: return STRENGTHS[1]
    if ph and ph in " ".join(norm(abstract).split()): return STRENGTHS[2]
    return STRENGTHS[3]

# measurand template shared by the 72 hypothesis-engine records; carries no topic
TEMPLATE = set("""whether claim holds under own stated conditions condition separates
corroborating contradicting sources any country year unless gap wider region regional""".split())
# generic research vocabulary: never distinctive, never an anchor
GENERIC = set("""was were has have had been being which where when what who how why can could may might
will would should must also more most less two three one first second new based using used use study
studies result results method methods analysis data model models modeling modelling system systems
approach approaches specific effective internal external mean means search per each all other such
evaluation assessment review framework general level levels case cases rate rates type types part
large small high low time times work works paper report reports""".split())
GATE_MIN = 3
DF_MAX = 3        # an anchor word shared by more than 3 records' anchor sets is not distinctive
def raw_anchors(r):
    txt = " ".join((r.get("queries_en") or []) + [r.get("measurand") or "", r.get("scope") or ""])
    return {t for k, t in terms_of(txt) if k == "WORD" and t not in TEMPLATE and t not in GENERIC}

def set_anchor_df(records):
    global ANCHOR_DF
    ANCHOR_DF = {}
    for r in records:
        for t in raw_anchors(r): ANCHOR_DF[t] = ANCHOR_DF.get(t, 0) + 1
ANCHOR_DF = {}

def anchors(r):
    """the record's own distinctive words (queries_en + measurand + scope, in <= DF_MAX records):
    AI_ENTRY §3 query = terms × measurand × scope"""
    return sorted(t for t in raw_anchors(r) if ANCHOR_DF.get(t, 1) <= DF_MAX)

def scope_gate(r, job_text, kinds, lang, strength_, hay):
    """English hits need >= GATE_MIN anchor words beyond the job's own terms; exact title of a
    queries_en (PHRASE_IN_TITLE) passes; non-English hits: NOT_APPLIED (anchors are English)"""
    if lang != "en": return "NOT_APPLIED_CROSS_LANGUAGE", []
    if "queries_en" in kinds and strength_ == STRENGTHS[0]: return "PASS_EXACT_TITLE", []
    own = {t for _, t in terms_of(job_text)}
    words = set(re.findall(r"[^\W_]+", norm(hay)))
    # an anchor that is a form of the job's own term (hazard/hazards, chain/chained) adds nothing
    got = [a for a in anchors(r) if not word_hit(a, own) and not any(word_hit(o, {a}) for o in own)
           and word_hit(a, words)]
    return ("PASS" if len(got) >= GATE_MIN else "TERM_ONLY"), got

def quote(abstract, found, n=40):
    if not abstract: return VOID, False
    best, score = VOID, 0
    for s in re.split(r"(?<=[.!?。])\s+", abstract):
        sc = sum(1 for t in found if t in norm(s))
        if sc > score: best, score = s, sc
    if best is VOID: return VOID, False
    w = best.split()
    return (" ".join(w[:n]), len(w) > n)

# ------------------------------------------------------------------ plan
def load_records(path=FILL, only=None, include_retired=False):
    """rows marked "retired" (a gap id the register retired) stay in the file for history
    but are not searched; rows marked "waiting" (fill condition not ready, e.g. source paper unread)
    are not searched until that field is removed; include_retired=True keeps both
    (document-frequency gate only)"""
    rs = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    if not include_retired: rs = [r for r in rs if not r.get("retired") and not r.get("waiting")]
    if only: rs = [r for r in rs if r["fill_key"] in set(only.split(","))]
    return rs

def record_queries(r):
    """(lang, text, kind) the record asks for, per AI_ENTRY §3"""
    out = [("en", q, "queries_en") for q in (r.get("queries_en") or [])]
    langs = set(r.get("languages") or [])
    for s in r.get("term_sets") or []:
        for lang, ts in sorted(((r.get("native_terms") or {}).get(s) or {}).items()):
            if lang != "en" and lang not in langs: continue
            out += [(lang, t, f"native_terms.{s}") for t in ts]
    return out

def qid(source, lang, text): return sha(f"{source}|{lang}|{text}".encode())[:16]

def plan(records, since, until, openalex):
    jobs = {}
    for r in records:
        for lang, text, kind in record_queries(r):
            for s in sources_for(lang, openalex):
                k = qid(s, lang, text)
                j = jobs.setdefault(k, {"qid": k, "source": s, "lang": lang, "text": text, "kinds": [],
                                        "fill_keys": [], "url": SOURCES[s][0](text, lang, since, until)})
                if kind not in j["kinds"]: j["kinds"].append(kind)
                if r["fill_key"] not in j["fill_keys"]: j["fill_keys"].append(r["fill_key"])
    return [jobs[k] for k in sorted(jobs)]

# ------------------------------------------------------------------ fetch
def window(since, until):
    u = date.fromisoformat(until) if until else date.today()
    s = date.fromisoformat(since) if since else u - timedelta(days=WINDOW_DAYS)
    if s > u: raise SystemExit(f"FAIL: since {s} is after until {u}")
    return s.isoformat(), u.isoformat()

def user_agent():
    m = os.environ.get("GAP_SEARCH_MAILTO", "").strip()
    return "method-layer-gap-search/0.1 (+https://github.com/JinnZ2/method-layer" + (f"; mailto:{m})" if m else ")")

def http_get(url, headers, timeout=TIMEOUT):
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout).read()

def fetch_one(job, getter, headers, sleep, budget=None, pace=None, trail=None):
    """budget (OpenAlex): dict with 'left' billable requests. Every sent request is counted, then a
    per-second 429 is given back (OpenAlex: 429s cost nothing); ATTEMPTS still bounds each job.
    pace: dict {'s': spacing} raised on 429. trail: list collecting errors of failed attempts.
    Returns (body, attempts, err, halt): halt = reason to stop all further jobs of this source."""
    err = VOID; attempts = 0
    for attempts in range(1, ATTEMPTS + 1):
        if budget is not None:
            if budget["left"] <= 0:
                m = f"OPENALEX_BUDGET_CAP: per-run cap of {budget['cap']} requests reached"
                return None, attempts - 1, m + "; not sent", m
            budget["left"] -= 1; budget["sent"] += 1
        if err and trail is not None: trail.append(err)
        try:
            body = getter(job["url"], headers)
            SOURCES[job["source"]][1](body)      # must parse, else it's an error, not an empty result
            return body, attempts, VOID, None
        except urllib.error.HTTPError as ex:
            err = http_error_reason(ex)
            if ex.code in (401, 403) and job["source"] == "openalex":
                return None, attempts, err, err     # key_not_activated / invalid key: stop OpenAlex, never empty
            if 400 <= ex.code < 500 and ex.code not in (408, 429): break   # a bad request won't heal
            wait = 2 * attempts
            if ex.code == 429:
                if job["source"] == "openalex" and any(w in err.lower() for w in OPENALEX_HALT_429):
                    return None, attempts, err, err  # daily budget spent: retrying won't help today
                if budget is not None:
                    budget["left"] += 1; budget["sent"] -= 1; budget["free_429"] = budget.get("free_429", 0) + 1
                ra = None
                try: ra = float((ex.headers or {}).get("Retry-After"))
                except (TypeError, ValueError): pass
                wait = min(60, max(1.0, ra)) if ra is not None else 10 * attempts
                if pace is not None: pace["s"] = min(PACE_MAX, max(pace["s"] * 2, 0.5))
            sleep(wait)
        except Exception as ex:   # recorded, never swallowed
            err = f"{type(ex).__name__}: {ex}"[:300]
            sleep(2 * attempts)
    return None, attempts, err, None

def fetch(jobs, snapdir, since, until, openalex_key=None, getter=http_get, sleep=time.sleep, progress=False,
          resume=False, openalex_cap_usd=None):
    """resume=True: keep SAVED entries of an existing manifest (same window), re-run the rest

    openalex_cap_usd: per-run OpenAlex cap override (see openalex_preflight)."""
    os.makedirs(snapdir, exist_ok=True)
    entries = {}; lock = threading.Lock()
    mp = os.path.join(snapdir, "manifest.json")
    if resume and os.path.exists(mp):
        old = json.load(open(mp, encoding="utf-8"))
        if (old["since"], old["until"]) != (since, until):
            raise SystemExit(f"FAIL: --resume window {since}…{until} differs from manifest {old['since']}…{old['until']}")
        want = {j["qid"] for j in jobs}
        entries = {e["qid"]: e for e in old["entries"] if e["state"] == "SAVED" and e["qid"] in want}
        jobs_all = jobs
        jobs = [j for j in jobs if j["qid"] not in entries]
        if progress: print(f"resume: {len(entries)} kept, {len(jobs)} to run", file=sys.stderr)
    else:
        jobs_all = jobs
    oa_jobs = [j for j in jobs if j["source"] == "openalex"]
    pre = budget = None
    if oa_jobs:
        h = {"User-Agent": user_agent(), "Accept": "*/*"}
        if openalex_key: h["Authorization"] = f"Bearer {openalex_key}"
        pre = openalex_preflight(openalex_key, getter, h, cap_usd=openalex_cap_usd)
        run_cap_requests = int(round((OPENALEX_RUN_CAP_USD if openalex_cap_usd is None else openalex_cap_usd)
                                     / OPENALEX_COST_USD, 6))
        if resume and os.path.exists(mp):   # the per-run cap covers all passes of one run
            pb = json.load(open(mp, encoding="utf-8")).get("openalex_budget") or {}
            done = pb.get("requests_sent", 0) + pb.get("earlier_passes_requests_sent", 0)
            pre["cap_requests"] = max(0, min(pre["cap_requests"], run_cap_requests - done))
        budget = {"cap": pre["cap_requests"], "left": pre["cap_requests"], "sent": 0}
    def run_source(src, js):
        headers = {"User-Agent": user_agent(), "Accept": "*/*"}
        if src == "openalex" and openalex_key: headers["Authorization"] = f"Bearer {openalex_key}"
        pace = {"s": SOURCES[src][3]}
        halt = None; consec = 0
        if src == "openalex":
            js = sorted(js, key=lambda j: (j["lang"] == "en", j["qid"]))   # native-language jobs first
            if pre and pre["state"] == "REFUSED": halt = f"{pre['error']} (preflight /rate-limit)"
            elif pre and pre.get("day_exhausted"):
                halt = (f"{DAY_EXHAUSTED_REASON}: /rate-limit shows ${pre['daily_remaining_usd']} remaining "
                        f"at preflight, below the cost of one request; another run the same UTC day has "
                        f"likely spent the daily budget. Not retried today; resume this run on a fresh "
                        f"UTC day (gap_search_finisher.yml does this automatically).")
        for j in js:
            t0 = time.time()
            if halt:
                body, attempts, err = None, 0, f"not sent: {halt}"
            else:
                trail = []
                body, attempts, err, h = fetch_one(j, getter, headers, sleep, budget if src == "openalex" else None,
                                                   pace, trail)
                if h: halt = h
            err = redact(err, openalex_key)
            e = {k: j[k] for k in ("qid", "source", "lang", "text", "kinds", "fill_keys", "url")}
            e["url"] = redact(e["url"], openalex_key)
            e["attempts"] = attempts
            if not halt and attempts > 1 and trail:
                e["earlier_attempt_errors"] = [redact(t, openalex_key) for t in trail]
            if body is None:
                e.update(state="NOT_RUN", error=err)
            else:
                name = f"{src}/{j['qid']}.{SOURCES[src][2]}.gz"
                os.makedirs(os.path.join(snapdir, src), exist_ok=True)
                with open(os.path.join(snapdir, name), "wb") as f: f.write(gzip.compress(body, mtime=0))
                e.update(state="SAVED", file=name, bytes=len(body), sha256=sha(body),
                         stored="gzip (mtime 0); sha256 and bytes are of the raw response")
            with lock:
                entries[j["qid"]] = e
                if progress: print(f"  {len(entries)}/{len(jobs)} {src} {e['state']} {time.time()-t0:.1f}s a{attempts}"
                                   + (f" {e.get('error')}" if e.get("error") else ""), file=sys.stderr, flush=True)
            if body is None and not halt:
                consec += 1
                if consec >= BREAKER:
                    halt = f"SOURCE_UNAVAILABLE: {consec} consecutive jobs failed after {ATTEMPTS} attempts ({err[:80]})"
            elif body is not None:
                consec = 0
            if body is None and halt: continue
            sp = max(1.0, pace["s"]) if src == "openalex" and broad_boolean(j["text"]) else pace["s"]
            sleep(max(0.0, sp - (time.time() - t0)))
    by = {}
    for j in jobs: by.setdefault(j["source"], []).append(j)
    th = []
    for s, js in sorted(by.items()):
        n = WORKERS.get(s, 1)
        th += [threading.Thread(target=run_source, args=(s, js[i::n])) for i in range(n)]
    for t in th: t.start()
    for t in th: t.join()
    man = {"tool": VERSION, "since": since, "until": until,
           "openalex": "RUN" if any(j["source"] == "openalex" for j in jobs_all) else "NOT_SEARCHED_BY_LOOP",
           "entries": [entries[k] for k in sorted(entries)]}
    if pre is not None:
        oa = dict(pre, requests_sent=budget["sent"], free_429_retries=budget.get("free_429", 0), est_cost_usd=round(budget["sent"] * pre["cost_per_request_usd"], 4),
                  note="cost estimated as requests_sent x cost_per_request_usd (search cost); per-second 429s "
                       "are free and listed apart as free_429_retries")
        if resume and os.path.exists(mp):
            prev = (json.load(open(mp, encoding="utf-8")).get("openalex_budget") or {})
            oa["earlier_passes_requests_sent"] = prev.get("requests_sent", 0) + prev.get("earlier_passes_requests_sent", 0)
        man["openalex_budget"] = {k: redact(v, openalex_key) for k, v in oa.items()}
    elif resume and os.path.exists(mp):
        # 2026-12-31 (issue #70): a resume pass whose OpenAlex jobs are all SAVED kept has no
        # oa_jobs left, so pre stays None and the budget block was dropped from the rewritten
        # manifest (seen in the 2026-12-16 and 2026-12-23 run folders). Carry it forward.
        pb = json.load(open(mp, encoding="utf-8")).get("openalex_budget")
        if pb:
            man["openalex_budget"] = dict(pb, carried_from_earlier_pass=True,
                                          note=str(pb.get("note", "")) +
                                               "; carried forward: this resume pass had no OpenAlex jobs left to run")
    with open(os.path.join(snapdir, "manifest.json"), "w", encoding="utf-8") as f: f.write(dumps(man))
    return man

# ------------------------------------------------------------------ offline
def load_snapshots(snapdir):
    man = json.load(open(os.path.join(snapdir, "manifest.json"), encoding="utf-8"))
    out = []
    for e in man["entries"]:
        if e.get("state") != "SAVED": out.append((e, None, None)); continue
        b = open(os.path.join(snapdir, e["file"]), "rb").read()
        if e["file"].endswith(".gz"): b = gzip.decompress(b)
        if sha(b) != e["sha256"]: raise SystemExit(f"FAIL: snapshot {e['file']} sha256 does not match manifest")
        items, total = SOURCES[e["source"]][1](b)
        out.append((e, items, total))
    return man, out

SNAP_BRANCH = "gap-search-snapshots"

def restore(run_dir, ref="origin/" + SNAP_BRANCH, path=None, do_fetch=True, git_cwd=None):
    """copy raw snapshots of one run back from the snapshot branch; verify against the committed manifest"""
    import subprocess
    cwd = git_cwd or HERE
    snapdir = os.path.join(run_dir, "snapshots")
    mp = os.path.join(snapdir, "manifest.json")
    committed = open(mp, "rb").read()
    path = path or os.path.basename(os.path.normpath(run_dir))
    def git(*a):
        r = subprocess.run(["git", *a], cwd=cwd, capture_output=True)
        if r.returncode: raise SystemExit(f"FAIL: git {' '.join(a)}: {r.stderr.decode(errors='replace').strip()}")
        return r.stdout
    if do_fetch and ref.startswith("origin/"):
        b = ref[len("origin/"):]
        git("fetch", "--quiet", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
    if git("show", f"{ref}:{path}/manifest.json") != committed:
        raise SystemExit(f"FAIL: {ref}:{path}/manifest.json differs from committed {mp}")
    man = json.loads(committed)
    n = 0
    for e in man["entries"]:
        if e.get("state") != "SAVED": continue
        b = git("show", f"{ref}:{path}/{e['file']}")
        raw = gzip.decompress(b) if e["file"].endswith(".gz") else b
        if sha(raw) != e["sha256"]: raise SystemExit(f"FAIL: {ref}:{path}/{e['file']} sha256 does not match manifest")
        fp = os.path.join(snapdir, e["file"]); os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "wb") as f: f.write(b)
        n += 1
    return n

def earlier_seen(runs_dir, until):
    seen = set()
    if not runs_dir or not os.path.isdir(runs_dir): return seen
    for d in sorted(os.listdir(runs_dir)):
        f = os.path.join(runs_dir, d, "candidates.json")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) or d >= until or not os.path.exists(f): continue
        for c in json.load(open(f, encoding="utf-8")).get("candidates", []):
            seen.add((c["fill_key"], c["work"]["key"]))
    return seen

def load_audit(path, records):
    """person-written decisions; read only. Bad lines are reported, not applied."""
    keys = {r["fill_key"]: r for r in records}; ok, bad = [], []
    if not path or not os.path.exists(path): return ok, bad
    for n, l in enumerate(open(path, encoding="utf-8"), 1):
        if not l.strip(): continue
        try: a = json.loads(l)
        except ValueError: bad.append({"line": n, "reason": "not JSON"}); continue
        why = VOID
        if a.get("decision") not in AUDIT_DECISIONS: why = f"decision must be one of {AUDIT_DECISIONS}"
        elif a.get("fill_key") not in keys: why = "unknown fill_key"
        elif not a.get("by") or not a.get("date"): why = "by and date required (audit is a person's act)"
        elif a["decision"] == "reject" and not a.get("reason"): why = "reject needs a reason"
        elif a["decision"] == "MEASURED_ABSENT" and not keys[a["fill_key"]].get("negative_fill"):
            why = "MEASURED_ABSENT only via a met negative_fill; this record has none"
        (bad.append({"line": n, "reason": why}) if why else ok.append(a))
    return ok, bad

def lang_state(lang, rec, n_cand, not_run, ran):
    # 2026-12-02: candidates found while another source for this language was NOT_RUN →
    # CANDIDATES_PARTIAL (before, NOT_RUN was checked first and hid the candidates). The slot is
    # still incomplete: its NOT_RUN jobs stay in the NOT_RUN table and the run still fails.
    if not_run and n_cand: return "CANDIDATES_PARTIAL"
    if not_run: return "NOT_RUN"
    if n_cand: return "CANDIDATES"
    if not ran: return "NOT_SEARCHED_BY_LOOP"
    if lang != "en" and rec.get("native_terms_status") == "VERIFY_NATIVE": return "UNSEARCHED-RELIABLY"
    return "SEARCHED_NONE_FOUND"

def offline(records, snapdir, out, runs_dir=None, audit_path=None, df_records=None):
    man, snaps = load_snapshots(snapdir)
    since, until = man["since"], man["until"]
    openalex_ran = man.get("openalex") == "RUN"
    recs = {r["fill_key"]: r for r in records}
    set_anchor_df(df_records or records)   # full fill file, so an --only subset gates the same way
    seen_before = earlier_seen(runs_dir, until)
    cands = {}; removed = {"NO_MATCH": 0, "OUT_OF_WINDOW": 0, "SEEN_IN_EARLIER_RUN": 0, "NO_TITLE": 0}
    per_job = []; not_run = []
    for e, items, total in snaps:
        pj = {"qid": e["qid"], "source": e["source"], "lang": e["lang"], "text": e["text"], "state": e["state"]}
        if items is None:
            not_run.append({k: e.get(k) for k in ("qid", "source", "lang", "text", "error", "fill_keys")})
            per_job.append(pj); continue
        pj.update(returned=len(items), total=total, matched=0,
                  truncated=bool(isinstance(total, int) and total > len(items)))
        for it in items:
            if not it["title"]: removed["NO_TITLE"] += 1; continue
            if e["source"] == "jstage" and not (it["date"] and since <= it["date"] <= until):
                removed["OUT_OF_WINDOW"] += 1; continue
            ok, found = match(e["text"], it["title"] + " " + it["abstract"])
            if not ok: removed["NO_MATCH"] += 1; continue
            pj["matched"] += 1
            wkey = (it["doi"] or it["id"] or it["url"] or "").lower()
            for fk in e["fill_keys"]:
                if fk not in recs: continue
                if (fk, wkey) in seen_before: removed["SEEN_IN_EARLIER_RUN"] += 1; continue
                c = cands.get((fk, wkey))
                if c is None:
                    r = recs[fk]
                    q, cut = quote(it["abstract"], found)
                    c = cands[(fk, wkey)] = {
                        "candidate_id": "C-" + sha(f"{fk}|{wkey}".encode())[:12],
                        "fill_key": fk, "applies_to": r["applies_to"], "state": "CANDIDATE",
                        "route": [x for x in (r.get("routes") or []) if x != "INFERENCE"] or VOID,
                        "work": {"key": wkey, "url": it["url"], "doi": it["doi"], "title": it["title"],
                                 "date": it["date"], "language": it["language"], "type": it["type"]},
                        "read_depth": "ABSTRACT" if it["abstract"] else "SNIPPET",
                        "ceiling": "CANDIDATE (read-depth ceiling: SNIPPET/ABSTRACT)",
                        "quote": q, "quote_truncated": cut, "produced_by": [], "sources": [],
                        "translation": VOID,
                        "audit": {"decision": VOID, "by": VOID, "date": VOID, "reason": VOID,
                                  "allowed": list(AUDIT_DECISIONS)}}
                if e["source"] not in c["sources"]: c["sources"].append(e["source"])
                st_ = strength(e["text"], it["title"], it["abstract"])
                gate, got = scope_gate(recs[fk], e["text"], e["kinds"], e["lang"], st_, it["title"] + " " + it["abstract"])
                pb = {"qid": e["qid"], "source": e["source"], "lang": e["lang"], "query": e["text"],
                      "kinds": e["kinds"], "match": {"rule": "ALL_TERMS", "found": found, "strength": st_,
                                                     "scope_gate": gate, "anchors_found": got}}
                if pb not in c["produced_by"]: c["produced_by"].append(pb)
                if e["lang"] != "en" and c["translation"] is VOID:
                    c["translation"] = {"query_lang": e["lang"], "step": "NOT_DONE (machine loop)",
                                        "loss_ledger": "VOID until a reader translates (study-aperture ADDENDUM A2)"}
        per_job.append(pj)
    for c in cands.values():
        c["sources"].sort(); c["produced_by"].sort(key=lambda p: (p["source"], p["lang"], p["query"]))
        c["basis"] = "queries_en" if any("queries_en" in p["kinds"] for p in c["produced_by"]) else "term_set"
        c["best_strength"] = min((p["match"]["strength"] for p in c["produced_by"]), key=STRENGTHS.index)
    for c in cands.values():
        c["scope_gate"] = "TERM_ONLY" if all(p["match"]["scope_gate"] == "TERM_ONLY" for p in c["produced_by"]) else \
            next(p["match"]["scope_gate"] for p in c["produced_by"] if p["match"]["scope_gate"] != "TERM_ONLY")
    allc = sorted(cands.values(), key=lambda c: (c["fill_key"], c["work"]["date"] or "", c["work"]["key"]))
    clist = [c for c in allc if c["scope_gate"] != "TERM_ONLY"]
    term_only = [{"fill_key": c["fill_key"], "work": c["work"]["key"], "url": c["work"]["url"],
                  "title": c["work"]["title"][:200], "queries": sorted({p["query"] for p in c["produced_by"]}),
                  "state": "TERM_ONLY (not a CANDIDATE: no record anchor words; AI_ENTRY §3 terms × measurand × scope)"}
                 for c in allc if c["scope_gate"] == "TERM_ONLY"]

    # per-record search log
    by_job = {e["qid"]: e for e, _, _ in snaps}
    log_records = []
    for r in records:
        fk = r["fill_key"]; mine = [c for c in clist if c["fill_key"] == fk]
        langs = {}
        for lang, text, kind in record_queries(r):
            L = langs.setdefault(lang, {"queries": [], "sources_run": [], "sources_not_run": [],
                                       "sources_not_in_run": [], "candidates": 0})
            if text not in L["queries"]: L["queries"].append(text)
            srcs = sources_for(lang, openalex_ran)
            for s in srcs:
                e = by_job.get(qid(s, lang, text))
                bucket = ("sources_not_in_run" if e is None else
                          "sources_run" if e["state"] == "SAVED" else "sources_not_run")
                if s not in L[bucket]: L[bucket].append(s)
        for lang, L in langs.items():
            L["candidates"] = sum(1 for c in mine if any(p["lang"] == lang for p in c["produced_by"]))
            L["state"] = lang_state(lang, r, L["candidates"], L["sources_not_run"], L["sources_run"])
            for b in ("sources_run", "sources_not_run", "sources_not_in_run"): L[b].sort()
        searched_v, not_v = [], []
        for lang, vs in sorted((r.get("venues") or {}).items()):
            for v in vs:
                covered = [s for s, spec in SOURCES.items() if spec[5] == v
                           and (s != "openalex" or openalex_ran) and (spec[4] in ("any", lang) or lang == "any")]
                (searched_v if covered else not_v).append(
                    {"lang": lang, "venue": v, **({"via": covered[0]} if covered else
                                                  {"state": "NOT_SEARCHED_BY_LOOP", "reason": no_api_reason(v)})})
        log_records.append({
            "fill_key": fk, "applies_to": r["applies_to"], "gap_state": "OPEN",
            "search_state": "CANDIDATES_FOR_AUDIT" if mine else "SEARCHED_NONE_FOUND (still OPEN)",
            "candidates": len(mine), "term_only": sum(1 for t in term_only if t["fill_key"] == fk),
            "anchor_words": anchors(r), "languages": langs,
            "extra_sources_searched": sorted({s for L in langs.values() for s in L["sources_run"]}),
            "venues_searched_by_loop": searched_v, "venues_not_searched_by_loop": not_v,
            "inference": "LEFT_TO_READER: INFERENCE proposes a study only (AI_ENTRY §4); not run by the loop",
            "negative_fill": "not evaluated by machine; MEASURED_ABSENT is an audit decision"
                             if r.get("negative_fill") else VOID,
            "searched": {"langs": sorted(langs), "window": [since, until]}})

    audits, bad_audits = load_audit(audit_path, records)
    watch = []
    for a in audits:
        if a["decision"] == "FILLED":
            for w in a.get("opens_next") or []:
                watch.append({"from_fill_key": a["fill_key"], "from_candidate": a.get("candidate_id"),
                              "watch": w, "audited_by": a["by"], "audited_at": a["date"]})
    watch.sort(key=lambda w: (w["from_fill_key"], json.dumps(w["watch"], sort_keys=True, ensure_ascii=False)))

    counts = {"records": len(records), "jobs": len(snaps),
              "jobs_saved": sum(1 for e, i, _ in snaps if i is not None), "not_run": len(not_run),
              "returned": sum(p.get("returned", 0) for p in per_job),
              "matched_hits": sum(p.get("matched", 0) for p in per_job), "candidates": len(clist),
              "records_with_candidates": sum(1 for x in log_records if x["candidates"]),
              "removed": removed,
              "jobs_by_source": {s: sum(1 for p in per_job if p["source"] == s) for s in sorted({p["source"] for p in per_job})},
              "candidates_by_source": {s: sum(1 for c in clist if s in c["sources"]) for s in sorted({s for c in clist for s in c["sources"]})},
              "candidates_by_basis": {b: sum(1 for c in clist if c["basis"] == b) for b in ("queries_en", "term_set")},
              "candidates_by_strength": {k: sum(1 for c in clist if c["best_strength"] == k) for k in STRENGTHS},
              "term_only": len(term_only), "scope_gate_min_anchor_words": GATE_MIN, "anchor_df_max": DF_MAX,
              "candidates_by_gate": {g: sum(1 for c in clist if c["scope_gate"] == g)
                                     for g in ("PASS", "PASS_EXACT_TITLE", "NOT_APPLIED_CROSS_LANGUAGE")},
              "lang_states": {}}
    for x in log_records:
        for lang, L in x["languages"].items():
            counts["lang_states"].setdefault(L["state"], 0); counts["lang_states"][L["state"]] += 1
    os.makedirs(out, exist_ok=True)
    head = {"tool": VERSION, "window": [since, until], "status": "PROPOSED, unreviewed: every row is CANDIDATE"}
    files = {
        "candidates.json": dumps({**head, "candidates": clist}),
        "search_log.json": dumps({**head, "counts": counts, "window_applied": WINDOW_BY,
                                  "openalex": man.get("openalex"), "not_run": not_run, "jobs": per_job,
                                  "records": log_records}),
        "term_only.json": dumps({**head, "status": "kept, not candidates: matched a bare term-set term but none/too few "
                                 "of the record's own anchor words", "rows": term_only}),
        "watch_list.json": dumps({**head, "rule": "a FILLED audit decision's opens_next becomes the next watch list",
                                  "audit_file": "search/audit.jsonl", "audit_lines_applied": len(audits),
                                  "audit_lines_refused": bad_audits, "watch": watch}),
        "report.md": report(head, counts, clist, log_records, not_run, man),
        "pr_body.md": pr_body(head, counts, not_run, man),
    }
    for n, s in files.items():
        with open(os.path.join(out, n), "w", encoding="utf-8") as f: f.write(s)
    return counts

def report(head, counts, clist, log_records, not_run, man):
    s, u = head["window"]
    L = [f"# Gap search {s} … {u} (PROPOSED, unreviewed)", "",
         "Every row is a CANDIDATE: lexical match on title + abstract, read depth SNIPPET/ABSTRACT,",
         "so CANDIDATE is the ceiling. Order within a gap (declared sort key, not relevance): basis",
         "queries_en before term_set, then match strength PHRASE_IN_TITLE > ALL_IN_TITLE >",
         "PHRASE_IN_ABSTRACT > ALL_IN_TITLE_PLUS_ABSTRACT. Audit decides FILLED / PARTIAL / reject (with reason) in",
         "`search/audit.jsonl`; this file is never edited by the loop. A gap with nothing found is",
         "still OPEN: \"searched {langs, venues, date}\", never \"no evidence exists\".", "",
         "```", f"records {counts['records']} · jobs {counts['jobs']} · saved {counts['jobs_saved']} · "
         f"NOT_RUN {counts['not_run']} · returned {counts['returned']} · matched {counts['matched_hits']} · "
         f"candidates {counts['candidates']} on {counts['records_with_candidates']} records · "
         f"TERM_ONLY {counts['term_only']} (term_only.json)",
         f"removed {json.dumps(counts['removed'], sort_keys=True)}",
         f"language states {json.dumps(counts['lang_states'], sort_keys=True, ensure_ascii=False)}",
         f"OpenAlex {man.get('openalex')}", "```", ""]
    if not_run:
        L += ["## NOT_RUN (run failed)", ""] + [f"- `{n['source']}` {n['lang']} \"{n['text']}\": {n['error']}" for n in not_run] + [""]
    L += ["## Candidates per gap", ""]
    for x in log_records:
        mine = [c for c in clist if c["fill_key"] == x["fill_key"]]
        if not mine: continue
        mine.sort(key=lambda c: (c["basis"] != "queries_en", STRENGTHS.index(c["best_strength"]), c["candidate_id"]))
        L += [f"### {x['fill_key']}", f"applies_to {', '.join(x['applies_to'])} · gap OPEN · "
              f"TERM_ONLY {x['term_only']} more in term_only.json", ""]
        part = partial_slots(x)
        if part:
            L += [f"CANDIDATES_PARTIAL {lg}: {v['candidates']} candidate(s); sources run {', '.join(v['sources_run']) or 'VOID'}; "
                  f"jobs NOT_RUN on {', '.join(v['sources_not_run'])} (incomplete, see NOT_RUN)" for lg, v in part] + [""]
        for c in mine:
            w = c["work"]; p = c["produced_by"][0]
            L.append(f"- [{w['title'][:160]}]({w['url']}) · {w['date']} · lang {w['language'] or 'VOID'} · "
                     f"{c['read_depth']} · {c['basis']} · {c['best_strength']} · gate {c['scope_gate']} · route {','.join(c['route'] or ['VOID'])} · {'+'.join(c['sources'])} · "
                     f"`{c['candidate_id']}`")
            L.append(f"  query [{p['lang']}] \"{p['query']}\"" + (f" (+{len(c['produced_by'])-1} more)" if len(c['produced_by']) > 1 else ""))
            if c["quote"]: L.append(f"  > {c['quote']}" + (" [TRUNCATED]" if c["quote_truncated"] else ""))
            L.append("  audit: [ ] FILLED  [ ] PARTIAL  [ ] reject, reason: ____")
        L.append("")
    L += ["## Searched, nothing found (still OPEN)", ""]
    for x in log_records:
        if x["candidates"]: continue
        st = ", ".join(f"{k}:{v['state']}" for k, v in sorted(x["languages"].items()))
        L.append(f"- {x['fill_key']}: searched {{{st}}}, window {s}…{u}"
                 + (f" · TERM_ONLY {x['term_only']} (term_only.json)" if x["term_only"] else ""))
    L += ["", "## Venues not searched by the loop", "",
          "Listed per record in search_log.json (`venues_not_searched_by_loop`). Totals:", ""]
    vc = {}
    for x in log_records:
        for v in x["venues_not_searched_by_loop"]: vc[(v["venue"], v["reason"])] = vc.get((v["venue"], v["reason"]), 0) + 1
    L += [f"- {v} ({why}): {n} records" for (v, why), n in sorted(vc.items())]
    return "\n".join(L) + "\n"

def oa_budget_line(man):
    b = man.get("openalex_budget")
    if not b: return ""
    return (f" · preflight {b.get('state')} · requests {b.get('requests_sent')} · est ${b.get('est_cost_usd')}"
            f" (cap {b.get('cap_requests')} requests = ${b.get('cap_usd')})")

def not_run_reason(err):
    """short reason class for a NOT_RUN error string"""
    e = err or ""
    for k in ("SOURCE_UNAVAILABLE", "OPENALEX_BUDGET_CAP", "key_not_activated"):
        if k in e: return k
    m = re.search(r"HTTPError (\d+)", e)
    if m: return f"HTTP {m.group(1)}"
    if "timed out" in e.lower() or "timeout" in e.lower(): return "timeout"
    return (e.split(":")[0] or "unknown")[:40]

def partial_slots(rec_log):
    return [(lg, v) for lg, v in sorted(rec_log["languages"].items()) if v["state"] == "CANDIDATES_PARTIAL"]

def not_run_table(not_run, counts=None):
    """NOT_RUN counts by (source, reason); [] when none (keeps complete runs' bytes unchanged)"""
    if not not_run: return []
    c = {}
    for n in not_run:
        k = (n["source"], not_run_reason(n.get("error"))); c[k] = c.get(k, 0) + 1
    return ([f"**INCOMPLETE RUN: {len(not_run)} job(s) NOT_RUN.** The workflow fails this run on purpose; "
             "the candidates below come from the jobs that ran. A NOT_RUN job is not \"searched\": its languages "
             "are NOT_RUN in search_log.json, and nothing here says those sources found nothing.", "",
             "| source | reason | jobs NOT_RUN |", "|---|---|---|"]
            + [f"| {src} | {why} | {n} |" for (src, why), n in sorted(c.items())] + [""]
            + partial_note(counts) + ["---", ""])

def partial_note(counts):
    n = ((counts or {}).get("lang_states") or {}).get("CANDIDATES_PARTIAL", 0)
    if not n: return []
    return [f"{n} language slot(s) CANDIDATES_PARTIAL: candidates were found there while another source for the "
            "same language was NOT_RUN (search_log.json: sources_run / sources_not_run per language). Their "
            "NOT_RUN jobs are counted in the table above.", ""]

def pr_body(head, counts, not_run, man):
    s, u = head["window"]
    return "\n".join(not_run_table(not_run, counts) + [
        f"Weekly gap search {s} … {u}. PROPOSED, unreviewed. Nothing here is FILLED; the loop writes CANDIDATE only.",
        "", "```", f"records {counts['records']} · jobs {counts['jobs']} · NOT_RUN {counts['not_run']} · "
        f"candidates {counts['candidates']} on {counts['records_with_candidates']} records",
        f"language states {json.dumps(counts['lang_states'], sort_keys=True, ensure_ascii=False)}",
        f"OpenAlex {man.get('openalex')}" + oa_budget_line(man), "```", "",
        "Review: `report.md` in this folder (candidates per gap). Record decisions in "
        "`experimental/gap-organization/search/audit.jsonl` (one JSON line: candidate_id, fill_key, decision "
        "FILLED|PARTIAL|reject|MEASURED_ABSENT, by, date, reason, opens_next).",
        "Read depth is SNIPPET/ABSTRACT, so CANDIDATE is the ceiling until someone reads the work.", ""])

# ------------------------------------------------------------------ selftest
def selftest():
    import tempfile, shutil
    fx = os.path.join(HERE, "fixtures", "gap_search")
    recs = load_records(os.path.join(fx, "fill_conditions.jsonl"))
    raw = {}
    for src in SOURCES:
        p = os.path.join(fx, f"{src}.{SOURCES[src][2]}")
        if os.path.exists(p): raw[src] = open(p, "rb").read()
    checks = []
    def ck(name, got, want): checks.append((name, got, want))
    d = tempfile.mkdtemp()
    try:
        since, until = "2026-11-16", "2026-11-30"
        jobs = plan(recs, since, until, openalex=True)
        # fake network: each source answers with its fixture; one query errors every time
        def getter(url, headers):
            assert "api_key" not in url
            if "Bearer" in headers.get("Authorization", "") and "openalex" not in url: raise AssertionError("key leak")
            if url == OPENALEX_RATE_URL:
                return json.dumps({"api_key": "FIX...KEY", "rate_limit": {"daily_budget_usd": 1, "daily_used_usd": 0,
                                   "daily_remaining_usd": 1, "endpoint_costs_usd": {"list": 0.0001, "search": 0.001}}}).encode()
            if "ALWAYS-FAILS" in urllib.parse.unquote_plus(url): raise urllib.error.URLError("fixture outage")
            for s, spec in SOURCES.items():
                if spec[0]("x", "en", since, until).split("?")[0] == url.split("?")[0]: return raw[s]
            raise AssertionError(url)
        man = fetch(jobs, os.path.join(d, "snap"), since, until, openalex_key="FIXTUREKEY",
                    getter=getter, sleep=lambda s: None)
        mtxt = open(os.path.join(d, "snap", "manifest.json"), encoding="utf-8").read()
        ck("key never stored", "FIXTUREKEY" in mtxt, False)
        nr = [e for e in man["entries"] if e["state"] == "NOT_RUN"]
        ck("failing query → NOT_RUN on every source", sorted({e["source"] for e in nr}), sorted(sources_for("en", True)))
        ck("NOT_RUN after 3 attempts", {e["attempts"] for e in nr}, {ATTEMPTS})
        c1 = offline(recs, os.path.join(d, "snap"), os.path.join(d, "o1"), runs_dir=None, audit_path=None)
        c2 = offline(recs, os.path.join(d, "snap"), os.path.join(d, "o2"), runs_dir=None, audit_path=None)
        same = all(open(os.path.join(d, "o1", n), "rb").read() == open(os.path.join(d, "o2", n), "rb").read()
                   for n in ("candidates.json", "search_log.json", "report.md", "watch_list.json", "pr_body.md",
                             "term_only.json"))
        ck("replay byte-identical", same, True)
        ck("NOT_RUN counted", c1["not_run"], len(nr))
        C = json.load(open(os.path.join(d, "o1", "candidates.json"), encoding="utf-8"))["candidates"]
        S = json.load(open(os.path.join(d, "o1", "search_log.json"), encoding="utf-8"))
        R = {x["fill_key"]: x for x in S["records"]}
        ck("only CANDIDATE state", {c["state"] for c in C}, {"CANDIDATE"})
        ck("audit slot empty", {c["audit"]["decision"] for c in C}, {None})
        titles = {c["work"]["title"] for c in C}
        ck("lexical match kept", any("Liquefaction" in t for t in titles), True)
        ck("partial match dropped", any("Unrelated" in t for t in titles), False)
        ck("CJK substring match (J-STAGE)", any("液状化" in t for t in titles), True)
        ck("J-STAGE out-of-window dropped", any("古い" in t for t in titles), False)
        ck("cross-source dedupe by DOI", max(len(c["sources"]) for c in C) >= 2, True)
        ck("SNIPPET when no abstract", {c["read_depth"] for c in C if "jstage" in c["sources"]}, {"SNIPPET"})
        ck("ABSTRACT when abstract", any(c["read_depth"] == "ABSTRACT" for c in C), True)
        ck("route excludes INFERENCE", any("INFERENCE" in (c["route"] or []) for c in C), False)
        ck("non-English hit carries translation slot", all(c["translation"] for c in C
                                                          if any(p["lang"] != "en" for p in c["produced_by"])), True)
        ck("gap stays OPEN", {x["gap_state"] for x in S["records"]}, {"OPEN"})
        # 2026-12-25: a row marked "retired" is kept in the file but not searched
        rp = os.path.join(d, "fill_retired.jsonl")
        with open(rp, "w", encoding="utf-8") as fr:
            fr.write(open(os.path.join(fx, "fill_conditions.jsonl"), encoding="utf-8").read().rstrip("\n") + "\n")
            fr.write(json.dumps({**recs[0], "fill_key": "FX-RETIRED", "retired": {"date": "2026-12-21"}}) + "\n")
        ck("retired row not searched", any(r["fill_key"] == "FX-RETIRED" for r in load_records(rp)), False)
        ck("retired row not planned", any("FX-RETIRED" in j["fill_keys"] for j in plan(load_records(rp), since, until, openalex=True)), False)
        ck("retired row kept for df", any(r["fill_key"] == "FX-RETIRED" for r in load_records(rp, include_retired=True)), True)
        # 2026-12-25: a row marked "waiting" is not searched until the field is removed
        wp = os.path.join(d, "fill_waiting.jsonl")
        with open(wp, "w", encoding="utf-8") as fw:
            fw.write(json.dumps({**recs[0], "fill_key": "FX-WAIT", "waiting": {"since": "2026-12-25", "on": "x"}}) + "\n")
            fw.write(json.dumps({**recs[0], "fill_key": "FX-READY"}) + "\n")
        ck("waiting row not searched", [r["fill_key"] for r in load_records(wp)], ["FX-READY"])
        ck("waiting row not planned", any("FX-WAIT" in j["fill_keys"] for j in plan(load_records(wp), since, until, openalex=True)), False)
        ck("waiting row kept for df", any(r["fill_key"] == "FX-WAIT" for r in load_records(wp, include_retired=True)), True)
        ck("nothing found → still OPEN", R["FX-NONE"]["search_state"], "SEARCHED_NONE_FOUND (still OPEN)")
        ck("VERIFY_NATIVE miss → UNSEARCHED-RELIABLY", R["FX-NONE"]["languages"]["de"]["state"], "UNSEARCHED-RELIABLY")
        ck("english miss → SEARCHED_NONE_FOUND", R["FX-NONE"]["languages"]["en"]["state"], "SEARCHED_NONE_FOUND")
        ck("errored lang → NOT_RUN", R["FX-FAIL"]["languages"]["en"]["state"], "NOT_RUN")
        nv = {v["venue"] for v in R["FX-LIQ"]["venues_not_searched_by_loop"]}
        ck("no-API venues listed", {"CNKI", "Google Scholar with language filter"} <= nv, True)
        ck("J-STAGE venue searched", any(v["venue"] == "J-STAGE" for v in R["FX-LIQ"]["venues_searched_by_loop"]), True)
        # OpenAlex without a key → venue NOT_SEARCHED_BY_LOOP, not dropped
        jobs_nk = plan(recs, since, until, openalex=False)
        ck("no key → no OpenAlex jobs", any(j["source"] == "openalex" for j in jobs_nk), False)
        man2 = fetch([j for j in jobs_nk if "ALWAYS-FAILS" not in j["text"]], os.path.join(d, "snap2"),
                     since, until, getter=getter, sleep=lambda s: None)
        c3 = offline(recs, os.path.join(d, "snap2"), os.path.join(d, "o3"))
        S3 = json.load(open(os.path.join(d, "o3", "search_log.json"), encoding="utf-8"))
        nv3 = {v["venue"]: v["state"] for x in S3["records"] for v in x["venues_not_searched_by_loop"]}
        ck("OpenAlex listed NOT_SEARCHED_BY_LOOP", nv3.get("OpenAlex (multilingual metadata)"), "NOT_SEARCHED_BY_LOOP")
        ck("no NOT_RUN when nothing errors", c3["not_run"], 0)
        # earlier run dedupe
        runs = os.path.join(d, "runs"); os.makedirs(os.path.join(runs, "2026-11-23"))
        shutil.copy(os.path.join(d, "o1", "candidates.json"), os.path.join(runs, "2026-11-23", "candidates.json"))
        c4 = offline(recs, os.path.join(d, "snap"), os.path.join(d, "o4"), runs_dir=runs)
        ck("earlier-run candidates dropped", (c4["candidates"], c4["removed"]["SEEN_IN_EARLIER_RUN"] > 0), (0, True))
        # sha mismatch fails loudly
        f = os.path.join(d, "snap", man["entries"][0]["file"] if man["entries"][0].get("file") else
                         next(e["file"] for e in man["entries"] if e.get("file")))
        open(f, "wb").write(gzip.compress(gzip.decompress(open(f, "rb").read()) + b" ", mtime=0))
        try: offline(recs, os.path.join(d, "snap"), os.path.join(d, "o5")); ck("sha mismatch fails", False, True)
        except SystemExit: ck("sha mismatch fails", True, True)
        # audit: person-written only; FILLED → watch list; MEASURED_ABSENT needs negative_fill
        ap = os.path.join(d, "audit.jsonl")
        with open(ap, "w", encoding="utf-8") as fa:
            fa.write(json.dumps({"candidate_id": C[0]["candidate_id"], "fill_key": "FX-LIQ", "decision": "FILLED",
                                 "by": "reader", "date": "2026-12-01", "opens_next": ["next question"]}) + "\n")
            fa.write(json.dumps({"fill_key": "FX-LIQ", "decision": "MEASURED_ABSENT", "by": "r", "date": "2026-12-01"}) + "\n")
            fa.write(json.dumps({"fill_key": "FX-LIQ", "decision": "reject", "by": "r", "date": "2026-12-01"}) + "\n")
            fa.write(json.dumps({"fill_key": "FX-LIQ", "decision": "FILLED"}) + "\n")
        offline(recs, os.path.join(d, "snap2"), os.path.join(d, "o6"), audit_path=ap)
        W = json.load(open(os.path.join(d, "o6", "watch_list.json"), encoding="utf-8"))
        ck("FILLED opens_next → watch list", [w["watch"] for w in W["watch"]], ["next question"])
        ck("bad audit lines refused", len(W["audit_lines_refused"]), 3)
        C6 = json.load(open(os.path.join(d, "o6", "candidates.json"), encoding="utf-8"))["candidates"]
        ck("loop never writes a decision even after audit", {c["audit"]["decision"] for c in C6}, {None})
        # resume: only NOT_RUN jobs re-run; a healed outage clears NOT_RUN
        calls = []
        def healed(url, headers):
            if url != OPENALEX_RATE_URL: calls.append(url)
            return getter(url.replace("ALWAYS-FAILS", "healed"), headers)
        man7 = fetch(jobs, os.path.join(d, "snap"), since, until, openalex_key="K", getter=healed,
                     sleep=lambda s: None, resume=True)
        ck("resume re-runs only NOT_RUN", len(calls), len(nr))
        ck("resume clears NOT_RUN", sum(1 for e in man7["entries"] if e["state"] == "NOT_RUN"), 0)
        ck("resume keeps every job", len(man7["entries"]), len(jobs))
        # scope gate: a bare-term hit without record anchor words is TERM_ONLY, kept, not a candidate
        T = json.load(open(os.path.join(d, "o1", "term_only.json"), encoding="utf-8"))["rows"]
        ck("bare-term hit → TERM_ONLY", any("Sand boils only" in t["title"] for t in T), True)
        ck("TERM_ONLY not in candidates", any("Sand boils only" in t for t in titles), False)
        ck("anchored term hit kept", any(c["scope_gate"] == "PASS" for c in C), True)
        # matcher units
        ck("prefix match", match("pore pressures liquefaction", "Excess pore pressure in liquefied sands")[0], False)
        ck("prefix match ok", match("pore pressure", "Excess pore-pressures measured")[0], True)
        ck("short words exact", match("dam break", "damage to breakwater")[0], False)
        ck("stopwords ignored", match("the safety of dams", "Dam safety review")[0], True)
        # OpenAlex: key handling, activation, budget cap, Retry-After, language filter
        import io
        KEY = "SECRET-oa-key-9yuvo"
        def herr(url, code, body, hdrs=None):
            return urllib.error.HTTPError(url, code, "fixture", hdrs or {}, io.BytesIO(json.dumps(body).encode()))
        def oa_getter(rate=None, query=None):
            sent = []
            def g(url, headers):
                if "openalex" in url and url != OPENALEX_RATE_URL: sent.append(url)
                if url == OPENALEX_RATE_URL and rate: return rate(url, headers)
                if "openalex" in url and url != OPENALEX_RATE_URL and query: return query(url, headers)
                return getter(url, headers)
            return g, sent
        oa_jobs = [j for j in jobs if j["source"] == "openalex"]
        nat = [j for j in oa_jobs if j["lang"] != "en"]
        ck("native OpenAlex jobs carry the language filter",
           all(f"language:{j['lang']}" in urllib.parse.unquote(j["url"]) for j in nat) and bool(nat), True)
        ck("English OpenAlex jobs carry no language filter",
           any("language:" in urllib.parse.unquote(j["url"]) for j in oa_jobs if j["lang"] == "en"), False)
        # (a) key echoed by the API in an error body and a header → never written anywhere
        def leaky(url, headers):
            raise herr(url, 500, {"error": "boom", "message": f"bad key {KEY}", "code": f"x{KEY}"})
        g, sent = oa_getter(query=leaky)
        fetch(jobs, os.path.join(d, "snapk"), since, until, openalex_key=KEY, getter=g, sleep=lambda s: None)
        offline(recs, os.path.join(d, "snapk"), os.path.join(d, "ok"), runs_dir=None, audit_path=None)
        blobs = []
        for root in (os.path.join(d, "snapk"), os.path.join(d, "ok")):
            for dp, _, fs in os.walk(root):
                for fn in fs:
                    b = open(os.path.join(dp, fn), "rb").read()
                    blobs.append(gzip.decompress(b) if fn.endswith(".gz") else b)
        ck("key never in any snapshot, manifest or output", any(KEY.encode() in b for b in blobs), False)
        mk = json.load(open(os.path.join(d, "snapk", "manifest.json"), encoding="utf-8"))
        ck("key-bearing error recorded redacted", any("[REDACTED]" in (e.get("error") or "") for e in mk["entries"]), True)
        # (b) key not activated (preflight 403) → every OpenAlex job NOT_RUN with the reason, none sent
        def not_act(url, headers):
            raise herr(url, 403, {"error": "Forbidden", "code": "key_not_activated", "message": "activate"})
        g, sent = oa_getter(rate=not_act, query=not_act)
        mna = fetch(jobs, os.path.join(d, "snapna"), since, until, openalex_key=KEY, getter=g, sleep=lambda s: None)
        oe = [e for e in mna["entries"] if e["source"] == "openalex"]
        ck("key_not_activated → OpenAlex NOT_RUN, not empty", {e["state"] for e in oe}, {"NOT_RUN"})
        ck("key_not_activated reason recorded", all("key_not_activated" in e["error"] for e in oe), True)
        ck("key_not_activated → no query sent", len(sent), 0)
        ck("other sources unaffected by OpenAlex refusal",
           all(e["state"] == "SAVED" for e in mna["entries"] if e["source"] != "openalex" and "ALWAYS-FAILS" not in e["text"]), True)
        c_na = offline(recs, os.path.join(d, "snapna"), os.path.join(d, "ona"), runs_dir=None, audit_path=None)
        ck("key_not_activated → run fails (NOT_RUN counted)", c_na["not_run"] >= len(oe), True)
        # (c) preflight OK, first query 403 → halt after one request
        g, sent = oa_getter(query=not_act)
        mh = fetch(jobs, os.path.join(d, "snaph"), since, until, openalex_key=KEY, getter=g, sleep=lambda s: None)
        ck("mid-run 403 halts OpenAlex after one request", len(sent), 1)
        # (d) budget cap from /rate-limit remaining: $0.002 → 2 requests, native-language jobs first
        def low(url, headers):
            return json.dumps({"rate_limit": {"daily_remaining_usd": 0.002, "endpoint_costs_usd": {"search": 0.001}}}).encode()
        g, sent = oa_getter(rate=low)
        mb = fetch(jobs, os.path.join(d, "snapb"), since, until, openalex_key=KEY, getter=g, sleep=lambda s: None)
        ck("budget cap: requests sent", (len(sent), mb["openalex_budget"]["requests_sent"]), (2, 2))
        ck("budget cap: rest NOT_RUN with OPENALEX_BUDGET_CAP",
           sum("OPENALEX_BUDGET_CAP" in (e.get("error") or "") for e in mb["entries"]) >= len(oa_jobs) - 2 - 1, True)
        ck("budget cap: native-language jobs sent first",
           all(urllib.parse.unquote(u).count("language:") == 1 for u in sent) or len(nat) < 2, True)
        ck("per-run cap never above $0.80", openalex_preflight(KEY, getter, {})["cap_requests"],
           int(OPENALEX_RUN_CAP_USD / OPENALEX_COST_USD))
        # (d2) issue #70: the day already spent at preflight → a reason that says so, not "per-run cap"
        def spent_day(url, headers):
            return json.dumps({"rate_limit": {"daily_remaining_usd": 0.0, "endpoint_costs_usd": {"search": 0.001}}}).encode()
        g, sent = oa_getter(rate=spent_day)
        mday = fetch(jobs, os.path.join(d, "snapday"), since, until, openalex_key=KEY, getter=g, sleep=lambda s: None)
        oe = [e for e in mday["entries"] if e["source"] == "openalex"]
        ck("day exhausted → every OpenAlex job NOT_RUN", {e["state"] for e in oe}, {"NOT_RUN"})
        ck("day exhausted reason distinct from the per-run cap",
           (all(DAY_EXHAUSTED_REASON in (e.get("error") or "") and "OPENALEX_BUDGET_CAP" not in (e.get("error") or "") for e in oe),
            mday["openalex_budget"].get("day_exhausted")), (True, True))
        ck("day exhausted → no query sent", len(sent), 0)
        ck("cap override lowers the run cap (manual runs)",
           openalex_preflight(KEY, getter, {}, cap_usd=0.20)["cap_requests"], 200)
        # (d3) issue #70: a resume pass with no OpenAlex jobs left kept the budget block
        #      (the 2026-12-16 and 2026-12-23 manifests dropped it)
        g, sent = oa_getter()
        ok_jobs = [j for j in jobs if "ALWAYS-FAILS" not in j["text"]]   # every OpenAlex job saves
        mfull = fetch(ok_jobs, os.path.join(d, "snapcf"), since, until, openalex_key=KEY, getter=g, sleep=lambda s: None)
        ck("full run has a budget block", mfull["openalex_budget"]["requests_sent"] > 0, True)
        mres = fetch(ok_jobs, os.path.join(d, "snapcf"), since, until, openalex_key=KEY, getter=g,
                     sleep=lambda s: None, resume=True)
        ck("resume with nothing left carries the budget block forward",
           (mres["openalex_budget"].get("carried_from_earlier_pass"),
            mres["openalex_budget"].get("requests_sent")),
           (True, mfull["openalex_budget"]["requests_sent"]))
        # (d4) issue #70: the day ledger — one line per run, day totals, idempotent add
        L = os.path.join(d, "ledger.jsonl")
        ledger_add(L, "2026-12-03", "47080866722", 547, 0.547, "…2026-12-02")
        ledger_add(L, "2026-12-03", "47099267439", 453, 0.453, "…2026-12-03")
        ledger_add(L, "2026-12-03", "47099267439", 453, 0.453)   # replace, not duplicate
        tot = ledger_total(L, "2026-12-03")
        ck("ledger: day total across runs (2026-12-03 reconstruction)",
           (tot["runs"], tot["requests_sent"], tot["est_cost_usd"]), (2, 1000, 1.0))
        ck("ledger: other day empty", ledger_total(L, "2026-12-04")["runs"], 0)
        import subprocess as _sp, sys as _sys
        mL = os.path.join(d, "snapcf", "manifest.json")
        _sp.run([_sys.executable, os.path.abspath(__file__), "ledger", "--file", L, "--date", "2026-12-03",
                 "--run-id", "47080866722", "--from-manifest", mL], check=True, capture_output=True)
        row = [r for r in _ledger_rows(L) if r["run_id"] == "47080866722"][0]
        ck("ledger: --from-manifest reads totals incl. earlier passes",
           (row["requests_sent"], row["window"]), (mres["openalex_budget"]["requests_sent"], "2026-11-16…2026-11-30"))
        # (e) per-second 429 → wait Retry-After, then retry; daily-budget 429 → halt, NOT_RUN
        waits = []; first = {}
        def ra(url, headers):
            if url not in first:
                first[url] = 1; raise herr(url, 429, {"reason": "requests_per_second", "perSecondLimit": 30},
                                           {"Retry-After": "1"})
            return getter(url, headers)
        g, sent = oa_getter(query=ra)
        mr = fetch(jobs, os.path.join(d, "snapr"), since, until, openalex_key=KEY, getter=g, sleep=waits.append)
        ck("429 Retry-After honoured", 1.0 in waits, True)
        ck("free 429 retries don't use the cap", (mr["openalex_budget"]["requests_sent"],
                                                   mr["openalex_budget"]["free_429_retries"]),
           (len([j for j in oa_jobs if "ALWAYS-FAILS" not in j["text"]]) + (ATTEMPTS - 1) * len([j for j in oa_jobs if "ALWAYS-FAILS" in j["text"]]),
            len(oa_jobs)))
        ck("failed attempt kept in earlier_attempt_errors", any("requests_per_second" in " ".join(e.get("earlier_attempt_errors", []))
                                                           for e in mr["entries"]), True)
        ck("429 then success → SAVED", all(e["state"] == "SAVED" for e in mr["entries"]
                                          if e["source"] == "openalex" and "ALWAYS-FAILS" not in e["text"]), True)
        def spent(url, headers):
            raise herr(url, 429, {"reason": "daily_budget_exceeded", "message": "wait"}, {"Retry-After": "3600"})
        g, sent = oa_getter(query=spent)
        fetch(jobs, os.path.join(d, "snaps"), since, until, openalex_key=KEY, getter=g, sleep=lambda s: None)
        ck("daily-budget 429 halts OpenAlex", len(sent), 1)
        # breaker: a source that times out on every request stops after BREAKER jobs; rest NOT_RUN, not sent
        tcalls = []
        def down(url, headers):
            if "crossref" in url: tcalls.append(url); raise urllib.error.URLError("timed out")
            return getter(url, headers)
        mdn = fetch(jobs, os.path.join(d, "snapdn"), since, until, getter=down, sleep=lambda s: None)
        cr = [e for e in mdn["entries"] if e["source"] == "crossref"]
        ck("breaker: requests to a dead source bounded", len(tcalls), min(len(cr), BREAKER) * ATTEMPTS)
        ck("breaker: every job of the dead source NOT_RUN", {e["state"] for e in cr}, {"NOT_RUN"})
        ck("breaker: unsent jobs say SOURCE_UNAVAILABLE",
           sum("SOURCE_UNAVAILABLE" in e["error"] for e in cr), max(0, len(cr) - BREAKER))
        pb = open(os.path.join(d, "o1", "pr_body.md"), encoding="utf-8").read()
        ck("NOT_RUN table at the top of pr_body", pb.startswith("**INCOMPLETE RUN:"), True)
        ck("NOT_RUN table counts by source + reason",
           all(f"| {src} | URLError |" in pb for src in {e["source"] for e in nr}), True)
        ck("no NOT_RUN table on a complete run", not_run_table([]), [])
        # 2026-12-02 CANDIDATES_PARTIAL: candidates + a NOT_RUN source no longer reads as NOT_RUN
        rr = {"native_terms_status": "VERIFY_NATIVE"}
        ck("candidates + not_run → CANDIDATES_PARTIAL", lang_state("ru", rr, 3, ["openalex"], ["crossref"]), "CANDIDATES_PARTIAL")
        ck("not_run, no candidates → NOT_RUN", lang_state("ru", rr, 0, ["openalex"], ["crossref"]), "NOT_RUN")
        ck("complete slot unchanged", (lang_state("ru", rr, 2, [], ["openalex"]), lang_state("ru", rr, 0, [], ["openalex"]),
                                       lang_state("en", {}, 0, [], ["crossref"]), lang_state("en", {}, 0, [], [])),
           ("CANDIDATES", "UNSEARCHED-RELIABLY", "SEARCHED_NONE_FOUND", "NOT_SEARCHED_BY_LOOP"))
        ck("complete run: no CANDIDATES_PARTIAL", "CANDIDATES_PARTIAL" in c3["lang_states"], False)
        sl1 = json.load(open(os.path.join(d, "o1", "search_log.json"), encoding="utf-8"))
        slots1 = [v for r in sl1["records"] for v in r["languages"].values()]
        ck("no NOT_RUN slot hides candidates", any(v["state"] == "NOT_RUN" and v["candidates"] for v in slots1), False)
        ck("every partial slot has candidates and a NOT_RUN source",
           all(v["candidates"] and v["sources_not_run"] for v in slots1 if v["state"] == "CANDIDATES_PARTIAL"), True)
        ck("partial note only when partial slots exist",
           (partial_note({"lang_states": {"CANDIDATES": 4}}), bool(partial_note({"lang_states": {"CANDIDATES_PARTIAL": 2}}))), ([], True))
        ck("reason classes", [not_run_reason(x) for x in ("not sent: SOURCE_UNAVAILABLE: 3 consecutive", "HTTPError 503: x",
                                                          "URLError: <urlopen error timed out>", "OPENALEX_BUDGET_CAP: cap",
                                                          "HTTPError 403: Forbidden [key_not_activated]")],
           ["SOURCE_UNAVAILABLE", "HTTP 503", "timeout", "OPENALEX_BUDGET_CAP", "key_not_activated"])
        ck("broad boolean detector", (broad_boolean("a AND b OR c NOT d AND e OR f AND g"), broad_boolean("rock and ice")),
           (True, False))
        # snapshot branch: raw files live on a separate branch; restore verifies against the committed manifest
        import subprocess
        g = os.path.join(d, "git"); os.makedirs(os.path.join(g, "run1"))
        def git(*a): subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=g, check=True,
                                   capture_output=True)
        man = fetch(jobs, os.path.join(d, "snap8"), since, until, openalex_key="K", getter=getter, sleep=lambda s: None)
        offline(recs, os.path.join(d, "snap8"), os.path.join(d, "o8"), runs_dir=None, audit_path=None)
        git("init", "-q", "-b", SNAP_BRANCH); shutil.copytree(os.path.join(d, "snap8"), os.path.join(g, "run1"),
                                                             dirs_exist_ok=True)
        git("add", "-A"); git("commit", "-q", "-m", "snapshots run1")
        run = os.path.join(d, "committed", "run1"); os.makedirs(os.path.join(run, "snapshots"))
        shutil.copy(os.path.join(d, "snap8", "manifest.json"), os.path.join(run, "snapshots", "manifest.json"))
        nsaved = sum(e["state"] == "SAVED" for e in man["entries"])
        ck("restore copies every SAVED file", restore(run, ref=SNAP_BRANCH, do_fetch=False, git_cwd=g), nsaved)
        offline(recs, os.path.join(run, "snapshots"), os.path.join(d, "o9"), runs_dir=None, audit_path=None)
        ck("replay from restored snapshots byte-identical", all(
            open(os.path.join(d, "o8", n), "rb").read() == open(os.path.join(d, "o9", n), "rb").read()
            for n in ("candidates.json", "search_log.json", "report.md", "pr_body.md", "term_only.json")), True)
        f0 = next(e["file"] for e in man["entries"] if e["state"] == "SAVED")
        with open(os.path.join(g, "run1", f0), "wb") as fh: fh.write(gzip.compress(b"tampered", mtime=0) if f0.endswith(".gz") else b"tampered")
        git("commit", "-q", "-am", "tamper")
        try: restore(run, ref=SNAP_BRANCH, do_fetch=False, git_cwd=g); bad = None
        except SystemExit as ex: bad = str(ex)
        ck("restore refuses a tampered snapshot", bool(bad and "sha256" in bad), True)
        with open(os.path.join(run, "snapshots", "manifest.json"), "a") as fh: fh.write(" ")
        try: restore(run, ref=SNAP_BRANCH, do_fetch=False, git_cwd=g); bad = None
        except SystemExit as ex: bad = str(ex)
        ck("restore refuses a manifest that differs from the committed one", bool(bad and "differs" in bad), True)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    bad = [(n, g, w) for n, g, w in checks if g != w]
    print(f"selftest: {len(checks)} checks, {len(bad)} failed" + ("".join(f"\n  FAIL {n}: got {g!r} want {w!r}" for n, g, w in bad)))
    return 1 if bad else 0

# ------------------------------------------------------- OpenAlex day ledger (2026-12-31, issue #70)
LEDGER = os.path.join(HERE, "search", "openalex_day_ledger.jsonl")

def _ledger_rows(path):
    if not os.path.exists(path): return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]

def ledger_add(path, date, run_id, requests, est_usd, window=None):
    """append/replace one line per (UTC date, run_id): what that run spent on OpenAlex. Idempotent."""
    row = {"date": str(date), "run_id": str(run_id), "requests_sent": int(requests),
           "est_cost_usd": round(float(est_usd), 4)}
    if window: row["window"] = str(window)
    rows = [r for r in _ledger_rows(path) if (r.get("date"), r.get("run_id")) != (row["date"], row["run_id"])]
    rows.append(row)
    os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in sorted(rows, key=lambda r: (r["date"], r["run_id"])):
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    return row

def ledger_total(path, date):
    """sum of one UTC day across runs: the answer to 'what used the rest of today's budget'."""
    rs = [r for r in _ledger_rows(path) if r.get("date") == str(date)]
    return {"date": str(date), "runs": len(rs), "requests_sent": sum(r.get("requests_sent", 0) for r in rs),
            "est_cost_usd": round(sum(r.get("est_cost_usd", 0.0) for r in rs), 4)}

# ------------------------------------------------------------------ cli
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    s = p.add_subparsers(dest="cmd", required=True)
    f = s.add_parser("fetch")
    o = s.add_parser("offline")
    for x in (f, o):
        x.add_argument("--fill", default=FILL); x.add_argument("--only")
        x.add_argument("--out", required=True); x.add_argument("--runs-dir", default=RUNS)
        x.add_argument("--audit", default=AUDIT)
    f.add_argument("--since"); f.add_argument("--until")
    f.add_argument("--resume", action="store_true",
                   help="keep SAVED snapshots in --out, re-run only NOT_RUN / missing jobs (same window)")
    f.add_argument("--openalex-anonymous", action="store_true",
                   help="try OpenAlex without a key (anonymous budget is shared per IP)")
    f.add_argument("--openalex-cap-usd", type=float,
                   help="per-run OpenAlex cap in USD (default 0.80; a manual run can pass lower so it "
                        "cannot eat the weekly scheduled run's share of the $1 day)")
    o.add_argument("--snapshots", required=True)
    r = s.add_parser("restore", help="copy raw snapshots back from the gap-search-snapshots branch")
    r.add_argument("--run", required=True, help="run folder holding snapshots/manifest.json (committed)")
    r.add_argument("--ref", default="origin/" + SNAP_BRANCH)
    r.add_argument("--path", help="folder on the snapshot branch (default: run folder name)")
    r.add_argument("--no-fetch", action="store_true")
    s.add_parser("selftest")
    l = s.add_parser("ledger", help="record / query the OpenAlex day ledger (one line per run)")
    l.add_argument("--file", default=LEDGER)
    l.add_argument("--date", help="UTC date YYYY-MM-DD (default today) when adding or the day to total")
    l.add_argument("--run-id"); l.add_argument("--requests", type=int)
    l.add_argument("--est-usd", type=float); l.add_argument("--window")
    l.add_argument("--from-manifest", help="manifest.json to read requests / est / window from "
                   "(overrides --requests / --est-usd / --window; no-op if it has no openalex_budget)")
    a = p.parse_args(argv)
    if a.cmd == "selftest": return selftest()
    if a.cmd == "restore":
        n = restore(a.run, a.ref, a.path, do_fetch=not a.no_fetch)
        print(f"restore: {n} snapshot files verified against {a.run}/snapshots/manifest.json"); return 0
    if a.cmd == "ledger":
        import datetime
        day = a.date or datetime.datetime.now(datetime.timezone.utc).strftime("%F")
        if a.run_id is not None:
            req, est, win = a.requests, a.est_usd, a.window
            if a.from_manifest:
                b = json.load(open(a.from_manifest, encoding="utf-8")).get("openalex_budget") or {}
                if not b:
                    print(json.dumps(ledger_total(a.file, day), sort_keys=True)); return 0   # no OpenAlex run
                req = b.get("requests_sent", 0) + b.get("earlier_passes_requests_sent", 0)
                est = round(req * b.get("cost_per_request_usd", OPENALEX_COST_USD), 4)
                m = json.load(open(a.from_manifest, encoding="utf-8"))
                win = f"{m['since']}…{m['until']}"
            if req is None or est is None:
                p.error("ledger --run-id needs --requests and --est-usd (or --from-manifest)")
            ledger_add(a.file, day, a.run_id, req, est, win)
        print(json.dumps(ledger_total(a.file, day), sort_keys=True))
        return 0
    recs = load_records(a.fill, a.only)
    if a.cmd == "fetch":
        since, until = window(a.since, a.until)
        key = os.environ.get("OPENALEX_API_KEY", "").strip() or None
        jobs = plan(recs, since, until, openalex=bool(key or a.openalex_anonymous))
        t0 = time.time()
        every = load_records(a.fill, include_retired=True)
        n_ret = sum(1 for r in every if r.get("retired"))
        n_wait = sum(1 for r in every if r.get("waiting") and not r.get("retired"))
        print(f"fetch: {len(recs)} records ({n_ret} retired, {n_wait} waiting, not searched), {len(jobs)} jobs, window {since}…{until}",
              file=sys.stderr)
        snap = os.path.join(a.out, "snapshots")
        man = fetch(jobs, snap, since, until, openalex_key=key, progress=True, resume=a.resume,
                    openalex_cap_usd=a.openalex_cap_usd)
        counts = offline(recs, snap, a.out, a.runs_dir, a.audit, df_records=load_records(a.fill, include_retired=True))
        lp = os.path.join(a.out, "fetch_log.json")
        prev = json.load(open(lp, encoding="utf-8")) if a.resume and os.path.exists(lp) else {}
        passes = prev.get("passes") or ([{k: v for k, v in prev.items() if k not in ("tool", "note")}] if prev else [])
        passes.append({"resume": a.resume, "seconds": round(time.time() - t0, 1), "jobs": len(jobs),
                       "not_run_after_pass": counts["not_run"],
                       "not_run_jobs": [f"{n['source']}:{n['qid']}" for n in json.load(
                           open(os.path.join(a.out, "search_log.json"), encoding="utf-8"))["not_run"]]})
        with open(lp, "w", encoding="utf-8") as fl:
            fl.write(dumps({"tool": VERSION, "note": "wall-clock, one entry per pass; not part of the replay",
                            "passes": passes}))
    else:
        counts = offline(recs, a.snapshots, a.out, a.runs_dir, a.audit, df_records=load_records(a.fill, include_retired=True))
    print(json.dumps({k: counts[k] for k in ("records", "jobs", "not_run", "candidates", "records_with_candidates")}))
    if counts["not_run"]:
        print(f"FAIL: {counts['not_run']} job(s) NOT_RUN; see search_log.json not_run", file=sys.stderr)
        return 3
    return 0

if __name__ == "__main__":
    sys.exit(main())
