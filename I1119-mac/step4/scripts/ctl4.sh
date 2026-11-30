#!/bin/bash
# #1119 step 4, cut 1 controls on the S13 8-part Jacobian in 2 parts (ks 300 and 600, 2 threads) against step 3's hashes:
#   m53 (FS_MUT_ZREC) and m56 (FS_MUT_RELAX_DROP) with C = 1: must DIFFER from the unmutated hashes (the existing controls
#   still fire on the chunked path); m58 (FS_MUT_CHUNK_DROP, the last chunk's columns left out) with C = 1: must DIFFER;
#   m58 with C = 0: must be SAME (no chunk, nothing to drop).
#   ctl4.sh SITE OUTDIR
SP=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1119/05411911-1a49-4e64-a51a-273ef3b9ad15/scratchpad
SITE=$1; OUT=$2
REF=$SP/bits_rx/rx_win_S13_j2.json
cd /Users/nathan/Source/choptuik-i1119-mem/hp || exit 2
mkdir -p "$OUT"
export HP_HORIZON_RELAXED=1 PYTHONPATH=$SITE
PY=$HOME/Source/venv-md21/bin/python
for row in "53 1 DIFFER" "56 1 DIFFER" "58 1 DIFFER" "58 0 SAME"; do
  set -- $row; M=$1; C=$2; WANT=$3
  name=S13_j2_t2_c${C}_m$M
  [ -s "$OUT/$name.json" ] || nice -n 10 $PY -X utf8 $SP/meas/ks_bits.py $SP/step4/state/S13.npz 300,600 --threads=2 --parts=8 --jac=2 --cif=$C --mutate=$M --out="$OUT/$name.json" > "$OUT/$name.txt" 2>&1
  if $PY $SP/meas/compare_bits.py "$REF" "$OUT/$name.json" > "$OUT/$name.cmp" 2>&1; then got=SAME; else got=DIFFER; fi
  if [ "$got" = "$WANT" ]; then echo "OK   $name against rx_win_S13_j2.json: $got (wanted $WANT)"; else echo "FAIL $name against rx_win_S13_j2.json: $got (wanted $WANT)"; fi
done
echo "ctl4 done"
