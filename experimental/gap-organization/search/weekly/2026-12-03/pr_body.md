**INCOMPLETE RUN: 94 job(s) NOT_RUN.** The workflow fails this run on purpose; the candidates below come from the jobs that ran. A NOT_RUN job is not "searched": its languages are NOT_RUN in search_log.json, and nothing here says those sources found nothing.

| source | reason | jobs NOT_RUN |
|---|---|---|
| openalex | OPENALEX_BUDGET_CAP | 94 |

30 language slot(s) CANDIDATES_PARTIAL: candidates were found there while another source for the same language was NOT_RUN (search_log.json: sources_run / sources_not_run per language). Their NOT_RUN jobs are counted in the table above.

---

Weekly gap search 2026-11-19 … 2026-12-03. PROPOSED, unreviewed. Nothing here is FILLED; the loop writes CANDIDATE only.

```
records 120 · jobs 1768 · NOT_RUN 94 · candidates 238 on 38 records
language states {"CANDIDATES": 26, "CANDIDATES_PARTIAL": 30, "NOT_RUN": 51, "SEARCHED_NONE_FOUND": 33, "UNSEARCHED-RELIABLY": 431}
OpenAlex RUN · preflight OK · requests 0 · est $0.0 (cap 0 requests = $0.0)
```

Review: `report.md` in this folder (candidates per gap). Record decisions in `experimental/gap-organization/search/audit.jsonl` (one JSON line: candidate_id, fill_key, decision FILLED|PARTIAL|reject|MEASURED_ABSENT, by, date, reason, opens_next).
Read depth is SNIPPET/ABSTRACT, so CANDIDATE is the ceiling until someone reads the work.
