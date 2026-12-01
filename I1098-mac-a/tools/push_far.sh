#!/bin/bash
# #1098 (coordinator, 2026-12-01): one push of a live far-point folder LV/REL to the raw repository's main. The commit is
# built in a fresh no-checkout worktree of LV whose index is origin/main's tree plus REL's files (git add
# --ignore-removal), so neither the live folder nor the rest of the clone is touched while a job writes there. Files of
# 90 MB or more are skipped and listed. Retries five times on a moved main (fetch, then rebuild on the new tree).
#     push_far.sh LV REL MSG
{
LV=$1; REL=$2; MSG=$3
[ -d "$LV/$REL" ] && [ -n "$MSG" ] || { echo "usage: push_far.sh LV REL MSG"; exit 1; }
git -C "$LV" fetch -q origin || exit 2
WT=$(mktemp -d "$HOME/Source/rawpushfar.XXXX") || exit 2
git -C "$LV" worktree add -q --no-checkout --detach "$WT" origin/main || exit 2
cd "$WT" || exit 2
(cd "$LV" && find "$REL" -type f -size +90M) | sed 's/^/skipped, 90 MB or more: /'
(cd "$LV" && find "$REL" -type f ! -size +90M) | while IFS= read -r f; do
  mkdir -p "$(dirname "$f")" && cp -p "$LV/$f" "$f"
done
rc=3
for i in 1 2 3 4 5; do
  git reset -q --soft origin/main && git read-tree origin/main && git add --ignore-removal -- "$REL" || break
  if git diff --cached --quiet; then echo "nothing new in $REL"; rc=0; break; fi
  git commit -qm "$MSG" || break
  if git push -q origin HEAD:main; then echo "pushed $(git rev-parse --short=9 HEAD): $(git show --stat --format= HEAD | tail -1)"; rc=0; break; fi
  sleep 30; git fetch -q origin
done
cd "$LV" && git worktree remove --force "$WT"
exit $rc
}
