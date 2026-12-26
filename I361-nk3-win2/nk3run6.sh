#!/bin/bash
# the certificate of solution 3 at D = infinity: four commands, one after the other
O=/d/choptuik-361nk3-out; K=C:/Users/nathan/Source/nk3-keep; C=D:/choptuik-361nk3-out/third_56.json; P=/c/Users/nathan/Source/venv-i1239/Scripts/python.exe
export OPENBLAS_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_CORETYPE=Haswell PYTHONUNBUFFERED=1
B="--blk=101,103,102 --kappa=5,6,16"; cd /d/choptuik-361nk3/solver/inner_conv
one() { n=$1; shift; echo "$n start $(date -u +%H:%M)" >> $O/run.rc; "$P" third_361_run.py "$@" > $O/$n.log 2>&1; r=$?; echo "$n rc $r $(date -u +%H:%M)" >> $O/run.rc; return $r; }
echo "head $(git rev-parse HEAD) $(date -u '+%F %H:%M')" > $O/run.rc
one solve solve || exit 1
one solve_entry solve --mutate=entry && { echo "STOP: the control passed" >> $O/run.rc; exit 1; }
one inverse inverse $C $B --keep=$K || { echo "STOP" >> $O/run.rc; exit 1; }
one verify verify $C $B --keep=$K --probe=8 --out=D:/choptuik-361nk3-out/third.json
one shift verify $C $B --keep=$K --mutate=shift
one ctl_inverse verify $C $B --keep=$K --mutate=inverse
echo "nk3 end $(date -u '+%F %H:%M')" >> $O/run.rc
