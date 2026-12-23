set -e
. $HOME/Source/out-1326y/run/env.sh
S=$OUT/z2
T locate $N5 --start=4.943895244,1.357279046 --from=$S/m5loc/e6.json --dir=$S/m5loc_b --iters=20 --cap=0.05 --tol=1e-7
