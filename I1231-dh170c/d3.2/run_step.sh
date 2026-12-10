#!/bin/bash
# D 3.2 M 320 pilot, resumed from I1231-dh170's pass-1 checkpoint (iteration 12), ks 400, default f64 Jacobian (desk/d3.2_M320_pilot.md)
export PY=$HOME/Source/choptuik-1157/.venv/bin/python HP=$HOME/Source/choptuik-1157/hp LANES=1 THREADS=6 HOURS=14
export LIFT_ARGS="--ks=400"
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c/d3.2
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt; git -C $HP diff --cached --stat >> kernel.txt
mkdir -p snap
# a copy of every checkpoint file (either pass) each time it changes
( declare -A seen
  while :; do
    for f in $HP/data/lowD_states/lift1231*_D3.2000_M320*ckpt.npz; do
      [ -e "$f" ] || continue
      m=$(stat -c %Y.%N "$f")
      [ "${seen[$f]:-}" = "$m" ] && continue
      seen[$f]=$m; sleep 1; cp -p "$f" "snap/$(basename "${f%.npz}")_$(date -u +%H%M%S).npz"
    done
    sleep 1
  done ) &
SN=$!
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170c/d3.2
echo "rc $? $(date -u '+%F %T')" >> step.exit
kill $SN
