Status: v0 holding registry, co-authored, 2026-11-30. Implemented: OSF-style records for pre-registrations (by pointer and hash) and gap reports for giving back to study authors; validator and hash verify. NOT established: that anything here is registered on OSF or sent to anyone. Nothing is sent by any tool; every record starts HELD.

# Registry (beside the library)

Two jobs, held here until the route for posting is worked out:

1. **Pre-registrations**: studies with a filed plan, pointed to by commit + sha256 and never copied. They can be registered on OSF later as-is.
2. **Giving back**: a gap found in someone else's study, drafted so it can go back to its authors as a lead, not a verdict.

```
registry.jsonl   one record per line
registry.py      check · verify REPO_ROOT (pointer hashes against a local clone) · selftest
```

## Record types

```
PREREG_POINTER   reg_id · title · repo · path · commit · sha256 · filed_by · filed_date ·
                 status_in_source · amends · osf{template, registered, osf_url} · outbound
GAP_REPORT       reg_id · target{doi/url, title, authors as listed, version read} ·
                 gap (one statement, scoped to what the study claimed) ·
                 evidence{quote VERBATIM, location, read_depth} ·
                 our_basis{fill_key / audit path / run, commit} · suggested_measurand ·
                 drafted{by, date} · outbound
outbound.state   HELD (default) · DRAFT_READY · SENT (a person: route, date, by) · NOT_SENDING (reason)
```

The OSF Preregistration template's sections map onto a filed plan: study information, design plan, sampling plan, variables, analysis plan, other. A pointer keeps the plan where it was filed; registering it on OSF later is a copy of a pinned file, so the hash shows it unchanged.

## Seeded (2026-11-30)

```
REG-IFR-PR-1..6        internet-forest-registry PREREG/PR-1..6, filed 2026-11-30, "filed, not run"
REG-IFR-PR-1_A1        the PR-1 amendment (committed before any fixture was generated, per that repo)
verify                 7 of 7 MATCH against internet-forest-registry @ 8b4ba57
```

## Added since

```
REG-ML-EIS-1           emotion-instrument-study/PLAN.md, filed 2026-12-29, not run (this repo)
```

## Gap reports drafted (all HELD; quotes verbatim from study-aperture audits @03bd201)

```
GR-ARX-2611.05459-01   login test: subscription access and site blocks not separable (§8 p.27)
GR-ARX-2611.05459-02   run-to-run chance variation between tools not measured
GR-W2011-01            posterior increase found, anterior decrease not observed
GR-M2000-01            volume correlated with training + driving time pooled together
```

## Gap reports not yet drafted (sources to draw from)

```
study-aperture examples/          power pose · reproducibility model · AAIW reversal · Arase May 2024
search/manual/                    evidence where a study leaves its own claim open
library/ gems                     a gem tagged with a gap in the source study
```
A gap report needs the verbatim passage it rests on. A gap from a title alone is not ready.

## Routes for giving back (open; the operator chooses)

```
OSF comment on the authors' project · OSF registration of our own follow-up study ·
journal comment or correspondence · email to the corresponding author · public review platform
```
