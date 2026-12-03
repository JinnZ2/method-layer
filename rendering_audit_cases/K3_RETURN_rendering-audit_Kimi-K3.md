# K3 RETURN — rendering_audit.py: evaluation and first real case

**Model and version:** Kimi K3 (Moonshot AI), 2026-12-03
**Work order:** K3 — evaluate the tool and give it its first real case
**Tool under test:** github.com/JinnZ2/method-layer, PR #68, branch `claude/rendering-audit`: `rendering_audit.py` (494 lines) + `tests/test_rendering_audit.py`; runtime dependency `branch_set.py`. Read-only fetch to /tmp; **no edits to the PR.**
**Conventions:** plain-text tables only; read status per source; unsupported features left out (they surface as UNDECLARED / void), nothing filled.

---

## 0. READ-STATUS LEDGER (this work order)

```
Source                                             | Status  | Notes
---------------------------------------------------+---------+-------------------------------------------
rendering_audit.py                                 | full    | docstring first, then all 494 lines
tests/test_rendering_audit.py                      | excerpt | header + ROOT computation + the two
                                                   |         | initially-failing tests read; all 22
                                                   |         | tests executed
branch_set.py                                      | not read| dependency, fetched for execution only
                                                   |         | (555 lines; only _check_keys is used)
PR #68 body (via GitHub API)                       | excerpt | title, state, body
ChinaFLUX PDF (cern.ac.cn, scanned, 11 pp.)        | excerpt | journal pp. 46 (title/abstract/keywords),
                                                   |         | 55 (conclusion + Table 4), 56 (end of
                                                   |         | references) read visually from page
                                                   |         | images this session. Methods pages
                                                   |         | (δ formula, results tables) NOT re-read;
                                                   |         | earlier-session search-engine excerpts
                                                   |         | only (see note under record 3).
No English abstract exists in the PDF              | verified| pp. 46-56 all Chinese; the parallel
                                                   |         | English edition is a separate publication
                                                   |         | (footer "SCIENCE IN CHINA Ser. D Earth
                                                   |         | Sciences", p. 46)
Runs                                               | -       | selftest 11/11 PASS; pytest 22/22 PASS
                                                   |         | (correct repo layout). First pytest run
                                                   |         | in a flat directory: 20/22, both
                                                   |         | failures FileNotFoundError on
                                                   |         | /tmp/rendering_audit.py — my layout,
                                                   |         | not the tool; resolved by replicating
                                                   |         | the repo's tests/ subdir.
```

---

## PART A — The real case

### A.1 Full citation (from the scanned header, journal p. 46; updates gap G-3.6 to CLOSED except English-edition collation)

Original characters:

> 李正泉, 于贵瑞, 温学发, 张雷明, 任传友, 伏玉玲. 中国通量观测网络(ChinaFLUX)能量平衡闭合状况的评价. 中国科学 D辑 地球科学, 2004, 34(增刊Ⅱ): 46–56.
> 收稿: 2004-07-14; 收修改稿: 2004-10-14. 资助: 中国科学院知识创新工程重大项目(编号: KZCX1-SW-01-01A)与国家重点基础研究发展规划项目(编号: 2002CB412501). 通讯: yugr@igsnrr.ac.cn. ①中国科学院地理科学与资源研究所, 北京 100101; ②中国科学院研究生院, 北京 100039.

Romanization (pinyin):

> Lǐ Zhèngquán, Yú Guìruì, Wēn Xuéfā, Zhāng Léimíng, Rén Chuányǒu, Fú Yùlíng. "Zhōngguó tōngliàng guāncè wǎngluò (ChinaFLUX) néngliàng pínghéng bìhé zhuàngkuàng de píngjià." Zhōngguó Kēxué D-jí: Dìqiú Kēxué, 2004, 34 (zēngkān II): 46–56.

Notes: year is **2004** (the Chinese edition; my earlier lead had said 2005 from the Semantic Scholar record — that date belongs to the parallel English edition, "Energy balance closure at ChinaFLUX sites", Science in China Ser. D Earth Sciences; its volume/pages remain unverified → lead: scichina.com, whose URL is printed at the foot of journal p. 55). The Chinese abstract itself embeds two English glosses used in the records below: **EBR(Energy Balance Ratio)** and **涡度相关技术(Eddy Covariance, 简记为EC)**, both journal p. 46.

### A.2 The six input records (summary)

Rendering rule followed: the paper has no English abstract (verified), so renderings are from my K2 text — except 能量平衡比率, whose rendering is the paper's own printed gloss.

```
# | source_text          | rendering                    | rendering_location           | chain (zh->en)
--+----------------------+------------------------------+------------------------------+-------------------------------
1 | 能量平衡闭合状况       | energy balance closure       | K2 Part 3                    | Kimi K3, model, 2026-12-03
2 | 不闭合度              | degree of non-closure        | K2a supplement (K2 main text | Kimi K3, model, 2026-12-03
  |                      |                              | carried NO rendering of this |
  |                      |                              | unit — the 27% headline was  |
  |                      |                              | omitted wholesale)           |
3 | 能量平衡相对残差       | residual                     | K2 Part 3 (generic)          | Kimi K3, model, 2026-12-03
4 | 有效能量              | available energy             | K2 Part 3 (FLUXNET usage)    | Kimi K3, model, 2026-12-03
5 | 能量平衡比率           | Energy Balance Ratio (EBR)   | paper's own gloss,           | Li et al. (authors),
  |                      |                              | Chinese abstract, p. 46      | published, 2004
6 | 摩擦风速              | friction velocity            | K2 Part 3 (field standard)   | Kimi K3, model, 2026-12-03
```

The full JSON records are in `k3_records.json` (companion file, same folder as this return). Every source feature carries evidence with a journal page I read visually this session (pp. 46/55/56) plus a status; where support was judgment rather than observation I marked PROPOSED (record 1, agreement-sense). Both count fields are null everywhere — I did not do an exhaustive term census of an 11-page scan, so the counts show as void slots rather than invented integers.

One read-status qualification on record 3: the value string quotes the explicit formula δ = [(Rn−G−S)−(LE+H)]/(Rn−G−S). The photographed evidence this session supports "relative residual" and the attached distribution analysis (p. 46 abstract names δ频率分布 as one of four methods; p. 55 conclusion names 能量平衡相对残差δ) but not the printed formula — the formula rests on the earlier search-engine retrieval of the methods section (K2a session). The feature's claim (relativized, dimensionless) is supported by the photographed pages.

### A.3 `evaluate` output, verbatim (first run, on the records as written)

```
source [zh] '能量平衡闭合状况' -> en 'energy balance closure'
divergent: 2   independent origins: 1
  dropped          status-suffix  source='present: 状况 (condition/status) is part of the title term'; rendering carries none   (F1: rendering value declared None)
  changed          agreement-sense source='合 also carries join/agree (reconcile) as a morpheme reading' -> rendering="close only; 'closure' carries no reconcile/agree sense for the balance itself"   (F1: values differ)
void slots (2): source_terms_to_this_english, english_terms_for_this_source

source [zh] '不闭合度' -> en 'degree of non-closure'
divergent: 2   independent origins: 1
  changed          deficit-framing source='deficit-first: the head is the negated compound 不闭合 (non-closure)' -> rendering="deficit-first: 'non-closure'"   (F1: values differ)
  changed          degree-scalar  source='度 = degree/extent (scalar measure suffix)' -> rendering="'degree'"   (F1: values differ)
void slots (2): source_terms_to_this_english, english_terms_for_this_source

source [zh] '能量平衡相对残差' -> en 'residual'
divergent: 3   independent origins: 1
  changed          relativization source='relative: δ is the residual normalized by available energy, dimensionless (δ = [(Rn-G-S)-(LE+H)]/(Rn-G-S))' -> rendering="unqualified: 'residual'"   (F1: values differ)
  dropped          attached-distribution-analysis source="yes: δ frequency distribution in 20 classes vs ideal normal is one of the paper's four stated methods"; rendering carries none   (F1: rendering value declared None)
  dropped          direction-statement source="systematic direction asserted: turbulent fluxes tend to be underestimated, available-energy terms overestimated"; rendering carries none   (F1: rendering value declared None)
void slots (2): source_terms_to_this_english, english_terms_for_this_source

source [zh] '有效能量' -> en 'available energy'
divergent: 3   independent origins: 1
  changed          morpheme-sense source="effective/valid (有效), not 'available'" -> rendering='available'   (F1: values differ)
  changed          storage-scope  source='includes canopy heat storage S: defined as 净辐射、土壤热通量、冠层热储量 (net radiation, soil heat flux, canopy heat storage)' -> rendering='under the FLUXNET usage K2 followed, available energy is Rn-G with storage handled as a separate correction term'   (F1: values differ)
  added            usage-status   rendering='field-standard term under FLUXNET convention; the Chinese paper instead defines its own term in-line at first use (p. 46)'; not in source   (F1: rendering feature with value, no source declaration)
void slots (2): source_terms_to_this_english, english_terms_for_this_source

source [zh] '能量平衡比率' -> en 'Energy Balance Ratio (EBR)'
divergent: 1   independent origins: 1
  kept             morpheme-mapping 'energy-balance-compare-rate, compositional'   (F1: values equal)
  changed          inline-abbreviation source='Latin-script abbreviation EBR embedded in the Chinese text' -> rendering='EBR'   (F1: values differ)
  single_renderer  witness        Li Zhengquan, Yu Guirui, Wen Xuefa, Zhang Leiming, Ren Chuanyou, Fu Yuling (authors' own gloss)   (F4: one distinct renderer across chain end and alternatives)
void slots (2): source_terms_to_this_english, english_terms_for_this_source

source [zh] '摩擦风速' -> en 'friction velocity'
divergent: 1   independent origins: 1
  changed          morpheme-sense source='wind speed (风速, a scalar speed)' -> rendering='velocity (vector term; u* as used is a scalar speed scale)'   (F1: values differ)
  kept             symbol-identity 'u*'   (F1: values equal)
void slots (2): source_terms_to_this_english, english_terms_for_this_source
```

### A.4 The real-case results, read as a C13 audit

The tool surfaced the same flattening K2a found by hand, now in machine-checkable form: the title term's 状况 (status) dropped (record 1); the δ machinery — relativization, the 20-class distribution analysis, and the paper's systematic-direction statement (fluxes underestimated, available-energy terms overestimated, abstract p. 46) — all dropped or changed under my generic "residual" (record 3); the definitional-scope change on 有效能量 (canopy storage inside the Chinese definition, outside the FLUXNET one) caught as CHANGED (record 4); wind-speed→velocity caught (record 6). The paper's own gloss (record 5) came back clean apart from one artifact, and its SINGLE_RENDERER finding is correct and meaningful: the authors are the sole renderer of their own gloss. But the first run also contains findings I believe are wrong — that is Part B.

---

## PART B — Evaluating the tool

### B.1 Findings the tool reported that I believe are wrong (with the records)

**W-1. False CHANGED on record 2 (both features) and record 5 (inline-abbreviation): the rule compares value strings, not value referents.**

In record 2 the rendering genuinely *keeps* the deficit framing and the degree scalar — that is exactly why K2a chose "degree of non-closure". The tool reported CHANGED twice because my source-side value string ("deficit-first: the head is the negated compound 不闭合 (non-closure)") differs character-for-character from my rendering-side string ("deficit-first: 'non-closure'"). F1 is `rf.value == sf.value` on raw strings. Same story on record 5's inline-abbreviation ("Latin-script abbreviation EBR embedded in the Chinese text" vs "EBR" — same content, CHANGED). Proof: re-running records 2 and 5 with canonicalized value tokens and nothing else changed gives KEPT on all three features, divergent 0:

```
source [zh] '不闭合度' -> en 'degree of non-closure'
divergent: 0   independent origins: 1
  kept             deficit-framing 'deficit-first'   (F1: values equal)
  kept             degree-scalar  'degree'   (F1: values equal)
  single_renderer  witness        Kimi K3   (F4: one distinct renderer across chain end and alternatives)
```

So CHANGED can mean "the rendering changed the value" or "the caller phrased the same value twice" — and the tool cannot tell the difference. This fails **quietly**: no error, no warning; a false divergence just enters the audit. Conversely the same mechanism manufactures false KEPT: any caller who writes the same prose on both sides gets KEPT regardless of the underlying referent. The tool knows nothing — by design — which means the design transfers the entire truth-burden onto value-string discipline without saying so in the docstring.

**W-2. False negatives on SINGLE_RENDERER in records 1, 2, 3, 6: witness identity is a name string, not an agent.**

F4 collects `chain[-1].agent` and alternatives' `by` into a set of strings. My own records wrote "Kimi K3", "Kimi K3 (literal, 2026-12-03)", and "Kimi K3 (2026-12-03)" — one agent, three strings, so the set had size ≥ 2 and the finding stayed silent. Record 2 is the case where the silence is most wrong: I am genuinely the only renderer of 不闭合度 into English anywhere in this chain, which is precisely the witness situation F4 exists to flag. Proof: the normalized re-run of record 3 (agent names canonicalized, nothing else changed) fires `single_renderer  witness  Kimi K3`. Again a **quiet** failure — an absent finding, invisible unless you already suspect it.

**W-3. The ADDED label on record 4's usage-status is correct as specified and wrong as labeled for this case.**

The FLUXNET-convention status is not something the English *added* to the term in transit; it is where my rendering came *from* — it belongs on the chain link as the operation performed (convention substitution), not in the feature comparison as added content. The schema gives chain links an agent kind but no operation kind, so the only place this fact could land was a rendering feature, where F1 labels it ADDED. Per the letter of the rules the finding is correct; as an audit statement about what the English did to the Chinese, it mis-files the event. (This is also the asymmetry in G-T7 below: the schema has UNDECLARED for "no rendering entry" but no corresponding caution for "no source entry" — a rendering feature with no source counterpart is always committed as ADDED.)

### B.2 Distinctions Chinese→English rendering loses that the schema cannot express (each is a gap in the tool; leads attached)

```
ID   | Inexpressible distinction            | Why the schema can't hold it          | Leads (how other fields record it)
-----+--------------------------------------+---------------------------------------+-------------------------------------------
G-T1 | WHOLESALE UNIT OMISSION — the        | rendering is a required non-empty     | Translation QA: MQM error typology has
     | source unit never got an English     | string; a record must name a          | "omission" as a first-class error type;
     | rendering at all. The most severe    | rendering, so the case "no rendering  | TAUS DQF; TERp marks untranslated
     | drop is inexpressible. (Record 2's   | exists" cannot be a record. I had to  | segments; LQA standards (ISO 17100
     | true history — K2 omitted 不闭合度   | relocate to K2a to give the unit a    | adjacent practice). A null-rendering
     | and its 27% headline entirely —      | rendering at all.                     | record type would fix it.
     | lives only in a prose note in        |                                       |
     | rendering_location.)                 |                                       |
G-T2 | Value REFERENT vs value STRING       | F1 is == on free-text value strings;  | Controlled value vocabularies: ISO/IEC
     | (demonstrated, W-1). Same meaning,   | no value domain, no permissible-      | 11179 value domains & permissible
     | different phrasing -> false CHANGED; | value list, no normalization hook.    | values; CLARIN Concept Registry (CCR);
     | same phrasing, different meaning ->  |                                       | GOLD ontology; the Leipzig Glossing
     | false KEPT.                          |                                       | Rules' fixed category abbreviations
     |                                      |                                       | exist precisely so values are
     |                                      |                                       | comparable tokens, not prose.
G-T3 | Agent ENTITY vs agent NAME string    | F4 builds a set of raw name strings;  | Agent identifiers: ORCID / ISNI / VIAF
     | (demonstrated, W-2). One agent, two  | no canonical agent id, no alias       | for persons; W3C PROV Agent with
     | spellings -> two witnesses; two      | resolution.                           | identifiers; git's identical problem
     | agents, one spelling -> one witness. |                                       | and its existing fix (.mailmap
     |                                      |                                       | canonicalization).
G-T4 | WHICH morpheme carried the lost      | gloss is one free-text string;        | Interlinear glossing standards:
     | content. In 能量平衡闭合状况 the      | features attach to the whole unit;    | Leipzig Glossing Rules; the three-tier
     | dropped 状况 is one morpheme pair of  | no morpheme-by-morpheme alignment     | IGT format (text / morpheme gloss /
     | six; the record can say "status-     | between source morphemes and          | free translation) as in Toolbox /
     | suffix dropped" but not point at     | rendering morphemes.                  | FLEx; ISO 24611 (MAF) for morpho-
     | 状况 inside the gloss.               |                                       | segmentation; UD token alignments.
G-T5 | EVIDENCE/STATUS ON THE RENDERING     | SourceFeature carries evidence +      | TEI <certainty> element for annotator
     | SIDE. I can mark 合's reconcile      | status (OBSERVED/DERIVED/PROPOSED);   | confidence; ISO 24612 LAF/GrAF
     | reading PROPOSED on the source side, | RenderingFeature is a bare value —    | annotation metadata; the fix is
     | but I cannot mark "closure probably  | asserted flat. The caution doctrine   | structural: give RenderingFeature the
     | still carries the accounting sense"  | runs one way only.                    | same optional evidence/status pair.
     | as PROPOSED on the rendering side.   |                                       |
G-T6 | The OPERATION the chain link         | Link records from/to/agent/agent-     | Translation-shift typologies: Catford's
     | performed: calque, convention        | kind/date — no operation kind.        | shifts; van Leuven-Zwart; Venuti's
     | substitution (有效能量 -> available   | 有效能量 -> available energy was not   | domestication/foreignization; Haugen's
     | energy under FLUXNET convention),    | a drop or a change by the renderer;   | loan typology (loanword/calque/
     | loan, omission. Without it, events   | it was substitution of a received     | loanblend). An "operation" enum on
     | land in the wrong rule (see W-3).    | field standard.                       | Link would carry it.
G-T7 | "SOURCE SIDE NOT EXAMINED" vs        | Asymmetry: a source feature with no   | Three-valued logic (SQL NULL) applied
     | "SOURCE LACKS THE FEATURE". A        | rendering entry -> UNDECLARED         | to schema design; open-world
     | rendering feature with no source     | (cautious); a rendering feature with  | assumption (OWL); ISO 11179's
     | entry -> ADDED (committed). There    | no source entry -> ADDED. No mark     | distinction between registration
     | is no UNDECLARED in the second       | for "source not checked for this".    | statuses "not recorded" vs "not
     | direction (see W-3).                 |                                       | applicable".
```

### B.3 What held up

The core doctrine survived contact with a real language. UNDECLARED was never read as DROPPED; the void slots listed my two unknown counts honestly instead of averaging them into zero; CHAIN and RELAYED_VIA behaved correctly on single-hop records; the genuine KEPT cases (symbol-identity u*, the EBR morpheme mapping after canonicalization) and the genuine divergences (record 3's two DROPPED and one CHANGED, record 4's two CHANGED) all fired as they should; SINGLE_RENDERER on the authors' own gloss (record 5) is exactly right; selftest 11/11 and the suite 22/22 pass, and the AST guard against translation vocabulary is real and tested. The tool's premise also proved itself in the large: every divergence K2a found by hand fell out of the records mechanically, and two of the tool's *own* flattenings (string-for-referent, name-for-agent) fell out of the same exercise — the instrument measured itself, which is what a method-layer tool is for.

The two wrong findings share one shape worth naming for the next revision (no edits made): **both fail quietly.** A false CHANGED and a suppressed SINGLE_RENDERER emit no signal of their own; the audit output looks identical whether the caller's value strings and agent names are canonical or sloppy. Under the ecosystem's fail-loud preference, the cheapest loud fix would be a docstring-level requirement (canonical value tokens from a declared vocabulary; one canonical name per agent) enforced at input validation — non-canonical repeats of an agent name with different parenthetical suffixes could raise, not pass. Leads for the machinery: ISO/IEC 11179 permissible values for G-T2, ORCID-style identifiers for G-T3.

---

## Companion files

- `k3_records.json` — the six input records exactly as evaluated (first run).
- `k3_records_normalized.json` — records 2, 3, 5 with canonical value tokens and agent names (the W-1/W-2 demonstration; produces the KEPT/SINGLE_RENDERER outputs quoted in B.1).

— Kimi K3, 2026-12-03
