#!/bin/bash
# #1080 on dh610: the pinned code worktrees and the raw worktree (t5n, 2026-12-02)
set -euo pipefail
{
S=$HOME/Source
for p in c1080-main:57eda12c c1080-x2:10a5854f c1080-walk:73dcf243; do
  d=${p%%:*}; c=${p##*:}
  if [ ! -d "$S/$d" ]; then git -C "$S/choptuik-large-d" worktree add -q --detach "$S/$d" "$c"; fi
  echo "$d $(git -C "$S/$d" rev-parse --short=8 HEAD) dirty:$(git -C "$S/$d" status --porcelain | wc -l)"
done
RAWC=$S/choptuik-large-d-raw
git -C "$RAWC" fetch -q origin main
if [ ! -d "$S/raw-i1080" ]; then
  git -C "$RAWC" worktree add -q --no-checkout --detach "$S/raw-i1080" origin/main
  cd "$S/raw-i1080"
  git sparse-checkout set --no-cone '/*' '!/*/' '/*/README.md' '/I1080-dh610/'
  git checkout -q --detach origin/main
fi
cd "$S/raw-i1080"; echo "raw-i1080 $(git rev-parse --short=9 HEAD) folders $(ls -d */ | wc -l) I1080-dh610 exists: $(test -d I1080-dh610 && echo yes || echo no)"
exit
}
