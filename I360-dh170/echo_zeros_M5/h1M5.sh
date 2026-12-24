#!/bin/bash
# H1 at the final centre: lemma 6a's sector lemmas (S, 6b0, flat estimate) over p^ +- 1e-6, then the series mutation
. /home/nathan/Source/out-360s5/env.sh
P=$(cat $OUT/p_s2b.txt)
mkdir -p $OUT/h1
date -u
$PY lemma6_sector_M.py --M=5 --rp=0.08 --k=20 --box=1e-6 --rO=0.07 --Z=0.004489 --x=$P --json=$OUT/h1/lemma6_sector_M5_s2b_rp0.08.json; echo "H1 rc $?"
$PY lemma6_sector_M.py --M=5 --rp=0.08 --k=20 --box=1e-6 --rO=0.07 --Z=0.004489 --x=$P --mutate=series --json=$OUT/h1/lemma6_sector_M5_s2b_rp0.08_mut.json; echo "H1 mutate=series rc $?"
date -u
