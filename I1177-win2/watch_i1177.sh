#!/bin/bash
# watch the two #1177 points: every 5 min look for a "job rc" line (either point) or low headroom; every 30 min push the folders to the raw repository
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
SRC=/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/rerun
WT=/d/choptuik-i1157-raw-push
LOG=/c/Users/nathan/Source/i1177-run/watch.log
last=0
seen=""
push() {
  mkdir -p $WT/I1177-win2/rerun
  cp -a $SRC/. $WT/I1177-win2/rerun/ 2>/dev/null
  cd $WT || return
  git add I1177-win2 2>/dev/null
  git diff --cached --quiet && return
  git commit -qm "I1177-win2: the rerun's two points in progress ($(date -u +%H:%M) UTC)"
  for i in 1 2 3; do git pull -q --rebase origin main && git push -q origin HEAD:main && break; sleep 30; done
  echo "$(date -u +%H:%M:%S) pushed $(git rev-parse --short=9 HEAD)" >> $LOG
}
while true; do
  now=$(date +%s)
  if [ $((now - last)) -ge 1800 ]; then push; last=$now; fi
  for D in 259.903 259.0; do
    l=$(grep "^job rc" $SRC/D$D/job.log 2>/dev/null | tail -1)
    if [ -n "$l" ] && [[ "$seen" != *"$D"* ]]; then seen="$seen $D"; push; echo "EVENT: D $D: $l"; exit 0; fi
  done
  head=$(tail -1 /c/Users/nathan/Source/i1177-run/commit.log 2>/dev/null | grep -o "headroom_GB=[0-9.]*" | cut -d= -f2)
  if [ -n "$head" ] && awk -v h="$head" 'BEGIN { exit !(h < 12) }'; then echo "EVENT: commit headroom $head GB"; exit 0; fi
  sleep 300
done
