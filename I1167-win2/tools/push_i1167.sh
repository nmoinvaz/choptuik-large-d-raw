#!/bin/bash
# push_i1167.sh "message": copies /d/choptuik-i1098-raw-live/I1167-win2 into the push worktree /d/choptuik-i1157-raw-push (sparse) and
# pushes it linear (pull --rebase, up to 5 tries). Never a force push.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
MSG=${1:-"I1167-win2: results"}
SRC=/d/choptuik-i1098-raw-live/I1167-win2; WT=/d/choptuik-i1157-raw-push
PY=${PY:-/c/Users/nathan/Source/venv-main1157/Scripts/python.exe}
LOG=/d/choptuik-i1098-logs/i1167_push.log
mkdir -p /d/choptuik-i1098-logs
cd $WT || exit 1
# the sparse rules of the worktree name /I1167-win2/ (set once with MSYS_NO_PATHCONV=1; without it git bash turns the pattern into a path under C:/Program Files/Git)
mkdir -p $WT/I1167-win2
cp -a $SRC/. $WT/I1167-win2/
$PY make_index.py > /dev/null
git add INDEX.md I1167-win2
if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
git commit -qm "$MSG"
ok=0
for i in 1 2 3 4 5; do
  if git pull -q --rebase origin main && git push -q origin HEAD:main; then ok=1; break; fi
  sleep 60
done
echo "$(date -u +%H:%M:%S) $(git rev-parse --short=9 HEAD) ok=$ok $MSG" | tee -a $LOG
[ $ok = 1 ]
