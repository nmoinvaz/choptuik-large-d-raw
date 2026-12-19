#!/usr/bin/env bash
# Makes D 100000's ladder record (README.md gives the inputs and the checks). Needs bash.
#   bash make_record.sh <choptuik-large-d checkout> <raw folder I1098-win2/ladder/D100000> <python with mpmath, numpy> <new dir>
# kstar_before.json is kstar_r/kstar.json as the k* rerun wrote it before its re-converge.
# Writes OUT/direct_s.jsonl and OUT/check.log (the checker at its default err_tail bar, 2e-26), and prints "same" or "DIFFERS" against the stored record (all keys).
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
blob "$S/kstar_before.json" 84295ec9e28318b20ffe9441606933c1e0770416
NOTE="D 100000 far point on win2, kernel site_d100k (hp 16166226): the M 48 tail h13..h23 in tail/ and its second resume \
tail_r2/ (rc 0, 2026-12-18 17:29 UTC). The tail's h15 ended at release_ls's Delta floor at outer 1 (done false, pending \
dDelta -2.21e-23), so err_resid is the k* stage's bound before its re-converge: gain 3.851076e34 (kstar/gain.log, \
kstar_gain.py at kfreeze 15) x that floor record's |F| 6.0247e-58. kstar_r/ re-converges the k* system."
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH="$CODE/hp" nice -n 10 "$PY" \
  "$CODE/hp/ladder_record.py" "$D/tail_r2/release_ls_h23_D100000.0000.npz" "$OUT/direct_s.jsonl" \
  "$D/tail/release_ls.jsonl" "$D/tail_r2/release_ls.jsonl" --start "$D/tail/h13_M48_ph.npz" --kstar 15 \
  --gain 3.851076e+34 --F_kstar 6.0247112182907115e-58 --note "$NOTE" > "$OUT/record.log" 2>&1 || { echo "FAIL  ladder_record.py"; exit 1; }
"$PY" -I "$CODE/hp/ladder_record_check.py" check "$OUT/direct_s.jsonl" \
  --logs="$D/tail/release_ls.jsonl,$D/tail_r2/release_ls.jsonl" --kstar_json="$S/kstar_before.json" > "$OUT/check.log" 2>&1
echo "check exit $? ($(tail -1 "$OUT/check.log"))"
if [ "$OUT" != "$S" ] && [ -s "$S/direct_s.jsonl" ]; then
  "$PY" -I "$CODE/hp/ladder_record_check.py" compare "$S/direct_s.jsonl" "$OUT/direct_s.jsonl" > /dev/null 2>&1 \
    && echo "same  direct_s.jsonl" || echo "DIFFERS  direct_s.jsonl"
fi
