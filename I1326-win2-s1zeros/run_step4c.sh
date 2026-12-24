#!/usr/bin/env bash
# the refitted Kummer family at K 45 from the data's start x0 19+0.1j
cd /d/choptuik-s1zeros/solver/independent_second_zero || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/c/Users/nathan/Source/venv-t177/Scripts/python.exe
O=D:/choptuik-s1zeros-out
S=$O/step4/k45
D=$S/x0_19
mkdir -p $D
run() {
  local label=$1; shift
  echo "start $label $(date -u '+%F %T') $*" >> $D/exits.txt
  $PY -u third_zero.py "$@" > $D/$label.log 2>&1
  echo "$label exit $? $(date -u '+%F %T')" >> $D/exits.txt
}
for method in da lapl; do
  P="k45_${method}_kummer_x0_19"
  F="--method $method --family kummer --fit $S/fit_kummer.json --x0 19+0.1j --cache $O/cache --procs 4 --csv $D/third_zero_planted.csv --ncoef 23"
  run ${method}_in  planted $F --wp 1.187 --label ${P}_in  --out $D/${method}_in.json
  run ${method}_out planted $F --wp 1.23  --label ${P}_out --out $D/${method}_out.json
  if [ $method = da ]; then
    run ${method}_mut_wshift planted $F --wp 1.187 --mutate=wshift:0.005 --seeds 1,2,3 --label ${P}_mut_wshift
    run ${method}_mut_noise  planted $F --wp 1.187 --mutate=noise:1e-6 --seeds 1,2,3 --label ${P}_mut_noise
  fi
done
date -u '+%F %T' > $D/done
