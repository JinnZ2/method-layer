Status: manual 3-month pass, co-authored (Claude Opus 5.5 with JinnZ2), 2026-11-30. Every direction is a PROPOSED reading by the model, not an audit. Nothing here is FILLED. Window 2026-08-30..2026-11-30.

# Manual 3-month pass: evidence and pull (17 gaps with source-written fill conditions)

```
evidence.jsonl   12 entries (7 in window, 3 out of window as anchors/context, 2 window unknown)
searched.json    what was searched per gap, what wasn't read, gaps with nothing found in window
pull             python3 pull.py   (lanes AUDITED / PROPOSED never pooled; depths kept apart)
```

Note 2026-12-28 (OBSERVED): the count line above read "9 in window, 2 out of window ..., 1 date unknown". Recounted from the `in_window` field of evidence.jsonl: 7 true, 3 false, 2 null. The entries and the pull table are unchanged.

How this differs from the weekly loop: web search + page reads (some full text) over 3 months, one query per gap per language, English mostly. The loop's runs are lexical matches over 2 weeks across keyless APIs in up to 12 languages. Audit both through search/audit.jsonl.

## Pull (PROPOSED lane, at the time of writing)

```
 GR-0001
   AUDITED  none
   PROPOSED lean VOID (no directional evidence in window)
            listed  E-012: not counted: in_window False
 GR-0005
   AUDITED  none
   PROPOSED lean 0.6  (toward 0.5, against 0.0; depths FULL_TEXT)
            FULL_TEXT      {'TOWARD_FILL_PARTIAL': 1}
 GR-0007
   AUDITED  none
   PROPOSED lean 0.6  (toward 0.5, against 0.0; depths ABSTRACT, SNIPPET)
            ABSTRACT       {'TOWARD_FILL_PARTIAL': 1}
            SNIPPET        {'UNASSESSED': 1}
 SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
   AUDITED  none
   PROPOSED lean 0.6  (toward 0.5, against 0.0; depths PRESS_RELEASE)
            PRESS_RELEASE  {'TOWARD_FILL_PARTIAL': 1}
 SCR-02-HAZARD-CLASS-CURRENCY
   AUDITED  none
   PROPOSED lean VOID (no directional evidence in window)
            listed  E-007: not counted: in_window False
 SCR-03-IMPOUNDMENT-STORAGE-LOSS
   AUDITED  none
   PROPOSED lean 0.6  (toward 0.5, against 0.0; depths PRESS_RELEASE)
            PRESS_RELEASE  {'TOWARD_FILL_PARTIAL': 1}
 THW-01
   AUDITED  none
   PROPOSED lean VOID (no directional evidence in window)
            PRESS_RELEASE  {'BOUNDS': 1}
            listed  E-002: not counted: in_window None
            listed  E-003: not counted: in_window None
 THW-02
   AUDITED  none
   PROPOSED lean 0.33  (toward 0.0, against 1.0; depths ABSTRACT)
            ABSTRACT       {'CONFIRMS_OPEN': 1}
 THW-03
   AUDITED  none
   PROPOSED lean VOID (no directional evidence in window)
            listed  E-005: not counted: in_window False
```

Reading the numbers: a lean of 0.6 means one PARTIAL toward-fill reading against a flat prior. That is thin, and the depth beside it shows how thin. VOID means nothing directional fell inside the window.

## Still open after this pass

```
nothing found in window   THW-03 · THW-04 · SUB-01 · SUB-02 · SUB-05 · GR-0001 · GR-0002 · GR-0003 · GR-0004 · GR-0006
not read                  see searched.json not_read (fetch failures / rate limits)
```
