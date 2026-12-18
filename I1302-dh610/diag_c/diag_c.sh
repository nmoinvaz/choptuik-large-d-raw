#!/bin/bash
# #1302 stage 2, control C failed: read U320's converged state on its stored plan and on a fresh plan
F=$HOME/Source/raw-1302/I1302-dh610/diag_c
Z=$HOME/Source/raw-1302/I1302-dh610/stage2/u320w56_D3.009156_M320.npz
PY=$HOME/Source/venv-prab-M/bin/python
cd $HOME/Source/t5-1302/hp
echo "input sha256 $(sha256sum "$Z" | cut -d' ' -f1)" > $F/checks.log
for n in stored plain; do
  extra=""; [ $n = stored ] && extra="--plan stored"
  echo "$n start $(date -u '+%Y-%m-%d %H:%M:%S')" >> $F/checks.log
  timeout 2h nice -n 10 $PY i1274/rii.py $F/chk_$n "$Z" --tilt --check_only --sigma 0 --threads 4 $extra > $F/chk_$n.log 2>&1
  rc=$?
  grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_$n.log | tail -n 3 >> $F/checks.log
  echo "$n exit $rc $(date -u '+%H:%M:%S')" >> $F/checks.log
done
