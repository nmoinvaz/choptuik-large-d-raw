#!/bin/bash
# #1146: the stop rule on each far point with an M 48 tail past h13, and its three controls. ROOT = the raw-data repository's
# root (the logs at the commit named in README.md); logs are written beside this script.
{
ROOT=${1:?ROOT}; H=$(cd "$(dirname "$0")" && pwd)
A=10000:48:I1098-dh170/ladder/D10000/tail_a
B=20000:48:I1098-mm5/ladder/D20000/tail+I1098-mm5/ladder/D20000/tail_nk
E=50000:48:I1098-mm5/ladder/D50000/tail
: > $H/stop_rule_exits.txt
for t in A B E; do
  case $t in A) set -- $A $B $E;; B) set -- $B $A $E;; E) set -- $E $A $B;; esac
  D=${1%%:*}
  nice -n 10 python3 $H/stop_rule.py $ROOT "$@" > $H/stop_rule_D$D.log 2>&1
  echo "D $D rule exit $? (0)" >> $H/stop_rule_exits.txt
  for m in slow planted drop_last; do
    nice -n 10 python3 $H/stop_rule.py $ROOT "$@" --mutate=$m > $H/control_${m}_D$D.log 2>&1
    echo "D $D control $m exit $? (0: fired, or not applicable) $(tail -1 $H/control_${m}_D$D.log)" >> $H/stop_rule_exits.txt
  done
done
exit
}
