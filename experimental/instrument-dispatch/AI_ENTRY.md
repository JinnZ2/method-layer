Status: PROPOSED navigation entry point, Perplexity RESILIENCE-01, 2026-12-01. Machine-readable twin: ai_entry.json (same folder). Navigation, not proof: reaching every path below establishes nothing about whether the evidence is valid, and failing to reach one establishes nothing about whether it exists.

# AI entry: reviewing experimental/instrument-dispatch

Read this file first. It is self-contained. Paths are relative to the repository root.

## 1. Where

```
repository   https://github.com/JinnZ2/method-layer
branch       claude/instrument-dispatch   (pull request #50, HOLD MERGE by user decision)
target       named, with its full id, in the handoff file for your round
             (this file cannot name the commit that adds it)
```

Use full 40-character commit ids. A short id cannot be fetched into a shallow clone: `git fetch --depth 1 origin 5fca36d` fails with "couldn't find remote ref"; the full id works.

```
baseline 9bdf54c   9bdf54c6bdf63141eb0d1882ddd0742242f4e6af
round 2  4d62424   4d62424d0f8b81ecb02b55be6587334afcdcd784
round    5fca36d   5fca36de2c183586cbf20fd22c1accb243f15cfe
main at draft      6dfb1063c6d66349564739369eacef8db702ca79
```

## 2. What to acquire (minimum set)

```
experimental/instrument-dispatch/*.py, *.md, activation_index.json
experimental/instrument-dispatch/contracts/   register.json, check_register.py, selftest_register.py
experimental/instrument-dispatch/anchors/9bdf54c/   MANIFEST.json + 10 files/*.anchor
experimental/instrument-dispatch/samples/
premise-traceability/register_map.py          outside the folder; selftest.py needs it
Simulators (optional)  https://github.com/JinnZ2/Simulators
                       commit b40dfdee8ee70310c62b712d8c2dc5c172c3f30e
                       found via SIMULATORS_PATH, else a sibling directory holding TOOL_FINDER/
                       registry.py pins each referenced file by sha256 and reports
                       VERSION_MATCH / VERSION_DRIFT / NOT_PRESENT
                       measured: shallow fetch about 100 MB, a few seconds (2026-12-01)
```

The full list of paths is in ai_entry.json under minimum_acquisition_set.

## 3. How to acquire (any one route)

```
A full clone     git clone https://github.com/JinnZ2/method-layer
                 git checkout <full target id>
B shallow        git clone --depth 1 -b claude/instrument-dispatch https://github.com/JinnZ2/method-layer
                 git fetch --depth 1 origin <full target id> && git checkout FETCH_HEAD
                 for history checks also: git fetch --depth 1 origin 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af
C per file       https://raw.githubusercontent.com/JinnZ2/method-layer/<full target id>/<path>
                 no git history this way: history checks become unavailable; report that
D listing        https://api.github.com/repos/JinnZ2/method-layer/git/trees/<full target id>?recursive=1
                 unauthenticated limit measured at 60 requests per hour
E none work      read source only; label the review SOURCE_INSPECTED, NOT_EXECUTED
```

## 4. Evidence, manifests, anchors

```
anchors/9bdf54c/MANIFEST.json   sha256 97f5bdca4c9a29408064a4f2f31367c1a3174333a7be6810e2369dfb46ccafc9
                                lists the sha256 of each of the 10 baseline files at 9bdf54c
anchors/9bdf54c/files/          the byte copies (suffix .anchor)
samples/                        recorded outputs from the author's runs
contracts/register.json         which behaviours are SETTLED and which BRANCHED (sha256 in ai_entry.json;
                                at draft 020884e4...7c8c, changed by the 2026-12-28 round)
```

Expected checksums of every code file at draft time are in ai_entry.json, with the ones changed by the 2026-12-28 corrective round listed beside them under their own date. A later target may change a file legitimately: record expected and observed, do not repair.

The word "anchor" has two meanings here. In anchors/ it means historical byte copies (provenance). In experimental/anchor-provenance/anchor_register.json, CA-01..CA-06 are PROPOSED reconstructible anchors (derivations). Keep them apart.

## 5. Run

```
required   python3 >= 3.8 (standard library only), git CLI
optional   network (acquisition only), Simulators checkout

cd experimental/instrument-dispatch
python3 selftest.py
python3 selftest_trace.py
python3 baseline_check.py        0 all corrected, 1 some not, 3 no baseline, 4 some case not executed (C-02)
python3 rec_cases.py             the reproduced findings, before and after the 2026-12-28 round
python3 contracts/check_register.py
cd ../.. && python3 -m unittest discover -s tests
python3 experimental/anchor-provenance/check_entry.py .    navigation check of this file only
```

## 6. Phases

```
phase 1, do not read   experimental/instrument-dispatch/review/reviewer-*
                       experimental/instrument-dispatch/review/reconciliation-01
                       experimental/instrument-dispatch/review/reciprocal-investigation-01
                       experimental/anchor-provenance/ logs and fixtures/ar_expected*.json
phase 1 rule           write and hash your own findings before reading phase-2 material
                       honour-based: the repository cannot enforce it
phase 2                everything, including review/*.md orders and handoffs
```

## 7. Stop and continue

```
STOP      target commit not obtainable by any route -> NOT_ACQUIRED, each route tried, exact error
STOP      a listed checksum differs -> record expected and observed, do not repair
CONTINUE  Simulators missing -> name the cases not executed
CONTINUE  git history missing -> history checks unavailable, not passed and not failed
CONTINUE  no execution possible -> source-only, labelled NOT_EXECUTED
```

## 8. Known acquisition limitations

```
selftest.py needs premise-traceability/register_map.py; acquire it even for a folder-only fetch
per-file acquisition carries no history
review/REVIEW_ORDER_2.md has acquisition statements true at 4d62424 and stale later (dated note there)
```
