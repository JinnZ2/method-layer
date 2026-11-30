**INCOMPLETE RUN: 117 job(s) NOT_RUN.** The workflow fails this run on purpose; the candidates below come from the jobs that ran. A NOT_RUN job is not "searched": its languages are NOT_RUN in search_log.json, and nothing here says those sources found nothing.

| source | reason | jobs NOT_RUN |
|---|---|---|
| openalex | OPENALEX_BUDGET_CAP | 117 |

---

Weekly gap search 2026-08-30 … 2026-11-29. PROPOSED, unreviewed. Nothing here is FILLED; the loop writes CANDIDATE only.

```
records 17 · jobs 553 · NOT_RUN 117 · candidates 104 on 14 records
language states {"CANDIDATES": 5, "NOT_RUN": 74, "UNSEARCHED-RELIABLY": 37}
OpenAlex RUN · preflight OK · requests 0 · est $0.0 (cap 0 requests = $0.0008)
```

Review: `report.md` in this folder (candidates per gap). Record decisions in `experimental/gap-organization/search/audit.jsonl` (one JSON line: candidate_id, fill_key, decision FILLED|PARTIAL|reject|MEASURED_ABSENT, by, date, reason, opens_next).
Read depth is SNIPPET/ABSTRACT, so CANDIDATE is the ceiling until someone reads the work.
