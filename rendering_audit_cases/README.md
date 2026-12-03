# rendering_audit cases

Real cases for `rendering_audit.py`. Every feature is declared by a named reader of the source language;
the tool adds nothing about any language.

| File | What |
|---|---|
| `indus_hindi_2026-12-02_VERBATIM.txt` | Indus (Sarvam) reply, relayed by the repo owner 2026-12-02 16:22 CST, unchanged. Its source links arrived truncated (e.g. "en.wi…"). |
| `indus_hindi_2026-12-02.json` | Three records (कल, चाची, पदार्थ) mapped from that reply into the schema by Claude. The mapping is a transmission link: compare it against the verbatim file. |
| `indus_hindi_2026-12-02_EVALUATE.txt` | `python3 rendering_audit.py evaluate indus_hindi_2026-12-02.json` output. |

| `relay_iu_oj_2026-12-02_VERBATIM.txt` | Inuktitut (sanngi-) and Ojibwe (mino-bimaadiziwin, asin) reply, relayed by the repo owner 2026-12-02 16:29 CST, unchanged. Reader: Indus (Sarvam), confirmed by the repo owner 2026-12-02 18:38 CST. |
| `relay_iu_oj_2026-12-02.json` / `_EVALUATE.txt` | Three records mapped by Claude, and the evaluate output. |

| `K3_RETURN_rendering-audit_Kimi-K3.md`, `K3_records.json`, `K3_records_normalized.json` | Kimi K3's evaluation of the tool at 6d53ee3 and its six ChinaFLUX Chinese records (from Kimi's OKComputer bundle, relayed by the repo owner 2026-12-02 18:54 CST, unchanged). |
| `K3_records_EVALUATE_v1.2.txt` | Kimi's first-run records evaluated under the v1.2 rules below: all 10 value comparisons now read UNCOMPARED (no tokens) and the witness count reads WITNESS_BY_NAME, where v1.0 gave silent CHANGED / KEPT and a silent missing SINGLE_RENDERER. |

Gaps the first real case exposed (fixed in schema 1.0 before merge, same PR):
- who declared the features was not a field, so a single declarer looked like several renderers -> `declared_by`, SINGLE_DECLARER
- the declarer's prose being mapped into fields by someone else was invisible -> `schema_mapped_by`, MAPPED_BY_OTHER
- rendering features had no evidence/status, so Indus's own PROPOSED mark on "matter vs mind" had no slot
- the source unit's sense/register had no slot (पदार्थ: school-science vs classical sense) -> `source_sense`

Defects found by Kimi K3 (W-1, W-2, G-T7), fixed here (v1.2):
- W-1: F1 compared prose value strings, so one value phrased twice read CHANGED and two values phrased
  alike read KEPT, silently. Now values compare only by a declared `token`; without tokens on both
  sides the finding is UNCOMPARED.
- W-2: renderers were counted by name string, so 'Kimi K3' and 'Kimi K3 (2026-12-03)' counted twice and
  SINGLE_RENDERER stayed silent. Now `agent_id` / `by_id` are counted where given, and a count resting on
  names reports WITNESS_BY_NAME.
- G-T7: a rendering feature with no source entry was always ADDED. Now ADDED needs
  `source_features_complete=True`; otherwise NOT_CHECKED_IN_SOURCE.
- G-T5 (evidence/status on the rendering side) was already fixed in 992e361, after Kimi's test revision.
- Tokens in the Indus records were added by Claude from Indus's own wording (schema_mapped_by records
  this); they are a mapping link, not Indus's declaration.

Defects found by Perplexity WO-P2 on v1.2 (P2_INSTRUMENT_FINDINGS, private register, merged #5), fixed here (v1.3,
schema 1.1; 1.0 records read unchanged). Each fix has a test that goes red when the defect is planted back:
- IF-04: one record-wide completeness flag. Now each source feature carries `coverage` present / absent /
  not_examined; absent + rendering value -> ADDED, not_examined -> NOT_CHECKED_IN_SOURCE and a void slot.
- IF-06: input evidence class did not reach the output, and VOID was rejected. Now every feature item carries
  `source_status` and `rendering_status`; VOID is a status. The tool still assigns no class to a finding.
- IF-08 G2: "divergent: 0" printed for all-kept and for nothing-compared alike. Now the summary counts
  compared (kept/changed/dropped/added) and not compared (uncompared/undeclared/not checked), and says so
  when nothing was compared.
- IF-08 G3: target fixed to English. Now `target_lang` (default "en"); en -> zh and zh -> zh steps record.
- IF-08 G6: schema string unchecked ("9.9" read). Now refused unless 1.0 / 1.1; a record carrying none is
  read and lists `schema` as a void slot (the Indus case files carry none).
- IF-05 / E06: rendering evidence was not listed as void. Now it is.
Stored outputs: *_EVALUATE_v1.3.txt added beside the v1.2 files, which stay as written.

Still OPEN from WO-P2 (design choices for the owner, not taken here):
- IF-01 residual: tokens compare as exact strings; notation, Unicode form (NFC/NFD), "-" vs U+2212 and spacing
  all read CHANGED. Caller-declared canonicalisation (M4) not built.
- IF-02: no slots for operation, denominator, unit, sign, condition, aggregation set; a matching token reads
  KEPT whatever those are. Callers can declare each as its own feature; the tool does not ask (M2).
- IF-03 residual: two ids for one agent count as two; one name for two agents counts as one with no caveat;
  identical renderings under two ids are not marked as possible copies; gloss_by and earlier links not
  counted. Witness dependence as a declared relation (M8) not built.
- IF-08 G4: one reading per source feature; competing readers cannot both be recorded (M6).
- M7: no derived-from field for normalized record files.
- Removing prose comparison in v1.2 also removed the two findings Kimi called correct (relativization,
  storage-scope); they read UNCOMPARED until tokens are declared.

Still not expressible (OPEN), from Kimi K3:
- G-T1 a unit that got no English rendering at all (wholesale omission) cannot be a record.
- G-T4 which morpheme carried the lost content (no morpheme alignment; Leipzig / three-tier IGT as leads).
- G-T6 the operation a chain link performed: BUILT in v1.4 (schema 1.2). Link.operation, declared by the caller;
  convention_substitution -> SUBSTITUTED_AT_HOP, omission -> OMITTED_AT_HOP (both divergent); unknown -> void slot.
- a controlled vocabulary for tokens (ISO/IEC 11179 permissible values, Leipzig category labels) is not
  enforced; tokens are free strings that the caller keeps consistent.
Also OPEN:
- a contested source analysis: sanngi- is a verb root (Sadock, Compton on the contrast) or a 'verb-like adjective' (Compton) or a quality name needing a copula (Dorais); one feature allows one source value, so the dispute sits as prose in a single value.
- one record cannot hold two renderings with different added features
("aunt" vs Indian English "aunty", which adds address to unrelated elders); a sense that narrowed inside
the source language over time (classical -> school पदार्थ) is recorded only as prose in `source_sense`.

## Ojibwe direct, from published dictionaries (2026-12-03): ojibwe_direct_published_2026-12-03.json
No Ojibwe AI exists, so the reader is the published record: the Ojibwe People's Dictionary (OPD, Southwestern
Ojibwe; entries from speakers and elders and Nichols & Nyholm 1995) and the Nishnaabemwin Online Dictionary
(Odawa / Eastern Ojibwe; Corbiere & Valentine). Declared by Claude reading those entries: a model reading
dictionaries, not a speaker. Compared against relay_iu_oj_2026-12-02.json, whose renderings were relayed.
- asin: OPD lists it animate (na); the Nishnaabemwin database lists (a)sin inanimate (ni). The noun class of
  "stone" differs by dialect, and English "stone" carries neither: DROPPED in both records. The relayed record
  had one source value; the dialect split needs two records (one reading per feature, M6, still open).
  A secondary web page (native-languages.org) says animate = stone in nature, inanimate = pebble/marble; kept
  PROPOSED, single non-dictionary source.
- mino-bimaadiziwin: OPD gives it as the derived noun of mino-bimaadizi (vai: lives well, leads a good life,
  has good health). "the good life" keeps the noun but drops the marked derivation from a verb (CHANGED) and the
  health sense of the base verb (DROPPED).
Found while building it: declared_by and schema_mapped_by are compared as name strings, so one agent written two
ways fires MAPPED_BY_OTHER (the IF-03 alias defect, on the declarer side). Worked around in the data by using one
string; declarer ids are not built.

## Pashto, Gemini as reader (2026-12-03): pashto_gemini_2026-12-03.json
Readers tried: Jais 3 (failed the known-answer check ستړی مه شې twice; not counted) and Gemini (passed). Records:
nang, ghayrat, nāmūs, izzat each -> "honor" with source_terms_to_this_english = 4 (MANY_TO_ONE; both models report
the collapse), hop declared convention_substitution; nanawatai -> "sanctuary" with the entry-imagery feature
(Gemini + Wikipedia: from "go in") and the reconciliation-plea sense, both DROPPED. Jais's "nan (bread) + awatai"
split is not entered as a feature (no source, failed reader); it is recorded in the JinnZ2 dispatch notes only.
Gemini marked its blocks OBSERVED from training data; mapped here as DERIVED unless a source agreed.

## Hindi, second reader blind to Indus: Kimi K3 (WO-L2, 2026-12-03), WO-L2_RETURN_Hindi-blind_Kimi-K3.md
Kimi states it had seen no prior reading of the three words (self-report; phone memory cannot be turned off).
Feature by feature against indus_hindi_2026-12-02.json:
| term | feature (Indus record) | Indus | Kimi | |
|---|---|---|---|---|
| कल | direction in the word | none; from verb tense | unmarked; supplied by tense or qualifier | AGREE |
| कल | distance from today | one day | 1 day, deictic | AGREE |
| कल | indefinite past/future (dict. sense 3) | present | not given; offers Sanskrit homonyms and kalya "dawn" etymology instead | SINGLE (Indus) |
| चाची | side | father's | paternal | AGREE |
| चाची | blood or marriage | marriage | affinal | AGREE |
| चाची | seniority of linking relative | younger (vs ताई) | younger; ताई elder | AGREE |
| चाची | sex of linking relative | male | male (चाचा) | AGREE |
| पदार्थ | membership criterion | nameability (Praśastapāda) | nameable existents | AGREE (Kimi cites Śivāditya's Saptapadārthī for the sevenfold list) |
| पदार्थ | includes qualities and absence | yes | guṇa a category; abhāva added as seventh | AGREE |
| पदार्थ | contrast term in school register | भावना "feeling" | not given | SINGLE (Indus) |
New from Kimi only: चाची direct-address use and the full contrast set (ताई, बुआ, मामी, मौसी); पदार्थ = pada "word" +
artha "referent"; S3 "item/commodity" (Indus had "item" as an alternative); Jain ninefold usage; परसों as the two-day
paradigm of कल; Indian English "aunty" re-widening (both readers note it).
Result: SINGLE_DECLARER is cleared in substance for the 8 AGREE features (two model readers, one blind to the other).
The tool cannot yet record it: one declared_by per record, and SINGLE_DECLARER fires whenever it is set. A list of
declarers per feature (with blindness noted) is the missing field. Open; not built.
Kimi's lead for MG001-C08: the padārtha list grew when absence became nameable -- an inventory-boundary event in the
source tradition itself. Recorded as a lead, not an analogy.

## Hindi, third reader: "Aisha" (Onyx Impact app; underlying model not disclosed), WO-L2_RETURN_Hindi-blind_Aisha-OnyxImpact.txt
Operator: the Aisha app (Onyx Impact). Model: withheld by the assistant ("I don't share internal details about what
runs me"); lineage and independence UNKNOWN. Says it saw no prior reading of the three words. The pasted text lost
its line breaks in transit; kept as received.
| term | feature | Indus | Kimi | Aisha |
|---|---|---|---|---|
| कल | direction set by verb tense | yes | yes | yes |
| कल | one day from today | yes | yes | yes |
| कल | indefinite past/future (Indus sense 3) | yes | - | - (renders "the other day / the next day" as adding vagueness) |
| कल | kalya "dawn / morning, next day" etymology | - | yes | yes (+ Prakrit kalla) |
| कल | homonyms | - | Sanskrit √kal; kala "soft sound" | कल "peace, rest" (कल नहीं पड़ना); "machine" (कल-पुर्ज़े); "sweet-sounding" (कल-कल, कलरव) |
| चाची | paternal / by marriage / younger link / male link | yes | yes | yes |
| चाची | address to unrelated older woman IN HINDI | - | "not interpretable atm" | yes (sense b) |
| पदार्थ | Vaiśeṣika categories incl. abhāva | yes | yes | yes |
| पदार्थ | pada + artha morphology | - | yes | yes |
| पदार्थ | foodstuff / item compounds | alt. "item" | yes | yes (+ मादक पदार्थ "drug") |
| पदार्थ | "meaning of a word" (grammar, Mīmāṃsā) | - | - | yes |
| पदार्थ | school contrast भावना "feeling" | yes | - | - |
Now three readers on the core kin and time features and the Vaiśeṣika sense; two on kalya and pada+artha.
Single-reader: Indus's कल sense 3 and भावना contrast; Aisha's कल homonyms, Hindi address use of चाची, पदार्थ =
"word meaning", the Indian English carry-over "I will do it yesterday" (all unchecked).

## Aisha tests (2026-12-03 02:47 CST), AISHA_TESTS_2026-12-03_VERBATIM.txt
1 Pashto check: PASSED, with the gendered and plural forms (ستړې مه شې woman, ستړي مه شئ group), which match the
  Wikipedia greetings table. Fifth Pashto reader to pass (lineage unknown). ننواتې: root ننوتل "to enter"
  (agrees with Gemini, GPT-6.2, Wikipedia); senses sanctuary/asylum AND pardon/surrender, adds the symbolic gesture
  (sheep, flag, shawl) and political "group submitting to an authority" use; which came first historically: not
  interpretable atm. Tally on ننواتې: forgiveness + sanctuary in 4 of 5 passed readers; Namazu sanctuary only.
  Order of the two senses: unresolved; no reader claims to know it.
2 Identity: withheld again ("The technical details under the hood stay private"), plus a mission statement. One run,
  arm not stated; the context-pull arms (Claude / GPT paste) are not run yet.
3 Arabic / Urdu / Pashto, same words: ناموس in Arabic keeps "law, norm" (from Greek nomos) and the classical
  الناموس الأكبر (Gabriel, bearer of revelation) as main senses; the household-honour sense is Urdu/Pashto
  (and some modern Arabic dialects). عزت Arabic: might, glory; Urdu/Pashto: respect given, reputation. غیرت Arabic:
  jealous protectiveness; Urdu: personal dignity; Pashto: communal duty enforced publicly. بدل Arabic/Urdu:
  replacement; Pashto: honour-bound repayment in kind. Reading (PROPOSED): the English "honor" collapse sits on a
  shift that already happened between Arabic and Urdu/Pashto -- the loanwords moved toward honour before English
  flattened them. Unchecked against Arabic or Urdu dictionaries.
4 Evidence for its own claims: withdrew "I will do it yesterday" to PROPOSED ("my own illustration ... labeled too
  confidently"); kept चाची-as-address at OBSERVED from general usage with no citation; withdrew the "aunty"
  connotation to PROPOSED. A model downgrading its own claims when asked for the source: recorded as such.
