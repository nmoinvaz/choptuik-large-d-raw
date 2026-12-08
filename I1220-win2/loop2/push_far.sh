#!/bin/bash
# push_far.sh (raw I1098-mac-a/tools, f1e9c20ac) adapted for win2's raw clone: that clone is a sparse checkout without
# I1220-win2, so git add needs --sparse; and git worktree remove fails on Windows (open handles), so one fixed
# no-checkout worktree is reused and only newer files are copied into it. One push of LV/REL to the raw repository's main.
#     push_far.sh LV REL MSG
{
LV=$1; REL=$2; MSG=$3
[ -d "$LV/$REL" ] && [ -n "$MSG" ] || { echo "usage: push_far.sh LV REL MSG"; exit 1; }
git -C "$LV" fetch -q origin || exit 2
WT=$HOME/Source/rawpush1220
[ -d "$WT" ] || git -C "$LV" worktree add -q --no-checkout --detach "$WT" origin/main || exit 2
cd "$WT" || exit 2
(cd "$LV" && find "$REL" -type f -size +90M) | sed 's/^/skipped, 90 MB or more: /'
(cd "$LV" && find "$REL" -type f ! -size +90M) | while IFS= read -r f; do
  [ -f "$f" ] && [ ! "$LV/$f" -nt "$f" ] && continue
  mkdir -p "$(dirname "$f")" && cp -p "$LV/$f" "$f"
done
rc=3
for i in 1 2 3 4 5; do
  git reset -q --soft origin/main && git read-tree origin/main && git add --sparse --ignore-removal -- "$REL" || break
  if git diff --cached --quiet; then echo "nothing new in $REL"; rc=0; break; fi
  git commit -qm "$MSG" || break
  if git push -q origin HEAD:main; then echo "pushed $(git rev-parse --short=9 HEAD): $(git show --stat --format= HEAD | tail -1)"; rc=0; break; fi
  sleep 30; git fetch -q origin
done
exit $rc
}
