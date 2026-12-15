#!/bin/bash
# chain8.sh : W16_newchart (n = 17), released by t5's band rule after W19_newchart minus W19 = +4.472497e-9 (outside 4.30e-9 to 4.45e-9).
# Builds the start of W16 afresh (build_start.sh without KEEP: march_rn.py --build without --keep_chart, from points 15, 14, 13, 12 = W14, W13, W12, W11,
# the recipe of W13_newchart and W19_newchart), runs the pilot with lane_b4.sh's flags into W16_newchart/, writes the walk check line (check.txt, it measures
# the chart, not the walk) and the difference to W16 (diff_to_W16.txt). It does not touch lane B or its stop file. A failed build gate skips the pilot (note file).
# Overrides for tests: H, S, T, BSH, PJO, HPQ, PY, PROBE.
S=${S:-$HOME/Source/i1274-scratch}; R=$HOME/Source/raw-1274; H=${H:-$R/I1153-mm5/frontier/h22}
PY=${PY:-$HOME/Source/venv-1274/bin/python}; T=${T:-"$PY -I $H/lane_tools.py"}
BSH=${BSH:-$H/build_start.sh}; PJO=${PJO:-$S/pjo_d.sh}
PROBE=${PROBE:-$H/probe_stop.txt}; HPQ=${HPQ:-$HOME/Source/choptuik-1153q/hp}
N=17; W=W16
log() { echo "$(date -u '+%H:%M:%S') $*" | tee -a $PROBE; }
note() { echo "$(date -u '+%H:%M:%S') $*" >> $H/${W}_newchart_not_run.txt; log "chain8: $*"; }
D=$($T dstr $N); TAG=$($T tag $N); D0=$($T d0 $N) || { note "Delta0 of $W failed its cross-check; nothing run"; exit 1; }
Z1=$($T npz $((N-2))); Z2=$($T npz $((N-3))); Z3=$($T npz $((N-4))); Z4=$($T npz $((N-5)))
for f in "$Z1" "$Z2" "$Z3" "$Z4"; do [ -f "$f" ] || { note "source state $f missing; nothing run"; exit 1; }; done
mkdir -p $H/${W}_newchart
log "chain8: ${W}_newchart D $D: fresh-chart build from $(basename $Z1) $(basename $Z2) $(basename $Z3) $(basename $Z4) (4 threads, controls first)"
bline=$(env -u KEEP HP=$HPQ bash $BSH $H/${W}_newchart/build ${TAG}b $D $Z1 $Z2 $Z3 $Z4 4 | tail -n 1)
case "$bline" in
  "BUILD yes "*)
    START=${bline#BUILD yes }; START=${START%% *}
    log "chain8: ${W}_newchart build passed: ${bline#BUILD yes }"
    log "chain8: starting ${W}_newchart pilot from $START, threads 10, pilot main d069412f, walk-check Delta0 $D0"
    NICE=10 bash $PJO $H/run_${W}_newchart.out $START $H/${W}_newchart --tag $TAG --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30
    WJ=$(ls $H/${W}_newchart/${TAG}_D*_M320.json 2>/dev/null | head -n 1)
    if [ -z "$WJ" ]; then ok="no (no json: the run stopped before writing one; see run_${W}_newchart.out)"
    else ok=$($PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $N 2>&1); fi
    echo "$ok" > $H/${W}_newchart/check.txt
    log "chain8: ${W}_newchart walk check line (it measures the chart, not the walk): $ok"
    if [ -n "$WJ" ]; then
      WK=$(ls $H/$W/${TAG}_D*_M320.json | head -n 1)
      $PY -I - "$WJ" "$WK" "$D0" > $H/${W}_newchart/diff_to_${W}.txt 2>&1 <<'PYEOF'
import sys, json
from decimal import Decimal, getcontext
getcontext().prec = 50
a, b, d0 = sys.argv[1:4]
da = Decimal(json.load(open(a))['Delta_str']); db = Decimal(json.load(open(b))['Delta_str'])
print('Delta W16_newchart', da); print('Delta W16', db)
print('W16_newchart minus W16 %.6e' % float(da - db))
print('W16_newchart minus Delta0 %.6e' % float(da - Decimal(d0)))
print('W16 minus Delta0 %.6e' % float(db - Decimal(d0)))
PYEOF
      log "chain8: $(tr '\n' ';' < $H/${W}_newchart/diff_to_${W}.txt)"
    fi ;;
  *) note "build did not pass ($bline); ${W}_newchart pilot not run" ;;
esac
