Status: v1 register, co-authored, 2026-11-30. Read-only over 103 public JinnZ2 repos, with full git history. Implemented: harvest of marked gaps (tiers A/B/C), RECONSTRUCTED provenance per row, pull/facets/add tool with NATIVE rows for gaps written from now on. NOT established: that every gap was found; that any row is a real gap (a row records a MARK, not a finding); who first raised any past gap (git holds the text's history, not the idea's); that any gap is filled. Search slots are all VOID. Private repos (experiments, gap-quantification-protocol) and the fork were not read.

# Gap register v1

```
files
  gaps_v1.jsonl       one row per marked gap (5,245 at the 2026-11-30 rerun) + RECONSTRUCTED provenance
  retired.jsonl       rows that left the register at a rerun, last state kept (63 at the first rerun)
  fill_conditions_bc.jsonl  TEMPLATE fill records for tiers B/C (5,098); NOT read by the loop
  fill_bc.py          builds them: triage, route by keyword rule, rarest-term queries; measurand VOID except the 217 READ
  library/            every pulled work, kept and read for gems across domains (library/README.md)
  registry/           OSF-style holding registry: pre-registration pointers + gap reports to give back (HELD)
  RECYCLING.md        seven design rules for giving back the energy a search spends (PROPOSED)
  reuse.py            possible ways of recycling what a search pulled and did not use
                      (search/reuse/<run>.json; search/README.md "reuse/")
  gaps.py             pull / facets / add (NATIVE rows) / selftest (12 checks, 0 failed)
  AI_ENTRY.md         read first (AIs): route → multilingual search → inference → report
  fill_conditions.jsonl  120 PROPOSED fill records covering all 147 tier A rows; 2026-12-25: + 10
                      for native rows (130: 104 searched, 25 retired, 1 waiting)
  native.jsonl        rows written with gaps.py add (tier N); 2026-12-25: 10, all CFA; 2026-12-29: + 1
  emotion-instrument-study/  study plan, open to run: does a model treat emotion as a reading or a state (not run)
  fill_drafts.py      builds fill_conditions.jsonl (term sets in 12 languages, VERIFY_NATIVE)
  gap_search.py       weekly search loop: fetch / offline / restore / selftest (2026-11-30, see Next 2)
  search/             run folders (weekly/<until>/) + audit.jsonl format (search/README.md)
  search/manual/      manual passes (web search + page reads); evidence.jsonl with PROPOSED directions
  pull.py             lean per gap from audit.jsonl (AUDITED) and manual evidence (PROPOSED), never pooled
  SCHEMA.md           RECONSTRUCTED vs NATIVE provenance, chain per row, facets, rules
  summary.json        counts by tier / format / repo, zero-row repos, skipped files
  gap_consolidate.py  harvester       python3 gap_consolidate.py ROOT OUTDIR
  gap_provenance.py   reconstruction  python3 gap_provenance.py ROOT IN.jsonl OUT.jsonl
pipeline: clone (full history) → gap_consolidate → gap_provenance → gaps.py
```

## Rerun 2026-11-30 (co-authored)

```
heads           104 repos at their HEAD on 2026-11-30, full history (internet-forest-registry new)
rows            5,206 → 5,245   kept 4,928 · added 101 · retired 63 (retired.jsonl, not deleted)
added           simulation 47 · explorative-math 21 · internet-forest-registry 18 ·
                Geometric-manifold- 13 · G2B 1 · curly-octo 1
retired         line/text moved in simulation 47 · Geometric-manifold- 13 · explorative-math 3
self-ingestion  the register's own folders are no longer harvested (SELF_PATHS): the first
                rerun read 378 rows back out of its own outputs, 368 from one weekly report
tier A          unchanged (147); all 120 fill records still resolve, 0 dangling applies_to
not yet in      GAP RSA-INTENT-01 (infrastructure-stability-model #11, Resilience-indigenous-worldwide #24)
                is on unmerged branches; the next rerun after merge picks it up as tier A
```

## Tiers B/C: template fill records (fill_conditions_bc.jsonl)

```
records 5,098   LIVE 3,730 · DUPLICATE 987 (points to the first row of its cluster) · NOISE 314 ·
                NOT_A_GAP 46 · NOT_AN_OPEN_GAP 21 (the last two from bc_readings.jsonl)
routes (LIVE)   STUDY 2,617 · INTERNAL 355 · ASSEMBLY 303 · LOOKUP 260 · WATCH 190 · REANALYSIS 5
searchable      3,375 (LIVE, not INTERNAL); INTERNAL = repo to-do, no outside search fills it
measurand       written on the 217 READ records, VOID on the other 4,881; measurand_source = the gap's first sentence, verbatim
languages       VOID (no native terms written for B/C)
loop            loop_eligible false: the weekly loop reads fill_conditions.jsonl only
promote a row   write measurand / scope / counts_as_fill, add term sets, move the record into
                fill_conditions.jsonl (AI_ENTRY §6); that is a reading, not a template step
spot-check      20 rows, 4 per route: about 8 on a clearly right route, the rest
                keyword-misrouted (e.g. a version table read as LOOKUP) -- PROPOSED means PROPOSED
```

Note 2026-12-28: the counts here, in the tier table, in the provenance table and in F1 were recounted from the data files (they still described the first build or the 5,206-row register).

Note 2026-12-28: three rows had their text taken out as private; rows and ids are kept, and fill_conditions_bc.jsonl was rebuilt from the changed file.

## Tiers (precision drops left → right)

```
A  structured registers          147   GAP_ID blocks · gap-register REGISTER.jsonl ·
                                       curly-octo hypothesis_engine registry · study-aperture no_fit_log
B  gap-named documents           731   GAPS / OPEN_QUESTIONS / UNKNOWNS / KNOWN_RED / COLLISIONS /
                                       TODO / ADDENDUM (ADDENDUM: state-word table rows only)
C  headings + clauses inline   4,367   "open questions / gaps / limitations / unknowns / future work"
                                       sections, "## GAP:" headings, "Not established:" clauses
N  native rows                    11   written with gaps.py add (0 until 2026-12-25)
```

Tier C includes prose that only sits under a gap-like heading (e.g. a "Limitations" list of features), so read it as candidates.

## Provenance coverage (OBSERVED)

```
line-origin commit found      5,165 / 5,245   (80 VOID: JSON registries without line numbers)
model trailer on that commit  2,506 / 5,245   (2,739 VOID: mostly committed before model marking)
models seen                   Opus 5 829 · Opus 5.5 597 · Fable 5.1 506 · Perplexity 256 ·
                              Sonnet 4.6 94 · Opus 4.8 70 · Fable 5 59 · others < 30
line-origin dates             2025-07 … 2026-11; peak 2026-08 (1,232) and 2026-09 (894)
```

## Findings from the harvest (OBSERVED unless tagged)

```
F1  fill conditions        44 of 5,245 rows carry one, all tier A
                           (GAP_ID ENTRY_POINT + gap-register closure_condition)
                           → the rest can't be searched until a fill condition is written   DERIVED
F2  ID collision           GR-0001..0007 exist in Simulators/gap-register AND
                           SOMS/experiments/gap_register with DIFFERENT wording for the same id
F3  copied gap sets        THW-01..04 in CEED, Simulators (2 files), earth-systems-physics;
                           5 open questions verbatim in 4 repos; 202 cross-repo clusters
F4  GAP_ID KIND            boundary-artifact dominates the 53 GAP_ID blocks; 6 knowledge
F5  existing search loop   curly-octo-happiness hypothesis_engine already re-reads literature
                           (72 entries, last_seen 2026-11-23) → pattern for the fill check   DERIVED
F6  marker drift           GAP_ID blocks with no indent or single-space fields are ingested here;
                           Simulators' markers.py misses them (thwaites-risk-audit/CLAIM_TABLE.md)
F7  33 repos, zero rows    markers there, if any, aren't parsed by v1 (see summary.json)
```

## Next (PROPOSED)

```
1  tier A fill conditions: DRAFTED 2026-11-30 (PROPOSED, fill_conditions.jsonl); next: native-term
   check by a second model / native reader, then tier B
2  weekly search loop (next work, not built):
     has_fill rows → queries (study search + inference from adjacent findings)
       → hits[] as CANDIDATE (url · date · read depth · route: STUDY | INFERENCE)
       → audit sets FILLED / PARTIAL / reject; never automatic
       → FILLED row's opens_next[] becomes the next watch list
   note 2026-11-30 (co-authored, Perplexity Computer): the loop now exists, PROPOSED, not merged
     to main: gap_search.py + .github/workflows/weekly_gap_search.yml (Wednesdays 09:23 UTC).
     keyless sources: Crossref · Europe PMC · arXiv (en) · Crossref · J-STAGE (ja) · HAL (fr)
       (native terms); OpenAlex only with an OPENALEX_API_KEY secret, else listed per record
       as NOT_SEARCHED_BY_LOOP. Venues with no keyless API (CNKI, eLIBRARY, KCI, ministry
       pages, …) are listed per record as NOT_SEARCHED_BY_LOOP, never dropped.
     match is lexical (ALL_TERMS on title + abstract) → CANDIDATE at most (read-depth ceiling);
       VERIFY_NATIVE language with no candidate → UNSEARCHED-RELIABLY; nothing found → still
       OPEN; INFERENCE not run (LEFT_TO_READER); the loop never writes FILLED / PARTIAL /
       reject / MEASURED_ABSENT; audit decisions go in search/audit.jsonl (person-written).
     first live run (window 2026-11-16…2026-11-30, search/weekly/2026-11-30/): 120 records,
       1,221 jobs; pass 1 left 7 arXiv jobs NOT_RUN (HTTP 429), exit 3; one --resume pass
       ran them, NOT_RUN 0; replay byte-identical. 14,179 returned → 726 matched per job →
       3,323 (record, work) pairs → scope gate (AI_ENTRY §3 terms × measurand × scope) →
       127 CANDIDATE on 38 records (85 works) + 3,196 TERM_ONLY (kept). Spot-check of 12 works (machine
       reading, not an audit): 4 bear on their gap, 3 topic-adjacent, 5 lexical noise; none
       meets a counts_as_fill on its face. Language states: 422 UNSEARCHED-RELIABLY.
   note 2026-11-30, later (co-authored, Perplexity Computer): raw snapshots are not committed to
     main. A run folder on main keeps snapshots/manifest.json (sha256 of every raw response) and
     all outputs; raw bytes go to the orphan branch gap-search-snapshots under <run folder>/ (one
     commit per run, never merged) and to the Actions artifact (90 days).
     `gap_search.py restore --run search/weekly/<run>` copies them back, refusing on any sha256 or
     manifest mismatch; the workflow replays a second time from that branch and must match.
     Not used: OpenAlex (no key yet), a Crossref mailto (none set). Scope gate kept at 3
     anchors / DF <= 3; TERM_ONLY kept. 3 pre-existing test_fitness_bin_self_test failures on
     Python 3.14 (argparse "%" in help), green on 3.12, which the workflow uses.
   note 2026-11-30, OpenAlex (co-authored, Perplexity Computer): OpenAlex is now enabled on user
     approval; key in the repo secret OPENALEX_API_KEY, sent only as Authorization: Bearer and
     redacted from every file written. Free GET /rate-limit first: activation (403
     key_not_activated → every OpenAlex job NOT_RUN with that reason, none sent, run fails) and
     remaining budget. Native-language jobs first, with language:<lang> (zh ja de es ru fr it pt
     ko no nl tr); English jobs too. Serial, <= 5/s (<= 1/s past 5 boolean operators); 429 waits
     Retry-After; a daily-budget 429 stops OpenAlex (rest NOT_RUN).
     budget: a /works request with title_and_abstract.search is billed $0.001 (response header
       x-ratelimit-cost-usd, probe 2026-11-30; list requests are $0.0001). Full run = 547
       OpenAlex jobs (298 en + 249 native) ≈ $0.55 of the $1/day free budget. Cap: per run, all
       passes together, min($0.80, remaining) / $0.001 = at most 800 requests; past the cap every
       unsent job is NOT_RUN (OPENALEX_BUDGET_CAP). Spend recorded in manifest.json openalex_budget.
     without the env key OpenAlex stays NOT_SEARCHED_BY_LOOP, as before; selftests need no key.
     first live run with the key (run 46445206653, 2026-11-30): after ~115 requests from the
       Actions runner OpenAlex answered most first attempts 429 (free) and they were counted, so
       the 800-request cap ended 90 English jobs NOT_RUN; all 249 native-language jobs had run
       (native first). Fix the same day: per-second 429s no longer use the cap (counted apart as
       free_429_retries), OpenAlex pacing doubles on 429 (<= 4 s), failed attempts are kept in
       earlier_attempt_errors, and the workflow's resume pass now runs (Actions' bash -e had
       ended the step at exit 3).
     second live run (run 46450717685, 66 non-CFA records, budget-limited): all 460 OpenAlex
       jobs SAVED ($0.46, 5 free 429s, reason first_dollar); HAL timed out from the runner on
       every request (4 x 60 s each, 21 jobs, twice) and the job hit its 150 min limit. Fix: a
       source whose last 3 jobs all failed is stopped for the pass; its unsent jobs are NOT_RUN
       (SOURCE_UNAVAILABLE), so an outage fails the run in minutes, not hours.
     note 2026-11-30, NOT_RUN policy (decided on today's evidence: two runs with complete data
       produced no output because the fail step came before push/open): NOT_RUN stays visible and
       the run stays red, but results are kept. On exit 3 the workflow still replays, uploads the
       artifact, pushes snapshots, and opens the PR/issue, titled "INCOMPLETE, N NOT_RUN", body
       starting with NOT_RUN counts by source + reason; the fail step runs last. A NOT_RUN job is
       not "searched": its languages stay NOT_RUN in search_log.json.
     note 2026-12-02, CANDIDATES_PARTIAL (decided on run 46492029367: NOT_RUN was checked before
       CANDIDATES and hid 69 candidates in 21 slots): a language slot with candidates and ≥1 NOT_RUN
       job is now CANDIDATES_PARTIAL; NOT_RUN keeps meaning NOT_RUN with no candidates. The NOT_RUN
       table and the red run are unchanged. The 2026-11-30 line above held for that day's code.
       See SCHEMA.md, Language-slot states.
3  F2: record both GR versions side by side
4  extend markers for the 33 zero-row repos
```

## Placement

Experimental folder in method-layer. It sits outside the core layer's constraints: plain functions, no dataclasses, and it's not in the matrix glob. `tests/test_gap_organization.py` runs `gaps.py selftest` in the main suite. The harvest scripts read a folder of cloned repos and aren't run by tests.

```
regenerate:  clone repos (full history) into ROOT
             python3 gap_consolidate.py ROOT out/
             python3 gap_provenance.py ROOT out/gaps.jsonl gaps_v1.jsonl
```

## Number-provenance rows (dated note 2026-12-01, co-authored, PROPOSED)

```
np_import.py     reads audit/number-provenance-2026-12-01/register.json in each checkout,
                 one gap row per open register row (FALSE_POSITIVE skipped), tier A,
                 provenance NATIVE (registers written 2026-12-01 by the pass)
gaps_np.jsonl    834 rows from 28 registers: UNSOURCED 619, LABEL_WITHOUT_SOURCE 215
                 every row carries the register's fill_condition; `gaps.py pull` / `facets` read this file
                 (dated note 2026-12-28: before that no tool did, and this line said "searchable").
                 The literature loop gap_search.py does not: a row has no queries yet
selftest         python3 -I np_import.py --selftest   (5 checks, 0 failed)
pull them        python3 gaps.py pull --format number_provenance_register --has-fill
```

Not merged into `gaps_v1.jsonl`; kept as its own file so the v1 harvest stays as harvested. A search hit never sets FILLED; the register row's `review_outcome` does. Index of the pass: JinnZ2/JinnZ2 `audit/NUMBER_PROVENANCE.md`.

## Tier B/C readings (bc_readings.jsonl)

A reader-owned overlay, keyed by dedupe_key, applied by fill_bc.py on every build and never overwritten.
First pass (2026-11-30, PROPOSED): 22 clusters, 217 rows. READ = measurand written (TAF Testimony
CLAIM-02/04/05 items use the source's own verbatim test); SAME_WORDING_DIFFERENT_SUBJECT = curly-octo
per-claim flags, no longer collapsed as duplicates; NOT_A_GAP = definitions, field lines, glyphs.
