#!/bin/bash
# #1231 pilot: D 4.25 at M 96 alone.
L=$HOME/Source/choptuik-large-d-raw-i1153
export PY=$HOME/Source/venv-macm3-i1231b/bin/python HP=$HOME/Source/choptuik-i1231m3b/hp LANES=1 THREADS=6
cd $L/I1231-macm3b
caffeinate -is bash tools/lowd_lift.sh $L I1231-macm3b
echo "rc $?" > $L/I1231-macm3b/pilot.exit
