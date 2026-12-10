#!/bin/bash
# D 3.125 M 384: resume of I1231-dh170's pass-2 checkpoint (it 8, |F| 1.4e-27) so that the driver's floor rule ends the pass and writes the record (desk/d3.125_M384.md)
export PY=$HOME/Source/choptuik-1157/.venv/bin/python HP=$HOME/Source/choptuik-1157/hp LANES=1 THREADS=6 HOURS=14
unset LIFT_ARGS
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c/d3.125
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt; git -C $HP diff --cached --stat >> kernel.txt
mkdir -p snap
( declare -A seen
  while :; do
    for f in $HP/data/lowD_states/lift1231*_D3.1250_M384*ckpt*.npz; do
      [ -e "$f" ] || continue
      m=$(stat -c %Y.%N "$f")
      [ "${seen[$f]:-}" = "$m" ] && continue
      seen[$f]=$m; sleep 1; cp -p "$f" "snap/$(basename "${f%.npz}")_$(date -u +%H%M%S).npz"
    done
    sleep 1
  done ) &
SN=$!
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170c/d3.125
echo "rc $? $(date -u '+%F %T')" >> step.exit
kill $SN
