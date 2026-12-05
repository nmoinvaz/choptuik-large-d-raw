#!/usr/bin/env bash
# Controls of patch_hats.py, patch_hats_check.py and hats_resid.py at D 50000 (#1161). Needs bash.
#   bash controls.sh <checkout of wip/i1161-hats> <hp checkout at 16166226> <raw view holding I1098-mm5, I1146-mm5, I1161-mm5> \
#        <python with mpmath, numpy> <site dir of hpkernel> <new empty output dir> [heavy=1]
# Prints one line per control and, when run apart from the stored folder, "same" or "DIFFERS" for each output against the stored
# copy. Exit 0 when every control holds and every output is the same. heavy=0 skips the two hats_resid runs (3 minutes each).
set -u
CODE=$(cd "$1" && pwd); HP=$(cd "$2" && pwd); RAW=$(cd "$3" && pwd); PY=$4; SITE=$(cd "$5" && pwd); OUT=$6; HEAVY=${7:-1}
S=$(cd "$(dirname "$0")" && pwd)
D=$RAW/I1098-mm5/ladder/D50000; H=$RAW/I1146-mm5/h19fix2; CSV=$RAW/I1161-mm5/refit_d100000.csv
START=$D/tail/release_ls_h13_D50000.0000.npz
mkdir -p "$OUT/controls" || exit 1
OUT=$(cd "$OUT" && pwd)
cd "$OUT/controls" || exit 1
C=.   # outputs are named relative to controls/, so no log carries a machine's path
bad=0
want() { if [ "$1" != "$2" ]; then echo "FAIL  $3: exit $1, wanted $2"; bad=1; else echo "ok    $3 (exit $1)"; fi; }
blob() { [ "$(git hash-object "$1")" = "$2" ] || { echo "FAIL  input blob $1"; exit 1; }; }
blob $START 99d509724361e0df60b335a5a57224f88239ace7
blob $D/tail/h13_M48_ph.npz bbf5929b95dd34acf1e88d648ad74f16b4a10908
blob $D/kstar_r/release_ls_h15_D50000.0000.npz 9f10cd21d904d967ded6d108d5d5f1d2e3b4e858
blob $H/release_ls_h19_D50000.0000.npz b984b1d115b69c9087f3c58dbc6a037848423921
blob $CSV 1795b1ddb904b25427d43d73264c41fd39005846
echo "ok    input blobs"

export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
hats() { PYTHONPATH="$SITE" nice -n 10 "$PY" "$CODE/hp/patch_hats.py" "$HP" "$@"; }
chk() { "$PY" -I "$CODE/hp/patch_hats_check.py" "$@"; }
same_arrays() { "$PY" -I -c "
import numpy as np, sys
a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
sys.exit(0 if sorted(a.files) == sorted(b.files) and all(np.array_equal(a[k], b[k]) for k in a.files if k != 'meta') else 1)" "$1" "$2"; }

# 1. identity: the state's own coefficients written back change no array
for s in $START $D/tail/h13_M48_ph.npz; do
  b=$(basename $s .npz)
  hats $s $C/self_$b.npz --self --k=15,17,19 > $C/self_$b.log 2>&1; want $? 0 "self $b: patch_hats"
  same_arrays $s $C/self_$b.npz; want $? 0 "self $b: every array bit-identical to the input"
  chk $s $C/self_$b.npz --self --k=15,17,19 > $C/check_self_$b.log 2>&1; want $? 0 "self $b: the independent check"
done

# 2. planted truth: the hats are D 50000's own released coefficients (k* h15 for 15; the #1146 h19 fix state for 17 and 19)
chk emit $C/truth.csv --kind=far --from=15:$D/kstar_r/release_ls_h15_D50000.0000.npz,17:$H/release_ls_h19_D50000.0000.npz,19:$H/release_ls_h19_D50000.0000.npz > $C/truth_emit.log 2>&1
want $? 0 "planted truth CSV written by the checker's own solve"
hats $START $C/truth.npz $C/truth.csv --k=15,17,19 --kind=far --no_old_check > $C/truth_patch.log 2>&1; want $? 0 "truth: patch_hats at 15, 17, 19"
chk $START $C/truth.npz $C/truth.csv --k=15,17,19 > $C/check_truth.log 2>&1
want $? 0 "truth: 15/17/19 equal the hats, the 21 other harmonics (13, 21, 23 included) unmoved, to 1e-100"
hats $START $C/truth15.npz $C/truth.csv --k=15 --kind=far --no_old_check > $C/truth15_patch.log 2>&1; want $? 0 "truth: patch_hats at 15 alone"
chk $START $C/truth15.npz $C/truth.csv --k=15 > $C/check_truth15.log 2>&1; want $? 0 "truth: 15 alone, 17 and 19 unmoved"

# 3. mutated hat: one coefficient of the CSV moved by a relative 1e-6; patch_hats writes what the CSV says, the check against the
# unmutated CSV must fail on that harmonic and on none other
"$PY" -I - $C/truth.csv $C/truth_mut.csv <<'PYEOF'
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
for r in rows:
    if r["k"] == "17":
        r["a_hat_sqrt_n"] = "%.60e" % (float(r["a_hat_sqrt_n"]) * (1 + 1e-6))
w = csv.DictWriter(open(sys.argv[2], "w", newline=""), fieldnames=list(rows[0]))
w.writeheader()
w.writerows(rows)
PYEOF
hats $START $C/mut.npz $C/truth_mut.csv --k=15,17,19 --kind=far --no_old_check > $C/mut_patch.log 2>&1; want $? 0 "mutated hat: patch_hats writes the mutated CSV"
chk $START $C/mut.npz $C/truth.csv --k=15,17,19 > $C/check_mut.log 2>&1; want $? 1 "mutated hat: the check against the unmutated CSV fails"
[ "$(grep -c '^FAIL: harmonic' $C/check_mut.log)" = 1 ] && grep -q '^FAIL: harmonic 17: written' $C/check_mut.log
want $? 0 "mutated hat: it fails on harmonic 17 and no other"
chk $START $C/mut.npz $C/truth_mut.csv --k=15,17,19 > $C/check_mut_own.log 2>&1; want $? 0 "mutated hat: the check against the mutated CSV passes (the failure is the CSV's difference)"

# 4. patch_hats's own mutation
rm_out=$C/mutate.npz; [ -e $rm_out ] && mv $rm_out "$HOME/.Trash/mutate.$$.npz"
hats $START $rm_out $C/truth.csv --k=15,17,19 --kind=far --no_old_check --mutate=k17 > $C/mutate.log 2>&1; want $? 1 "patch_hats --mutate=k17 fails its own check"
[ ! -e $rm_out ]; want $? 0 "patch_hats --mutate=k17 writes nothing"

# 5. the old-value check: the held-out row's patch_vs_hat is what the state's own h15 must show against the hat
hats $START $C/heldout15.npz $CSV --k=15 --kind=heldout > $C/heldout15_patch.log 2>&1; want $? 0 "held-out k 15 row: the state's value is the patch the refit used (1.58964e-7)"
chk $START $C/heldout15.npz $CSV --k=15 --kind=heldout > $C/check_heldout15.log 2>&1; want $? 0 "held-out k 15 row: the independent check"
"$PY" -I - $CSV $C/heldout_mut.csv <<'PYEOF'
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
for r in rows:
    if r["kind"] == "heldout" and r["k"] == "15" and r["target_D"] == "50000":
        r["patch_vs_hat"] = "%.6e" % (float(r["patch_vs_hat"]) * 1.01)
w = csv.DictWriter(open(sys.argv[2], "w", newline=""), fieldnames=list(rows[0]))
w.writeheader()
w.writerows(rows)
PYEOF
hats $START $C/heldout_mut.npz $C/heldout_mut.csv --k=15 --kind=heldout > $C/heldout_mut.log 2>&1; want $? 1 "patch_vs_hat 1% off: the old-value check fails"
hats $START $C/far.npz $CSV --k=15,17,19 --kind=far > $C/far_at_50000.log 2>&1; want $? 1 "far rows (D 100000) on a D 50000 state: refused"

# 6. the independent check fires on a harmonic that moved without being written, and on an array outside p1's samples
# (one ulp of zh at index M + 3 for the second, so the change cannot be absorbed by rounding)
"$PY" -I - $C/truth.npz $C/moved13.npz $C/moved_out.npz <<'PYEOF'
import json, sys
import numpy as np
z = dict(np.load(sys.argv[1]))
M = int(json.loads(str(z["meta"]))["M"])
a = {k: v.copy() for k, v in z.items()}
a["zl"][:M] += 1e-30 * np.cos(13 * np.pi * np.arange(M) / M)
np.savez(sys.argv[2], **a)
b = {k: v.copy() for k, v in z.items()}
b["zh"][M + 3] = np.nextafter(b["zh"][M + 3], np.inf)
np.savez(sys.argv[3], **b)
PYEOF
chk $START $C/moved13.npz $C/truth.csv --k=15,17,19 > $C/check_moved13.log 2>&1; want $? 1 "harmonic 13 moved by 1e-30: the check fails"
grep -q '^FAIL: harmonic 13: moved' $C/check_moved13.log; want $? 0 "harmonic 13 moved by 1e-30: and names harmonic 13"
chk $START $C/moved_out.npz $C/truth.csv --k=15,17,19 > $C/check_moved_out.log 2>&1; want $? 1 "an array outside p1's samples changed: the check fails"
grep -q "^FAIL: array zh outside" $C/check_moved_out.log; want $? 0 "an array outside p1's samples changed: and names zh"

# 7. hats_resid: the stage's first residual. The stored h13 state starts h15 at the log's 4.88e-57; a state with the harmonics patched
# starts it at the size of the shift, above the gate 1e-48 (the patch alone is not a held solution).
if [ "$HEAVY" = 1 ]; then
  PYTHONPATH="$SITE" nice -n 10 "$PY" "$CODE/hp/hats_resid.py" "$HP" $START 15 --threads=5 > $C/resid_stored.log 2>&1; want $? 0 "hats_resid on the stored h13 state"
  "$PY" -I - $C/resid_stored.log $D/tail/release_ls.jsonl <<'PYEOF'
import json, sys
v = float(open(sys.argv[1]).read().split()[-1])
f = [json.loads(x) for x in open(sys.argv[2]) if x.strip()]
f = [r["F"] for r in f if r["harm"] == 15 and r["outer"] == 0][0]
print(f"hats_resid {v:.6e}, the run's h15 outer 0 |F| {f:.6e}, relative difference {abs(v - f) / f:.2e}")
sys.exit(0 if abs(v - f) <= 1e-5 * f else 1)
PYEOF
  want $? 0 "hats_resid on the stored state equals the real run's h15 outer 0 |F| to 1e-5"
  PYTHONPATH="$SITE" nice -n 10 "$PY" "$CODE/hp/hats_resid.py" "$HP" $C/truth15.npz 15 --threads=5 > $C/resid_patched.log 2>&1; want $? 0 "hats_resid on a patched state"
  "$PY" -I -c "import sys; v = float(open(sys.argv[1]).read().split()[-1]); print('patched |F|', v); sys.exit(0 if v > 1e-48 else 1)" $C/resid_patched.log
  want $? 0 "a patched state is above the gate 1e-48 (the gate can fire)"
fi

for f in *.log; do sed "s|$RAW|RAW|g; s|$CODE|CODE|g; s|$HP|HP|g" "$f" > "$f.tmp" && mv "$f.tmp" "$f"; done  # no machine's path in a stored log
if [ "$OUT" != "$S" ]; then
  for f in $(cd $S && ls controls); do
    if cmp -s "$OUT/controls/$f" "$S/controls/$f"; then echo "same     controls/$f"; else echo "DIFFERS  controls/$f"; bad=1; fi
  done
fi
exit $bad
