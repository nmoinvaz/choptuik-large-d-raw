#!/bin/bash
# #354 part 2b: lemma 6b1(3)'s discs and covering, the review's runs (notes/P2_remaining.md 10).
# From solver/proof/review_354/discs_m3/ of choptuik-large-d; OUT is this folder.
OUT=${OUT:-$(cd "$(dirname "$0")" && pwd)}
PY=${PY:-python3}
run() { local name=$1; shift; nice -n 10 $PY "$@" > "$OUT/$name.log" 2>&1; echo "$name $?" >> "$OUT/exit_codes.txt"; }
: > "$OUT/exit_codes.txt"
run checkeq disc_m3.py --checkeq                                  # (D0), exit 0
run K6_checkeq_coef disc_m3.py --checkeq --mutate=coef            # K6, exit 1
run checkm1 disc_m3.py --M=1 --checkm1 --out="$OUT"               # (D0) at M = 1, exit 0
(cd ../../review_p2c && run checkm1_p2c_ref p2c_disc.py --discs=0:0,11:0 --tag=m1_regression_ref --out="$OUT")
run pilot_ray disc_m3.py --discs=ray --out="$OUT"                 # pilot: the 12 ray discs, exit 0
run checkrecon_run disc_m3.py --checkrecon --out="$OUT"           # (D1), writes recon_m3.json, exit 0
run all disc_m3.py --discs=all --out="$OUT"                       # (D2), all 183, exit 0
run K1_radius16 disc_m3.py --discs=11:0 --radius=16 --out="$OUT"  # K1, exit 1
run K2_sign disc_m3.py --discs=ray --mutate=sign --out="$OUT"     # K2, exit 1
run cover_stored cover_m3.py --out="$OUT" --tag=stored            # (D3) on the stored flags, exit 0
run cover_own cover_m3.py --out="$OUT" --tag=own --verdicts="$OUT/disc_m3_all.jsonl"   # (D3) on this review's verdicts
run K3_cover_drop cover_m3.py --out="$OUT" --plant=drop           # K3, exit 1
run K4_cover_gap cover_m3.py --out="$OUT" --plant=gap             # K4, exit 1
run K5_cover_droprow0 cover_m3.py --out="$OUT" --plant=droprow0   # K5, exit 1
