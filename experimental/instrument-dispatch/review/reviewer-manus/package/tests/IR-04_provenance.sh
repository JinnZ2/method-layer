#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
export SIMULATORS_PATH=/home/ubuntu/independent_review/Simulators
ML=/home/ubuntu/independent_review/method-layer
SIM=/home/ubuntu/independent_review/Simulators
TARGET=4d62424d0f8b81ecb02b55be6587334afcdcd784
DEP=b40dfdee8ee70310c62b712d8c2dc5c172c3f30e
printf 'UTC=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
printf 'PYTHON '; python3 -B --version
printf 'PLATFORM '; uname -srmo
printf 'SIMULATORS_PATH=%s\nPYTHONDONTWRITEBYTECODE=%s\n' "$SIMULATORS_PATH" "$PYTHONDONTWRITEBYTECODE"
for repo in "$ML" "$SIM"; do
    printf '\nREPO=%s\nHEAD=' "$repo"
    git -C "$repo" rev-parse HEAD
    printf 'STATUS_BEGIN\n'
    git -C "$repo" status --porcelain
    printf 'STATUS_END\n'
    printf 'PYCACHE_PATHS_BEGIN\n'
    find "$repo" -name '__pycache__' -print
    printf 'PYCACHE_PATHS_END\n'
done
while IFS= read -r rel; do
    printf '\nREVIEWED_SOURCE method-layer@%s %s\n' "$TARGET" "$rel"
    printf 'GIT_BLOB_SHA256 '; git -C "$ML" show "$TARGET:$rel" | sha256sum
    printf 'WORKTREE_SHA256 '; sha256sum "$ML/$rel"
done <<'EOF'
experimental/instrument-dispatch/WORK_ORDER.md
experimental/instrument-dispatch/revalidation.py
experimental/instrument-dispatch/registry.py
experimental/instrument-dispatch/dispatcher.py
experimental/instrument-dispatch/envelope.py
experimental/instrument-dispatch/locate.py
EOF
for rel in claim-record/record.py claim-record/frames.py; do
    printf '\nREVIEWED_NATIVE_SOURCE Simulators@%s %s\n' "$DEP" "$rel"
    printf 'GIT_BLOB_SHA256 '; git -C "$SIM" show "$DEP:$rel" | sha256sum
    printf 'WORKTREE_SHA256 '; sha256sum "$SIM/$rel"
done
printf '\nIMPORTED_NOT_REVIEWED_SOURCE Simulators@%s sheet-structure-scan/no_severity.py\n' "$DEP"
git -C "$SIM" show "$DEP:sheet-structure-scan/no_severity.py" | sha256sum
while IFS= read -r rel; do
    printf '\nLOADED_FRAME_METADATA Simulators@%s %s\n' "$DEP" "$rel"
    printf 'GIT_BLOB_SHA256 '; git -C "$SIM" show "$DEP:$rel" | sha256sum
    printf 'WORKTREE_SHA256 '; sha256sum "$SIM/$rel"
done < <(git -C "$SIM" ls-tree -r --name-only "$DEP" claim-record/frames)
printf '\nGOVERNING_ORDER_BLOB method-layer@cb900b5a26ff06b6c7febf4a9b37fd64e0139854 experimental/instrument-dispatch/review/REVIEW_ORDER_2.md\n'
git -C "$ML" show cb900b5a26ff06b6c7febf4a9b37fd64e0139854:experimental/instrument-dispatch/review/REVIEW_ORDER_2.md | sha256sum
printf '\nBASELINE_TEMPORAL_SOURCE_HASH_ONLY_NOT_EXECUTED method-layer@9bdf54c6bdf63141eb0d1882ddd0742242f4e6af\n'
git -C "$ML" show 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af:experimental/instrument-dispatch/revalidation.py | sha256sum
printf '\nBASELINE_TO_TARGET_TEMPORAL_SOURCE_DIFF_ONLY\n'
git -C "$ML" diff 9bdf54c6bdf63141eb0d1882ddd0742242f4e6af "$TARGET" -- experimental/instrument-dispatch/revalidation.py
printf '\nARTIFACT_SHA256\n'
sha256sum /home/ubuntu/independent_review/tests/IR-04_temporal.py /home/ubuntu/independent_review/tests/IR-04_temporal.initial.py /home/ubuntu/independent_review/tests/IR-04_provenance.sh /home/ubuntu/independent_review/evidence/IR-04_temporal.raw.log /home/ubuntu/independent_review/evidence/IR-04_temporal.initial.raw.log
printf '\nUTC_END=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
