#!/bin/bash
# pushraw.sh "title": copies the logs, scripts and states here into the raw-data worktree and pushes; deletes nothing
set -e
P=~/Source/raw-1328l-push F=I1328-large-dh610
cd $P; git fetch -q origin; git checkout -q --detach origin/main
mkdir -p $F; rsync -a --max-size=90M ~/Source/out-1328d/{log,st,jobs,scratch,bench,forecast.md,progress.md,reading.md,README.md} $F/
rsync -a ~/Source/out-1328d/*.sh $F/
git show HEAD:INDEX.md > ~/Source/out-1328d/index_base.md; python3 make_index.py > /dev/null; cp INDEX.md ~/Source/out-1328d/index_made.md
python3 ~/Source/out-1328d/index_row.py $F ~/Source/out-1328d/index_base.md ~/Source/out-1328d/index_made.md INDEX.md
git add --sparse $F INDEX.md; git commit -q -m "$F: $1"
[ "$(git diff --numstat origin/main HEAD -- INDEX.md | cut -f2)" -le 1 ] 2>/dev/null || [ -z "$(git diff --numstat origin/main HEAD -- INDEX.md)" ] || { echo "refusing: INDEX.md loses rows"; exit 4; }
[ -z "$(git diff --name-only --diff-filter=D origin/main HEAD)" ] || { echo "refusing: a deletion"; exit 4; }
for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && break; done
git log --oneline -1; git status -sb | head -3
