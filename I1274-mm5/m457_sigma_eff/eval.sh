#!/bin/bash
# m457: check-only evaluations, one at a time, 4 threads, nice 10 (jobm3.sh), from the worktree choptuik-1274m
F=$HOME/Source/raw-1274/I1274-mm5/m457_sigma_eff
S=$HOME/Source/i1274-scratch
export HPDIR=$HOME/Source/choptuik-1274m/hp
R=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
run() { # name path
  echo "$1 start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/eval.log
  bash $S/jobm3.sh $F/chk_$1.log i1274/rii.py $F/chk_$1 "$2" --tilt --check_only --sigma 0 --plan stored --threads 4
  echo "$1 exit $? $(date -u '+%H:%M:%S')" >> $F/eval.log
}
for n in z_base z_wlate z_wlate_x1000; do run $n $F/$n.npz; done
~/Source/venv-1274/bin/python -I $F/verdict.py $F > $F/verdict_12.out 2>&1
echo "control check rc $? $(date -u '+%H:%M:%S')" >> $F/eval.log
if grep -q "CONTROL FAILED" $F/verdict_12.out; then echo "stop: control failed" >> $F/eval.log; exit 3; fi
for n in z_step z_wearly; do run $n $F/$n.npz; done
for n in z_wlate_nop1 z_wlate_p1only z_wearly_nop1 z63_wlate z55_wearly; do run $n $F/$n.npz; done
run z63_base $R/W63/nh3089375h22w_D3.008938_M320.npz
run z55_base $R/W55/nh3091875h22w_D3.009187_M320.npz
~/Source/venv-1274/bin/python -I $F/verdict.py $F > $F/verdict.out 2>&1
echo "done $(date -u '+%H:%M:%S')" >> $F/eval.log
