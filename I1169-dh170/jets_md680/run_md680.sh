#!/bin/bash
# #1169 on dh170: the jets reference made with multidouble 6.8.0 (bump build, branch bump/multidouble-6.8 at c93191b2), on the plans
# and inputs stored beside the old reference (anm-mac/jets_inputs). Run from anywhere:
#   nice -n 10 bash run_md680.sh
# Writes jets_md680.json and jets_md680_inputs.npz (highm_check.py jets --compare=OLD --save=NEW), then compares the new file
# on this build (must pass) and with --mutate=kappa (must fail). Refuses to overwrite an output.
set -u
WT=/home/nathan/Source/choptuik-1169-bump
VENV=/home/nathan/Source/choptuik-1169-bump-venv
OUT=$(cd "$(dirname "$0")" && pwd)
OLD=$OUT/../bump/refs/anm-mac/jets_inputs/jets_inputs.json
export VIRTUAL_ENV=$VENV PATH=$VENV/bin:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
[ -e "$OUT/jets_md680.json" ] && { echo "$OUT/jets_md680.json exists"; exit 9; }
cd "$WT/hp" || exit 9
echo "# $(date -u '+%F %T') UTC hp $(git rev-parse HEAD), $(python --version 2>&1), hpkernel $(python -c 'import hpkernel; print(hpkernel.__file__)')" > "$OUT/versions.txt"
python highm_check.py jets --compare="$OLD" --save="$OUT/jets_md680.json" > "$OUT/save.log" 2>&1; echo "save $?" >> "$OUT/exit_codes.txt"
python highm_check.py jets --compare="$OUT/jets_md680.json" > "$OUT/compare.log" 2>&1 &
P1=$!
python highm_check.py jets --compare="$OUT/jets_md680.json" --mutate=kappa > "$OUT/compare_mutate_kappa.log" 2>&1 &
P2=$!
wait $P1; echo "compare $?" >> "$OUT/exit_codes.txt"
wait $P2; echo "compare_mutate_kappa $?" >> "$OUT/exit_codes.txt"
date -u '+%F %T' > "$OUT/done"
