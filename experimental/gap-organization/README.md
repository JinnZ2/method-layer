Status: v1 register, co-authored, 2026-11-30. Read-only over 103 public JinnZ2 repos, with full git history. Implemented: harvest of marked gaps (tiers A/B/C), RECONSTRUCTED provenance per row, pull/facets/add tool with NATIVE rows for gaps written from now on. NOT established: that every gap was found; that any row is a real gap (a row records a MARK, not a finding); who first raised any past gap (git holds the text's history, not the idea's); that any gap is filled. Search slots are all VOID. Private repos (experiments, gap-quantification-protocol) and the fork were not read.

# Gap register v1

```
files
  gaps_v1.jsonl       one row per marked gap (5,206) + RECONSTRUCTED provenance block
  gaps.py             pull / facets / add (NATIVE rows) / selftest (12 checks, 0 failed)
  AI_ENTRY.md         read first (AIs): route → multilingual search → inference → report
  fill_conditions.jsonl  120 PROPOSED fill records covering all 147 tier A rows
  fill_drafts.py      builds fill_conditions.jsonl (term sets in 12 languages, VERIFY_NATIVE)
  SCHEMA.md           RECONSTRUCTED vs NATIVE provenance, chain per row, facets, rules
  summary.json        counts by tier / format / repo, zero-row repos, skipped files
  gap_consolidate.py  harvester       python3 gap_consolidate.py ROOT OUTDIR
  gap_provenance.py   reconstruction  python3 gap_provenance.py ROOT IN.jsonl OUT.jsonl
pipeline: clone (full history) → gap_consolidate → gap_provenance → gaps.py
```

## Tiers (precision drops left → right)

```
A  structured registers          147   GAP_ID blocks · gap-register REGISTER.jsonl ·
                                       curly-octo hypothesis_engine registry · study-aperture no_fit_log
B  gap-named documents           716   GAPS / OPEN_QUESTIONS / UNKNOWNS / KNOWN_RED / COLLISIONS /
                                       TODO / ADDENDUM (ADDENDUM: state-word table rows only)
C  headings + clauses inline   4,343   "open questions / gaps / limitations / unknowns / future work"
                                       sections, "## GAP:" headings, "Not established:" clauses
N  native rows                     0   written with gaps.py add from now on
```

Tier C includes prose that only sits under a gap-like heading (e.g. a "Limitations" list of features), so read it as candidates.

## Provenance coverage (OBSERVED)

```
line-origin commit found      5,126 / 5,206   (80 VOID: JSON registries without line numbers)
model trailer on that commit  2,469 / 5,206   (2,737 VOID: mostly committed before model marking)
models seen                   Opus 5 829 · Opus 5.5 597 · Fable 5.1 506 · Perplexity 219 ·
                              Sonnet 4.6 94 · Opus 4.8 70 · Fable 5 59 · others < 30
line-origin dates             2025-07 … 2026-11; peak 2026-08 (1,230) and 2026-09 (894)
```

## Findings from the harvest (OBSERVED unless tagged)

```
F1  fill conditions        44 of 5,206 rows carry one, all tier A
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
