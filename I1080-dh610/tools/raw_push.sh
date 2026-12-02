#!/bin/bash
# push a snapshot of I1080-dh610 from a separate worktree of the raw repository (the live folder in ~/Source/raw-i1080 is
# only read): raw_push.sh "commit message"
set -euo pipefail
{
LIVE=$HOME/Source/raw-i1080
PUSH=$HOME/Source/raw-i1080-push
RAWC=$HOME/Source/choptuik-large-d-raw
git -C "$RAWC" fetch -q origin main
if [ ! -d "$PUSH" ]; then
  git -C "$RAWC" worktree add -q --no-checkout --detach "$PUSH" origin/main
  cd "$PUSH"
  git sparse-checkout set --no-cone '/*' '!/*/' '/*/README.md' '/I1080-dh610/'
fi
cd "$PUSH"
git checkout -q --detach origin/main
rsync -a "$LIVE/I1080-dh610/" I1080-dh610/
python3 make_index.py > /dev/null
git add I1080-dh610 INDEX.md
if git diff --cached --quiet; then echo "nothing to push"; exit 0; fi
git commit -q -m "$1"
git pull -q --rebase origin main
git push -q origin HEAD:main
git log -1 --format='pushed %h %s'
exit
}
