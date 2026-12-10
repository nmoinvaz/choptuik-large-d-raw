#!/bin/bash
# The D 5.0 M 128 lift with --jac=dd and --ks=400 (the ks rule, desk/ks_rule_D5.0.md), resumed from the 13-call checkpoint of ../out/lift_D5.0.log; the pilot's options otherwise.
export PY=$HOME/Source/venv-1231c/bin/python HP=$HOME/Source/choptuik-1231c/hp LANES=1 THREADS=6 HOURS=14
export LIFT_ARGS="--kc=80 --ks=400 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 --jac=dd"
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c/ks400
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt; git -C $HP diff --cached --stat >> kernel.txt
mkdir -p snap
# a copy of every checkpoint file (either pass) each time it changes
( declare -A seen
  while :; do
    for f in $HP/data/lowD_states/lift1231*_D5.0000_M128*ckpt.npz; do
      [ -e "$f" ] || continue
      m=$(stat -c %Y.%N "$f")
      [ "${seen[$f]:-}" = "$m" ] && continue
      seen[$f]=$m; sleep 1; cp -p "$f" "snap/$(basename "${f%.npz}")_$(date -u +%H%M%S).npz"
    done
    sleep 1
  done ) &
SN=$!
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170c/ks400
echo "rc $? $(date -u '+%F %T')" >> step.exit
kill $SN
