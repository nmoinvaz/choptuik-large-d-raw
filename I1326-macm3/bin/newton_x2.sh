#!/bin/sh
# usage: newton_x2.sh TAG REC MODES ITERS [extra m7_zero_mp.py flags]; starts at the tuned harmonics of REC
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326x
P=$HOME/Source/venv-1274/bin/python
TAG=$1 REC=$2 MODES=$3 ITERS=$4
shift 4
cd $HOME/Source/choptuik-1326x/solver/proof || exit 1
p=$($P -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(",".join(d.get("p_tuned") or d["history"][-1]["p_out"]))' $REC) || exit 1
caffeinate -is nice -n 19 $P -u m7_zero_mp.py run --M=7 --p=$p --modes=$MODES --max_iters=$ITERS \
  --out=$O/m7x2/$TAG.json --log=$O/m7x2/$TAG.log "$@"
echo "exit $?"
