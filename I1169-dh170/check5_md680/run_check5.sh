#!/bin/bash
# #1169 on dh170: check 5 of modecount_check --quick on the bump build (multidouble 6.8.0, branch bump/multidouble-6.8 at
# c93191b2) against the new reference and, as the control, the old one (the macOS cache, stored pmin ...4f8):
#   nice -n 10 bash run_check5.sh
# Expect: new exit 0, old exit 1 (check 5 at 4.047931818181818+4.79811235253509i, pmin). Refuses to overwrite outputs.
set -u
WT=/home/nathan/Source/choptuik-1169-bump
VENV=/home/nathan/Source/choptuik-1169-bump-venv
OUT=$(cd "$(dirname "$0")" && pwd)
RAW=$(cd "$OUT/../.." && pwd)
export VIRTUAL_ENV=$VENV PATH=$VENV/bin:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
[ -e "$OUT/check_new.log" ] && { echo "$OUT/check_new.log exists"; exit 9; }
cd "$WT/hp" || exit 9
echo "# $(date -u '+%F %T') UTC hp $(git rev-parse HEAD), $(python --version 2>&1), hpkernel $(python -I -c 'import hpkernel; print(hpkernel.__file__)')" > "$OUT/versions.txt"
STATE=$RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz
python -I modecount_check.py "$STATE" --M=64 --threads=1 --quick --regress="$OUT/modecount_D30.0688_M64_evals_md680.jsonl" \
  --regress_n=4 --out="$OUT/check_new.jsonl" > "$OUT/check_new.log" 2>&1 &
P1=$!
python -I modecount_check.py "$STATE" --M=64 --threads=1 --quick --regress="$RAW/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" \
  --regress_n=4 --out="$OUT/check_old.jsonl" > "$OUT/check_old.log" 2>&1 &
P2=$!
wait $P1; echo "check_new $?" >> "$OUT/exit_codes.txt"
wait $P2; echo "check_old $?" >> "$OUT/exit_codes.txt"
date -u '+%F %T' > "$OUT/done"
