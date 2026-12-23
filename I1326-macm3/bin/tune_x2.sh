#!/bin/sh
# usage: tune_x2.sh TAG START [extra m7_wind.py tune flags]; START is F7geo or F7zero (s2/x2start.json), or a record
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326x
TAG=$1 START=$2
shift 2
cd $HOME/Source/choptuik-1326x/solver/proof || exit 1
if [ -f "$START" ]; then from="--from=$START"; else
  from="--p=$($HOME/Source/venv-1274/bin/python -I -c 'import json,sys; print(",".join(json.load(open(sys.argv[1]))[sys.argv[2]]))' $O/s2/x2start.json $START)"; fi
caffeinate -is nice -n 19 $HOME/Source/venv-1274/bin/python -u m7_wind.py tune --A=${A:-3.4473057648190735} \
  --w=${W:-0.23084043623509043} "$from" --out=$O/m7x2/$TAG.json --log=$O/m7x2/$TAG.log "$@"
echo "exit $?"
