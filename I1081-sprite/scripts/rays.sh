#!/bin/bash
# C^1 rays (ray --c1) for the h-scan and requirement (d): <name> <x> <h>, then c1check plain / nov / nov --c1tol=1e-11 on each
source ~/out1081/scripts/env.sh
RAW=${RAW:-$HOME/choptuik-large-d-raw}
X1=$(jsonkey $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc1/ray.json x)
X2=$(jsonkey $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc2/ray.json x)
one() {  # one <name> <x> <h>
  local n=$1 x=$2 h=$3 d=$OUT/runs/$1 t0=$(date +%s)
  mkdir -p $d
  ( cd $NEW && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py ray --c1 --M=3 --h=$h --x=$x --runsdir=$d > $OUT/logs/ray_$n.log 2>&1; echo "exit $?" >> $OUT/logs/ray_$n.log; echo "wall $(( $(date +%s) - t0 )) s" >> $OUT/logs/ray_$n.log )
  local A="c1check --M=3 --h=$h --x=$x --runsdir=$d"
  for v in "" "--mutate=nov" "--mutate=nov --c1tol=1e-11"; do
    local k=$(echo "$v" | tr -d ' =-' | sed 's/mutatenov/nov/;s/c1tol/_c1tol/')
    ( cd $NEW && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py $A $v > $OUT/logs/c1_${n}_${k:-plain}.log 2>&1; echo "exit $?" >> $OUT/logs/c1_${n}_${k:-plain}.log )
  done
}
one exc1_h9  "$X1" 1e-9 &
one exc2_h9  "$X2" 1e-9 &
one fund_h11 "$P3" 1e-11 &
one fund_h13 "$P3" 1e-13 &
wait
one fund_h9  "$P3" 1e-9 &
wait
