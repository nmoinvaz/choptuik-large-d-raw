#!/bin/bash
# lane A: ref then scaled against the stored references, on the native build. nice -n 10 bash run_ref_scaled.sh
set -u
OUT=$(cd "$(dirname "$0")" && pwd)
RAW=/home/nathan/Source/choptuik-large-d-raw-push
V=/home/nathan/Source/venv-main-1210
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /home/nathan/Source/choptuik-main-1210/hp || exit 9
[ -e "$OUT/ref_compare.log" ] && { echo "ref_compare.log exists"; exit 9; }
date -u '+%F %T UTC start' > "$OUT/ref_compare.log"
python highm_check.py ref --compare="$RAW/I1169-dh370/ref_md690/ref_md690.json" --Ms=8,16,32,48,64,80,96,128 >> "$OUT/ref_compare.log" 2>&1
echo "ref $?" >> "$OUT/exit_codes_A.txt"; date -u '+%F %T UTC end' >> "$OUT/ref_compare.log"
date -u '+%F %T UTC start' > "$OUT/scaled_compare.log"
python highm_check.py scaled --compare="$RAW/T81/scaled_main.json" >> "$OUT/scaled_compare.log" 2>&1
echo "scaled $?" >> "$OUT/exit_codes_A.txt"; date -u '+%F %T UTC end' >> "$OUT/scaled_compare.log"
touch "$OUT/laneA.done"
