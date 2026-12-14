#!/bin/bash
# t5's order after 08:00 UTC (#1153): when W1 (D 3.010875) has converged with a Delta miss (|Delta - Delta0| > 1e-6), start the second
# start W1b from the parabola through F, R1 and R2 (--prev R1 _fail --prev2 R2 _fail), the same Delta0 and options, on W1's 8 threads.
# W1 inside the bar: chain3 runs, this does nothing. W1 not converged: report, nothing started.
S=${S:-$HOME/Source/i1274-scratch}; H=${H:-$HOME/Source/raw-1274/I1153-mm5/frontier/h22}
PY=${PY:-$HOME/Source/venv-1274/bin/python}; T="$PY -I $S/w1b_tools.py"; PJO=${PJO:-bash $S/pjo.sh}; CH2=${CH2:-28728}
D0=2.07836432381174638512461096187477000431994339892996666666666
log() { echo "$(date -u '+%H:%M:%S') $*" >> $H/probe_stop.txt; }
until grep -q "queue 2 chain done" $H/probe_stop.txt 2>/dev/null; do
  if ! kill -0 $CH2 2>/dev/null && ! grep -q "queue 2 chain done" $H/probe_stop.txt; then
    log "chain4: chain2 ended without its done line, nothing started"; exit 0; fi
  sleep ${POLL:-30}
done
WJ=$(ls $H/W/nh3108750h22w_D*_M320.json 2>/dev/null | head -n 1)
[ -n "$WJ" ] || { log "chain4: STOP, no W1 json"; exit 0; }
$PY -I -c "import sys,json; from decimal import Decimal as D, getcontext; getcontext().prec=60; sys.exit(0 if abs(D(json.load(open(sys.argv[1]))['Delta0'])-D(sys.argv[2]))<D('1e-50') else 1)" "$WJ" "$D0" \
  || { log "chain4: STOP, W1's Delta0 is not the one written in chain4.sh"; exit 0; }
cls=$($T class $WJ $D0 ${WJ%.json}.npz 2>&1)
case "$cls" in
  converged-miss*) log "chain4: W1 $cls; starting W1b" ;;
  *) log "chain4: W1 $cls; W1b not started"; exit 0 ;;
esac
FN=$H/F/nh31090625h22_D3.010906_M320.npz; R1F=$H/R1/nh3109375h22_D3.010937_M320_fail.npz; R2F=$H/R2/nh3110h22_D3.0110_M320_fail.npz
for f in $FN $R1F $R2F; do [ -f $f ] || { log "chain4: STOP, $f missing"; exit 0; }; done
mkdir -p $H/W1b
NICE=10 $PJO $H/run_W1b.out $FN $H/W1b --D 3.010875 --Delta0 $D0 --prev $R1F --prev2 $R2F --tag nh3108750h22b --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
WJ2=$(ls $H/W1b/nh3108750h22b_D*_M320.json 2>/dev/null | head -n 1)
[ -n "$WJ2" ] || { log "W1b check: no json (the pilot ended without one)"; log "chain4 done"; exit 0; }
log "W1b check: $($T cmp $WJ $WJ2 ${WJ2%.json}.npz 2>&1)"
log "chain4 done"
