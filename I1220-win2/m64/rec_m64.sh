#!/bin/bash
# Records of the M 64 reruns, for the D given: rec() of m64_1220.sh, with the shift printed through float, since
# mpmath's mpf takes no "e" format and m64_1220.sh's records failed on an empty shift.
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
W=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2
M=$W/m64
HP=D:/choptuik-i1177/hp; SITE=C:/Users/nathan/Source/site_d100k; PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $M/rec.log; }

rec() {
  local d=$1 O=$M/D$1 OLD=$W/D$1_chain/record.jsonl FINAL GAIN SH rc
  FINAL=$(ls $O/tail/release_ls_h25_D*.npz 2>/dev/null | grep -v _step)
  [ -s "$FINAL" ] && [ -s $O/kstar/kstar.json ] && [ -s $O/tail/h13_M64.npz ] || { log "D$d: tail or kstar files missing, no record"; return 1; }
  grep -q "kstar rc 0" $O/run.log || { log "D$d: run.log has no kstar rc 0, no record"; return 1; }
  GAIN=$($PY - $O/kstar/kstar.json <<'PYEOF'
import json, sys
print(json.load(open(sys.argv[1]))["gain"])
PYEOF
)
  PYTHONPATH="$SITE;$HP" $PY $HP/ladder_record.py $FINAL $O/rec0.jsonl $O/tail/release_ls.jsonl --start $O/tail/h13_M64.npz \
    --kstar 15 --gain $GAIN --kstar_json $O/kstar/kstar.json --note "probe for Delta" > $O/rec0.out 2>&1
  rc=$?
  [ $rc -eq 0 ] || { log "D$d: probe record rc $rc"; return 1; }
  SH=$($PY - $O/rec0.jsonl $OLD <<'PYEOF'
import json, sys
from mpmath import mp, mpf
mp.dps = 50
last = lambda p: json.loads(open(p).read().strip().splitlines()[-1])
a, b = last(sys.argv[1]), last(sys.argv[2])
print(f"{float(abs(mpf(a['Delta']) - mpf(b['Delta']))):.4e}")
PYEOF
)
  [ -n "$SH" ] || { log "D$d: empty shift, no record"; return 1; }
  PYTHONPATH="$SITE;$HP" $PY $HP/ladder_record.py $FINAL $O/record.jsonl $O/tail/release_ls.jsonl --start $O/tail/h13_M64.npz \
    --kstar 15 --gain $GAIN --kstar_json $O/kstar/kstar.json \
    --xcheck "M|$SH|this M 64 full solve against the M 48 full solve of I1220-win2/D$1_chain (both h25 and k* 15), the M 48 to 64 shift at kfree 25" \
    --note "D $d full solve of #1220 at M 64: the M 32 h13 state of I1220-win2/D$1_chain/rls13 resampled to M 64, h13 re-converged, the tail through h25 and k* (ladder_tail_1220.sh e96a7eed, hp d40a9c62)" \
    > $O/record.out 2>&1
  rc=$?
  [ $rc -eq 0 ] || { log "D$d: record rc $rc"; return 1; }
  log "D$d record: $($PY - $O/record.jsonl <<'PYEOF'
import json, sys
r = json.loads(open(sys.argv[1]).read().strip().splitlines()[-1])
print("Delta", r["Delta"], "err_xcheck_M", r["err_xcheck_M"], "err_sum", r["err_sum"])
PYEOF
)"
}

log "start: $*"
for d in "$@"; do
  if [ -e $M/D$d/record.jsonl ]; then log "D$d: record.jsonl exists, skipped"; continue; fi
  rec $d
done
log "records done: $*"
}
