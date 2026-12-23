# Z2 at M = 7: tune, one full step at the tuned point, move there if the step is above 1e-8 (radius 0.10);
# then the same point at radius 0.12, started from the converged 0.10 harmonics
set -e
. $HOME/Source/out-1326y/run/env.sh
S=$HOME/Source/out-1326y/z2/m7
CM=$HOME/Source/choptuik-1326y/solver/proof/m7_zero_mp.py
get() { $PY -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(eval(sys.argv[2]))' "$@"; }
full() { $PY -u -B $CM run --M=7 --rho=$1 --xi1=$1 --mixed --modes=full --max_iters=1 --p=$2 --out=$3.json --log=$3.log; }
start=(--from=$S/v_r010.json)
P=$(cat $S/p_it3.txt); AW=(${(s:,:)P}); A=$AW[1]; w=$AW[2]
for n in 1 2 3 4; do
  T tune --M=7 --rho=0.10 --max_evals=20 --A=$A --w=$w $start --out=$S/w${n}_r010.json --log=$S/w${n}_r010.log
  Q=$(get $S/w${n}_r010.json '",".join(d["p_tuned"])')
  full 0.10 $Q $S/y${n}_r010
  step=$(get $S/y${n}_r010.json 'max(d["zero_full_step_outer"], d["zero_full_step_inner"])')
  echo "round $n: full step at the tuned point $step"
  [ $(get $S/y${n}_r010.json 'int(max(d["zero_full_step_outer"], d["zero_full_step_inner"]) <= 1e-8)') = 1 ] && break
  N=$(sed -n 's/^ *p_out = //p' $S/y${n}_r010.log | tr -d ' ' | tail -1); AW=(${(s:,:)N}); A=$AW[1]; w=$AW[2]
  start=(--p=$N)
done
T tune --M=7 --rho=0.12 --max_evals=20 --A=$A --w=$w --from=$S/w${n}_r010.json --out=$S/w_r012.json --log=$S/w_r012.log
Q=$(get $S/w_r012.json '",".join(d["p_tuned"])')
full 0.12 $Q $S/y_r012
