#!/bin/bash
# push_raw.sh "message": copy out-1326s5's runs into I1326-fifth-dh170 of a worktree of the raw clone, index, commit, push
O=/home/nathan/Source/out-1326s5; WT=/home/nathan/Source/choptuik-large-d-raw-1326s5; F=I1326-fifth-dh170
cd $WT || exit 9
git fetch -q origin && git checkout -q --detach origin/main || exit 9
mkdir -p $F/s $F/runs
for d in $O/*/; do n=$(basename $d); case $n in in|scripts|target) continue;; esac; mkdir -p $F/s/$n; rsync -a --exclude='*.J.npz' --exclude='*.failed*.npz' $d $F/s/$n/; done
rsync -a $O/scripts/ $F/runs/scripts/; cp $O/forecast.md $O/env.sh $O/push_raw.sh $O/build.log $F/runs/ 2>/dev/null; cp $O/*.log $F/runs/ 2>/dev/null; cp $O/*.sh $F/runs/ 2>/dev/null; cp $O/chk/ks_all.jsonl $O/chk/control.json $F/runs/ 2>/dev/null
[ -f $O/README.md ] && cp $O/README.md $F/README.md
find $F -type f -size +90M | grep . && { echo "file over 90 MB"; exit 7; }
python3 make_index.py || echo "make_index exit $?"
git add $F INDEX.md; git commit -q -m "$F: ${1:-update}" || { echo nothing; exit 0; }
git pull -q --rebase origin main 2>&1 | tail -1
git push -q origin HEAD:refs/heads/main 2>&1 | tail -2; git log --oneline -1
