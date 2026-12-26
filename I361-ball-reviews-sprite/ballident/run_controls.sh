#!/bin/zsh
# every plain command and its mutation of ball_ident_check.py; one line per run: exit code and the last line
cd ~/wballident/solver/inner_conv
export OMP_NUM_THREADS=1
C=~/in361b/centre_36_m131.json
CACHE=${CACHE:-~/outballrev2/flat/flat.npz}
run() {
  local t0=$(date +%s)
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python ball_ident_check.py "$@" > /tmp/ctl_one.out 2>&1 )
  local rc=$?
  echo "exit $rc | ball_ident_check.py $* | $(tail -1 /tmp/ctl_one.out) | $(( $(date +%s) - t0 )) s"
}
for m in "" --mutate=exponent --mutate=shrink --mutate=energy --mutate=nowendel; do run dyson $m; done
for m in "" --mutate=nu --mutate=sign; do run jordan $m; done
for m in "" --mutate=weakA --mutate=noB --mutate=halfmoment; do run moments $C $m; done
for m in "" --mutate=halfexp; do run weights $m; done
for m in "" --mutate=nu; do run exactmodes $C $m; done
for m in "" --mutate=big; do run crop $C $m; done
for m in "" --mutate=keepweight; do run flatdom $C $m; done
for m in "" --mutate=samecircle; do run circle_pilot $C --J=80 --N=101 --K=256 $m; done
for m in "" --mutate=samecircle; do run circle_run $C $CACHE --J=80 --N=101 --K=400 $m; done
echo done
