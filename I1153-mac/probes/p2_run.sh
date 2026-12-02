#!/bin/bash
# #1153 probe 2 on the Mac: one process, nice 10. The tilted march through the valley segment on the D 3.04315 and
# 3.04335 states (arg 1: the scratch inputs); on 3.04315 the control (the chart term dropped, must fail), the baseline
# without tilt, and the end error's cause: rtol 1e-13, half the tilt, a wider tilt, and the M 384 state.
{
PY=$HOME/venv-314/bin/python
P=$(cd "$(dirname "$0")" && pwd)
O=$P/../p2
mkdir -p "$O"
IN=$1
S315=$IN/lowD343_D3.043150_M320.npz
one() {  # label state args...
  l=$1; st=$2; shift 2
  nice -n 10 "$PY" "$P/p2_tilt_segment.py" "$st" "$O/$l.json" "$@" > "$O/$l.log" 2>&1
  echo "p2 $l exit $? $(date -u '+%H:%M:%S')"
}
echo "p2 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one tilt_D3.043150 "$S315"
one tilt_D3.043350 "$IN/lowD343_D3.043350_M320.npz"
one nochart_D3.043150 "$S315" --mutate=nochart
one notilt_D3.043150 "$S315" --A=0
one tilt_rtol1e-13_D3.043150 "$S315" --rtol=1e-13
one tilt_halfA_D3.043150 "$S315" --A=7.25e-4
one tilt_kappa2_D3.043150 "$S315" --kappa=2
one tilt_D3.043150_M384 "$IN/lowD343_D3.043150_M384.npz"
one notilt_D3.043150_M384 "$IN/lowD343_D3.043150_M384.npz" --A=0
exit
}
