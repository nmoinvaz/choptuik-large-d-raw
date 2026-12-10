#!/bin/bash
# The D 4.75 M 96 to 128 lift with --jac=dd and --ks=400, no resume (desk/ks400_D4.75.md); the options of the D 5.0 run otherwise.
export PY=$HOME/Source/venv-1231c/bin/python HP=$HOME/Source/choptuik-1231c/hp LANES=1 THREADS=6 HOURS=14
export LIFT_ARGS="--kc=80 --ks=400 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 --jac=dd"
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c/d4.75
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt; git -C $HP diff --cached --stat >> kernel.txt
mkdir -p snap
# a copy of every checkpoint file (either pass) each time it changes
( declare -A seen
  while :; do
    for f in $HP/data/lowD_states/lift1231*_D4.7500_M128*ckpt.npz; do
      [ -e "$f" ] || continue
      m=$(stat -c %Y.%N "$f")
      [ "${seen[$f]:-}" = "$m" ] && continue
      seen[$f]=$m; sleep 1; cp -p "$f" "snap/$(basename "${f%.npz}")_$(date -u +%H%M%S).npz"
    done
    sleep 1
  done ) &
SN=$!
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170c/d4.75
echo "rc $? $(date -u '+%F %T')" >> step.exit
kill $SN
