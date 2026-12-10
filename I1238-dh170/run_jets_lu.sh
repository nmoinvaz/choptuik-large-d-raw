#!/bin/bash
# lane B: jets (and its kappa control, which must fail), then lu (and its norefine control at M 32, which must fail)
set -u
OUT=$(cd "$(dirname "$0")" && pwd)
RAW=/home/nathan/Source/choptuik-large-d-raw-push
J=$RAW/I1169-dh170/jets_md680/jets_md680.json
LU=$RAW/I1169-dh170/lu/lu_md680.json
V=/home/nathan/Source/venv-main-1210
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /home/nathan/Source/choptuik-main-1210/hp || exit 9
[ -e "$OUT/jets_compare.log" ] && { echo "jets_compare.log exists"; exit 9; }
python highm_check.py jets --compare="$J" > "$OUT/jets_compare.log" 2>&1 &
P1=$!
python highm_check.py jets --compare="$J" --mutate=kappa > "$OUT/jets_mutate_kappa.log" 2>&1 &
P2=$!
wait $P1; echo "jets $?" >> "$OUT/exit_codes_B.txt"
wait $P2; echo "jets_mutate_kappa $? (must be nonzero)" >> "$OUT/exit_codes_B.txt"
python highm_check.py lu --inputs="$J" --compare="$LU" --threads=4 > "$OUT/lu_compare.log" 2>&1
echo "lu $?" >> "$OUT/exit_codes_B.txt"
python highm_check.py lu --inputs="$J" --compare="$LU" --mutate=norefine --Ms=32 --threads=2 > "$OUT/lu_mutate_norefine.log" 2>&1
echo "lu_mutate_norefine $? (must be nonzero)" >> "$OUT/exit_codes_B.txt"
touch "$OUT/laneB.done"
