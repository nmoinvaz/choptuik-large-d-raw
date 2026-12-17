#!/bin/bash
# The same inputs through the code before #413 (acb_mat.inv; first argument: a worktree at c14f7154), for the old rho_6a
# on identical inputs. One at a time, nice 10, one thread; logs base_*.log here, exits in exits_base.txt.
CODE="$1"
OUT="$(cd "$(dirname "$0")" && pwd)"
RAW="$(dirname "$OUT")"
PY=/Users/nathan/Source/venv-md720/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd "$CODE/solver/proof" || exit 1
echo "code $(git rev-parse HEAD), started $(date -u '+%Y-%m-%d %H:%M:%S') UTC" > "$OUT/exits_base.txt"

run() {
    local name="$1"
    shift
    local t0=$(date +%s)
    nice -n 10 "$PY" -u "$@" > "$OUT/base_$name.log" 2>&1
    local rc=$?
    echo "$name exit $rc ($(( $(date +%s) - t0 )) s): $*" >> "$OUT/exits_base.txt"
}

P18=$("$PY" -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))['p']))" "$RAW/I103-macm3/A_M2_6a_M5_sub1e-18.json")
P20=$("$PY" -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))['p']))" "$RAW/I103-macm3/A_M2_6a_M5_sub1e-20w.json")
B18="--M=5 --box=$RAW/I103-macm3/A_M2_6a_M5_sub1e-18.json --x=$P18 --rp=0.08 --k=20"
B20="--M=5 --box=$RAW/I103-macm3/A_M2_6a_M5_sub1e-20w.json --x=$P20 --rp=0.08 --k=20"
B5C="--M=5 --box=data/A_M2_6a_M5_sub1e-18.json --x=$P18 --rp=0.08 --k=20"
B3C="--M=3 --box=data/A_M_6a_M3_1e-10_in.json"
MC="$RAW/I1159-mm5/step5-MC/lemmas_M_runs"

run I103_sub1e-18 lemma6_jump_M.py $B18 --load-B="$OUT/B_M5_sub1e-18_I103_order24.json" --json="$OUT/base_I103_sub1e-18.json"
run I381 lemma6_jump_M.py $B18 --load-B="$RAW/I381-mac/B_M5_sub1e-18_phat.json" --json="$OUT/base_I381.json"
run I103_sub1e-18_coords lemma6_jump_M.py $B18 --load-B="$OUT/B_M5_sub1e-18_I103_order24.json" --mutate=coords
run I103_sub1e-20w lemma6_jump_M.py $B20 --load-B="$OUT/B_M5_sub1e-20w_I103_order24.json" --json="$OUT/base_I103_sub1e-20w.json"
run cert_M5 lemma6_jump_M.py $B5C --load-B="$MC/lemma6a_M5_cert_B.json" --json="$OUT/base_cert_M5.json"
run cert_M3 lemma6_jump_M.py $B3C --load-B="$MC/lemma6a_M3_cert_B.json" --json="$OUT/base_cert_M3.json"
run cert_M3_coords lemma6_jump_M.py $B3C --load-B="$MC/lemma6a_M3_cert_B.json" --mutate=coords
echo "ended $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> "$OUT/exits_base.txt"
