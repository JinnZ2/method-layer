Status: PROPOSED, reviewer record. Perplexity (orchestrating model Claude Opus 5.5), 2026-12-01, under the user's "PR50 — Anchor, Provenance and Investigation Resilience Work Order" (a ChatGPT formalization; ChatGPT did not inspect Grok's investigation, section 15 of the order). HOLD MERGE. CC0.

What this record does not establish: that PR #50 is correct, that any reviewer's findings hold, why Grok's clone failed, or anything about substrates other than the tested software conditions (order section 12). Every new contract, tool and file here is PROPOSED.

# RESILIENCE-01: anchor, provenance and investigation resilience for PR #50

Raw outputs are in raw/ beside this file, hashed in SHA256SUMS. Observations are marked OBSERVED, interpretations INTERPRETATION.

## 0. Revisions

```
PR #50 head when this work began  79e775c7d171fa5bf74a34ca64b1299109537074
method-layer main                 6dfb1063c6d66349564739369eacef8db702ca79
baseline (anchors/)               9bdf54c6bdf63141eb0d1882ddd0742242f4e6af
round-2 target                    4d62424d0f8b81ecb02b55be6587334afcdcd784
round at 5fca36d                  5fca36de2c183586cbf20fd22c1accb243f15cfe
Simulators pin                    b40dfdee8ee70310c62b712d8c2dc5c172c3f30e
this record's commit (target A)   named in review/handoff-grok-02/HANDOFF.md and the PR comment
                                  (a file cannot carry the id of the commit that adds it)
```

Revision each reviewer worked against, as recorded in its own package (OBSERVED from package hashes and declarations):

```
Kimi, Manus, Perplexity Phase 1   4d62424  (hashes in their packages match 4d62424 files)
Gemini                            5fca36d declared; declared no repository access, ran nothing
Grok                              5fca36d declared; partial raw-file access, no execution
ChatGPT anchor answer             no revision named (reviewer-chatgpt/anchor-reconstruction)
```

There is no in-repo review order for 5fca36d. NEXT_ROUND.md (added at 5fca36d) is a record of independence gaps, not an order. The order text Grok received is not in the repository: MISSING.

## 1. Grok access-failure investigation

### 1.1 What Grok declared (OBSERVED, review/reviewer-grok/5fca36d/OUTPUT_VERBATIM.txt, DECL-4)

```
web_search / open_page for repo discovery; raw.githubusercontent.com at ref=5fca36d and branch
bash: "clone attempts (failed/partial), API list, curl downloads of WORK_ORDER.md + code files only
      ... (no review/ or contracts/ contents fetched for Phase 1), python3 -c hash, head/read_file"
screenshot log ends: "No runtime execution of selftest.py / ba..."
```

The pasted text ends at the heading "Raw logs of probes run" (PROVENANCE.md of that package). The file list Grok downloaded is the 16 names visible in its loop, reconstructed in raw/repro_grok_access.py as GROK16:

```
WORK_ORDER.md README.md dispatcher.py envelope.py revalidation.py registry.py locate.py
correspondence.py find.py fixtures.py baseline_check.py selftest.py selftest_trace.py
trace_baseline.py corrective_cases.py activation_index.json
```

### 1.2 Where the path terminated

INTERPRETATION, from the declaration plus the reproduction below. Grok's path went: discovery reached; clone not completed; listing reached; 16 files acquired; static reading; stop. It never reached git history, the anchor archive, the cross-folder dependency, the contract register or Simulators. It terminated at static reading of an acquired set that could not run the review's own checks, even had execution been attempted.

### 1.3 Factor by factor (order section 3)

Manifest discoverability. OBSERVED: the recursive tree at 5fca36d is not truncated: 1379 entries, 205 under the folder, 16 under anchors/, 3 under contracts/ (G3). At 5fca36d, README.md and WORK_ORDER.md (both fetched by Grok) do not mention anchors/ or MANIFEST.json; TRAIL.md does, and Grok did not fetch it. Classification: anchors/ was discoverable in the listing but undiscovered as required. No document Grok read pointed to it.

Pointers. OBSERVED: nothing in README.md at 5fca36d names premise-traceability/register_map.py as a path to acquire. It names register_map as a concept and says instruments are pinned at method-layer main 6dfb106. selftest.py imports it from outside the folder.

Repository and branch identification. OBSERVED: Grok named the right repository, branch and commit. Raw URLs work with the short id, the full id and the branch name (G1); the contents API works with the short id (G2). This factor did not stop Grok.

Revision-specific paths. OBSERVED: in a shallow clone, `git checkout 5fca36d` gives rc 1 (pathspec did not match) and `git fetch --depth 1 origin 5fca36d` gives rc 128 ("couldn't find remote ref") (G5b, G5c). Fetching the full id works (G5d, G5e). The baseline commit 9bdf54c is absent from a shallow clone (G5f). REVIEW_ORDER_2.md, the only in-repo order, gives short-id checkout commands. Classification: a candidate cause for "clone attempts (failed/partial)". It is consistent with the declaration and not established as Grok's actual failure: UNVERIFIABLE without Grok's logs.

Relative and absolute paths. OBSERVED: Grok saved files flat into /home/workdir/artifacts/id. Flat and repo-relative layouts of the same 16 files behave the same (G6 flat, G7 repo-relative): selftest.py crashes, baseline_check.py rc 3. Layout was not the deciding factor; the missing files were.

Dependencies. OBSERVED: with the 16 files, `python3 selftest.py` crashes with KeyError 'ri07.register_join' (routing-isolation section, about line 101) because premise-traceability/register_map.py is absent (G6, G7). This is an implementation defect, recorded here and not repaired: an absent dependency should read NOT_PRESENT, not crash. Adding the anchors via raw URLs: baseline_check.py rc 0 with corrected 5, not executed 4 (G8). Adding Simulators at the pin: rc 0, corrected 7, not executed 2 (G10). A shallow clone fetched by full id, plus Simulators: rc 0, 9/9 corrected (G11).

History requirements. OBSERVED: per-file raw acquisition carries no git history. The 9bdf54c baseline was then reachable only through the anchors/ copies, which Grok did not acquire. Classification of 9bdf54c for Grok: inaccessible by the route Grok used; present in the repository.

Platform restrictions. OBSERVED: the unauthenticated GitHub API limit is 60 requests per hour (G4). The Simulators shallow fetch is about 100 MB and took 3 seconds here (G9). Whether Grok's sandbox limited git network access, disk or time is unknown: UNVERIFIABLE.

Execution capability. OBSERVED from DECL-4: Grok ran bash, curl and python3 -c. Execution capability existed. Grok did not run selftest.py or baseline_check.py. INTERPRETATION: on its acquired set, running them would have produced a crash and BASELINE_UNRESOLVED (G6), not a reproduction.

Instructions requiring unavailable tools. Grok's order text is MISSING, so this cannot be checked against what Grok was told. The only in-repo order (REVIEW_ORDER_2.md, for 4d62424) requires a full clone and says a shallow clone gives BASELINE_NOT_REACHABLE. That sentence is stale at 5fca36d (dated note added there).

### 1.4 Artifact classes for Grok's round

```
MISSING        Grok's order text; Grok's raw probe logs (text ends at the log heading)
INACCESSIBLE   9bdf54c history by the raw-file route; 5fca36d by short id in a shallow clone
UNDISCOVERED   anchors/9bdf54c/ as a requirement; premise-traceability/register_map.py
WITHHELD       contracts/ and review/: Grok excluded them from Phase 1 by its own reading of the
               phase rule (DECL-4)
NOT ACQUIRED   Simulators at the pin (Grok marked its finder.json items UNVERIFIED)
UNVERIFIABLE   the cause of the clone failure; Grok's platform limits
```

### 1.5 Not attributed to the model

The evidence supports four repository and navigation conditions that would stop any reviewer on the same route: no stated minimum acquisition set, a dependency outside the folder, short ids that cannot be fetched shallowly, and no pointer to the anchor archive in the documents read. Two choices recorded in Grok's own declaration also shaped the path: the file filter "code files only", and not running the checks. This record does not rank these causes. It does not claim Grok would have succeeded under other conditions.

### 1.6 Reproduction conditions

The reproduction ran from this sandbox on 2026-12-01, with network, authenticated git available but unauthenticated HTTP for G1 to G4, and Python 3.14.8. It is not Grok's environment. Script: raw/repro_grok_access.py. Log: raw/raw_repro_grok_access.log.

## 2. Evidence-navigation corrections

Repository convention investigated first (order section 4). experimental/gap-organization/AI_ENTRY.md opens with a status line and "Read this file first. It is self-contained." The same pattern is followed here, with no other new convention.

Added (PROPOSED):

```
experimental/instrument-dispatch/AI_ENTRY.md     human-readable entry point
experimental/instrument-dispatch/ai_entry.json   machine-readable twin, repo-relative paths
experimental/anchor-provenance/check_entry.py    checks only that listed paths exist and
                                                 listed checksums match
```

The entry point gives: where the review instructions are (the per-round handoff); full 40-character ids for every revision, with the reason; the Simulators pin and how it is found (SIMULATORS_PATH or a sibling TOOL_FINDER/); evidence directories; the manifest location and its sha256; expected checksums for every code file at draft time; the two meanings of "anchor"; required tools (python3 >= 3.8, git) and optional ones; five acquisition routes (full clone, shallow plus full-id fetch, raw per file, tree listing with the 60/hour limit, source-only); known acquisition limitations; phase-1 do-not-read paths without their content; and stop and continue conditions. It opens and closes with "navigation, not proof".

It names reviewer folders only as paths and summarizes no reviewer findings. Known code defects found in this work (section 6) are kept out of it, so a fresh reviewer is not primed.

Navigation test (OBSERVED, raw/raw_entry_navigation.log): Grok's 16 files plus ai_entry.json give 24 navigation problems, including the anchors, register_map.py and contracts. They exit 1 with "this is not an evidence verdict". The full working tree gives 0 problems, exit 0.

Dated note added at the end of review/REVIEW_ORDER_2.md. The note covers its two stale statements: 22 files outside review/ changed between 4d62424 and 5fca36d, and a shallow clone now reaches 9/9 by GIT_FETCH. The original text is unchanged.

## 3. Historical provenance assessment

### 3.1 Preservation

PRESERVATION_79e775c.sha256 lists sha256 for all 178 files under review/, anchors/ and contracts/ at 79e775c (164 under review/). After this commit, each listed file is re-hashed. The only difference allowed is REVIEW_ORDER_2.md, which gains the appended note; its pre-note bytes are checked as a prefix. Result: see section 9.

No original review record was edited. Grok's incomplete package and Gemini's declared limitations stand as landed. Corrections to my own tools are dated notes beside the original lines (provenance.py) and added fields with reasons (fixtures/ar_expected_corrections.json). The original expectations file is unchanged (sha256 72ce1bc9ff2bbb4f91dff998029518adef7d9c92ad837afc5ca3396bad21844a).

### 3.2 The three functions kept apart (order section 5)

experimental/anchor-provenance/provenance.py reports four separate fields:

```
navigation              FOUND_PRIMARY | FOUND_ALTERNATIVE | FOUND_BY_SEARCH | NOT_FOUND
local_agreement         copies vs the manifest in the same tree
historical_continuity   copies vs the bytes at an externally pinned commit
pin_source              where the pin came from (CALLER, or the manifest itself)
```

### 3.3 Findings on the real tree (OBSERVED, raw/raw_pr50_probes.log, run on copies of 79e775c)

T4 strengthened. With the genuine 9bdf54c bytes in local git, a matched tamper of one anchor copy and its manifest entry still gives baseline_check.py rc 0, 9/9, source ARCHIVE+GIT_LOCAL. Its log reads "GIT_LOCAL: experimental/instrument-dispatch/dispatcher.py hash mismatch, rejected". The in-tree manifest outranks genuine history. provenance.py with the pin held outside the tree reads CONTRADICTED and names dispatcher.py.

Navigation read as unrecoverable. With anchors/9bdf54c removed, baseline_check.py gives rc 3, "0/1 files verified ... BASELINE_UNRESOLVED: 1 file(s) not recoverable". This happens although the pinned commit is still in local git and all 10 files are recoverable from it. With the folder moved to anchors/moved/, the result is the same rc 3. That outcome is safe (it is not a pass), but a missing pointer is reported as missing evidence. provenance.py reads NOT_FOUND / NOT_ASSESSED_NO_MANIFEST (removed) and FOUND_BY_SEARCH / ESTABLISHED (moved).

Untouched tree: baseline_check.py rc 0, GIT_LOCAL 10/10, 9/9; provenance.py ESTABLISHED.

Exit code. The baseline_check.py docstring says exit 0 means every case CORRECTED. The code computes bad = n - corrected - not_executed and returns 0 when cases were skipped (G8: rc 0 with 4 not executed). Contract C-02 (exit status when cases are not executed) is OPEN. This is classified as a docstring/code mismatch under an open contract, not as a settled defect.

### 3.4 Defect in my own tool, found and corrected the same day

The first provenance.py turned a missing manifest into an integrity verdict. Every copy read COPY_MISSING, so historical_continuity read CONTRADICTED (AR-01 primary, and the PR50 AR-01 probe). When only the manifest was renamed, it silently fell back to the commit tree and read ESTABLISHED (AR-11b). The before-fix outputs are kept in raw/raw_resilience_before_fix.log and raw/raw_pr50_probes_before_fix.log.

Now, with no manifest, the result is NOT_ASSESSED_NO_MANIFEST plus pinned_commit_available, unless the caller passes fallback_tree=True. A missing copy gives INCOMPLETE, never CONTRADICTED by itself. The dated note sits in provenance.py.

## 4. Candidate anchor register (order section 6)

Machine-readable: experimental/anchor-provenance/anchor_register.json. CA-0x is work-order ANCHOR-0x, renamed so it does not collide with my earlier ANCHOR-01 check document. Each was derived by finite model checking in anchors.py, written without reading the implementation. Each has known-answer fixtures, a must-accept control and an invalidation probe. Result (raw/raw_anchors.log): 6 of 6 DERIVED_IN_OWN_VOCABULARY, 0 not derived, rc 0. That shows the derivation holds inside its declared domain. It does not show the PR #50 implementation honours it.

CA-01 measurement correspondence. Relationship: absence is not established by a measurement that was not performed, unless separately established evidence supports it. Reconstructs: NOT_EXECUTED may not be read as absent or as passed. Cannot: whether the target is present. Invalidated if "not performed" is declared to imply absence (closed-world axiom). Detection limit: a performed run with an undeclared detection limit is outside it (CA-01-EXCEPTION, UNRESOLVED).

CA-02 identity. Relationship: equal labels do not establish equal origin. Reconstructs: a matching path or short id does not identify the same bytes. Cannot: which origin a label refers to. Invalidated if labels are injective over origins. Its assumption that labels can be reused is declared, not measured on any PR50 registry.

CA-03 temporal. Relationship: a verification cannot have occurred after the assessment at which it is claimed already done. Holds only on one timebase. Invalidated by an unknown clock offset of plus or minus 1: v=2, a=1 becomes admissible. Footing UNRESOLVED (ASM-CLOCK-COMPARABLE).

CA-04 result preservation. Relationship: a downstream execution failure does not establish that an upstream measurement never occurred. Cannot tell never-measured from measured-and-lost without a retrieved upstream record. Invalidated only if downstream could run, and so fail, only after a recorded upstream measurement, and records could not be lost.

CA-05 corrective correspondence. Relationship: disappearance of an erroneous output does not establish production of the expected output. NOT_EXECUTED is a third value. Invalidated if the output space is exactly {bad, expected}.

CA-06 evidence correspondence. Relationship: a declaration that evidence exists establishes neither its existence, its applicability nor its sufficiency. Only retrieved and hash-verified material reaches "exists". Sufficiency waits on contract C-12 (OPEN): CA-06-SUFFICIENCY UNRESOLVED.

Contract dependencies preserved: C-01 SETTLED; C-02 to C-16 OPEN (contracts/check_register.py: 16 entries, OPEN 15, SETTLED 1).

## 5. Anchor dependency map (order section 7)

experimental/anchor-provenance/dependency_map.json, traced backward by deps.py (raw/raw_deps.log). The edges are this reviewer's reading, each a claim to check.

```
GROUNDED            CA-01, CA-02, CA-04, CA-05, CA-06 (in their own vocabulary)
UNRESOLVED          CA-03 (ASM-CLOCK-COMPARABLE); CA-01-EXCEPTION (ASM-DETECTION-LIMIT-DECLARED,
                    reached through CA-06); CA-06-SUFFICIENCY (C-12)
applied to PR50     CA-01, CA-04, CA-05, CA-06: DEPENDS_ON_SUBJECT (they rest on the subject's own
                    grade vocabulary or case structure, plus open contracts)
                    CA-02 UNRESOLVED (C-05); CA-03 UNRESOLVED (clock, C-08)
open contracts met  C-02, C-03, C-04, C-05, C-08, C-12
cycles              none in the map; deps.py detects them (AR-06: CIRCULAR, control GROUNDED)
shared              PHY-CAUSAL-ORDER (CA-03, CA-04); C-03 (CA-01@PR50, CA-04@PR50);
                    CA-06 feeds CA-01-EXCEPTION; LOGIC-FMC under every anchor
```

Two paths reaching the same premise count as one independent path (AR-07: 2 support paths, 1 independent, shared Q-SHARED; control 2 and 2). INTERPRETATION: every anchor shares one logic (LOGIC-FMC) and one author. Their agreement with each other is therefore not independent confirmation.

## 6. Reconstruction and closure test results (order sections 8 to 10)

experimental/anchor-provenance/resilience_tests.py runs AR-01 to AR-12 on synthetic git worlds built in temporary directories. No network is used, and no existing repository is read or written. Expectations come from fixtures/ar_expected.json, written before the first run. Observed values are recorded separately, field by field (raw/raw_resilience_tests.log).

```
against corrected expectations   0 fields mismatched
against original expectations    2 fields mismatched; 4 corrections applied, 2 of them added fields
```

Corrections, each dated with a reason in fixtures/ar_expected_corrections.json:

```
AR-03, AR-12 determination UNIQUE -> UNDERDETERMINED: my arithmetic error; (1,1,1) and (0,2,0)
               both satisfy the anchors. Consequence: AR-09 is told apart from the AR-12
               control by unresolved_region [z], not by determination.
AR-01, AR-11b historical_continuity added = NOT_ASSESSED_NO_MANIFEST: the tool defect of 3.4
```

Per test (expected = observed after corrections):

```
AR-01  manifest removed: NOT_FOUND after 3 attempts; NOT_ASSESSED_NO_MANIFEST; explicit
       fallback ESTABLISHED; no false verification
AR-02  matched tamper: local AGREE, historical CONTRADICTED; control AR-02c ESTABLISHED
AR-03  no history: HISTORY_UNAVAILABLE; UNDERDETERMINED; closure NO_HISTORY
AR-04  anchors unavailable: UNCONSTRAINED
AR-05  no history and no anchors: UNCONSTRAINED, unresolved x, y, z
AR-06  circular support: CIRCULAR; control GROUNDED
AR-07  shared premise: 2 paths, 1 independent; control 2 and 2
AR-08  reconstruction vs record disagree: CLOSURE_DISCREPANCY, both history and admissible
       states preserved; control CLOSURE_CONSISTENT
AR-09  2 admissible states, unresolved [z]; control UNIQUE
AR-10  no execution: SOURCE_INSPECTED, NOT_REPRODUCED, NOT_ASSESSED
AR-11a relocated: FOUND_BY_SEARCH, AGREE, ESTABLISHED
AR-11b manifest renamed: NOT_FOUND, NOT_ASSESSED_NO_MANIFEST, explicit fallback ESTABLISHED
AR-12  intact control: FOUND_PRIMARY, AGREE, ESTABLISHED, UNDERDETERMINED, CLOSURE_CONSISTENT,
       RUNTIME_REPRODUCED
H-1    the comparator catches a deliberately wrong expectation
H-2    anchors.py rc 0
```

false_verification is false in every test. Each test reports its dimensions separately: anchors_established, closure_discrepancy, historical_continuity_retained, investigative_operations_executable, reconstruction_ambiguity, recovery effort. No single score is computed.

Harness sensitivity (raw/raw_mutation_check.log). Two deliberate breakages of provenance.py in memory: a history-blind tool (AR-02 reads HISTORY_UNAVAILABLE) and an always-match tool (AR-02 reads ESTABLISHED, a false verification). Both are detected by the AR-02 expectation (2/2). The unmutated tool reads CONTRADICTED.

Historical and reconstructed classifications are separate fields throughout (historical_continuity vs determination and closure).

## 7. Unresolved conditions

```
U-01  cause of Grok's clone failure: UNVERIFIABLE without its logs
U-02  Grok's order text: MISSING from the repository
U-03  selftest.py crashes (KeyError) when register_map.py is absent: implementation defect, not
      repaired here
U-04  in-tree manifest outranks genuine git history (T4, strengthened): not repaired here
U-05  baseline_check.py reports a missing manifest as "1 file(s) not recoverable" while the
      history is present: navigation conflated with recoverability; safe, not repaired
U-06  baseline_check.py exit 0 with cases not executed vs its docstring: under C-02 (OPEN)
U-07  CA-03 needs a declared common timebase; CA-01-EXCEPTION needs declared detection limits;
      CA-06-SUFFICIENCY needs C-12
U-08  CA-01, CA-04, CA-05, CA-06 applied to PR50 depend on the subject's own vocabulary
U-09  3 failures in tests/test_fitness_bin_self_test.py under Python 3.14.8 (argparse help
      formatting); they fail identically at 79e775c, so they predate this work and are unrelated
      to PR #50's folder. Not repaired.
U-10  the phase-1 restriction in the handoff is honour-based
```

## 8. Fresh Grok review handoff

The handoff is review/handoff-grok-02/HANDOFF.md, added in the commit after this one so it can name this commit's full id as the frozen target. It holds no previous conclusions and no other reviewer's findings. It lists the phase-1 do-not-read paths, states that the environment has changed since Grok's first round (entry point added, more files), so the round is not an identical-condition replication, forbids manufactured runtime evidence, and ends with an END marker.

## 9. Exact changed-file register

This commit (target A). Added:

```
experimental/anchor-provenance/anchor_register.json
experimental/anchor-provenance/anchors.py
experimental/anchor-provenance/check_entry.py
experimental/anchor-provenance/dependency_map.json
experimental/anchor-provenance/deps.py
experimental/anchor-provenance/fixtures/ar_expected.json
experimental/anchor-provenance/fixtures/ar_expected_corrections.json
experimental/anchor-provenance/mutation_check.py
experimental/anchor-provenance/pr50_probes.py
experimental/anchor-provenance/provenance.py
experimental/anchor-provenance/reconstruct.py
experimental/anchor-provenance/resilience_tests.py
experimental/instrument-dispatch/AI_ENTRY.md
experimental/instrument-dispatch/ai_entry.json
experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/RESILIENCE_01.md
experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/PRESERVATION_79e775c.sha256
experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/SHA256SUMS
experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01/raw/  (14 files: 2 scripts, 12 logs)
```

Modified, append only:

```
experimental/instrument-dispatch/review/REVIEW_ORDER_2.md   dated note at the end
```

Not modified: every PR #50 code file, anchors/, contracts/, samples/, tests/, every other review record, the Simulators repository, and every other repository. Preservation check (raw/preservation_check.py, log raw/raw_preservation_check.log, run on the working tree before commit): 178 of 178 unchanged or append-only, 0 problems. It is re-run after the commit and reported in the PR comment.

Next commit (B): review/handoff-grok-02/HANDOFF.md only.

## 10. Verification limitations and independence disclosures

```
- Same model family as the implementer (Claude Opus 5.5). Not a blind or differently built review.
- One author wrote the tools, the fixtures, the expectations and this report in one session.
  Expectations were written before the first run but not pre-registered with anyone else.
  Two of them were wrong (corrected, section 6) and the tool had a defect (section 3.4).
- The anchors are derived in a small finite vocabulary of my choosing. "Derived" means sound in
  that vocabulary, not true of PR #50.
- Synthetic worlds test the tools, not the subject. Section 3.3 is the only part run against
  the real tree, and it ran on copies.
- The Grok reproduction is from a different environment with network access; it gives
  candidate causes, not Grok's actual cause.
- Python 3.14.8 here; the repository targets >= 3.8. Not re-run on 3.8.
- The repo test suite: 3 failures, all pre-existing (U-09); selftest.py 92 checks, 0 failed,
  0 skipped with Simulators; contracts 16 entries; baseline_check 9/9 on the full tree.
- I had read every earlier review package before this work. Nothing here is blind to them.
```
