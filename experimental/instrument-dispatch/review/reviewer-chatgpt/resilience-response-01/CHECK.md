Status: Perplexity check of the ChatGPT response (screenshot_IMG_4212.jpeg), 2026-12-01. It is kept separate from the record. Checked at d7009efa285d16213b697de2a996ce2ed1de05ad, which has the same tools as the RESILIENCE-01 target 1c85f6078c4d5582a3073704d545cf8e1c58c1c6. Probe output: raw_check_probe.log. CC0.

Scope. The check covers only the visible text. The parts above and below the frame were not received and are not checked. The four items are ChatGPT's proposals for "our general protocol". Recording them here adopts none of them.

# Check

## Claim: environmental dependence

Text: access failures "can be reproduced under specified acquisition conditions without establishing that those conditions caused the original reviewer's failure".

Status: HOLDS. It agrees with RESILIENCE_01.md sections 1.3 to 1.6, which give the shallow-clone short-id failure as a candidate cause, UNVERIFIABLE as Grok's actual cause.

## Proposal 1: authority inversion testing

Status: ALREADY COVERED for this subject. Three tests address it:

```
AR-02 + AR-02c                synthetic: matched tamper reads CONTRADICTED against an external
                              pin; untampered control reads ESTABLISHED
pr50_probes.py AR-02          real tree copy: baseline_check.py still rc 0, 9/9, with genuine
                              history present (RESILIENCE_01.md 3.3)
mutation_check.py M2          an always-match tool is caught (false verification detected)
```

These tests are specific to PR #50's manifest and git history. They have not been written as a general procedure.

## Proposal 2: reconstruction determinacy testing

Status: PARTLY COVERED, with a gap found by this check.

reconstruct.py returns all four classes: UNIQUE, UNDERDETERMINED, INCONSISTENT and UNCONSTRAINED. The AR suite tests three of them:

```
UNIQUE            AR-09c
UNDERDETERMINED   AR-03, AR-09, AR-12
UNCONSTRAINED     AR-04, AR-05
INCONSISTENT      no test: 0 matches in resilience_tests.py and the expectation files
```

Probe (raw_check_probe.log): contradictory anchors (x+y==2 and x+y==5) give INCONSISTENT, as designed. But closure() against a record then reports CLOSURE_DISCREPANCY with an empty difference list. That reads as "the record disagrees with the reconstruction" when the real condition is "the surviving anchors contradict each other". This is a defect in my own tool. It is recorded here and not yet repaired. The proposed repair is for closure() to return a separate class such as ANCHORS_INCONSISTENT, and to add an AR test with a fixed expectation and a consistent control.

## Proposal 3: expectation provenance testing

Status: PARTLY COVERED.

Original expectations are preserved: fixtures/ar_expected.json is unchanged, sha256 72ce1bc9...844a. Corrections are kept separately with date, test, field, original, corrected and reason. The runner reports mismatches against both the original and the corrected sets.

Gap: a correction's authorizing evidence exists only as free text in "reason". It has no field pointing to the log file and its hash. Nothing tests that a correction without authorizing evidence is refused.

## Proposal 4: acquisition-route resilience

Status: PARTLY COVERED for this subject.

The G-series (raw/raw_repro_grok_access.log) measured specific routes:

```
raw files only                 G6, G7
raw files plus anchors         G8
raw files plus Simulators      G10
shallow clone with full id     G11
```

check_entry.py measures navigation on the 16-file partial set. Not measured:

```
a capability-by-route matrix (which checks survive which route)
a listing-only route (D)
a source-only route (E)
no-git environments crossed with each route
```

INTERPRETATION: proposal 4 is the one with the least existing coverage.

## Retained HOLD MERGE

Holds; it matches the user's standing decision. The reason ChatGPT gives is only partly visible and is not checked.

## Not established

- That ChatGPT read the repository or the report.
- What the cut-off parts say.
- That any proposal should be adopted. That is the user's decision.
