# REVIEW ORDER -- method-layer PR #50 (instrument-dispatch), frozen at 9bdf54c

Drafted 2026-11-30 from the operator's request (protocol proposed in a ChatGPT
session, relayed by screenshot). CC0.

## What you review
- method-layer at commit 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af, checked out at
  REVIEW_ROOT/method-layer-9bdf54c (read-only worktree; do not commit, do not push).
- Simulators at b40dfdee8ee70310c62b712d8c2dc5c172c3f30e, checked out at
  REVIEW_ROOT/Simulators-b40dfde. Set SIMULATORS_PATH to this path when running
  anything; the module looks for a sibling named simulators/Simulators otherwise.
- The governing spec: method-layer-9bdf54c/experimental/instrument-dispatch/WORK_ORDER.md.

## Phase 1 -- blind to the implementer's findings
Before reading README.md, samples/, DISPATCH_PROCEDURE.md, the docstring claims of
correspondence.py, or the PR description, read only WORK_ORDER.md and the code.
Design and run YOUR OWN synthetic tests (write them under REVIEW_ROOT/tests/, not
in the worktree) for these five gaps:
1. RI-01: is a shared origin between sources derived from records anywhere, or only declared?
2. RI-07: does anything refuse a PROPOSED-status item being used as a premise?
3. Does anything handle a quantity split across a reclassified boundary (candidate: Simulators labor-instrument/decompose)?
4. Does anything detect distinct concepts consolidated under one term (candidate: Simulators category-weld)?
5. Are the instruments the dispatcher routes to present in Simulators/TOOL_FINDER/finder.json?
Also test, against the work order's own requirements, anything else you judge load-bearing
(absence states kept distinct, native output carried unaltered, failure isolation,
recursion guard, revalidation rules).
For each test: a known-positive and a known-negative arm; record execution success
apart from detection success. A test that cannot fail is not a test -- show each one can.

Write REVIEW_ROOT/REVIEW_PHASE1.md BEFORE opening the implementer's report. For every
finding: file path, sha256 of the file at the frozen commit, the command run, the
observed output, and a dated note. Then compute its sha256 and record it at the top of
REVIEW_PHASE2.md, so the order of the two phases is checkable.

## Phase 2 -- compare
Now read README.md (sections 1 and 8), the samples, and the selftest. Write
REVIEW_ROOT/REVIEW_PHASE2.md: agreements, differences, and anything the implementer
claimed that your tests do not support or that you did not test. Do not revise Phase 1.

## Independence statement (required, in Phase 2)
State plainly what independence this setup does and does not give: you are a fresh
session with no access to the implementing conversation, but the same model family
and builder; you read a work order the implementer also read; the implementer chose
the frozen commit and wrote this order's gap list. Agreement between you is weaker
evidence than agreement with a differently built reviewer.

## Limits
Stdlib only. Do not modify either worktree or any repository. No network. Do not merge.
Return a short summary: counts of findings by agree/differ/untested, and the paths of
the two files.
