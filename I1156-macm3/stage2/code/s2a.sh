#!/bin/bash
# #1156 stage 2, follow-up (a): the double-double module in its float64 mode (ELL_DD_F64=1) at D 20.043653, dx 2e-4,
# width 1, under #358's driver unchanged: the vacuum guard (A = 1e-10), then the bisection (--tol=1e-13, cap 43200 s).
# macbook-air-m3, one thread, nice 10; stop rule: the driver's cap, and an alarm 600 s past it (3600 s for the guard).
#   s2a.sh PY
{
PY=$1
cd "$HOME/Source/i1156-probe/stage2/s2a" || exit 1
EV=../code/p358_evolve_v4.py
export ELL_DD_F64=1 NUMBA_NUM_THREADS=1
echo "s2a start $(date -u '+%Y-%m-%d %H:%M:%S') on $(hostname) ELL_DD_F64=$ELL_DD_F64 threads $NUMBA_NUM_THREADS"
shasum -a 256 ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV" 2>/dev/null || sha256sum ../code/ell_collapse_dd.py ../matter_dd/ell_collapse.py "$EV"
p=g_f64mode_D20.0437_dx0.0002
perl -e 'alarm shift; exec @ARGV or die' 3600 nice -n 10 "$PY" "$EV" ../matter_dd 18.043653 "$p" --dx=0.0002 \
  --single=1e-10 > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"
p=s2a_f64mode_D20.0437_dx0.0002_w1
perl -e 'alarm shift; exec @ARGV or die' 43800 nice -n 10 "$PY" "$EV" ../matter_dd 18.043653 "$p" --dx=0.0002 \
  --width=1 --tol=1e-13 --cap=43200 > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"
echo "s2a end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
