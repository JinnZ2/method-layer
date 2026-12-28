Status: v0, co-authored, 2026-11-30. Implemented: catalog of every work any search has pulled (693 entries at the first build), with the gaps that pulled it, possible ways of recycling, and empty gem slots. NOT established: any gem (none read yet); that a recycling route is right; anything about a work beyond its title and, for 74, its abstract.

# Library

Pulling a study costs energy, so nothing pulled is waste. The library keeps every work a search pulls, whether it filled its gap or not, and reads it to pull out gems of information across many domains.

```
catalog.jsonl   one entry per distinct work (doi / url / title), rebuilt by library.py
library.py      build · stats · selftest; a rebuild refreshes catalog fields and never touches
                gems, lenses_read or reader_notes; an entry a reader worked on is never dropped
sources         search/weekly/*/candidates.json + term_only.json · search/manual/*/evidence.jsonl
                · search/reuse/*.json (possible ways of recycling)
```

## First build (2026-11-30)

```
entries                 693   (127 candidate pulls + 3,196 term-only pulls, deduplicated by work)
possible recycling      120 entries could feed another gap (reuse.py, title words, SNIPPET)
read depth              619 title only · 74 abstract · 0 full text
gems                    0 — every slot open
```

## Reading for gems

Run one lens at a time on one entry, and record the lens in `lenses_read` even when it finds nothing. An unread lens is not the same as "no gem".

```
lenses   goal · prevention · safety · security · formulation · how-to-utilize ·
         what is absent here · mechanism (shape, not topic) · instrument / measurement ·
         scope (who, where, when it holds)
gem      {lens, domain, gem, quote, location, read_depth, tag, by, date, feeds[]}
  gem        one statement, in the reader's words
  quote      the passage it rests on, verbatim; location = page / section / figure
  read_depth SNIPPET | ABSTRACT | FULL_TEXT — a gem from a title alone is tagged PROPOSED
  tag        OBSERVED (the work measured it) · DERIVED (follows from what it measured) ·
             PROPOSED (a reading not yet checked)
  domain     where the gem can be used, which need not be the work's own field
  feeds[]    fill_keys or domains it could feed; a gem feeding a gap is a CANDIDATE for that
             gap, never FILLED
  by         channel or model, never a personal name
```

Mechanism transfer is the move: connect by shared shape (charge handling, threshold with gaps, rerouting around failed paths), not by shared subject. A study on fungal transport can carry a gem for battery degradation. Saying two things don't connect carries the burden of proof.
