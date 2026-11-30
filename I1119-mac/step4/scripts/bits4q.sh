#!/bin/bash
# #1119 step 4, cut 1: the reduced matrix of bits4.sh (its whole matrix is about 13 h at 4 threads on this Mac).
#   bits4q.sh SITE OUTDIR QUEUE [WAITPID]      QUEUE lines: T C set        set: S13_j2 S13_j8 S66_j2 S66_j8
# Each run writes OUTDIR/<set with t<T>_c<C>>.json and is compared with step 3's hashes (rx_win_*); a finished run is only
# compared again. cols_in_flight_check.py covers the other C and the 2 and 4 part Jacobians bit for bit against C = 0.
SP=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1119/05411911-1a49-4e64-a51a-273ef3b9ad15/scratchpad
SITE=$1; OUT=$2; Q=$3; WAITPID=${4:-}
REF=$SP/bits_rx; ST=$SP/step4/state
HP=/Users/nathan/Source/choptuik-i1119-mem/hp
PY=$HOME/Source/venv-md21/bin/python
mkdir -p "$OUT"; cd "$HP" || exit 2
export HP_HORIZON_RELAXED=1 PYTHONPATH=$SITE
[ -n "$WAITPID" ] && while kill -0 "$WAITPID" 2>/dev/null; do sleep 20; done
fail=0
while read -r T C set; do
  case "$set" in
    S13_j2) state=S13; kss=300,600; ref=rx_win_S13_j2.json; args="--jac=2";;
    S13_j8) state=S13; kss=300; ref=rx_win_S13_j8_t1.json; args="--jac=8 --tangents=1";;
    S66_j2) state=S66; kss=400; ref=rx_win_S66_j2.json; args="--jac=2";;
    S66_j8) state=S66; kss=400; ref=rx_win_S66_j8_t1.json; args="--jac=8 --tangents=1";;
    *) continue;;
  esac
  name=${set}_t${T}_c$C; name=${name/_j/_j}
  name=$(echo "$set" | sed -E 's/_(j[0-9])$/_\1/')_t${T}_c$C
  if [ ! -s "$OUT/$name.json" ]; then
    nice -n 10 $PY -X utf8 $SP/meas/ks_bits.py "$ST/$state.npz" "$kss" --threads=$T --parts=8 $args --cif=$C --out="$OUT/$name.json" > "$OUT/$name.txt" 2>&1 || { echo "RUN FAIL $name"; fail=1; continue; }
  fi
  if $PY $SP/meas/compare_bits.py "$REF/$ref" "$OUT/$name.json" > "$OUT/$name.cmp" 2>&1; then echo "SAME   $name vs $ref"; else echo "DIFFER $name vs $ref"; fail=1; fi
done < "$Q"
echo "bits4q done, fail=$fail"
exit $fail
