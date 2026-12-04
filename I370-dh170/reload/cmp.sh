#!/bin/bash
# base vs port: logs after dropping the worktree names, traceback line numbers and wall-clock figures; JSON leaf by leaf.
O=$(dirname $0)
norm() { sed -E 's#/home/[^ ]*/choptuik-370(base)?/#W/#g; s/line [0-9]+/line N/g; s/[0-9]+(\.[0-9]+)? s\b/T s/g; s/\[[0-9]+ s\]/[T s]/g' "$1"; }
for n in $(cut -d' ' -f1 $O/base/exits.txt); do
  rb=$(grep "^$n " $O/base/exits.txt | cut -d' ' -f2); rp=$(grep "^$n " $O/port/exits.txt | cut -d' ' -f2)
  if diff <(norm $O/base/$n.log) <(norm $O/port/$n.log) > $O/diff_$n.txt; then l=same; else l="DIFFERS ($(wc -l < $O/diff_$n.txt) lines)"; fi
  j="-"
  if [ -f $O/base/$n.json ] && [ -f $O/port/$n.json ]; then j=$(python3 $O/../m3_cmp/cmp_json.py $O/base/$n.json $O/port/$n.json | head -1); fi
  echo "$n | exit base $rb port $rp | log $l | json $j"
done
