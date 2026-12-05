#!/bin/bash
# prediction test: the nov control at the excited centres below 1e-11 (r_c, the centre set's radius, is h-independent)
source ~/out1081/scripts/env.sh
RAW=$HOME/choptuik-large-d-raw
X1=$(jsonkey $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc1/ray.json x)
X2=$(jsonkey $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc2/ray.json x)
one() {
  local n=$1 x=$2 h=$3 d=$OUT/runs/$1 t0=$(date +%s)
  mkdir -p $d
  ( cd $NEW && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py ray --c1 --M=3 --h=$h --x=$x --runsdir=$d > $OUT/logs/ray_$n.log 2>&1; echo "exit $?" >> $OUT/logs/ray_$n.log; echo "wall $(( $(date +%s) - t0 )) s" >> $OUT/logs/ray_$n.log )
  local A="c1check --M=3 --h=$h --x=$x --runsdir=$d"
  ( cd $NEW && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py $A > $OUT/logs/c1_${n}_plain.log 2>&1; echo "exit $?" >> $OUT/logs/c1_${n}_plain.log )
  ( cd $NEW && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py $A --mutate=nov > $OUT/logs/c1_${n}_nov.log 2>&1; echo "exit $?" >> $OUT/logs/c1_${n}_nov.log )
  nice -n 10 $PY $OUT/scripts/scale_scan.py $n "$x" $h $d > $OUT/logs/scan_$n.txt 2>&1
}
one exc1_h13 "$X1" 1e-13 &
one exc2_h13 "$X2" 1e-13 &
one exc2_h12 "$X2" 1e-12 &
wait
