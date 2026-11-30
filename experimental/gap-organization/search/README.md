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
