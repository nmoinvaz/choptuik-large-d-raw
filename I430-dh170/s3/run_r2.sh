#!/bin/bash
# I430 step 3b: why S3's criterion R failed. (a) planted_dinf.py T1 at the commit that stored T1 reproduces it;
# (b) current code with the D set cut to the stored run's size.
REPO=$HOME/Source/choptuik-430
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
OUT=$(cd "$(dirname "$0")" && pwd)
W=${W:?set W to a scratch path for the old worktree}
echo "start $(date -u '+%Y-%m-%d %H:%M') UTC, code $(git -C "$REPO" rev-parse HEAD)"
git -C "$REPO" worktree add -q --detach "$W" 1078e1ef || exit 2
cp "$W/hp/data/planted_dinf.json" "$OUT/t1_stored_1078e1ef.json"
cd "$W/hp" || exit 2
nice -n 10 $PY planted_dinf.py T1 > "$OUT/t1_old_commit.log" 2>&1
echo "planted_dinf T1 at 1078e1ef exit $?"
cp "$W/hp/data/planted_dinf.json" "$OUT/t1_old_commit_result.json"
cmpjson() {  # a.json akey b.json bkey: max |diff| of lo, hi, centre
  $PY - "$@" <<'PYEOF'
import json, sys
a = json.load(open(sys.argv[1]))[sys.argv[2]]; b = json.load(open(sys.argv[3]))[sys.argv[4]]
print(max(abs(a[k] - b[k]) for k in ("lo_minus_L", "hi_minus_L", "centre_minus_L")))
PYEOF
}
d=$(cmpjson "$OUT/t1_old_commit_result.json" T1 "$OUT/t1_stored_1078e1ef.json" T1)
c=$(cmpjson "$OUT/t1_old_commit_result.json" T1 "$OUT/t1_stored_1078e1ef.json" T2)
echo "R2a: old-commit T1 against stored T1 differs by $d (tolerance 1e-13); control, against stored T2: $c (must exceed 1e-13)"
cd "$REPO/hp" || exit 2
nice -n 10 $PY fractional_powers.py t1-check --out "$OUT" --s3 "$OUT" --alld-max 61.03 > "$OUT/t1_check_61.03.log" 2>&1
echo "R2b: t1-check --alld-max 61.03 exit $? (1 = differs from stored T1 by more than 1e-13)"
tail -n 12 "$OUT/t1_check_61.03.log"
git -C "$REPO" worktree remove --force "$W"
echo "finished $(date -u '+%Y-%m-%d %H:%M') UTC"
