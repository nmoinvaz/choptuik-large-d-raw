#!/bin/bash
# #1119 step 4, cut 1: hashes of form S's residual and Jacobian with C horizon columns in flight against step 3's stored hashes.
#   bits4.sh SITE OUTDIR
# One run at a time. Each ks_bits.py run writes OUTDIR/<name>.json; the ones with the step 3 reference are compared to it
# (the reference build's hashes at 4 threads: the hashes do not depend on the thread count, so 1 and 10 threads are checked
# against the same file). The column rows (--cols, 2 light columns and the 33 horizon columns) compare cif=C with cif=0.
set -u
SP=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1119/05411911-1a49-4e64-a51a-273ef3b9ad15/scratchpad
SITE=$1
OUT=$2
REF=$SP/bits_rx
ST=$SP/step4/state
HP=/Users/nathan/Source/choptuik-i1119-mem/hp
mkdir -p "$OUT"
cd "$HP" || exit 2
export HP_HORIZON_RELAXED=1 PYTHONPATH=$SITE
PY=$HOME/Source/venv-md21/bin/python
fail=0
run() { # name state kss refjson args...
  local name=$1 state=$2 kss=$3 ref=$4; shift 4
  if [ ! -s "$OUT/$name.json" ]; then # a finished run is only compared again
    nice -n 10 $PY -X utf8 $SP/meas/ks_bits.py "$ST/$state.npz" "$kss" "$@" --out="$OUT/$name.json" > "$OUT/$name.txt" 2>&1 || { echo "RUN FAIL $name"; fail=1; return; }
  fi
  if [ -n "$ref" ]; then
    if $PY $SP/meas/compare_bits.py "$REF/$ref" "$OUT/$name.json" > "$OUT/$name.cmp" 2>&1; then echo "SAME   $name vs $ref"; else echo "DIFFER $name vs $ref"; fail=1; fi
  fi
}
# 4 and 10 threads first, the 1 thread rows last (the slowest). C: 0 is step 3's kernel; 1 and 4 chunk the horizon columns.
# cols_in_flight_check.py covers C = 2, 8, 33 and 34 and the 2 and 4 part Jacobians bit for bit against C = 0.
for T in 4 10 1; do
  for C in 0 1 4; do
    run S13_j2_t${T}_c$C S13 300,600 rx_win_S13_j2.json --threads=$T --parts=8 --jac=2 --cif=$C
    run S13_j8_t${T}_c$C S13 300 rx_win_S13_j8_t1.json --threads=$T --parts=8 --jac=8 --tangents=1 --cif=$C
    run S66_j2_t${T}_c$C S66 400 rx_win_S66_j2.json --threads=$T --parts=8 --jac=2 --cif=$C
    run S66_j8_t${T}_c$C S66 400 rx_win_S66_j8_t1.json --threads=$T --parts=8 --jac=8 --tangents=1 --cif=$C
  done
done
echo "bits4 done, fail=$fail"
exit $fail
