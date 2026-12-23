# tune M = 7 at the Newton iterate, then take one full step at the tuned point; $1 = radius
set -e
. $HOME/Source/out-1326y/run/env.sh
S=$HOME/Source/out-1326y/z2/m7
r=$1; t=r0${r#0.}
P=$(cat $S/p_it3.txt)
AW=(${(s:,:)P})
T tune --M=7 --rho=$r --max_evals=6 --A=$AW[1] --w=$AW[2] --p=$P --out=$S/v_$t.json --log=$S/v_$t.log
Q=$($PY -I -c 'import json,sys; d=json.load(open(sys.argv[1])); assert d["status"]=="converged", d["status"]; print(",".join(d["p_tuned"]))' $S/v_$t.json)
$PY -u -B $HOME/Source/choptuik-1326y/solver/proof/m7_zero_mp.py run --M=7 --rho=$r --xi1=$r --mixed --modes=full --max_iters=1 --p=$Q --out=$S/z_$t.json --log=$S/z_$t.log
