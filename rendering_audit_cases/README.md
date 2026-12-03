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

Gaps the first real case exposed (fixed in schema 1.0 before merge, same PR):
- who declared the features was not a field, so a single declarer looked like several renderers -> `declared_by`, SINGLE_DECLARER
- the declarer's prose being mapped into fields by someone else was invisible -> `schema_mapped_by`, MAPPED_BY_OTHER
- rendering features had no evidence/status, so Indus's own PROPOSED mark on "matter vs mind" had no slot
- the source unit's sense/register had no slot (पदार्थ: school-science vs classical sense) -> `source_sense`

Still not expressible (OPEN):
- a contested source analysis: sanngi- is a verb root (Sadock, Compton on the contrast) or a 'verb-like adjective' (Compton) or a quality name needing a copula (Dorais); one feature allows one source value, so the dispute sits as prose in a single value.
- one record cannot hold two renderings with different added features
("aunt" vs Indian English "aunty", which adds address to unrelated elders); a sense that narrowed inside
the source language over time (classical -> school पदार्थ) is recorded only as prose in `source_sense`.
