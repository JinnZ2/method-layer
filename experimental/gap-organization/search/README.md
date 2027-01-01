Status: v0, co-authored, 2026-11-30. Implemented: folder layout for gap_search.py runs and the audit file format. NOT established: that any audit has been done (audit.jsonl does not exist yet).

# search/

```
weekly/<until>/            one folder per run (written by gap_search.py fetch)
  snapshots/manifest.json  sha256 of every raw API response (committed) + "earlier": the runs this one was compared with
  snapshots/<source>/…     raw responses, gzip (mtime 0); NOT on main (see below)
  candidates.json          CANDIDATE rows only; audit slot empty
  seen_again.json          rows an earlier run already listed: whole row + where it was first seen
  search_log.json          per record: langs, sources, venues searched / NOT_SEARCHED_BY_LOOP, counts, window
  report.md                candidates per gap, for audit (a reading view; the json files hold the whole row)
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
NOT_RUN reasons                 key_not_activated · OPENALEX_BUDGET_CAP · daily-budget 429  (never an empty result)
no key in the environment       OpenAlex = NOT_SEARCHED_BY_LOOP per record
the key                         header only; never in a URL, snapshot, log or output (selftest checks)
```

## audit.jsonl (one decision per line)

```
{"candidate_id": "C-…", "fill_key": "…", "decision": "FILLED | PARTIAL | reject | MEASURED_ABSENT",
 "by": "<channel, not a personal name>", "date": "YYYY-MM-DD", "read_depth": "FULL_TEXT | ABSTRACT",
 "reason": "…", "opens_next": ["…"]}

required on every line   fill_key, decision, read_depth, by, date; candidate_id (all but MEASURED_ABSENT)
refused                  a candidate_id this run knows under another gap
not checked              a candidate_id this run has never seen (it may be from a run it did not read)

FILLED            meets the record's counts_as_fill at the read depth it requires
PARTIAL           bears on it, doesn't meet counts_as_fill
reject            reason required
MEASURED_ABSENT   only via a met negative_fill; refused for records without one
```

Refused lines are listed in the next run's `watch_list.json` (`audit_lines_refused`) and not applied.

## Repeats, cut-off searches, sense (2026-12-31, co-authored)

Measured by replaying the saved answers of run 2026-12-30, before and after:

```
                                         before     after
rows listed as new                       462        257
found again, linked to the first run     0 (said)   187     188 of the 462 were already in the 12-23 run
one work counted twice (arXiv link/DOI)  18 rows    0
rows lost                                           0       every old row found again by gap + work; old ids kept (other_ids)
"searched, nothing found" language slots 53         0       all 53 had a search that stopped early
cut-off searches                         595 of 1,796, now counted at the top of report.md and pr_body.md
```

```
earlier runs     weekly runs sit on unmerged branches (gap-search/weekly-*), so a checkout alone sees none of them.
                 fetch reads those branches and pins what it read in manifest.json; a replay needs no git.
                 A branch that can't be read is named (BRANCHES_NOT_READ / BRANCHES_NOT_REFRESHED).
                 A run from before this date: offline --earlier-branches
one work         arXiv link, any version, arXiv DOI, and the journal DOI arXiv itself gives → one row, all ids listed.
                 Same title under unrelated ids stays two rows that point at each other (same_title_as): in the saved
                 runs those are a dataset beside its paper, or one text in two journals.
cut off          the source had more than the page returned. The slot reads SEARCHED_CUT_OFF. What the total counts
                 differs: Crossref counts works with ANY of the words, so its cut is of unknown size.
sense            never checked by the loop, in any language: sense NOT_CHECKED on every row. A row found only by a
                 non-English word had no scope check either and stands apart in the report.
```

Decided, not settled by evidence (anchor points: go back here if results differ from what is expected):

```
page size stays 25     By the sources' own totals, 100 per page would finish 95 of the 595 cut-off searches (Crossref 41,
                       Europe PMC 27, OpenAlex 24, arXiv 3) and make 74 of the 444 cut-off language slots whole, with
                       no extra request. Not done here: it could not be tried on the live sources, and it makes more
                       rows while none has been audited. Alternative: 100 per page, then compare one week.
repeats in own file    not mixed into candidates.json. Alternative: one file with a "seen" field.
title is no identity   two ids with one title are not merged. Alternative: title + authors, once authors are fetched.
```

mixups.py + fixtures/gap_mixups: 24 real rows of these runs where the words matched, sorted by what the word meant there.
None of three plain checks (words stand together, words in the title, scope gate) separates a wrong word from the right
meaning in a strange place: "words stand together" holds back 9 of 12 wrong words and 7 of 7 of the others with them.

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
