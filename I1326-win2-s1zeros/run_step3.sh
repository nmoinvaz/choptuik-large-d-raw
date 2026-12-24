#!/usr/bin/env bash
# step 3 of the task: planted truth for the third zero; each command's exit code goes to step3/exits.txt
cd /d/choptuik-s1zeros/solver/independent_second_zero || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/c/Users/nathan/Source/venv-t177/Scripts/python.exe
O=D:/choptuik-s1zeros-out
S=$O/step3
CSV=$S/third_zero_planted.csv
run() {  # label, then third_zero.py planted's arguments
  local label=$1; shift
  echo "start $label $(date -u '+%F %T') $*" >> $S/exits.txt
  $PY -u third_zero.py planted "$@" --label $label --cache $O/cache --procs 4 --out $S/$label.json --csv $CSV > $S/$label.log 2>&1
  echo "$label exit $? $(date -u '+%F %T')" >> $S/exits.txt
}
for fam in kummer arc; do
  run ${fam}_in  --family $fam --wp 1.187
  run ${fam}_out --family $fam --wp 1.23
done
for fam in kummer arc; do
  run ${fam}_mut_wshift --family $fam --wp 1.187 --mutate=wshift:0.005 --ncoef 23,27 --seeds 1,2,3
  run ${fam}_mut_noise  --family $fam --wp 1.187 --mutate=noise:1e-6 --ncoef 23,27 --seeds 1,2,3
done
date -u '+%F %T' > $S/done
