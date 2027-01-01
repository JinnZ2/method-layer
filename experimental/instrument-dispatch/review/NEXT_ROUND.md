# Next review round -- how to tighten (2026-12-01)

Co-authored (Kavik with Claude Opus 5.5), from the voice assessment of the PR #50
review rounds. Record only; nothing here changes a result already landed.

## Split: what the constraint caused vs what can be fixed

```
item                                   cause                     next-round tightening
-------------------------------------  ------------------------  ------------------------------------------------
no fully blind reviewer                CONSTRAINT                declare per reviewer what it saw before Phase 1
  (every outside model has prior                                 (prior-exposure field), never claim BLIND
  exposure to the corpus)
no real-world event data to test       CONSTRAINT                carried; fixtures stay constructed and say so
  against
same-model reviewer                    FIXABLE (choice)          pick reviewers by DECLARED model and builder;
  (Perplexity ran Claude Opus 5.5,                               refuse a reviewer whose declared model matches
  the builder's model)                                           the implementer's; record the declaration
                                                                 before the order is sent
rationale leak into sub-sessions       FIXABLE (process breach)  order text: sub-sessions get the frozen code and
  (some Manus sub-sessions saw the                               the work order only; the package must list every
  code's rationale)                                              sub-session and what each was given
missing raw logs                       FIXABLE (packaging)       a package without raw logs/probes is INCOMPLETE,
  (Kimi's 57 probes and raw logs                                 not accepted; required file list in the order;
  not in its package)                                            intake checks it before landing
```

## Keep (what held)

- Phase 1 hashed before any reviewer reads earlier findings (information restriction).
- Cross-builder reviewers (GPT, Kimi, Manus).
- No reviewer majority as an acceptance basis (register gate refuses it).
- Reproduction step: every reviewer claim reproduced at the frozen commit before
  it enters the register (18 of 18 at 4d62424). Guard against multi-round false
  positives; do not drop it.

## Provenance

The comparison to published practice came from a voice-session web search
(2026 preprints, thin volume); the sources were not landed or read here.
CARRIED, not verified.
