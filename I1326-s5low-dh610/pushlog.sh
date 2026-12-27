#!/bin/bash
# usage: pushlog.sh "title"  -- copies log/ of the run (no series .txt states) into I1326-s5low-dh610/log of the push clone, commits, rebases, pushes
set -u
T=$1; [ ${#T} -gt 72 ] && { echo "title too long"; exit 2; }
O=/home/nathan/Source/out-1326s5low; P=/home/nathan/Source/raw-1326s5low-push; F=I1326-s5low-dh610
cd $P || exit 1
git fetch -q origin && git checkout -q --detach origin/main || exit 1
git sparse-checkout add '/*/README.md' || exit 1
mkdir -p $F/log/st
rsync -a --exclude 'st' --exclude '*.part' $O/log/ $F/log/
rsync -a --exclude '*.txt' $O/log/st/ $F/log/st/
rsync -a $O/pushlog.sh $F/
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
done
echo "push failed"; exit 1
