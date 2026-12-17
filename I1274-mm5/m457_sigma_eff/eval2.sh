#!/bin/bash
# m457 scale ladder: starts when eval.sh has ended (same flags and logging as eval.sh)
F=$HOME/Source/raw-1274/I1274-mm5/m457_sigma_eff
S=$HOME/Source/i1274-scratch
export HPDIR=$HOME/Source/choptuik-1274m/hp
while kill -0 $1 2>/dev/null; do sleep 5; done
run() {
  echo "$1 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/eval.log
  bash $S/jobm3.sh $F/chk_$1.log i1274/rii.py $F/chk_$1 "$2" --tilt --check_only --sigma 0 --plan stored --threads 4
  echo "$1 exit $? $(date -u '+%H:%M:%S')" >> $F/eval.log
}
for n in z_wlate_e1 z_wlate_e2 z_wlate_e3 z_wlate_e4 z_wlate_nop1_e1 z_wlate_nop1_e2 z_wlate_nop1_e3 z_wlate_nop1_e4; do run $n $F/$n.npz; done
echo "ladder done $(date -u '+%H:%M:%S')" >> $F/eval.log
