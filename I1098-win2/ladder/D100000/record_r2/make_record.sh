#!/usr/bin/env bash
# Makes D 100000's ladder record with the re-converged h15 in the tail's sequence (README.md gives the inputs, bars and
# checks). Needs bash.
#   bash make_record.sh <choptuik-large-d checkout> <raw folder I1098-win2/ladder/D100000> <python with mpmath, numpy> <new dir>
# The logs are read in this order: tail/, tail_r2/ lines 1-4 (h13 and h15 up to its floor record), kstar_r/ (h15
# re-converged from that floor state and released), tail_r2/ lines 5-9 (h17 to h23).
# Writes OUT/direct_s.jsonl and OUT/check.log (the checker at its default err_tail bar, 2e-26), and prints "same" or
# "DIFFERS" against the stored record (all keys).
set -u
CODE=$1; D=$2; PY=$3; OUT=$4
S=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT" || exit 1
blob() { [ "$(git hash-object --no-filters "$1")" = "$2" ] || { echo "FAIL  input blob $1"; exit 1; }; }
blob "$D/tail/release_ls.jsonl" a6b7eecfff9b864d6edd1021bf7c088bace96179
blob "$D/tail_r2/release_ls.jsonl" 551ba5dc5b1458899394564a9eb8ed2cdfdfc006
blob "$D/tail/h13_M48_ph.npz" 46a182501b2a27b3739c2382467d607027fc7bc6
blob "$D/tail_r2/release_ls_h23_D100000.0000.npz" b20c04891090b55d24228fad65bfd96663d2edb0
blob "$D/kstar/gain.log" 3f73732a484cd06f0cb1541d9248a350ca37a992
blob "$D/kstar_r/kstar.json" a6ca416e88e3759f605147ae1031af68fd87e0f3
blob "$D/kstar_r/release_ls.jsonl" 3562499cdd22226fad02f1478bb768a31ad1c23a
sed -n '1,4p' "$D/tail_r2/release_ls.jsonl" > "$OUT/tail_r2_h13_h15.jsonl"
sed -n '5,9p' "$D/tail_r2/release_ls.jsonl" > "$OUT/tail_r2_h17_h23.jsonl"
[ "$(cat "$OUT/tail_r2_h13_h15.jsonl" "$OUT/tail_r2_h17_h23.jsonl" | git hash-object --no-filters --stdin)" = \
  551ba5dc5b1458899394564a9eb8ed2cdfdfc006 ] || { echo "FAIL  the split does not rejoin to tail_r2's log"; exit 1; }
LOGS="$D/tail/release_ls.jsonl $OUT/tail_r2_h13_h15.jsonl $D/kstar_r/release_ls.jsonl $OUT/tail_r2_h17_h23.jsonl"
NOTE="D 100000 far point on win2, kernel site_d100k (hp 16166226): the M 48 tail h13..h23 in tail/ and its second resume \
tail_r2/ (rc 0, 2026-12-18 17:29 UTC). The tail's h15 ended at release_ls's Delta floor at outer 1 (done false, pending \
dDelta -2.21e-23), and kstar_r/ re-converged the k* system from that floor state (rc 0, 2026-12-21 00:06 UTC; same \
commit, residual and kmax): its records stand in the tail's sequence after h15's floor record, so h15's change is \
taken to the re-converged Delta and h17's from it. err_resid is gain 3.851076e34 (kstar/gain.log, kstar_gain.py at \
kfreeze 15) x the re-converged |F| 4.224e-74 plus |the re-converge's move of Delta| 1.185e-24 (kstar_r/kstar.json)."
# shellcheck disable=SC2086
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH="$CODE/hp" nice -n 10 "$PY" \
  "$CODE/hp/ladder_record.py" "$D/tail_r2/release_ls_h23_D100000.0000.npz" "$OUT/direct_s.jsonl" $LOGS \
  --start "$D/tail/h13_M48_ph.npz" --kstar 15 --gain 3.851076e+34 --kstar_json "$D/kstar_r/kstar.json" \
  --note "$NOTE" > "$OUT/record.log" 2>&1 || { echo "FAIL  ladder_record.py"; exit 1; }
"$PY" -I "$CODE/hp/ladder_record_check.py" check "$OUT/direct_s.jsonl" --logs="${LOGS// /,}" \
  --kstar_json="$D/kstar_r/kstar.json" > "$OUT/check.log" 2>&1
echo "check exit $? ($(tail -1 "$OUT/check.log"))"
if [ "$OUT" != "$S" ] && [ -s "$S/direct_s.jsonl" ]; then
  "$PY" -I "$CODE/hp/ladder_record_check.py" compare "$S/direct_s.jsonl" "$OUT/direct_s.jsonl" > /dev/null 2>&1 \
    && echo "same  direct_s.jsonl" || echo "DIFFERS  direct_s.jsonl"
fi
