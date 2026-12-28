Status: draft protocol, co-authored, 2026-11-30. Implemented: fill_conditions.jsonl (120 PROPOSED records covering all 147 tier A rows). NOT established: that any fill condition is the right reading of its gap; that non-English terms are correct (VERIFY_NATIVE); that any search has run. The weekly loop that applies this protocol is not built.

# AI entry: searching and inferring on the gap register

Read this file first. It is self-contained.

```
gaps_v1.jsonl          every marked gap (5,206 rows), provenance per row
fill_conditions.jsonl  what would close a gap: one record per gap, applies_to = row ids
                       (147 tier A rows so far; tiers B/C have none yet)
```

## 1. Pick a gap

```
fillable now = rows whose id appears in some fill_conditions.applies_to
skip         = rows with no fill record (write one first: §6)
```

## 2. Pick the route (record.routes; set by the gap's own STATE)

```
STATE       route        what to look for
uncounted   STUDY        an inventory / census / survey of that population
unasked     REANALYSIS   the existing dataset + anyone who posed this question on it
unowned     WATCH        a code / standard / mandate / body that takes the interface
assembly    ASSEMBLY     each component separately, then any work combining them
undated     LOOKUP       the date field per record
any         INFERENCE    see §4 — proposes a study, never fills
```

## 3. Search (every language listed, not English only)

```
for lang in record.languages + ["en"]:
    terms  = record.native_terms[set][lang]        native terms, not word-for-word translation
    venues = record.venues[lang] + venues["any"]   regional databases and ministry pages
    query  = terms × measurand × scope
log per hit: url · date · language · read depth (SNIPPET | ABSTRACT | FULL_TEXT) · route
non-English hit: log the translation step and anything it lost (translation-loss ledger)
VERIFY_NATIVE terms: a miss in that language may be a wrong term, not an absence → record as UNSEARCHED-RELIABLY
```

## 4. Infer (three cards, used together)

```
missing-wand     stay tied to inference.anchor_near (the last verified point); search out on a
                 tether; only bridge to the target from a second verified point. No anchor →
                 UNRESOLVED; set first anchors as pathfinder and log them. Two candidate routes →
                 hold both open (triangle back to the anchor), don't collapse early.
constraint       a donor (inference.donors) that faced the same constraints and solved it:
                 map the constraints first. Same constraints → same solution space.
                 Breaks when similarity comes from borrowing or a shared source → independence_check.
mechanism        connect by shared shape, not shared topic. Grade by step count (near: transfer;
transfer         far: segment at the handoff, or find a shorter route to the same endpoint).
                 Non-connection carries the burden of proof.
output           INFERRED (PROPOSED) + the STUDY query that would confirm it. Never FILLED.
```

## 5. Report

```
hit on a fill route   → CANDIDATE   (url, date, lang, depth, quote, route)
audit                 → FILLED (meets counts_as_fill) | PARTIAL | reject (with reason)
negative_fill met     → MEASURED_ABSENT, a result (≠ "not searched")
nothing found         → searched {langs, venues, date}; still OPEN, never "no evidence exists"
FILLED                → its opens_next becomes the next watch list
ABSTRACT / SNIPPET    → CANDIDATE at most (read-depth ceiling, study-aperture Card 07)
```

## 6. Writing a fill condition (for tiers B/C)

```
measurand        the quantity or relation, in physical units where possible
scope            population · window · conditions
counts_as_fill   minimum evidence + read depth
negative_fill    what result closes it as "measured, not there"
routes           from STATE; add INFERENCE
queries_en + term_sets → languages → venues
inference        anchor_near · donors · step_count · independence_check
mark drafted.status PROPOSED, drafted.by = model + "co-authored"
```

Retired rows (dated note 2026-12-25, co-authored). When the source register retires a gap id, its row
stays in fill_conditions.jsonl with a `retired` object (date, source, register_state, last_seen,
candidate_successor, successor_basis, successor_keyed). `gap_search.py` does not search a retired row;
it still counts it for the anchor document-frequency gate, so other rows gate as before. A row is never
deleted, and `candidate_successor` is a lead, not a re-key: carrying a fill condition to a new id needs
its own reviewed row.

Waiting rows (dated note 2026-12-25, co-authored). A row whose fill condition is not ready (for example,
the source paper could only be read as an abstract) carries a `waiting` object (since, on, why, resume).
`gap_search.py` does not search it and counts it for the anchor gate, like a retired row. Remove the field
once `resume` is done. 1 row waits: CFA_061.

Rows for gaps newer than the harvest (same date). `applies_to` needs a row to point to. A gap id opened
after gaps_v1.jsonl was harvested gets one with `gaps.py add` (native.jsonl, tier N, `reconstructs` = the
older row it re-states). First 10: CFA_057 058 061 062 063 065 066 067 069 071. The register retires ids
when it regenerates, so each fill record names its source paper (arXiv id or DOI) in
`source_fill_conditions`: match a new id by the paper, not by the id. fill_drafts.py does not build these
10 records; re-running it over fill_conditions.jsonl would drop them.
