#!/usr/bin/env bash
# The commands of a full C^2 point certificate at M = 9, as m7_c2_kit.sh runs them at M = 7. Only the centre check
# and one finite-difference point have been run at M = 9. Run from solver/proof; OUT is a new raw folder; JOBS
# parallel processes. Needs first: fixed_point_M.run_M's prec 320 -> 384 (step (i) fails at 320 bits at M = 9).
# Run inputs, then main: it decides whether the other boxes are worth running. It is not shown that main passes.
set -u
OUT=${1:?usage: kit_m9.sh OUT [inputs|main|runs|checks]}
STAGE=${2:?stage}
JOBS=${JOBS:-6}
PY=${PY:-python3}
mkdir -p "$OUT/data" "$OUT/logs" "$OUT/inputs/fd" "$OUT/corner"
OUT=$(cd "$OUT" && pwd)
export CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 CERTIFY_M_NTAY=32 CERTIFY_M_NJAC=20
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1

Z=$OUT/M9_zero_mp.json          # {"M": 9, "zero": [ten strings of I360-macm3-m9cert/newton/p6.txt], "zero_it": 6,
                                #  "path": ["0.049", "5pi/16", "0.11", "0.11"]}
CENTRE=$OUT/inputs/M9_zero_mp_check_r0.15_x0.15.json
FD=$OUT/inputs/A_M2_fd_M9_r0.15_x0.15.json
CHART=$OUT/inputs/A_M2_chart_M9_r0.15_x0.15.json
# inner widths guessed from M = 1..7, to be replaced by what `widths --box` accepts (max P_i <= 0.12). The
# first-order term sits in the outer columns, so H is small: it scales that term by H / w_i.
H=1e-24; W=1e-40,1e-43,1e-45,1e-46
HF=1e-25; WF=1e-41,1e-44,1e-46,1e-47
delta() { case $1 in 0|1) echo 1e-12;; 2|3) echo 1e-25;; 4|5) echo 1e-27;; 6|7) echo 1e-28;; 8|9) echo 1e-29;; esac; }
B=$OUT/data/A_M2_box_M9

case $STAGE in
inputs)
  $PY m7_zero_mp.py check --M=9 --zero="$Z" --rho=0.15 --xi1=0.15 --mixed --out="$CENTRE" \
      --log="$OUT/logs/in_centre.run.log" || exit 1
  for k in 0 1 2 3 4 5 6 7 8 9; do for s in 2 -2 1 -1; do
    echo "$PY certify_M2_fd.py run 9 --centre=$CENTRE --k=$k --s=$s --delta=$(delta $k) --out=$OUT/inputs/fd/M9_k${k}_s${s}.json"
  done; done | tr '\n' '\0' | xargs -0 -n 1 -P "$JOBS" sh -c 'eval "$0"'
  $PY certify_M2_fd.py combine 9 --centre="$CENTRE" --glob="$OUT/inputs/fd/M9_" --out="$FD" > "$OUT/logs/fd_combine.log"
  $PY certify_M2.py chart 9 --centre="$CENTRE" --fd="$FD" --out="$CHART"
  $PY certify_M2_fd.py widths 9 --centre="$CENTRE" --fd="$FD" --chart="$CHART" --box=$H,$W
  $PY certify_M2_fd.py widths 9 --centre="$CENTRE" --fd="$FD" --chart="$CHART" --box=$HF,$WF
  ;;
main)
  $PY certify_M2.py box 9 --chart="$CHART" --h=$H --w=$W --out=${B}_main.json --log="$OUT/logs/box_main.steps.log" || exit 1
  $PY certify_M2.py krawczyk --box=${B}_main.json --shrink
  ;;
runs)
  for spec in "fallback $HF $WF -" "w0 $H $W --mutate=w0" "chart $H $W --mutate=chart" "lin2 $HF $WF --mutate=lin2"; do
    set -- $spec
    mu=""; [ "$4" = - ] || mu=$4
    echo "$PY certify_M2.py box 9 --chart=$CHART --h=$2 --w=$3 $mu --out=${B}_$1.json --log=$OUT/logs/box_$1.steps.log"
  done | tr '\n' '\0' | xargs -0 -n 1 -P "$JOBS" sh -c 'eval "$0"'
  for k in 0 1; do for s in 1 -1; do
    $PY certify_M2_fd.py run 9 --chart="$CHART" --k=$k --s=$s --delta=$H --out="$OUT/corner/M9_k${k}_s${s}.json"
  done; done
  ;;
checks)
  run() { local want=$1; shift; "$@" > "$OUT/logs/check.tmp" 2>&1; local rc=$?; cat "$OUT/logs/check.tmp"
          echo "expected $want got $rc: $*" | tee -a "$OUT/summary.txt"; }
  C="$PY certify_M2.py"
  # no --hier: certify_M.HIER, HIER_SE and MP_ZERO have no M = 9 entry
  run 0 $C krawczyk --box=${B}_main.json --shrink
  run 0 $C krawczyk --box=${B}_fallback.json --shrink
  run 0 $C controls --box=${B}_main.json
  run 0 $C d2check --box=${B}_main.json --fd=$FD
  run 1 $C d2check --box=${B}_main.json --fd=$FD --mutate=fd
  for t in w0 chart lin2; do
    run 1 $C d2check --box=${B}_$t.json --fd=$FD
    run 1 $PY review_M2_d2mid.py ${B}_$t.json $FD
    run 1 $PY review_360/corner_d2.py ${B}_$t.json $CHART $OUT/corner/M9_
  done
  run 0 $PY review_M2_d2mid.py ${B}_main.json $FD
  run 0 $PY certify_M_recheck.py ${B}_main.json
  run 1 $PY certify_M_recheck.py ${B}_main.json --mutate
  run 0 $C export6a --box=${B}_main.json --out=$OUT/data/A_M2_6a_M9.json
  run 0 $PY certify_M2_fd.py corner 9 --chart=$CHART --glob=$OUT/corner/M9_ --box=$H,$W
  run 1 $PY certify_M2_fd.py corner 9 --chart=$CHART --glob=$OUT/corner/M9_ --box=$H,$W --mutate=nochart
  run 0 $PY review_360/corner_d2.py ${B}_main.json $CHART $OUT/corner/M9_
  run 0 $PY review_360/corner_d2.py ${B}_fallback.json $CHART $OUT/corner/M9_
  run 1 $PY review_360/corner_d2.py ${B}_main.json $CHART $OUT/corner/M9_ --mutate=mid
  ;;
*) echo "unknown stage $STAGE"; exit 2;;
esac
