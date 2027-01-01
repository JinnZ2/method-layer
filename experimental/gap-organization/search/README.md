Status: v0, co-authored, 2026-11-30. Implemented: folder layout for gap_search.py runs and the audit file format. NOT established: that any audit has been done (audit.jsonl does not exist yet).

# search/

```
weekly/<until>/            one folder per run (written by gap_search.py fetch)
  snapshots/manifest.json  sha256 of every raw API response (committed)
  snapshots/<source>/…     raw responses, gzip (mtime 0); NOT on main (see below)
  candidates.json          CANDIDATE rows only; audit slot empty
  search_log.json          per record: langs, sources, venues searched / NOT_SEARCHED_BY_LOOP, counts, window
  report.md                candidates per gap, for audit
  watch_list.json          opens_next of FILLED audit decisions
  fetch_log.json           wall-clock only; not part of the replay
audit.jsonl                written by a person, read by the loop, never written by it
```

## Raw snapshots (2026-11-30)

```
on main            weekly/<run>/snapshots/manifest.json + outputs; weekly/.gitignore keeps raw files out
orphan branch      gap-search-snapshots:<run>/  raw files + identical manifest.json, one commit per run
Actions artifact   gap-search-<until>, 90 days
verify / replay    python3 gap_search.py restore --run search/weekly/<run>   (refuses on any mismatch)
                   python3 gap_search.py offline --snapshots search/weekly/<run>/snapshots --out /tmp/r
```

## OpenAlex (2026-11-30, enabled on user approval)

```
manifest.json openalex_budget   preflight state, daily_remaining_usd, cap_requests, requests_sent, est_cost_usd
NOT_RUN reasons                 key_not_activated · OPENALEX_BUDGET_CAP · OPENALEX_DAY_BUDGET_EXHAUSTED · daily-budget 429  (never an empty result)
no key in the environment       OpenAlex = NOT_SEARCHED_BY_LOOP per record
the key                         header only; never in a URL, snapshot, log or output (selftest checks)
```

## OpenAlex day budget (2026-12-31, issue #70; co-authored)

2026-12-03: a manual run ($0.547) and the ~26 h late scheduled run (first pass $0.453) split the
$1/day exactly; the scheduled run's resume pass prefetched $0 remaining and 94 OpenAlex jobs were
NOT_RUN under a "per-run cap" message that hid the cause. Changes, tested in selftest:

```
OPENALEX_DAY_BUDGET_EXHAUSTED  preflight /rate-limit shows < one request's cost remaining:
                               the day is spent (another run), not this run's cap
--openalex-cap-usd             per-run cap override; workflow_dispatch defaults to 0.20 so a
                               manual run cannot eat the weekly scheduled run's share
openalex_day_ledger.jsonl      search/, one line per (UTC date, run id): requests, est cost;
                               travels on gap-search-snapshots; `gap_search.py ledger` adds/totals
resume keeps openalex_budget   a resume pass with no OpenAlex jobs left carried the block forward
                               (the 2026-12-16 and 2026-12-23 manifests had dropped it)
gap_search_finisher.yml        daily 03:17 UTC: resumes the newest <= 9-day-old run whose
                               manifest still has OpenAlex budget NOT_RUN, on a fresh day
```

NOT established: that GitHub's cron lateness is fixed (it is not; the finisher is the recovery),
or that /rate-limit's day boundary is exactly UTC midnight (observed consistent with it so far).

## audit.jsonl (one decision per line)

```
{"candidate_id": "C-…", "fill_key": "…", "decision": "FILLED | PARTIAL | reject | MEASURED_ABSENT",
 "by": "<channel, not a personal name>", "date": "YYYY-MM-DD", "read_depth": "FULL_TEXT | ABSTRACT",
 "reason": "…", "opens_next": ["…"]}

FILLED            meets the record's counts_as_fill at the read depth it requires
PARTIAL           bears on it, doesn't meet counts_as_fill
reject            reason required
MEASURED_ABSENT   only via a met negative_fill; refused for records without one
```

Refused lines are listed in the next run's `watch_list.json` (`audit_lines_refused`) and not applied.

## reuse/ (2026-11-30, co-authored)

Principle (operator): every pull cost energy. A result that misses its own gap is a measurement whose use hasn't been found yet, so it gets read for what else it can feed instead of being thrown away.

```
reuse/<run>.json   written by reuse.py from a run folder: every TERM_ONLY row + every candidate
                   audit.jsonl REJECTED, one row per distinct work, all gaps that pulled it kept
  measured         the work's title, verbatim (read depth SNIPPET, title only)
  possible_recycling[]     other gaps whose query vocabulary it shares: 2+ words rare both among gaps
                   and among the run's titles, or a 2+ word query phrase; reason (shared words) shown
  state            REUSE_CANDIDATE | NO_REUSE_FOUND
first run          3,196 unused rows = 651 distinct works; 120 could feed 119 other gaps
                   (tier A 43, B 3, C 73); spot-check: about 6 of 14 distinct works point at a gap
                   that plausibly fits, the rest share words in another sense
a reuse row        is at most a CANDIDATE for its target gap; the audit decides, as for any candidate
```

An audit line may carry an optional `reuse` field for a rejected candidate (the loop accepts extra keys and ignores this one):
`"reuse": {"measured": "<what the work measured, in its own words>", "possible_recycling": ["<fill_key>", ...]}`
