Status: v0 schema, co-authored, 2026-11-30. Implemented in gaps.py (pull/facets/add) and gap_provenance.py. NOT established: that the reconstructed anchors identify who raised a gap; that facet values outside tier A mean the same thing across repos.

# Gap register: provenance modes

```
                 past (already in repos)                    future (from 2026-11-30)
                 ───────────────────────                    ────────────────────────
mode             RECONSTRUCTED                              NATIVE
written by       gap_provenance.py, after the fact          gaps.py add, at the moment the gap is raised
anchors          line_origin  = last commit that set        written_at · raised_by (channel, never a name)
                                this exact line's text       model · session · source_context
                 file_first   = commit that added the file   reconstructs → id of an older row it re-states
                 model_from_trailer (Co-Authored-By)
                 native_dates (first_seen/last_seen if the
                                source register kept them)
always listed    not_recoverable[]: what git can't hold      (nothing missing by design; empty = VOID)
                  (prompt/session, who raised it, model
                   when no trailer)
```

Reconstruction anchors on the text. The origin of the idea is outside git. A row whose `line_origin` is VOID either had no line number (JSON registries) or blame came back empty.

## Chain per row

```
source file @ harvested_at_commit
   └─ line_origin commit (date, model trailer, session trailer)
        └─ file_first commit
             └─ native register dates (if any)
                  └─ NATIVE re-statement (reconstructs: <id>)   ← future rows link back here
```

## Pull facets (`python3 gaps.py facets`)

```
repo · tier (A/B/C, N = native) · format · state (native STATE) · kind (native KIND)
has_fill · mode · model · month (line-origin date) · clustered
text search · path substring · date range (--since/--until) · cluster id
```

## Rules

```
empty → VOID, never dropped or guessed
statement verbatim; native fields not renamed
no ranking unless a sort key is named
author names not stored; commit hash is the link (name-removal rule)
a search hit never sets FILLED; audit does
```

## Search-run evidence (dated note 2026-11-30, co-authored)

```
committed          weekly/<run>/snapshots/manifest.json: sha256 of each raw response, per job
not committed      raw bytes → branch gap-search-snapshots:<run>/ (+ Actions artifact, 90 days)
link               the manifest is byte-identical on both; gap_search.py restore checks it and every sha256
```

## OpenAlex in search runs (dated note 2026-11-30, co-authored)

```
enabled on user approval; a native-language OpenAlex job filters language:<lang>
refused / capped / budget-spent job → NOT_RUN with reason; it does not count as searched
```
