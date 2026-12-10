#!/bin/bash
# The D 5.0 M 128 lift of the dh170c pilot on the old build (main 435c8639, multidouble 6.10.0); same options as ../run_step.sh.
export PY=$HOME/Source/venv-main-1210/bin/python HP=$HOME/Source/choptuik-main-1210/hp LANES=1 THREADS=6 HOURS=14
export LIFT_ARGS="--kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7"
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c/old1210
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt
mkdir -p snap
( last=""; while :; do f=$HP/data/lowD_states/lift1231_p1_D5.0000_M128_ckpt.npz; m=$(stat -c %Y.%N "$f" 2>/dev/null); if [ -n "$m" ] && [ "$m" != "$last" ]; then last=$m; sleep 1; cp -p "$f" "snap/ckpt_$(date -u +%H%M%S).npz"; fi; sleep 1; done ) &
SN=$!
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170c/old1210
echo "rc $? $(date -u '+%F %T')" >> step.exit
kill $SN
