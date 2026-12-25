#!/bin/bash
# pushraw.sh "title": copies the logs, scripts and states here into the raw-data worktree and pushes; deletes nothing
set -e
P=~/Source/raw-1328l-push F=I1328-large-dh610
cd $P; git fetch -q origin; git checkout -q --detach origin/main
mkdir -p $F; rsync -a --max-size=90M ~/Source/out-1328d/{log,st,jobs,scratch,forecast.md,progress.md,reading.md,README.md} $F/
rsync -a ~/Source/out-1328d/*.sh $F/
python3 make_index.py; git add --sparse $F INDEX.md; git commit -q -m "$F: $1"
[ -z "$(git diff --name-only --diff-filter=D origin/main HEAD)" ] || { echo "refusing: a deletion"; exit 4; }
for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && break; done
git log --oneline -1; git status -sb | head -3
