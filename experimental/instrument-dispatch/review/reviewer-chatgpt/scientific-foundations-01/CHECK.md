Status: Perplexity check of ChatGPT's AUDIT_PROTOCOL_SCIENTIFIC_FOUNDATIONS v0.1, 2026-12-01, kept separate from the record. Repository state: method-layer dbb7fbf4e576b0556e215f27c0a57ca7a714f050. Tools probed: experimental/anchor-provenance/reconstruct.py, unchanged since RESILIENCE-01 (1c85f6078c4d5582a3073704d545cf8e1c58c1c6). CC0.

Scope. This check covers bibliographic identity, the stated abstract-level claims, the document's mathematics and fixtures, and how they correspond to the RESILIENCE-01 tools. It did not read full texts or query Scite, and it did not attempt any systematic literature review. Nothing in the document is adopted by recording it.

# Check

## 1. Bibliography (raw/raw_bibliography_check.log)

All 12 DOIs in references [1] and [3] to [13] resolve in Crossref. Title, year, venue, volume, issue and pages match what the document gives. Where the document leaves fields blank, Crossref supplies them:

```
[7]  authors Díaz-Seoane, Sellán, Villaverde
[9]  Pham, Malik, Foster; Lecture Notes in Computer Science, pp. 97-109
[10] Rousseau, Di Cosmo, Zacchiroli; Empirical Software Engineering 25(4) 2930-2959
[11] Leipzig, Nüst, Hoyt, Ram, Greenberg; Patterns 2(9) 100322
[12] Dhruv, Dubey; Computing in Science & Engineering 25(3) 60-65
[5]  ICSE 2018 Companion, pp. 538-539
[6]  Chen, Kuo, Ma, Susilo, Towey, Voas
```

[2] arXiv 2606.20158 exists: "N-Version Programming with Coding Agents", by Javier Ron, Benoit Baudry and Martin Monperrus, dated 2026-06-18 (arxiv.org/abs/2606.20158). The document left the authors as "require verification"; they are now identified. Its abstract says the paper revisits the Knight-Leveson experiment, evaluates 48 agent-generated implementations on 1,000,000 randomized inputs, and finds "substantial common-mode failure, along the findings of Knight-Leveson". Status of the document's claim that the paper "explicitly revisits the Knight–Leveson experiment": HOLDS at abstract level. ABSTRACT_INSPECTED only, full text not read.

Section 4.1 on Knight and Leveson [1] says 27 versions, "approximately one million test cases", and coincident failures more frequent than independence predicts. This HOLDS against the published abstract: 27 versions, one million tests, "the number of tests in which more than one program failed was substantially more than expected" ([IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/6312924); [author copy](https://people.cs.rutgers.edu/~uli/cs673/papers/EvaluationMultiVersionProgramming86.pdf)). ABSTRACT_INSPECTED. The figure is exactly one million, not approximately.

Not checkable here:
- the Scite match counts in section 3;
- the Scite citation counts in section 13.1 (729 / 4 / 0 / 717 / 1,408);
- which references were retrieved and which came from background knowledge.

The document itself says the raw responses were not archived.

## 2. Mathematics (probes/probe_foundations.py, raw/raw_probe_foundations.log)

Section 4.2. Reading the blank lines as "=" (see PROVENANCE.md), the statements are standard: independence is P(E_i∩E_j) = P(E_i)P(E_j), and conditional independence given Z does not imply marginal independence. HOLDS as stated. The probe does not test it, because it is a definition plus a standard result.

Section 4.4. The residual Δ = P̂(E_i∩E_j) − P̂(E_i)P̂(E_j) computes as defined on a hand fixture (1/6). The document's caveats are correct as stated: sampling uncertainty, fixture dependence and multiple comparisons.

Section 5.2. The oracle example is arithmetically correct (f(3) = g(3) = 6, h(3) = 9).

Section 7.3. R(A) ⊆ R(A′) for A′ ⊆ A. DERIVED in the document. Observed: 0 violations over 2,274 subset checks on random finite constraint sets (seed 0). That is consistent with the derivation. It is not a proof.

Section 7.4. The known-answer fixture gives cardinalities 1, 3 and 9, and returns to (1,1). reconstruct.py gives 1 and 3, then returns to (1,1). With no anchors it gives admissible = None, not D (9 states). That is a representation difference: the tool declines to list D.

Section 6. Constraint reordering, variable renaming and a duplicated constraint leave reconstruct.py's output unchanged. HOLDS for these three relations.

Section 13.1. The residual arithmetic is correct: 729 − (4 + 0 + 717) = 8.

## 3. Where the document's definitions expose gaps in my tools

Each item below is a difference between section 7.2 or 9.2 and reconstruct.py. All are defects or vocabulary gaps in my own RESILIENCE-01 tool, recorded here and not repaired.

D-01. Partial constraint is labelled UNIQUE. If the anchors fix x and y but z is never read, reconstruct.py returns determination UNIQUE and unresolved_region [z]. The label applies only to the constrained variables, but it does not say so. The document's PARTIALLY_CONSTRAINED class would not mislead. AR-09 was already distinguished by unresolved_region, so no landed result changes, but a reader of "UNIQUE" alone would be misled.

D-02. Tautological anchors. An anchor that admits every state gives UNDERDETERMINED. The document defines UNCONSTRAINED as "no effective restriction relative to the declared domain". reconstruct.py uses UNCONSTRAINED only when no anchors survive. The document's definition is semantic, mine is syntactic.

D-03. Empty region. Contradictory anchors give INCONSISTENT, but closure() then reports CLOSURE_DISCREPANCY with no differences. Section 9.2 says "For an empty reconstructed region, report inconsistency separately". This was already recorded in ../resilience-response-01/CHECK.md, and the probe reproduces it here.

D-04. No anchors. Under section 9.2, x_H ∈ R(∅) = D is a trivially consistent membership. reconstruct.py returns NOT_COMPARABLE_UNCONSTRAINED. That is a defensible refusal, but it does not match the document's formalism. Which reading the protocol wants is open.

## 4. Correspondence with existing RESILIENCE-01 work (not new evidence)

```
8.2 matched artifact+manifest alteration   = T4 / AR-02 (already observed on the real tree)
10 mutation testing                        mutation_check.py covers 2 of the 12 proposed classes:
                                           "always report verification" (M2) and
                                           close to "ignore historical pins" (M1: every git call fails)
5.4 oracle dependency register             not built; expectations have a reason field only
                                           (see ../resilience-response-01/CHECK.md, proposal 3)
4.4 reviewer dependence residual           not run; needs matched fixtures given to several
                                           reviewers
12 H / R / T                               belongs to the RESILIENCE-02 work order, separate
                                           session; no output in the repository yet
```

## 5. Not established

- That any cited paper supports the protocol beyond what its abstract says.
- That the Scite counts are correct.
- That the document's classification vocabulary is the right one.
- That the proposed repository structure (section 16) should be created. It has not been created; that decision is the user's.
