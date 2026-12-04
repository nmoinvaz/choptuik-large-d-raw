#!/bin/bash
# run_at.sh SHA [name,name,...]: the three mismatching entries of mutations_M.py's CHEAP, with its command lines, at commit SHA
# (git archive of solver/proof into a scratch dir). Prints "name exit OK|MISMATCH secs tail" and exits 0 always; 'caught' means exit 0.
SHA=$1; ONLY=${2:-fp_series_M3,fp_cdrop_M3,fp_series_M5}
REPO=${REPO:-$HOME/Source/choptuik-1158m2la}
SP=${SP:-/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad}
D=$SP/mutat/$(git -C $REPO rev-parse --short=8 $SHA); mkdir -p $D
[ -d $D/solver/proof ] || git -C $REPO archive $SHA solver/proof | tar -x -C $D
cd $D/solver/proof || exit 9
PY=${PY:-$HOME/Source/choptuik-large-d/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1
declare -A CMD=(
 [fp_series_M3]="fixed_point_M.py --M=3 --mutate=series"
 [fp_series_M5]="fixed_point_M.py --M=5 --mutate=series --r0=0.0622 --arg=5pi/16 --diag"
 [fp_cdrop_M3]="fixed_point_M.py --M=3 --mutate=cdrop")
for n in ${ONLY//,/ }; do
  t0=$(date +%s.%N)
  out=$(nice -n 10 $PY -u ${CMD[$n]} 2>&1); rc=$?
  t1=$(date +%s.%N)
  tail=$(printf '%s\n' "$out" | tail -1 | cut -c1-150)
  printf '%s %-13s exit %d %s (%.1f s) %s\n' "$(git -C $REPO rev-parse --short=8 $SHA)" $n $rc "$([ $rc = 0 ] && echo OK || echo MISMATCH)" $(echo "$t1 - $t0" | bc) "$tail"
done
