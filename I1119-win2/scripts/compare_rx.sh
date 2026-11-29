#!/bin/bash
# #1119 step 3: bits of the relaxed products (HP_HORIZON_RELAXED=1). ref (aaf596f5) is the baseline; win (rings and
# window) and new (rings) must equal it; win with FS_MUT_ZREC (mutate 53) must differ. Run from I1119-win2/bits.
for c in S13_j0 S13_j2 S13_j4 S13_j8_t1 S66_j2 S66_j8_t1; do
  for b in win new; do
    f=bits_${b}_rx_$c.json
    [ -f bits_ref_rx_$c.json ] && [ -f $f ] || { echo "== $b vs ref $c: missing"; continue; }
    echo "== $b vs ref $c (must be equal)"; python3 ../scripts/compare_bits.py bits_ref_rx_$c.json $f; echo "exit $?"
  done
  f=bits_win_rx_m53_$c.json
  [ -f $f ] && { echo "== win mutate 53 vs ref $c (control, must differ)"; python3 ../scripts/compare_bits.py bits_ref_rx_$c.json $f; echo "exit $?"; }
done
