#!/usr/bin/env bash
# sync_raw.sh "message": copy my runs into the sparse raw worktree and push.  Node folders keep only the states of the last M and J (all logs).
set -eu
O=/d/choptuik-1326s10-out; R=/d/choptuik-raw-1326s10; F=$R/I1326-s10-win2; PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
mkdir -p $F/start $F/controls $F/logs
cp -u $O/start/n1[01].txt $F/start/
cp -u $O/run/ctl_* $F/controls/ 2>/dev/null || true
cp -u $O/logs/*.log $F/logs/
cp -u $O/forecast.md $O/env.sh $O/cpu_time.py $O/cmp_states.py $O/pad.py $O/jtest.py $O/achain.py $O/ddcheck.py $O/sync_raw.sh $F/
for d in $O/run/*/; do
  n=$(basename $d); mkdir -p $F/$n
  for f in "$d"*.csv "$d"*.log "$d"*.rejected; do [ -f "$f" ] && cp -u "$f" $F/$n/; done
  case $n in
    nodes*) for f in "$d"*_M49_J210_a*.txt "$d"*_M49_J250_a*.txt "$d"*_M57_J*.txt "$d"*_M65_J*.txt; do [ -f "$f" ] && cp -u "$f" $F/$n/; done ;;
    *) for f in "$d"*.txt; do [ -f "$f" ] && cp -u "$f" $F/$n/; done; [ -d "$d"jshort ] && { mkdir -p $F/$n/jshort; cp -u "$d"jshort/*.txt $F/$n/jshort/; } ;;
  esac
done
cd $R
$PY -B make_index.py >/dev/null
git add I1326-s10-win2 INDEX.md
git diff --cached --quiet || git commit -q -m "I1326-s10-win2: $1"
git pull -q --rebase origin main || { $PY -B make_index.py && git add INDEX.md && GIT_EDITOR=true git rebase --continue; }
git push -q origin HEAD:main 2>/dev/null || { git pull -q --rebase origin main && git push -q origin HEAD:main; }
git log --oneline -1; du -sh $F
