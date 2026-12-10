#!/bin/bash
# The D 3.6 M 160 to 192 lift, the default f64 Jacobian and the start state's kc 100 and ks 250, no resume (desk/d3.6_M192.md).
export PY=$HOME/Source/venv-1231c/bin/python HP=$HOME/Source/choptuik-1231c/hp LANES=1 THREADS=6 HOURS=14
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c/d3.6
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt; git -C $HP diff --cached --stat >> kernel.txt
mkdir -p snap
# a copy of every checkpoint file (either pass) each time it changes
( declare -A seen
  while :; do
    for f in $HP/data/lowD_states/lift1231*_D3.6000_M192*ckpt.npz; do
      [ -e "$f" ] || continue
      m=$(stat -c %Y.%N "$f")
      [ "${seen[$f]:-}" = "$m" ] && continue
      seen[$f]=$m; sleep 1; cp -p "$f" "snap/$(basename "${f%.npz}")_$(date -u +%H%M%S).npz"
    done
    sleep 1
  done ) &
SN=$!
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170c/d3.6
echo "rc $? $(date -u '+%F %T')" >> step.exit
kill $SN
