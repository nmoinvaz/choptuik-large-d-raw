#!/bin/bash
# rawpush.sh MSG DIRGLOB...: copy logs and scripts, add the finished lift dirs (globs under scan/full/lift), commit and push the raw repo
MSG=$1; shift
S=~/Source/rawpush.1326d/I1326-dh370/scan; cd $S
cp -n ~/Source/out-1326d/logs/* logs/ 2>/dev/null; cp ~/Source/out-1326d/logs/lift_all.log logs/; cp ~/Source/out-1326d/{rtable.py,kchain.sh,dfree.sh,th_M4.py,free.sh,rawpush.sh,kc_check.py,ratios.py,ratio_start.py,rsolve.sh,lift.sh,solve.sh} . 2>/dev/null
for L in logs/*; do :; done
cd ~/Source/rawpush.1326d
find I1326-dh370/scan -type f | tr 'A-Z' 'a-z' | sort | uniq -d | head -2
git add I1326-dh370/scan/README.md I1326-dh370/scan/start_errors.tsv I1326-dh370/scan/wn5_list.txt I1326-dh370/scan/walk5.py I1326-dh370/scan/loo.py I1326-dh370/scan/ok_check.sh I1326-dh370/scan/logs I1326-dh370/scan/*.sh I1326-dh370/scan/*.py
for g in "$@"; do git add I1326-dh370/scan/full/lift/$g; done
git reset -q I1326-dh370/scan/logs/solve_M48_k*_D8.5.log 2>/dev/null
[ -n "$EXCL" ] && git reset -q I1326-dh370/scan/full/lift/$EXCL I1326-dh370/scan/logs/solve_${EXCL%/*}*.log 2>/dev/null
python3 make_index.py > /dev/null; git add INDEX.md
git commit -qm "$MSG" && git pull -q --rebase origin main && git push -q origin HEAD:main; git log --oneline -1
