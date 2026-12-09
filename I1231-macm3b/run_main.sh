#!/bin/bash
# #1231: all six D, M 96,128,160, two lanes.
L=$HOME/Source/choptuik-large-d-raw-i1153
export PY=$HOME/Source/venv-macm3-i1231b/bin/python HP=$HOME/Source/choptuik-i1231m3b/hp LANES=2 THREADS=3 HOURS=24
export LIFT_ARGS="--kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7"
cd $L/I1231-macm3b
caffeinate -is bash tools/lowd_lift.sh $L I1231-macm3b
echo "rc $?" > $L/I1231-macm3b/main.exit
