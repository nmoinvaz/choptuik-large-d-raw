#!/usr/bin/env bash
# Rebuilds every output of this folder from the stored inputs and compares it with the stored copy.
#   bash reproduce.sh <checkout of wip/i1161-score-mm5 at 06540ef8> <raw-repo checkout holding I1098-dh610, I1146-mac, I1161-mac, I1161-mm5> \
#        <python with mpmath, numpy> <new empty output dir>
# Prints one line per output, "same" or "DIFFERS". Exit 0 when all are the same.
# The score exits 2 by design while h17 outer 0 is not in the log (NOT SCORED), 1 under a mutation; the codes are checked.
set -u
CODE=$1; RAW=$2; PY=$3; OUT=$4
M=$RAW/I1161-mac; T=$RAW/I1098-dh610/ladder/D32000/tail; S=$RAW/I1161-mm5
mkdir -p "$OUT" || exit 1
bad=0
cmp_out() { if cmp -s "$OUT/$1" "$S/$1"; then echo "same     $1"; else echo "DIFFERS  $1"; bad=1; fi; }
want_rc() { if [ "$1" != "$2" ]; then echo "DIFFERS  exit code $3: $1, wanted $2"; bad=1; fi; }

(cd "$RAW" && "$PY" -I I1146-mac/live_0203b/run_0203b/release_shifts.py . "$OUT/far_shifts_D32000.csv" 32000:48:I1098-dh610/ladder/D32000/tail \
  > "$OUT/far_shifts_D32000.log")
cmp_out far_shifts_D32000.csv; cmp_out far_shifts_D32000.log

score() { # <extra args...>; run from the code checkout's hp/
  (cd "$CODE/hp" && nice -n 10 "$PY" -I score_extrap_release.py --k=15 --D=32000 \
    --state=$T/release_ls_h15_D32000.0000.npz --step_state=$T/release_ls_h15_D32000.0000_step.npz --held_state=$T/release_ls_h13_D32000.0000.npz \
    --ladder=$M/harmonics_vs_D_k23.csv --csv=$M/harmonics_vs_D_k23.csv --csv=data/harmonics_vs_D.csv --pred=$M/extrap_predictions.csv \
    --shifts=$OUT/far_shifts_D32000.csv --cal_shifts=$RAW/I1146-mac/far_shifts.csv --cal_live=$RAW/I1146-mac/live_0203b/far_shifts_D50000_0203b.csv \
    --moved=$M/moved_flags.csv --stored_log=$M/outers_saved.log --table=$M/outers_saved_table.csv --rls=$T/rls.log --next=17 "$@")
}
score --out="$OUT/score_h15_D32000.csv" > "$OUT/score_h15_D32000.log"; want_rc $? 2 score
cmp_out score_h15_D32000.csv; cmp_out score_h15_D32000.log
score --mutate=released > "$OUT/score_h15_D32000_mutate_released.log"; want_rc $? 1 mutate_released
score --mutate=shift > "$OUT/score_h15_D32000_mutate_shift.log"; want_rc $? 2 mutate_shift
cmp_out score_h15_D32000_mutate_released.log; cmp_out score_h15_D32000_mutate_shift.log
(cd "$CODE/hp" && nice -n 10 "$PY" -I score_extrap_release.py --selftest --rls_ref=$RAW/I1146-mac/live_0203b/D50000_live_0203b/rls.log) \
  > "$OUT/score_selftest.log"; want_rc $? 0 selftest
cmp_out score_selftest.log
(cd "$CODE/hp" && nice -n 10 "$PY" -I plot_score_h15.py --score="$OUT/score_h15_D32000.csv" --pred=$M/extrap_predictions.csv \
  --csv=$M/harmonics_vs_D_k23.csv --csv=data/harmonics_vs_D.csv --raw=3f7074610 --code="$(git -C "$CODE" rev-parse --short=8 HEAD)" \
  --out="$OUT/i1161_score_h15.svg") > "$OUT/plot_score_h15.log"; want_rc $? 0 plot
cmp_out i1161_score_h15.svg; cmp_out plot_score_h15.log
(cd "$CODE/hp" && "$PY" -I plot_score_h15.py --mutate --score="$OUT/score_h15_D32000.csv" --pred=$M/extrap_predictions.csv \
  --csv=$M/harmonics_vs_D_k23.csv --csv=data/harmonics_vs_D.csv --raw=x --code=x --out=/dev/null > "$OUT/plot_mutate.log"); want_rc $? 1 plot_mutate
exit $bad
