#!/bin/bash
# push_main1157.sh "message": copies /d/choptuik-i1098-raw-live/I1157-win2 into its own push worktree /d/choptuik-i1157-raw-push
# (sparse; the D 100000 pushes use /d/choptuik-i1098-raw-push, not this one) and pushes it linear (pull --rebase, up to 5 tries).
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
MSG=${1:-"I1157-win2: bits-main"}
SRC=/d/choptuik-i1098-raw-live/I1157-win2; WT=/d/choptuik-i1157-raw-push
PY=${PY:-/c/Users/nathan/Source/venv-main1157/Scripts/python.exe}
LOG=/d/choptuik-i1098-logs/i1157_push.log
mkdir -p /d/choptuik-i1098-logs $WT/I1157-win2
cp -a $SRC/. $WT/I1157-win2/
cd $WT || exit 1
$PY make_index.py > /dev/null
git add INDEX.md I1157-win2
if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
git commit -qm "$MSG"
ok=0
for i in 1 2 3 4 5; do
  if git pull -q --rebase origin main && git push -q origin HEAD:main; then ok=1; break; fi
  sleep 60
done
echo "$(date -u +%H:%M:%S) $(git rev-parse --short=9 HEAD) ok=$ok $MSG" | tee -a $LOG
[ $ok = 1 ]
