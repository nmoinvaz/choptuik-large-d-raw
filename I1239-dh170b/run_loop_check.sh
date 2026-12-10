#!/bin/bash
# loop_check.py on the build of a8f02ad6 (wip/i1239-newton-loop-f64): the check, then its two controls (each must exit 1). nice -n 10 bash run_loop_check.sh
set -u
OUT=$(cd "$(dirname "$0")" && pwd)
V=/home/nathan/Source/venv-1239b
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /home/nathan/Source/choptuik-1239b/hp || exit 9
[ -e "$OUT/loop_check.log" ] && { echo "loop_check.log exists"; exit 9; }
date -u '+%F %T UTC start' > "$OUT/loop_check.log"
python loop_check.py --threads=6 >> "$OUT/loop_check.log" 2>&1; echo "loop_check $?" >> "$OUT/exit_codes.txt"; date -u '+%F %T UTC end' >> "$OUT/loop_check.log"
date -u '+%F %T UTC start' > "$OUT/loop_mutate_ulp.log"
python loop_check.py --threads=6 --cases=dd4retry --mutate=ulp >> "$OUT/loop_mutate_ulp.log" 2>&1; echo "mutate_ulp $? (must be 1)" >> "$OUT/exit_codes.txt"; date -u '+%F %T UTC end' >> "$OUT/loop_mutate_ulp.log"
date -u '+%F %T UTC start' > "$OUT/loop_mutate_armijo.log"
python loop_check.py --threads=6 --cases=stall --mutate=armijo >> "$OUT/loop_mutate_armijo.log" 2>&1; echo "mutate_armijo $? (must be 1)" >> "$OUT/exit_codes.txt"; date -u '+%F %T UTC end' >> "$OUT/loop_mutate_armijo.log"
touch "$OUT/done"
