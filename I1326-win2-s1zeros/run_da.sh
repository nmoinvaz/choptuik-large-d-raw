#!/usr/bin/env bash
# planted truth for --method da (forecast.md, "Estimator change"): three families, in, outside and two mutations
cd /d/choptuik-s1zeros/solver/independent_second_zero || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/c/Users/nathan/Source/venv-t177/Scripts/python.exe
O=D:/choptuik-s1zeros-out
S=$O/step_da
mkdir -p $S
[ -e $S/done ] && mv $S/done $S/done.before_$(date -u +%H%M%S)
run() {  # label, then third_zero.py planted's arguments
  local label=$1; shift
  echo "start $label $(date -u '+%F %T') $*" >> $S/exits.txt
  $PY -u third_zero.py planted --method da "$@" --label $label --cache $O/cache --procs 4 --out $S/$label.json \
      --csv $S/third_zero_planted.csv > $S/$label.log 2>&1
  echo "$label exit $? $(date -u '+%F %T')" >> $S/exits.txt
}
for fx in kummer:19+0.1j arc:19+0.1j arcq:19.6+0j; do
  fam=${fx%:*}; x0=${fx#*:}
  run da_${fam}_in  --family $fam --x0 $x0 --wp 1.187
  run da_${fam}_out --family $fam --x0 $x0 --wp 1.23
done
for fx in kummer:19+0.1j arc:19+0.1j arcq:19.6+0j; do
  fam=${fx%:*}; x0=${fx#*:}
  run da_${fam}_mut_wshift --family $fam --x0 $x0 --wp 1.187 --mutate=wshift:0.005 --ncoef 17,23 --seeds 1,2,3
  run da_${fam}_mut_noise  --family $fam --x0 $x0 --wp 1.187 --mutate=noise:1e-6 --ncoef 17,23 --seeds 1,2,3
done
date -u '+%F %T' > $S/done
