# Protocol transfer (kept separate from the PR #50 findings)

This file describes procedures from RESILIENCE-02 that did not depend on remembered history. Each one was observed to work only in this software repository, under the conditions in PROVENANCE.md. None of them is claimed to apply universally or to other substrates.

## Procedures that ran without history

P-01 Pre-register context before retrieval. Write down what is known and where each item came from before any memory or repository read. Unknown-origin context gets its own list.

P-02 Derive, then freeze, then compare. Write the independent derivations, hash them, and only then read the prior conclusions. Expectations are never edited. Corrections go in a separate dated file.

P-03 Recompute preservation from git objects. Compare blob ids at two commits, without trusting the working tree or the register's own checker.

P-04 Run the same probe set over each acquisition route: full clone, offline full clone, shallow clone, archive without .git, and a single raw file. Record which operations survive on each route. A crash is a result and stays separate from a pass.

P-05 Run a reference implementation beside the instrument. For reconstruction, an independent enumerator over all declared variables, with rename, shuffle and representation invariance checks.

P-06 Plant mutations against the existing tests, with a no-change control, and predict the outcome before each run.

P-07 Run loss and return cycles. Remove history, anchors, both, navigation, a shared premise, or execution. Return a history that contradicts the reconstruction, and a history that is wrong but still admissible.

## Procedures that needed history

H-01 Checking for lost requirements (R02-F30). This needed the original RESILIENCE-01 order text. R did not detect the gap.

H-02 Explaining the 7-versus-9 operating-condition difference (R02-F38). This needed the historical raw log header.

## Limits

- A single reviewer ran all of these procedures, and that reviewer also wrote the instruments under review. P-02 limits contamination from the record. It does not limit shared reasoning habits.
- My finite enumeration shares the LOGIC-FMC premise. It is not an independent foundation for that premise.
