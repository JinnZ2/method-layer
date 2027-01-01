# REVIEW ORDER 2 -- PR #50 corrected target, frozen at 4d62424

Assembled 2026-11-30 from `SECOND_REVIEW_PREP_CHATGPT.md` (landed verbatim beside
this file, sha256 a75c0476...5123). That document is a ChatGPT review of the
implementer's corrective-pass report. IR-01..IR-07 below are its proposed
obligations, carried without adding new ones. CC0.

One correction to the prep document: it names the repository as
`JinnZ2/Simulators`. PR #50 is in **`JinnZ2/method-layer`**. Simulators is a
dependency: the instruments are imported from it and pinned at `b40dfde`.

STATUS: DRAFT -- HOLD MERGE.

## Targets (pinned by commit; nothing later on the branch is in scope)

```
corrected target   method-layer 4d62424   (review target)
original baseline  method-layer 9bdf54c   (first review froze this one)
dependency         Simulators   b40dfdee8ee70310c62b712d8c2dc5c172c3f30e
```

Commits after 4d62424 on `claude/instrument-dispatch` add only files under
`review/`, such as this order. The review target is the code at 4d62424.

Fetch, if you can execute:

    git clone https://github.com/JinnZ2/method-layer && git -C method-layer checkout 4d62424
    git clone https://github.com/JinnZ2/Simulators && git -C Simulators checkout b40dfdee
    export SIMULATORS_PATH=$PWD/Simulators
    cd method-layer/experimental/instrument-dispatch
    python3 baseline_check.py          # IR-01
    python3 selftest.py

A full clone is needed: `baseline_check.py` reads 9bdf54c from git history. A
shallow clone reports BASELINE_NOT_REACHABLE. That result is a failure to
reproduce, not a pass.

## Sequencing (prep doc section 2)

Routing of decompose, loop-weight and tax_step is out of scope. It will be a
separate expansion with its own baseline and review. The prep document says
that freezing before expanding needs originator approval. The implementer has
added no routing since 4d62424.

## Obligations (prep doc section 3, verbatim intent)

- **IR-01 Baseline reproduction.** Run `baseline_check.py` against 9bdf54c and 4d62424. Confirm the fixture inputs are byte-identical: they are defined inside `corrective_cases.py`, and the same file is run on both sides. Report skipped cases separately; a skip does not establish a correction.
- **IR-02 Observability semantics.** Check whether the records keep these five conditions distinguishable: cannot observe; not applicable; not executed; execution failed; observed evidence supporting absence. Check EXCLUDED, the `NOT_EXECUTED:*` statuses, `EXECUTION_FAILED`, `ROUTING_FAILED`, ESTABLISHED_ABSENT and `OBSERVABILITY_GUARD`.
- **IR-03 Shared-origin correspondence.** RI-01 now groups sources by identical node name. Build synthetic cases for: same name, different origin; different names, same origin; missing declarations; explicitly established shared origin. Do not infer dependence or independence from naming alone.
- **IR-04 Temporal revalidation.** Check how observations are treated when they fall before the last verification, within the verification interval, and after the assessment time (`as_of`). Separate historical evidence that still applies from evidence that requires revalidation. Keep temporal uncertainty visible.
- **IR-05 Adapter fidelity.** For each adapter, separate the instrument's original output, the adapter's representation, the dispatcher's envelope, and the final assessment. Record what each boundary drops or adds. Adapter-built content must not be called native output.
- **IR-06 Routing completeness.** Separate correct activations, incorrect activations, missed activations demonstrated by an independent reference, and activation completeness not assessed. Successful execution of every activated instrument does not show that routing was complete.
- **IR-07 Evidence basis.** Check that NOT_DECLARED stays distinct from UNMEASURED, and that every grade an adapter assigns corresponds to evidence that is actually present.

Phase discipline from review 1 still holds. Write your own findings first, then
hash them, and only then read `README.md` section 8a and the implementer's
`corrective_cases.py` rationale strings. Keep agreements and differences apart.

## Required disclosures (prep doc section 4)

Disclose each of these as its own item:
- model family and builder
- session separation
- prior exposure to repository material
- prior exposure to the implementer's findings
- fixture selection independence
- evidence access
- execution environment
- any inability to reproduce the baseline

Known before starting: ChatGPT has received summaries of review 1 and of the
corrective pass, so it cannot claim prior-exposure independence. Architectural
difference and independent execution are still available to it. A reviewer
that cannot execute code should report each IR as read from source, not
reproduced. Reading the code is not running it.

## Output (prep doc section 5)

Report each finding in exactly one of these classes:
- confirmed correction
- remaining implementation defect
- methodological contract question
- unmeasured instrument coverage
- proposed functionality expansion

Agreement between reviewers is an investigative signal, not proof.

## Isolation

PR #50 is separate from BAEA PR #3. Neither is merged on the strength of the
other. Additional experiments use isolated synthetic fixtures. Do not modify
either repository, and do not merge.

Note 2026-12-01 (Perplexity RESILIENCE-01; the text above is unchanged): two statements above were true when written at 4d62424 and are stale for later targets. (1) "Commits after 4d62424 ... add only files under review/": between 4d62424 and 5fca36d, 22 files outside review/ changed (baseline_check.py, trace_baseline.py, selftest_trace.py, corrective_cases.py, contracts/, anchors/9bdf54c/ with MANIFEST.json and 10 .anchor files, samples/, TRAIL.md, tests/test_instrument_dispatch.py); list with `git diff --name-only 4d62424 5fca36d -- . ':!experimental/instrument-dispatch/review'`. (2) "A shallow clone reports BASELINE_NOT_REACHABLE": at 5fca36d and later the tracer fetches 9bdf54c or falls back to the anchors/ copies, and in the reviewer's runs a shallow clone reached 9/9 by GIT_FETCH. The short-id checkout commands above work in a full clone only; in a shallow clone use the full id (see experimental/instrument-dispatch/AI_ENTRY.md). This order still governs only its own target, 4d62424.
