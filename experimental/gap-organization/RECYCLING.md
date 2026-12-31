Status: design rules, PROPOSED, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Each rule names its measurand; none is measured yet.

# Recycling: giving back the energy a search spends

Principle (operator): the internet is an ecology like a forest. Energy, electricity and money spent pulling information should go back into the commons rather than being spent once and lost.

```
R1  keep what you pull           library/ keeps every pulled work; reuse.py routes it to other gaps
                                 measurand: works reused per work pulled
R2  cache as CC0 data            run outputs + snapshots published (search/weekly/*, gap-search-snapshots
                                 branch), so the next reader doesn't spend the joules again
                                 measurand: repeat queries avoided (identical query + window already on file)
R3  one public index             gaps_v1.jsonl + library/catalog.jsonl as single files a scraper reads
                                 instead of crawling ~100 repos
                                 measurand: files a reader needs to open to see every gap (now 1)
R4  give back upstream           registry/ GAP_REPORT: a gap found in someone else's study goes back to
                                 them, which fills their gap too
                                 measurand: reports sent / acknowledged / acted on (0 sent; all HELD)
R5  time the compute             run the weekly loop when the grid has surplus (renewable) power
                                 measurand: run start vs regional grid surplus window -- UNMEASURED
R6  heat does two jobs           a local server's waste heat counted as winter heating   [DERIVED]
                                 measurand: kWh drawn vs kWh of heating displaced -- UNMEASURED
R7  provenance makes re-checks cheap   hashes, commits, read depths on every row, so a downstream
                                 check reuses the chain instead of rebuilding it
                                 measurand: checks done by hash vs by re-reading
R8  ask before it is waste       a row that looks like waste is held back with its reason, readable, and brought to
                                 the owner a few at a time for a use (2026-12-31; until a tool can judge it)
                                 measurand: held-back rows given a use / held-back rows shown
```

R8 in practice: `mixups.py` + `fixtures/gap_mixups/` keep 24 of the search's own mix-ups. Uses the owner named for such rows: training and learning data, classification precision, coding practice, telling things apart, common errors, a fit elsewhere in the repositories. The paper and the error are two things: the error is used here, the paper stays open to whoever reads it.
