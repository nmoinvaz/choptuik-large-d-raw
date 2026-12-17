#!/bin/bash
# The runs of #413, one at a time at nice 10 with one thread, from solver/proof of the code worktree (first argument).
# Each run's output goes to its .log here and its exit status to exits.txt.
CODE="$1"
OUT="$(cd "$(dirname "$0")" && pwd)"
RAW="$(dirname "$OUT")"
PY=/Users/nathan/Source/venv-md720/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd "$CODE/solver/proof" || exit 1
echo "code $(git rev-parse HEAD), started $(date -u '+%Y-%m-%d %H:%M:%S') UTC" > "$OUT/exits.txt"

run() {
    local name="$1"
    shift
    local t0=$(date +%s)
    nice -n 10 "$PY" -u "$@" > "$OUT/$name.log" 2>&1
    local rc=$?
    echo "$name exit $rc ($(( $(date +%s) - t0 )) s): $*" >> "$OUT/exits.txt"
}

P18=$("$PY" -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))['p']))" "$RAW/I103-macm3/A_M2_6a_M5_sub1e-18.json")
P20=$("$PY" -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))['p']))" "$RAW/I103-macm3/A_M2_6a_M5_sub1e-20w.json")
B18="--M=5 --box=$RAW/I103-macm3/A_M2_6a_M5_sub1e-18.json --x=$P18 --rp=0.08 --k=20"
B20="--M=5 --box=$RAW/I103-macm3/A_M2_6a_M5_sub1e-20w.json --x=$P20 --rp=0.08 --k=20"
B5C="--M=5 --box=data/A_M2_6a_M5_sub1e-18.json --x=$P18 --rp=0.08 --k=20"
B3C="--M=3 --box=data/A_M_6a_M3_1e-10_in.json"
MC="$RAW/I1159-mm5/step5-MC/lemmas_M_runs"

# planted truth and its controls
run inv_selftest lemma6_jump_M.py --inv-selftest
run inv_selftest_dropE lemma6_jump_M.py --inv-selftest --mutate=dropE
run inv_selftest_perturbR lemma6_jump_M.py --inv-selftest --mutate=perturbR
# rho_6a on #103's B (sub-box 1e-18, at p^ for the final step) and on #381's B
run I103_sub1e-18 lemma6_jump_M.py $B18 --load-B="$OUT/B_M5_sub1e-18_I103_order24.json" --json="$OUT/I103_sub1e-18.json"
run I381 lemma6_jump_M.py $B18 --load-B="$RAW/I381-mac/B_M5_sub1e-18_phat.json" --json="$OUT/I381.json"
# the mutations on #103's B
for mu in partial coords Bscale; do
    run "I103_sub1e-18_$mu" lemma6_jump_M.py $B18 --load-B="$OUT/B_M5_sub1e-18_I103_order24.json" --mutate=$mu
done
# extra rows: #103's sub-box 1e-20w, and the stored certificates' B (M = 5, and M = 3 with its coords control)
run I103_sub1e-20w lemma6_jump_M.py $B20 --load-B="$OUT/B_M5_sub1e-20w_I103_order24.json" --json="$OUT/I103_sub1e-20w.json"
run cert_M5 lemma6_jump_M.py $B5C --load-B="$MC/lemma6a_M5_cert_B.json" --json="$OUT/cert_M5.json"
run cert_M3 lemma6_jump_M.py $B3C --load-B="$MC/lemma6a_M3_cert_B.json" --json="$OUT/cert_M3.json"
run cert_M3_coords lemma6_jump_M.py $B3C --load-B="$MC/lemma6a_M3_cert_B.json" --mutate=coords
run cert_M3_partial lemma6_jump_M.py $B3C --load-B="$MC/lemma6a_M3_cert_B.json" --mutate=partial
run cert_M3_Bscale lemma6_jump_M.py $B3C --load-B="$MC/lemma6a_M3_cert_B.json" --mutate=Bscale
# the registered mutations: lemma 6a(5) on #381's B, the planted inverse, the pilot's and the B round trip's
run mutations_M mutations_M.py --raw="$RAW" --only=jump_M5,jump_M5_partial,jump_M5_coords,jump_M5_Bscale,jump_inv_planted,jump_inv_dropE,jump_inv_perturbR,jump_partial_M3,jump_coords_M3,jump_reload,jump_reload_radbit,jump_reload_midulp,jump_reload_plain,jump_reload_decimal,jump_reload_pilot,jump_reload_pilot_plain
cp lemmas_M_runs/mutations_M.json "$OUT/mutations_M.json"
# the site scan
run check_la_sites check_la_sites.py
run check_la_sites_selftest check_la_sites.py --selftest
echo "ended $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> "$OUT/exits.txt"
