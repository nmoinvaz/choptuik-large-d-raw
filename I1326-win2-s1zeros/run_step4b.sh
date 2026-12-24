#!/usr/bin/env bash
# step 4 at one order K, both methods: run_step4b.sh K PLANTED_NCOEFS DATA_NCOEFS
# snapshot the partial files, refit both families, planted truth with the fitted parameters, then the data
cd /d/choptuik-s1zeros/solver/independent_second_zero || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/c/Users/nathan/Source/venv-t177/Scripts/python.exe
RAW=/d/choptuik-large-d-raw/I1326-win2-s1z
O=D:/choptuik-s1zeros-out
K=$1; PN=$2; DN=$3
n=$(( (K - 1) / 2 + 1 ))
S=$O/step4/k$K
mkdir -p $S/data
[ -e $S/done ] && mv $S/done $S/done.before_$(date -u +%H%M%S)
for w in 1.18 1.19 1.20; do
  [ -e $S/data/sigF_w${w}_*.partial.json ] || cp $RAW/sigF_w${w}_*.partial.json $S/data/ || exit 8
  have=$(jq .k_done $S/data/sigF_w${w}_*.partial.json)
  [ "$have" -ge "$K" ] || { echo "w $w has k_done $have < $K" >> $S/exits.txt; exit 7; }
done
run() {  # label, then third_zero.py's arguments
  local label=$1; shift
  echo "start $label $(date -u '+%F %T') $*" >> $S/exits.txt
  $PY -u third_zero.py "$@" > $S/$label.log 2>&1
  echo "$label exit $? $(date -u '+%F %T')" >> $S/exits.txt
}
for fam in kummer arc; do
  run fit_$fam fit --family $fam --data $S/data --ncoef $n --out $S/fit_$fam.json
done
C="--cache $O/cache --procs 4 --csv $S/third_zero_planted.csv"
# method family fit x0: the refitted Kummer family's zero and arcq's sit near 19.6, the arc's near 19
for m in da:kummer:kummer:19.6+0j da:arc:arc:19+0.1j da:arcq:arc:19.6+0j lapl:kummer:kummer:19.6+0j lapl:arc:arc:19+0.1j; do
  IFS=: read -r method fam fit x0 <<< "$m"
  P="k${K}_${method}_${fam}"
  F="--method $method --family $fam --fit $S/fit_$fit.json --x0 $x0 $C"
  run ${method}_${fam}_in  planted $F --wp 1.187 --ncoef $PN --label ${P}_in  --out $S/${method}_${fam}_in.json
  run ${method}_${fam}_out planted $F --wp 1.23  --ncoef $PN --label ${P}_out --out $S/${method}_${fam}_out.json
  if [ $method = da ]; then
    run ${method}_${fam}_mut_wshift planted $F --wp 1.187 --mutate=wshift:0.005 --ncoef $PN --seeds 1,2,3 --label ${P}_mut_wshift
    run ${method}_${fam}_mut_noise  planted $F --wp 1.187 --mutate=noise:1e-6 --ncoef $PN --seeds 1,2,3 --label ${P}_mut_noise
  fi
done
for method in da lapl; do
  for x0 in 19+0.1j 18.7+0.1j 19.3+0.1j 19.6+0j; do
    label=k${K}_x0_$x0; [ $method = da ] && label=k${K}_da_x0_$x0
    run zero_${method}_$x0 zero --method $method --data $S/data --nodes 1.18,1.19,1.20 --x0 $x0 --ncoef $DN \
        --cache $O/cache --procs 4 --out $S/zero_${method}_$x0.json --csv $S/third_zero_results.csv --label $label
  done
done
date -u '+%F %T' > $S/done
