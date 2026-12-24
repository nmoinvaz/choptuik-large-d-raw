#!/bin/bash
# publish.sh MESSAGE: copy the walk's states and logs into the push worktree's I1326-ladder/high, commit and push
set -euo pipefail
O=$HOME/Source/out-1326hi; P=$HOME/Source/raw-1326hi; H=$P/I1326-ladder/high
cd $P
git fetch -q && git checkout -q --detach origin/main
mkdir -p $H/logs
cp $O/README_raw.md $H/README.md
for d in fourth_77 fourth_q9 fourth_kf9 fifth_kf9 fifth_kf11 fifth_M48 fifth_q9 fourth_M48 fourth_M64 restart restart_1e-4 restart_mutate third third_250b third_kf13 third_left fourth fifth fourth_plain fifth_plain old/fourth_tail; do
  s=$O/$d; [ $d = third_left ] && s=$O/old/third_left
  [ -d $s ] && mkdir -p $H/$d && rsync -a --exclude __pycache__ $s/ $H/$d/
done
mkdir -p $H/rows_old && cp $O/rows_old/*.csv $H/rows_old/
cp $O/run/*.log $O/run/*.txt $O/run/*.sh $O/run/*.py $O/forecast.md $O/run/quot*.json $H/logs/
mkdir -p $H/scratch && rsync -a --exclude __pycache__ $O/scratch/ $H/scratch/
[ -z "$(find $H -size +90M)" ] || { echo "a file over 90 MB"; exit 1; }
git add --sparse I1326-ladder/high
git commit -qm "I1326-ladder/high: $1"
git pull -q --rebase origin main
git push -q origin HEAD:main
git log --oneline -1
