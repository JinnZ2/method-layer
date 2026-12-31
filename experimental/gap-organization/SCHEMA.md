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

## Language-slot states (dated note 2026-12-02, co-authored)

The 2026-11-30 states stay as written above and in search_log.json. One state is added, because a slot with a NOT_RUN job used to read as NOT_RUN even when its other jobs had found candidates. In run 46492029367, 21 of 74 NOT_RUN slots held 69 candidates. 14 records had candidates, but only 4 showed a CANDIDATES slot.

```
CANDIDATES_PARTIAL   candidates > 0 AND ≥1 job for that language NOT_RUN (see sources_not_run).
                     Still incomplete: its NOT_RUN jobs count in the NOT_RUN table and the run still fails.
                     Read depth stays CANDIDATE; the gap stays OPEN. Not a fill, not a partial fill.
NOT_RUN              unchanged: ≥1 job NOT_RUN and no candidates in that slot
precedence           CANDIDATES_PARTIAL > NOT_RUN > CANDIDATES > NOT_SEARCHED_BY_LOOP > UNSEARCHED-RELIABLY > SEARCHED_NONE_FOUND
per-source view      sources_run / sources_not_run per language, as before
```

## Cut-off slots, repeats, sense (dated note 2026-12-31, co-authored)

Earlier states and files stay as written. In run 2026-12-30 all 53 SEARCHED_NONE_FOUND slots held a job whose source had more works than the page returned, and 188 of 462 rows were already in the run before.

```
SEARCHED_CUT_OFF     no candidate, and ≥1 job of that language stopped before the source's own total (cut_off per source:
                     jobs, returned, total, what the total counts). Not "none found"; the gap stays OPEN.
precedence           CANDIDATES_PARTIAL > NOT_RUN > CANDIDATES > NOT_SEARCHED_BY_LOOP > UNSEARCHED-RELIABLY > SEARCHED_CUT_OFF > SEARCHED_NONE_FOUND
                     cut_off is listed on every slot it touches, whatever the state
seen_in              on a row of seen_again.json: run, where (branch or checkout), candidate_id, read_depth of each earlier copy
work.ids             every id one work came back under; work.key is the publisher DOI, else the arXiv DOI, else the source's id
other_ids            candidate ids the row had when an arXiv link was its own key; still valid in audit.jsonl
sense                {state: NOT_CHECKED, scope_gate_applied}: the words matched, the meaning was not read
manifest "earlier"   runs compared (branch, commit, sha256) + their rows for works this run got back
```
