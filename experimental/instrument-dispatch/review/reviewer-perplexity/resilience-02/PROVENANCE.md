# RESILIENCE-02 provenance

Reviewer: Perplexity (Computer), task https://www.perplexity.ai/computer/tasks/454d2f38-5cde-4297-bc45-86661ed4603c
Work order: user-attached RESILIENCE-02 order (file pasted_text_1796136584.txt, 682 lines), received 2026-12-01.
Status of PR #50: OPEN, HOLD MERGE. Nothing was merged.

## Frozen target

Frozen SHA: d7009efa285d16213b697de2a996ce2ed1de05ad (HANDOFF GROK-02, 2026-12-01T14:03:01Z).
It contains RESILIENCE-01 (1c85f6078c4d5582a3073704d545cf8e1c58c1c6) and the Grok handoff, and nothing from Manus or Kimi.
Starting revision of RESILIENCE-01: 79e775c7d171fa5bf74a34ca64b1299109537074.
Branch head when this work began: dbb7fbf4e576b0556e215f27c0a57ca7a714f050. It adds 6 files, all under reviewer-chatgpt/resilience-response-01/. I did not investigate that commit as a target.
ChatGPT's comparison of 79e775c..d7009ef is reproduced: 2 commits, 33 files changed, 32 added, 1 modified (REVIEW_ORDER_2.md, +2/-0), 2462 insertions, 0 deletions (R02-F39).

## Timeline (UTC, 2026-12-01)

14:50:01  t0. Context pre-registration written before any clone or memory call (raw/preregistration/H0_preregistration.txt).
~14:58   H1 availability register: prior records listed but not read (H1_availability.txt).
R phase  The reconstruction derivations were written before I read the correction files or RESILIENCE_01.md (R1_derivations_before_corrections.txt). Those files were hashed (R_freeze.sha256). The hash check passes at packaging time.
14:59:18 T phase started (T_start.txt). I then read the historical record, the past session and the PR comments.
The Manus and Kimi results were not opened at any point.

## Prior exposure recorded

- During R, I had already read fixtures/ar_expected.json (the original expectations) and the provenance.py docstring, which states the AR-01 correction.
- After R, I saw the PR #50 comments, including my own earlier CHECK at dbb7fbf.
- The platform injected a learned-context summary whose origin cannot be inspected. It is listed as UNKNOWN in MEMORY_PROVENANCE.json.

## Environment

Python 3.14.8, git, Linux 6.1.155. Offline runs used `unshare -rn`. SIMULATORS_PATH was unset. No CPU-timing tool was available, so effort is recorded as wall-clock time only.
All new probes use the Python standard library only. They run on temporary copies, never on the repository.

## Independence

This reviewer is the same system that wrote RESILIENCE-01 in session 43d44462. The only thing that separates the two is the procedure: pre-registration, derivations frozen before the corrections were read, and hash freezing. Reviewer independence is not established (UC-03, U-10).
