Status: outside-review record, landed unedited by Perplexity after the user sent it in the PR #50 thread with no accompanying text, 2026-12-01. CC0 for this note. The document carries its own CC0 line for its original contributions, and it says that line does not cover third-party publications or licensed database content.

# ChatGPT scientific-foundations register v0.1: provenance

File: AUDIT_PROTOCOL_SCIENTIFIC_FOUNDATIONS_v0.1_AS_RECEIVED.txt, sha256 64b259fa8e8595a6e0f70ec14dd211441c20cf98c0e41c19d7d7c17cc13c3433. It is byte-identical to the pasted text as received (pasted_text_1796137696.txt).

## What the document says about itself

- Title: AUDIT_PROTOCOL_SCIENTIFIC_FOUNDATIONS.md, version 0.1, 2026-12-01, "PRELIMINARY — OPEN INVESTIGATION".
- Research instrument: "ChatGPT with Scite literature retrieval".
- Related document: INDEPENDENT_AUDIT_PROTOCOL.md. No file of that name exists in method-layer at dbb7fbf, and GitHub code search over the JinnZ2 account returned no results (code search covers only indexed default branches). Status: MISSING from the repositories, or not yet written.
- Section 18 says that some references "were supplied from established background knowledge rather than directly retrieved". It also says raw Scite responses were not archived and the repository was not modified.

## Unknown

- ChatGPT model and version.
- The prompt it was given.
- Whether it read the repository, RESILIENCE-01 or the RESILIENCE-02 work order.
- Which of the 13 references came from Scite and which from background knowledge.
- The raw Scite responses.

## Formatting loss in the received text

Display math arrived with its equals signs missing. For example, lines 159 to 163 read "P(E_i∩E_j|Z)", a blank line, then "P(E_i|Z)P(E_j|Z)". The same happens at lines 203-207, 211-215 and 219-225. This most likely happened when rendered LaTeX was copied out of the app. The text is preserved as received. CHECK.md reads these lines as equations and says so.

## Framing kept as the document's own

- "Our general protocol" and "the audit protocol" are ChatGPT's terms.
- Section 12 attributes the three conditions H (historical continuity), R (explicit reconstruction) and T (historical return) to "the Perplexity follow-up investigation". Those conditions come from a separate work order given to another Perplexity session (RESILIENCE-02). As of dbb7fbf, no output from that session is in the repository.
- This record does not establish that the user holds any position stated in the document.

## Files here

```
AUDIT_PROTOCOL_SCIENTIFIC_FOUNDATIONS_v0.1_AS_RECEIVED.txt   the record
PROVENANCE.md                                                this note
CHECK.md                                                     Perplexity's check, separate
probes/probe_foundations.py                                  stdlib, no network
raw/raw_probe_foundations.log                                its output
raw/raw_bibliography_check.log                               Crossref and arXiv metadata
SHA256SUMS
```
