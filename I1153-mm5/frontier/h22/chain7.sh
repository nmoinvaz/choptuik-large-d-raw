#!/bin/bash
# chain7.sh : chain6.sh with t5's band rule (2026-12-15 05:3x): W19_newchart in lane B's slot after W21, then lane B goes on from W23 only if
# W19_newchart minus W19 lies in [4.30e-9, 4.45e-9]; outside it, lane B stays stopped (W16_newchart is then released, and its forecast comes first).
# lane_stop_B.txt was written by hand before W21 ended, so lane_b4.sh B stops cleanly after W21's walk check ("STOP file present, W23 not started").
# This script waits for that exit, then checks that the stop was mine (probe line) and that W21's walk check says yes. If either fails it does nothing
# and writes W19_newchart_not_run.txt. Otherwise: builds the start of W19 afresh (build_start.sh without KEEP: march_rn.py --build without --keep_chart, from
# points 18, 17, 16, 15 = W17, W16, W15, W14, the recipe of W13_newchart), runs the pilot with lane_b4.sh's flags into W19_newchart/, writes the walk check
# line (check.txt) and the difference to W19 (diff_to_W19.txt), renames lane_stop_B.txt to lane_stop_B_W19_newchart.txt (as W13_newchart's was) and starts lane_b4.sh B 10 24 again.
# A failed build gate or a missing json skips the comparison (note file) and still restarts lane B. Outside the band the stop file stays as lane_stop_B.txt,
# W19_newchart_outside_band.txt is written and the script exits 2 without restarting lane B. BAND_LO and BAND_HI override the band for tests. Overrides for tests: H, S, T, BSH, PJO, LANEB, PROBE, BOUT, HPQ, PY.
S=${S:-$HOME/Source/i1274-scratch}; R=$HOME/Source/raw-1274; H=${H:-$R/I1153-mm5/frontier/h22}
PY=${PY:-$HOME/Source/venv-1274/bin/python}; T=${T:-"$PY -I $H/lane_tools.py"}
BSH=${BSH:-$H/build_start.sh}; PJO=${PJO:-$S/pjo_d.sh}; LANEB=${LANEB:-$H/lane_b4.sh}
PROBE=${PROBE:-$H/probe_stop.txt}; BOUT=${BOUT:-$H/lane_B4.out}; HPQ=${HPQ:-$HOME/Source/choptuik-1153q/hp}
N=20; W=W19
log() { echo "$(date -u '+%H:%M:%S') $*" | tee -a $PROBE; }
note() { echo "$(date -u '+%H:%M:%S') $*" >> $H/${W}_newchart_not_run.txt; log "chain7: $*"; }
log "chain7: waiting for lane B to exit after W21 (stop file $H/lane_stop_B.txt)"
until grep -q "^lane B4 rc" $BOUT 2>/dev/null; do sleep 20; done
last=$(grep "lane B:" $PROBE | tail -n 1)
case "$last" in
  *"STOP file present, W23 not started"*) ;;
  *) note "lane B did not stop at my stop file (last lane B line: $last); nothing run"; exit 1 ;;
esac
case "$(cat $H/W21/check.txt 2>/dev/null)" in
  yes*) ;;
  *) note "W21's walk check is not yes ($(cut -c1-120 $H/W21/check.txt 2>/dev/null)); nothing run, lane B left stopped"; exit 1 ;;
esac
D=$($T dstr $N); TAG=$($T tag $N); D0=$($T d0 $N) || { note "Delta0 of $W failed its cross-check; nothing run"; exit 1; }
Z1=$($T npz $((N-2))); Z2=$($T npz $((N-3))); Z3=$($T npz $((N-4))); Z4=$($T npz $((N-5)))
for f in "$Z1" "$Z2" "$Z3" "$Z4"; do [ -f "$f" ] || { note "source state $f missing; nothing run"; exit 1; }; done
mkdir -p $H/${W}_newchart
log "chain7: ${W}_newchart D $D: fresh-chart build from $(basename $Z1) $(basename $Z2) $(basename $Z3) $(basename $Z4) (4 threads, controls first)"
bline=$(env -u KEEP HP=$HPQ bash $BSH $H/${W}_newchart/build ${TAG}b $D $Z1 $Z2 $Z3 $Z4 4 | tail -n 1)
case "$bline" in
  "BUILD yes "*)
    START=${bline#BUILD yes }; START=${START%% *}
    log "chain7: ${W}_newchart build passed: ${bline#BUILD yes }"
    log "chain7: starting ${W}_newchart pilot from $START, threads 10, pilot main d069412f, walk-check Delta0 $D0"
    NICE=10 bash $PJO $H/run_${W}_newchart.out $START $H/${W}_newchart --tag $TAG --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30
    WJ=$(ls $H/${W}_newchart/${TAG}_D*_M320.json 2>/dev/null | head -n 1)
    if [ -z "$WJ" ]; then ok="no (no json: the run stopped before writing one; see run_${W}_newchart.out)"
    else ok=$($PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $N 2>&1); fi
    echo "$ok" > $H/${W}_newchart/check.txt
    log "${W}_newchart walk check line (it measures the chart, not the walk): $ok"
    if [ -n "$WJ" ]; then
      WK=$(ls $H/$W/${TAG}_D*_M320.json | head -n 1)
      $PY -I - "$WJ" "$WK" "$D0" > $H/${W}_newchart/diff_to_W19.txt 2>&1 <<'PYEOF'
import sys, json
from decimal import Decimal, getcontext
getcontext().prec = 50
a, b, d0 = sys.argv[1:4]
da = Decimal(json.load(open(a))['Delta_str']); db = Decimal(json.load(open(b))['Delta_str'])
print('Delta W19_newchart', da); print('Delta W19', db)
print('W19_newchart minus W19 %.6e' % float(da - db))
print('W19_newchart minus Delta0 %.6e' % float(da - Decimal(d0)))
print('W19 minus Delta0 %.6e' % float(db - Decimal(d0)))
PYEOF
      log "chain7: $(tr '\n' ';' < $H/${W}_newchart/diff_to_W19.txt)"
      X=$(grep "^W19_newchart minus W19 " $H/${W}_newchart/diff_to_W19.txt | cut -d" " -f4)
      case "$X" in [0-9.-]*e[+-][0-9]*) ;; *) note "could not read the difference ($X) from diff_to_W19.txt; lane B left stopped"; exit 3 ;; esac
      if [ -n "$X" ]; then
        inb=$($PY -I -c "import sys; x=float(sys.argv[1]); print(1 if float(sys.argv[2]) <= x <= float(sys.argv[3]) else 0)" "$X" ${BAND_LO:-4.30e-9} ${BAND_HI:-4.45e-9})
        if [ "$inb" != 1 ]; then
          echo "$(date -u '+%H:%M:%S') W19_newchart minus W19 = $X is outside [${BAND_LO:-4.30e-9}, ${BAND_HI:-4.45e-9}]: W16_newchart is released (t5); lane B left stopped" > $H/${W}_newchart_outside_band.txt
          log "chain7: $(cat $H/${W}_newchart_outside_band.txt)"; exit 2
        fi
        log "chain7: W19_newchart minus W19 = $X is inside the band: lane B goes on"
      fi
    fi ;;
  *) note "build did not pass ($bline); ${W}_newchart pilot not run, lane B restarted" ;;
esac
mv $H/lane_stop_B.txt $H/lane_stop_B_${W}_newchart.txt || { note "could not rename lane_stop_B.txt; lane B not restarted"; exit 1; }
log "chain7: lane_stop_B.txt renamed to lane_stop_B_${W}_newchart.txt; restarting lane B from W23 (lane_b4.sh B 10 24)"
cd $H && bash $LANEB B 10 24 > $H/lane_B5.out 2>&1
echo "lane B5 rc $? $(date -u '+%H:%M:%S')" >> $H/lane_B5.out
