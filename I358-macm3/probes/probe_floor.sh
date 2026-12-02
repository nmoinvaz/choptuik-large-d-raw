#!/bin/bash
# #358 premise probe: is status 2 (the step floor, 1e-3 of 0.3 dx) a collapse at large D? Status-2 runs rerun with
# the floor at 1e-5 and 1e-7: D 14 near threshold (the control's bisection), and the last status-2 amplitude of each
# scan at D 20.043653, 30.068824, 40.020065 and 60.001952. Two processes at nice 10; each command capped at 900 s
# (perl's alarm: this machine has no timeout command).
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
cd "$W/probes" || exit 1
echo "floor start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # n prefix floor amplitudes
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" p358_evolve_v3.py "$W/matter" "$1" "$2" --dx=4e-4 \
    --floor="$3" --single="$4" > "$2.log" 2>&1
  echo "$2 exit $? $(date -u '+%H:%M:%S')"
}
for f in 1e-5 1e-7; do
  ( one 58.001952 fl_D60_f$f $f 1.4551915228366853e-12
    one 38.020065 fl_D40_f$f $f 2.44140625e-05
    one 28.068824 fl_D30_f$f $f 0.000390625
    one 18.043653 fl_D20_f$f $f 0.0015625
    one 12 fl_D14_f$f $f 0.003325085623146151,0.0033250856229642524 ) &
done
wait
echo "floor end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
