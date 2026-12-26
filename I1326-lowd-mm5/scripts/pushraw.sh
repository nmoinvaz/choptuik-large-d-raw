# pushraw.sh MESSAGE: copies this task's output into the sparse raw worktree and pushes it as one new commit
set -e
cd ~/Source/out-rt3low/raw-lowd; F=I1326-lowd-mm5; A=~/Source/out-lowd; B=~/Source/out-rt3low
git fetch -q origin main; git checkout -q --detach origin/main
mkdir -p $F/series/s3/states $F/rt/n9 $F/tests $F/scripts
cp $A/README_raw.md $F/README.md
cp $A/s3/walk.jsonl $A/s3/solver.log $F/series/s3/
for p in $A/s3/states/s3_D[5-9]*.txt; do b=$(basename $p); case $b in s3_D8.8_*|s3_D9.4_*) continue;; esac; [ -e $F/series/s3/states/$b.gz ] || gzip -9 -c $p > $F/series/s3/states/$b.gz; done
cp $A/*.log $F/tests/; cp $B/tc/*.log $B/t73/*.log $F/tests/ 2>/dev/null || true
cp $B/n9/*.log $F/rt/n9/; for p in $B/n9/[0-9]*.rts; do cp $p $F/rt/n9/; done
cp $A/*.sh $A/*.py $B/rtw.sh $B/j[1-9].sh $F/scripts/
if [ -d $B/rtwalk ]; then rsync -a --exclude 'pre_*' --exclude 'from*' --exclude M256 $B/rtwalk $F/rt/; fi
mkdir -p $F/rt/rtwalk/s3/M256; for f in 3.0021 3.0019 3.0017 refused_3.0017; do for e in rts log; do [ -e $B/rtwalk/s3/M256/$f.$e ] && cp $B/rtwalk/s3/M256/$f.$e $F/rt/rtwalk/s3/M256/; done; done; true
for q in quad cone sigma tau kc deep kick kick3 s4c64 s4d7 s4d9 s4sv dh370; do rsync -a --exclude __pycache__ --exclude "pre_*" --exclude "x*.rts" $B/$q $F/rt/; done
cp $B/lane*.sh $B/rw3*.sh $B/*.log $F/scripts/
if find $F -size +90M -print | grep .; then exit 1; fi
python3 make_index.py > /dev/null; n=$(git diff --numstat -- INDEX.md | awk '{print $1+$2}'); [ "${n:-0}" -le 2 ] || { echo "INDEX.md: $n lines change, not pushed"; exit 1; }
git add $F INDEX.md; git commit -q -m "$F: $1"; git push -q origin HEAD:main; git log -1 --format='%h %s'; du -sh $F | cut -f1
