#!/bin/bash
# D 4.25 control, then D 5.0 (inputs/list.txt), at M 96.
export PY=$HOME/Source/choptuik-main-0773/.venv/bin/python HP=$HOME/Source/choptuik-main-0773/hp LANES=1 THREADS=6 HOURS=2
export LIFT_ARGS="--kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7"
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170b
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170b
echo "rc $?" > pilot.exit
