Status: review handoff, prepared by Perplexity 2026-12-01 under the user's PR50 resilience work order (section 11). For a fresh Grok session. HOLD MERGE. CC0.

# HANDOFF GROK-02: PR #50 instrument-dispatch, frozen target 1c85f60

This document gives locations, conditions and deliverables only. It contains no conclusion from any earlier round or reviewer, including your own earlier round.

## 1. Frozen target

```
repository   https://github.com/JinnZ2/method-layer
branch       claude/instrument-dispatch   (pull request #50; do not merge, do not open PRs)
target       1c85f6078c4d5582a3073704d545cf8e1c58c1c6
             review this commit only; later commits on the branch are out of scope
             (the commit adding this handoff is one of them)
folder       experimental/instrument-dispatch/
dependency   https://github.com/JinnZ2/Simulators at b40dfdee8ee70310c62b712d8c2dc5c172c3f30e
```

Always use the full 40-character ids above. A short id cannot be fetched into a shallow clone.

## 2. Entry points

```
experimental/instrument-dispatch/AI_ENTRY.md     read first
experimental/instrument-dispatch/ai_entry.json   same content, machine-readable:
                                                 minimum_acquisition_set, manifests,
                                                 expected_checksums_at_draft, phases,
                                                 stop_and_continue
experimental/instrument-dispatch/WORK_ORDER.md   what the code was built to do
experimental/instrument-dispatch/README.md       what the author claims it does
```

The entry point is navigation, not proof. If it is wrong or incomplete, that is a finding.

## 3. Manifest and anchor locations

```
experimental/instrument-dispatch/anchors/9bdf54c/MANIFEST.json
experimental/instrument-dispatch/anchors/9bdf54c/files/   10 .anchor copies
baseline commit  9bdf54c6bdf63141eb0d1882ddd0742242f4e6af
contract register experimental/instrument-dispatch/contracts/register.json
```

## 4. Acquisition (any route; record which one you used and every error verbatim)

```
A  git clone https://github.com/JinnZ2/method-layer && cd method-layer
   git checkout 1c85f6078c4d5582a3073704d545cf8e1c58c1c6
B  git clone --depth 1 -b claude/instrument-dispatch https://github.com/JinnZ2/method-layer
   cd method-layer
   git fetch --depth 1 origin 1c85f6078c4d5582a3073704d545cf8e1c58c1c6 && git checkout FETCH_HEAD
   git fetch --depth 1 origin 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af    (history checks)
C  https://raw.githubusercontent.com/JinnZ2/method-layer/1c85f6078c4d5582a3073704d545cf8e1c58c1c6/<path>
   for every path in ai_entry.json minimum_acquisition_set, kept at repo-relative paths
D  tree listing: https://api.github.com/repos/JinnZ2/method-layer/git/trees/1c85f6078c4d5582a3073704d545cf8e1c58c1c6?recursive=1
   (unauthenticated GitHub API: 60 requests per hour)
Simulators (optional):
   git clone --depth 1 https://github.com/JinnZ2/Simulators && cd Simulators
   git fetch --depth 1 origin b40dfdee8ee70310c62b712d8c2dc5c172c3f30e && git checkout FETCH_HEAD
   export SIMULATORS_PATH=<that directory>
```

After acquiring, run `python3 experimental/anchor-provenance/check_entry.py .` from the repo root. It checks only that the listed paths exist and the listed checksums match.

## 5. Execution conditions

```
required  python3 >= 3.8, standard library only; git CLI for history-based checks
optional  Simulators checkout; network only for acquisition
cd experimental/instrument-dispatch
python3 selftest.py
python3 selftest_trace.py
python3 baseline_check.py          read the printed counts as well as the exit code
python3 contracts/check_register.py
from the repo root: python3 -m unittest discover -s tests
```

Do not manufacture runtime evidence. If you did not run something, say NOT_EXECUTED. If you only read source, say SOURCE_INSPECTED. Paste raw terminal output; do not summarize it in place of the output.

## 6. Phase boundaries

Phase 1 (blind). Do not open, fetch or search these until your Phase 1 is written and hashed:

```
experimental/instrument-dispatch/review/reviewer-*            (every reviewer folder)
experimental/instrument-dispatch/review/reconciliation-01
experimental/instrument-dispatch/review/reciprocal-investigation-01
experimental/instrument-dispatch/review/reviewer-perplexity/resilience-01
experimental/anchor-provenance/   logs and fixtures/ar_expected*.json
the pull request #50 conversation and comments
```

This restriction is honour-based. The repository cannot enforce it. Declare in DECL-3 anything from this list, or from prior sessions, that you saw before Phase 1.

Phase 2 (informed). After hashing Phase 1 you may read everything, including the paths above and review/*.md. Phase 1 is not edited after it is hashed. Any change goes into Phase 2 as a dated note.

## 7. Environment has changed

Since your earlier round on 5fca36d, the branch has gained more files, including AI_ENTRY.md, ai_entry.json and experimental/anchor-provenance/. Your sandbox, tools and limits may also differ. This round is therefore not an identical-condition replication of the earlier one. Do not present it as one. If you remember the earlier round, declare that in DECL-3.

## 8. Deliverables (one plain-text package)

```
DECL-1  model and version        DECL-2  provider
DECL-3  prior exposure: JinnZ2 repos, method-layer, earlier PR #50 reviews, your earlier round
DECL-4  every tool used, with inputs (URLs, commands)
ACQ     acquisition route used, each attempt with its exact command and verbatim error or result;
        check_entry.py output
PHASE 1 findings: each with file:line at the target, reproducing input, expected, observed,
        status (CONFIRMED by run / SOURCE_INSPECTED / UNVERIFIED / NOT_TESTED)
HASH    sha256 of the Phase 1 text exactly as written, computed before Phase 2
PHASE 2 anything that changes after reading phase-2 material, each as a dated note
LIMITS  see section 9
RAW     raw logs of every command run, verbatim, complete
END marker as the last line (section 10)
```

## 9. Limitations reporting

Report as separate items: what you could not acquire (MISSING / INACCESSIBLE / UNDISCOVERED / UNVERIFIABLE, and which applies), what you could not execute and why, platform limits you met (time, network, disk, rate limit), and any instruction here that needed a tool you did not have. A navigation failure is not evidence that an artifact is absent. A navigation success is not evidence that it is valid.

## 10. Stop and continue

```
STOP      the target cannot be obtained by any route -> deliver DECL, ACQ (every attempt), LIMITS
STOP      a checksum in ai_entry.json differs at the target -> record expected and observed
CONTINUE  no Simulators -> name the cases not executed
CONTINUE  no git history -> history checks unavailable, not passed and not failed
CONTINUE  no execution -> SOURCE_INSPECTED review, labelled as such
```

End your package with this exact line:

```
END OF GROK-02 PACKAGE
```

END OF HANDOFF GROK-02
