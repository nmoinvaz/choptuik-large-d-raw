#!/bin/bash
# usage: pushraw.sh "title"  -- copies the run's files into I1326-s5low-dh610 of the push clone, commits, rebases, pushes
set -u
T=$1; [ ${#T} -gt 72 ] && { echo "title too long"; exit 2; }
O=/home/nathan/Source/out-1326s5low; P=/home/nathan/Source/raw-1326s5low-push; F=I1326-s5low-dh610
cd $P || exit 1
git fetch -q origin && git checkout -q --detach origin/main || exit 1
git sparse-checkout add '/*/README.md' || exit 1
mkdir -p $F/walk $F/step2
rsync -a $O/forecast.md $O/README.md $O/REPORT.md $O/RESUME.md $O/j_rate.log $O/chain.py $O/chain2.py $O/pad.py $O/pushraw.sh $F/ 2>/dev/null
rsync -a --exclude '*.in' --exclude '*.part' --exclude '*.rejected' $O/walk/ $F/walk/ --exclude bin
for W in walk49 walk14 walk17 walk12 walk18 walk19 walk20 walk21 walk125 walk08 walk07 check2; do
  [ -d $O/$W ] || continue
  mkdir -p $F/$W/states
  rsync -a $O/$W/walk.jsonl $O/$W/walk.log $O/$W/solver.log $O/$W/threads $O/$W/jcheck.jsonl $O/$W/jcheck.log $F/$W/ 2>/dev/null
  for n in $(jq -r '.states[2]' $O/$W/walk.jsonl 2>/dev/null); do rsync -aL $O/$W/states/$n $F/$W/states/ 2>/dev/null; done
done
rsync -a $O/atest/atest.py $O/atest/atest*.log $O/atest/solver.log $F/walk14/ 2>/dev/null
rsync -a $O/check2/check2.py $O/check2/check2*.log $F/check2/ 2>/dev/null
rsync -a $O/table_*.log $F/ 2>/dev/null
rsync -a $O/loo_explain.py $O/loo_explain.log $O/loo_order.py $F/ 2>/dev/null
rsync -a --include '*/' --include '*.jsonl' --include 'solver.log' --include '*.log' --include '*_M41_J170_a0.065.txt' --exclude '*' $O/step2/ $F/step2/
python3 make_index.py >/dev/null || exit 1
N=$(git diff --numstat INDEX.md | awk '{print $1+$2}'); N=${N:-0}
[ "$N" -gt 4 ] && { echo "INDEX.md changes $N lines (more than two rows): not pushed with the folder"; git checkout -q origin/main -- INDEX.md; }
git add $F INDEX.md
git diff --cached --quiet && { echo "nothing to commit"; exit 0; }
DEL=$(git diff --cached --diff-filter=D --name-only); [ -n "$DEL" ] && { echo "refusing deletions: $DEL"; git reset -q --hard origin/main; exit 4; }
git commit -q -m "$T" || exit 1
for i in 1 2 3 4 5; do
  git fetch -q origin && git rebase -q origin/main || { echo "rebase failed"; exit 1; }
  git push -q origin HEAD:main && { git log -1 --format='pushed %h %an <%ae> %s'; exit 0; }
  sleep 3
done
echo "push failed"; exit 1
