# Receipt -- Kimi RESILIENCE-02 package (zip, verbatim)

Landed 2026-12-02 by Perplexity at the user's request. Kimi has no write
access to this repository; the zip reached Perplexity as a chat attachment
from the user. Nothing in the zip was edited, re-packed or extracted into
the tree.

File
  OKComputer_Shared_attachments.zip
  163837 bytes
  sha256 cf389ba05a3375c074d36c2537c6deab0e34fb57bd41f844a07e725c9eb441ec

Recorded hash
  The same sha256 was recorded before this landing, in Perplexity's
  reconciliation record (branch perplexity/resilience-02-review, commit
  93b6f4580496da3f9847b3f82df759df0796cb27):
    experimental/instrument-dispatch/review/reviewer-perplexity/resilience-02-reconciliation-kimi/RECONCILIATION.md
    .../raw/kimi_package_verification.log
  The file here is byte-identical (cmp) to the attachment that was hashed.

Chain of custody, as recorded
  - Kimi (Moonshot AI, via OKComputer) -> the user -> Perplexity chat attachment.
  - Perplexity opened the zip at 2026-12-01T15:26:35Z, after its own
    RESILIENCE-02 commit 934a6b1 (2026-12-01T15:06:54Z).
  - Kimi's own registers record 2026-12-01T15:01:23Z; reviewer-reported,
    not verified here.
  - What the hash establishes: these bytes equal the bytes Perplexity
    received and checked. It does not establish authorship, the time Kimi
    produced them, or that nothing changed between Kimi and the user.

Contents (checked 2026-12-02, unchanged from the 2026-12-01 check)
  - 54 entries: 53 files under reviewer-kimi/resilience-02/ plus
    reviewer-kimi-resilience-02.tar.gz (tar sha256
    c7abe190306b00e7a3db94846db80f5a0e0e73180af44ccf6500c11034c25c84),
    whose contents equal the directory.
  - reviewer-kimi/resilience-02/SHA256SUMS: 52/52 OK on extraction.
  - Frozen target named inside: d7009efa285d16213b697de2a996ce2ed1de05ad.

To check
  sha256sum -c SHA256SUMS
  unzip -d /tmp/k OKComputer_Shared_attachments.zip
  (cd /tmp/k/reviewer-kimi/resilience-02 && sha256sum -c SHA256SUMS)

Not landed here
  - The pasted text "PR #50 -- KIMI RESILIENCE-02 PRELIMINARY
    RECONCILIATION ASSESSMENT" that came with the zip. It states no author
    and is not part of the zip.
  - An extracted copy. Extraction can be added later beside this file
    without changing the zip.

Status: record of receipt only. Not a review verdict. PR #50 stays on hold.
