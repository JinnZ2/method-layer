# ANCHOR-01: checking ChatGPT's "anchor reconstruction" proposal against the CHECK-02 T4 gap

Date: 2026-12-01. Reviewer: Perplexity Computer, orchestrator model Claude Opus 5.5. This is the same model family as the implementer, so the review is not blind (see NEXT_ROUND.md).
Branch head under test: `1b22e1f` (claude/instrument-dispatch). Anchor commit: `9bdf54c6bdf63141eb0d1882ddd0742242f4e6af`. Simulators: `97b1c1e`.
Source checked: `../../reviewer-chatgpt/anchor-reconstruction/` (PROPOSED, AI-generated, provenance partly unknown).
Status of this document: test results plus a PROPOSED fix. Nothing was implemented in the instrument. HOLD MERGE stands.

## The gap it is aimed at

CHECK-02 T4 showed that `baseline_check.py` trusts `anchors/9bdf54c/MANIFEST.json`, and that manifest lives inside the tree it vouches for. If someone edits an anchored file and its manifest entry together, the check still exits 0 with 9/9 CORRECTED.

ChatGPT's "external provenance anchor" ("a previously preserved reference outside the modification boundary") targets exactly this. Its "operational anchor" ("a minimal, reproducible experiment with a known expected outcome") describes what the nine corrective cases already are.

## What was run

`probes_anchor01.py` works in throwaway shallow clones in /tmp. It writes nothing to the repository. The raw output is in `raw_probes_anchor01.log`.

- E1a: computed the git blob SHA-1 of each of the 10 anchored files and compared it with the tree GitHub serves for commit 9bdf54c. Result: 10/10 match. The anchor bytes as they stand on the branch match the historical commit.
- T4 repeat: added a behaviour-neutral comment to dispatcher.py.anchor and updated the manifest to match. Result: rc 0, "10/10 files verified against anchor manifest", 9/9 CORRECTED. The CHECK-02 T4 result reproduces.
- E1b: ran the E1 comparison on that same tampered clone. Result: 9/10 match, with dispatcher.py flagged. DETECTED.
- E2: made a behaviour-changing tamper with the manifest updated. In envelope.py.anchor the default `evidence_basis=UNMEASURED`, which is the P1-15 defect, was changed to `"MEASURED_ABSENT"`. Result: rc 1. P1-15 reads NOT_DEMONSTRATED (baseline ORIGINAL_DEFECT_NOT_REPRODUCED), and the total is 8/9. DETECTED by the existing cases, with no external reference needed. E1 also flags envelope.py on this clone.

## The five anchor types, mapped to this gap

- Mathematical anchor: content addressing. A git blob ID is a fixed function of the bytes, and a commit ID fixes its tree. This is what makes E1 work. It rests on SHA-1 collision resistance for git objects, which is stated here, not tested.
- Physical anchor: no physical quantity bears on this software artifact. NOT APPLICABLE, not tested. I have not built one to fill the slot.
- Operational anchor: already present (the 9 corrective cases). E2 shows it catches a tamper that removes a defect.
  - Limit: it cannot tell the historical baseline apart from a substitute that shows the same tested behaviour. A substitute built to show a defect the real baseline never had would also read CORRECTED. Those cases test a property, not provenance. ChatGPT says the same thing in its own words: "reconstruction does not recover historical provenance."
- External provenance anchor: E1 works. The limits are these:
  - It is outside the branch's modification boundary, not outside the owner's account. It holds because of content addressing, not because GitHub is independent.
  - It still needs the anchor commit ID pinned somewhere outside the tree. Checked 2026-12-01: 9bdf54c does not appear in the PR #50 body or comments. Outside the tree it appears only in the frozen review zip (pr50-second-review-2026-12-01.zip, 16 occurrences), which is not on GitHub. In practice the external pin is weaker than it looks, and the comment posting this package adds one.
  - It needs network access, or the anchor commit present in the local clone (which the tracer already fetches; CHECK-02 T1b).
- Relational anchor: E1 and E2 test separate things, bytes against history and behaviour against declared defects. Each catches a tamper the in-tree manifest misses. Only those two were combined here. Other independent copies (the Phase 1 zip hashes, the reviewer-package hashes) were not cross-checked in this pass.

The fallback rule ("preserve the last verified point, mark the intervening gap") is consistent with the register's existing practice of logging gaps as OPEN and with card 18 (missing-wand). This check did not test it as a separate mechanism.

## Classification (the five classes from the work order)

- T4 stays a remaining implementation defect. E1 shows a working fix exists. It is not in the instrument.
- Whether ARCHIVE mode must be checked against an outside reference, or may rest on the in-tree manifest, is a methodological contract question. That is for the owner to settle through acceptance criteria, not for this review.
- "Anchor reconstruction under incomplete provenance" as a general method is a proposed functionality expansion. It overlaps the PROPOSED TOOL_FINDER gaps "pathfinder" (provisional anchor by triangulation ~ relational) and "backtrace". It is not validated, and one probe on one gap does not validate it.

## PROPOSED fix A-1 (not implemented)

1. Add a git blob SHA-1 for each file to the manifest, next to the sha256.
2. In ARCHIVE mode, when the anchor commit is reachable (local objects or network), check each anchored file with `git rev-parse <anchor>:<path>` or the hosting API. Report `anchor source: EXTERNAL_VERIFIED`, `IN_TREE_ONLY`, or `EXTERNAL_MISMATCH`.
3. EXTERNAL_MISMATCH refuses to run, like the existing manifest mismatch. IN_TREE_ONLY runs but prints that the result rests on an in-tree trust root, so the gap is disclosed and not substituted away.
4. Pin the anchor commit ID in one place outside the tree that the owner names, and record that location in TRAIL.md.

Acceptance tests for A-1:
- the T4 tamper gives EXTERNAL_MISMATCH and a non-zero exit;
- the untouched branch gives EXTERNAL_VERIFIED with 9/9;
- with no network and no local anchor objects, the run gives IN_TREE_ONLY and says so on the output.

## What this does not establish

- That the method works in general. Only two of the five anchor types were exercised, on one gap.
- That E2 catches every behaviour-changing tamper. One case was probed.
- That the historical baseline is what the review originally claimed it to be. E1 shows the bytes match commit 9bdf54c, not that 9bdf54c is the right baseline (that is C-01, settled separately).
- Anything about ChatGPT's reasoning beyond the captured text. The prompt and the opening of the answer are missing.
