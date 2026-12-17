#!/bin/bash
# Extra row: #104's B (win2, at x^, labeled copy) through the new code (first argument) and the code before #413 (second
# argument), the final step at p^. nice 10, one thread; logs I104_*.log and base_I104_*.log, exits appended to exits_i104.txt.
NEW="$1"
OLD="$2"
OUT="$(cd "$(dirname "$0")" && pwd)"
RAW="$(dirname "$OUT")"
PY=/Users/nathan/Source/venv-md720/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
P18=$("$PY" -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))['p']))" "$RAW/I104-win2/A_M2_6a_M5_sub1e-18.json")
B18="--M=5 --box=$RAW/I104-win2/A_M2_6a_M5_sub1e-18.json --x=$P18 --rp=0.08 --k=20 --load-B=$OUT/B_M5_sub1e-18_I104_order24.json"
echo "new $(git -C "$NEW" rev-parse HEAD), old $(git -C "$OLD" rev-parse HEAD), started $(date -u '+%Y-%m-%d %H:%M:%S') UTC" \
    > "$OUT/exits_i104.txt"
run() {
    local name="$1" code="$2"
    shift 2
    (cd "$code/solver/proof" && nice -n 10 "$PY" -u "$@" > "$OUT/$name.log" 2>&1)
    echo "$name exit $?: $*" >> "$OUT/exits_i104.txt"
}
run I104_sub1e-18 "$NEW" lemma6_jump_M.py $B18 --json="$OUT/I104_sub1e-18.json"
for mu in partial coords Bscale; do
    run "I104_sub1e-18_$mu" "$NEW" lemma6_jump_M.py $B18 --mutate=$mu
done
run base_I104_sub1e-18 "$OLD" lemma6_jump_M.py $B18 --json="$OUT/base_I104_sub1e-18.json"
echo "ended $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> "$OUT/exits_i104.txt"
