#!/usr/bin/env bash
# step 4 of the task at one order K of the sigma runs: run_step4.sh K PLANTED_NCOEFS DATA_NCOEFS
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
for fam in kummer arc; do
  F="--family $fam --fit $S/fit_$fam.json $C"
  run ${fam}_in  planted $F --wp 1.187 --ncoef $PN --label k${K}_${fam}_in  --out $S/${fam}_in.json
  run ${fam}_out planted $F --wp 1.23  --ncoef $PN --label k${K}_${fam}_out --out $S/${fam}_out.json
  run ${fam}_mut_wshift planted $F --wp 1.187 --mutate=wshift:0.005 --ncoef $PN --seeds 1,2,3 --label k${K}_${fam}_mut_wshift
  run ${fam}_mut_noise  planted $F --wp 1.187 --mutate=noise:1e-6 --ncoef $PN --seeds 1,2,3 --label k${K}_${fam}_mut_noise
done
for x0 in 19+0.1j 18.7+0.1j 19.3+0.1j; do
  run zero_$x0 zero --data $S/data --nodes 1.18,1.19,1.20 --x0 $x0 --ncoef $DN --cache $O/cache --procs 4 \
      --out $S/zero_$x0.json --csv $S/third_zero_results.csv --label k${K}_x0_$x0
done
date -u '+%F %T' > $S/done
