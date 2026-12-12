#!/bin/bash
# #1272 M = 5 at radius 0.15 with hier_nb's recipe (--pretune --schur --predict --floor), restarted from its own end point
# until A and w move by less than 1e-7 (at most 6 rounds). Usage: loop_m5.sh TAG A W X [SEED]
S=<g3>
PY=$HOME/venv-i1021nb/bin/python
cd $HOME/Source/choptuik-large-d/solver/inner_stokes || exit 2
tag=$1; A=$2; W=$3; X=$4; seed=${5:+--seed=$5}
for k in 0 1 2 3 4 5; do
  pre=""; [ $k -eq 0 ] && pre="--pretune"
  log=$S/m5p_${tag}_$k.log
  timeout 3600 nice -n 10 $PY -u hier_nb.py 5 $A $W --x=$X $seed --xi1=0.15 $pre --schur --predict --floor --procs 2 --verbose=2 > $log 2>&1
  rc=$?
  out=$($PY - "$log" "$A" "$W" <<'PY'
import re, sys
t = open(sys.argv[1]).read()
z = re.findall(r"ZERO M 5: A ([0-9.]+)\s+w/w_inf ([0-9.]+)", t)
xs = re.findall(r"x \[([^\]]*)\]", t)
if not z or not xs:
    print("FAIL"); sys.exit()
A, W = z[-1]; x = [s.strip() for s in xs[-1].split(",")]
d = max(abs(float(A) - float(sys.argv[2])), abs(float(W) - float(sys.argv[3])))
print(A, W, ",".join(x[2:]), f"{d:.2e}")
PY
)
  echo "$tag round $k rc $rc $(date -u +%H:%M): $out" >> $S/progress.txt
  set -- $out
  [ "$1" = FAIL ] && exit 1
  A=$1; W=$2; X=$3
  python3 -c "import sys; sys.exit(0 if float('$4') < 1e-7 else 1)" && exit 0
done
