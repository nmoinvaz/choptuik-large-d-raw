#!/bin/bash
# #1107 amendment 15: C5 from the pinned seeds at n ~ -39.3 and -43.6 (pin320), once the seed march ends at e_stop.
# Per seed: homotopy --dry, C5 (cap 3 h; --soc 4 --strict10, c0 step 1e-11; bar 3 x (last term + band)), C5's control
# (series moved by 1e-5, must fail), C4 and its control (ddcentre, must fail). The two seeds side by side, 2 + 2.
{
cd /home/nathan/Source/choptuik-1107-qd2/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
P=$S/pin320
O=$S/qd
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=$O/real_D16x.json
X="nice -n 10 $PY negn_qd.py"
rec() { echo "$1 exit $2 $(date -u '+%Y-%m-%d %H:%M')" >> $O/checks.txt; }
t0=$(date +%s)
while systemctl --user is-active -q i1107-pin320b; do
  [ $(( $(date +%s) - t0 )) -gt 14400 ] && { rec c5f_wait 3; exit 3; }
  sleep 60
done
grep -q '"why": "e_stop"' $P/pin.log || { rec c5f_gate 1; exit 1; }
rec c5f_gate 0
git log --oneline -1 > $O/code15.txt
pick() { $PY -c "
import glob, sys, numpy as np
best = min(glob.glob('$P/pts/pin_*_z0.npz'), key=lambda f: abs(1 / (float(np.load(f)['eh']) + float(np.load(f)['el'])) - float(sys.argv[1])))
print(best)" $1; }
chain() {  # $1 label, $2 target n, $3 bar
  L=$1; ST=$(pick $2); echo "$L seed $ST" >> $O/c5f_seeds.txt
  mkdir -p $O/c5f
  $X homotopy --dry --state $ST --ks 320 --stages 0.25,0.3125,0.375,0.40625,0.4375,0.453125:6:6 > $O/c5f/dry_$L.txt 2>/dev/null
  timeout 3h $X solve $O/c5f --state $ST --ks 320 --series $SER --dbar $3 --procs 2 --jstep_c0 1e-11 --soc 4 --strict10 \
    --save_jac --tag c5f_$L > $O/c5f_$L.log 2>&1; c=$?; rec c5f_$L $c
  R=$O/c5f/pts/c5f_${L}_0000_z0.npz
  [ -f $R ] || return
  $X solve $O/c5f --state $R --ks 320 --series $SER --dbar $3 --judge_only --mutate series --series_shift 1e-5 \
    --tag c5fctl_$L > $O/c5fctl_$L.log 2>&1; rec c5fctl_$L $?
  [ $c = 0 ] || return
  $X lift $O/c4f --state $R --ks 320 --procs 2 --jstep_c0 1e-11 --tag c4f_$L > $O/c4f_$L.log 2>&1; rec c4f_$L $?
  $X lift $O/c4f --state $R --ks 320 --procs 2 --jstep_c0 1e-11 --mutate ddcentre --tag c4fctl_$L \
    > $O/c4fctl_$L.log 2>&1; rec c4fctl_$L $?
}
chain n39 -39.29 1.3e-6 & p1=$!
chain n43 -43.57 3.5e-7 & p2=$!
wait $p1 $p2
exit
}
