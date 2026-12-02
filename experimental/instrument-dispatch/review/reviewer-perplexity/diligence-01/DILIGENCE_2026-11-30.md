# PR #50 diligence after the review landed — 2026-11-30 (Perplexity Computer)

Read-only. Nothing was written to method-layer or Simulators. PR #50 head is now `bb0aa71` (review-only); target stays `4d62424`.

## 1. What changed since my review

8 commits, `4d62424..bb0aa71`, all under `experimental/instrument-dispatch/review/`. `git diff --stat 4d62424 bb0aa71 -- . ':(exclude)experimental/instrument-dispatch/review'` is empty, so no implementation file changed. Added:

- REVIEW_ORDER_2, the ChatGPT handoff and the second-review prep
- my package plus ChatGPT's INTAKE_01 about it
- the Manus and Kimi packages
- reconciliation-01 (Claude, implementer)
- reciprocal-investigation-01 (GPT, Kimi and Manus follow-ups)

## 2. My package as landed

- The zip sha256 `aeb51f50…a0ef` matches PACKAGE_STATUS.md.
- All 12 files in `reviewer-perplexity/package/` are byte-identical to my local copies (per-file sha256 compared).
- PACKAGE_STATUS's independence note is correct. I am Claude Opus 5.5 (Anthropic), the same model family and builder as the implementer. So this review does not supply a "differently built" dimension.

## 3. Claims others make about my review: checked

| Claim (who) | Check | Status |
|---|---|---|
| 8 confirmed corrections include all 9 original corrective cases (ChatGPT INTAKE_01) | F01 is the 9/9 baseline result; the other seven are property checks | holds |
| F02: "existing behavior is intentional in the implementation" (INTAKE_01) | `baseline_check.py:17` docstring "(shallow CI)"; `:92-93` prints BASELINE_NOT_REACHABLE and then `return 0` | holds. The exit 0 is deliberate; its conflict with the work order is the contract question |
| REC-03 = P:F16 and REC-04 = P:F17 (reconciliation-01) | matches my arms T03d and T03e | holds |
| "each reviewer found a different one, and none found all three" (reconciliation-01) | I found two (F16, F17); Kimi found one (REC-05); Manus found none of the three | wrong as stated. GPT, Kimi and Manus each flag this. It is not corrected in reconciliation-01 itself yet |
| P:F21 listed as a "reproducible defect claim" (reconciliation-01) | my Phase 1 class is methodological contract question | the reconciliation's wording departs from my class. GPT recommends restoring it; Manus agrees it is a contract question |
| F21 "Imprecise dates terminate execution" (INTAKE_01 heading) | my text says the ri05 envelope becomes EXECUTION_FAILED. Manus shows the CLI exits 0 and a sibling instrument still runs | ChatGPT's paraphrase overstates my finding. The instrument fails; execution as a whole does not stop |
| F06 summary (INTAKE_01) | merges my Phase 1 F06 with my Phase 2 correction N1 | acceptable. The Phase 1 file still carries the uncorrected F06 text, by design; N1 sits in PHASE2_COMPARE |

## 4. Independent rerun of reconciliation-01's probes

I ran `reproduce.py` from `bb0aa71` against a `git archive` export of `4d62424`, with SIMULATORS_PATH set to Simulators at `b40dfde`. It reproduced all 18 of 18 probes, with the same observations as the register.

Caveat: REC-01 and REC-02 read REPRODUCED here because the export has no `.git` at all. That condition differs from the shallow clone the findings describe, so for those two probes this rerun adds nothing beyond my own ir01 runs. The rerun shares the implementer's probe code, so it shows that the probes behave the same on a second machine. It is not an independent fixture set.

## 5. What my review missed (recorded, not excused)

Found by others, absent from my 37 findings:

- REC-05 (Kimi): a bare string is iterated character by character.
- REC-06 (Manus): a completed parent result is lost after the follow-up.
- REC-08 (Manus): `Relation.from_dict` does not exist, so `ri07_join` raises AttributeError.
- REC-10 and REC-11 (Manus): evidence older than last_verified counts as fresh, and an inverted calibration interval is accepted.
- REC-12 (Manus): a NaN observation gives APPLICABLE.
- REC-13 and REC-14 (Kimi): MEASURED_DISCARDED invalidates, and a duplicate registry id runs twice and is scored correct.
- M:IR-07-F2 (Manus): an invalid instant yields ESTABLISHED_ABSENT.
- Mechanism distinctions (Manus): REC-06 vs REC-07 as pre- and post-envelope loss, and REC-16 as two omissions, not one.

My count of 10 remaining defects was a lower bound on this target, as INTAKE_01 §7 says.

## 6. Open items visible in the record

- reconciliation-01 still carries the "one per reviewer" sentence and the F21 class wording. A dated correction beside them is pending; it is not my place to write it.
- Seventeen of my findings are still unprobed by reconciliation, mostly contract questions: F03, F06, F08, F09, F12, F13, F15, F21, F23, F26, F28, F29, F31, F33, F35, F36, and F22 (the expansion). F21 has since been reproduced by Kimi and Manus.
- Kimi's original 57 probe runs cannot be reconstructed; only sources were supplied.

## What this does not establish

- That any reproduced behaviour is a defect. Contract decisions are still open.
- That the findings are complete.
- Anything about when the Phase 1 hash was written. A hash shows the file was not edited later, not when it was made.
