#!/bin/bash
# The six D below 216 whose M 32 -> 48 shift failed B3, rerun with the tail at M 64 from their own M 32 h13 states
# (ladder_tail_1220.sh D 146 T OUT 64 25), then each record with err_xcheck_M = |Delta(M 64) - Delta(M 48)| at kfree 25.
# Three lanes of T threads; D 171 is the pilot: the other lanes start after its first h13 outer step at M 64 completes.
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
W=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2
M=$W/m64
T=${T:-5}
TAIL=/c/Users/nathan/Source/i1177-run/ladder_tail_1220.sh
HP=D:/choptuik-i1177/hp; SITE=C:/Users/nathan/Source/site_d100k; PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe
mkdir -p $M
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $M/loop.log; }
[ "$(git hash-object $TAIL)" = "e96a7eedd762d75b2b379c1d4d0c3132930111b2" ] || { log "ladder_tail_1220.sh is not blob e96a7eed"; exit 9; }

rec() {
  local d=$1 O=$M/D$1 OLD=$W/D$1_chain/record.jsonl FINAL GAIN SH
  FINAL=$(ls $O/tail/release_ls_h25_D*.npz 2>/dev/null | grep -v _step)
  [ -s "$FINAL" ] && [ -s $O/kstar/kstar.json ] && [ -s $O/tail/h13_M64.npz ] || { log "D$d: tail or kstar files missing, no record"; return 1; }
  GAIN=$($PY - $O/kstar/kstar.json <<'EOF'
import json, sys
print(json.load(open(sys.argv[1]))["gain"])
EOF
)
  PYTHONPATH="$SITE;$HP" $PY $HP/ladder_record.py $FINAL $O/rec0.jsonl $O/tail/release_ls.jsonl --start $O/tail/h13_M64.npz \
    --kstar 15 --gain $GAIN --kstar_json $O/kstar/kstar.json --note "probe for Delta" > $O/rec0.out 2>&1 || { log "D$d: probe record rc $?"; return 1; }
  SH=$($PY - $O/rec0.jsonl $OLD <<'EOF'
import json, sys
from mpmath import mp, mpf
mp.dps = 50
last = lambda p: json.loads(open(p).read().strip().splitlines()[-1])
a, b = last(sys.argv[1]), last(sys.argv[2])
print(f"{abs(mpf(a['Delta']) - mpf(b['Delta'])):.4e}")
EOF
)
  PYTHONPATH="$SITE;$HP" $PY $HP/ladder_record.py $FINAL $O/record.jsonl $O/tail/release_ls.jsonl --start $O/tail/h13_M64.npz \
    --kstar 15 --gain $GAIN --kstar_json $O/kstar/kstar.json \
    --xcheck "M|$SH|empirical: this M 64 full solve against the M 48 full solve of I1220-win2/D$1_chain (both h25 and k* 15), the M 48 to 64 shift at kfree 25, not a bound" \
    --note "D $d full solve of #1220 at M 64: the M 32 h13 state of I1220-win2/D$1_chain/rls13 resampled to M 64, h13 re-converged, the tail through h25 and k* (ladder_tail_1220.sh e96a7eed, hp d40a9c62)" \
    > $O/record.out 2>&1 || { log "D$d: record rc $?"; return 1; }
  log "D$d record: $($PY - $O/record.jsonl <<'EOF'
import json, sys
r = json.loads(open(sys.argv[1]).read().strip().splitlines()[-1])
print("Delta", r["Delta"], "err_xcheck_M", r["err_xcheck_M"], "err_sum", r["err_sum"])
EOF
)"
}

one() {
  local d=$1 O=$M/D$1
  [ -e $O ] && { log "D$d: folder exists, skipped"; return; }
  mkdir -p $O && cp -r $W/D$1_chain/rls13 $O/ || { log "D$d: copy of rls13 failed"; return; }
  log "D$d start, $T threads"
  bash $TAIL $d 146 $T $O 64 25 >> $O/job.out 2>&1
  log "D$d tail script rc $?: $(tr '\n' ' ' < $O/run.log | tail -c 200)"
  rec $d
}

log "start: 3 lanes of $T threads, pilot D 171.0"
( one 171.0; one 166.0 ) &
end=$(( $(date +%s) + 3600 ))
until grep -q "h13 outer 0: target .* -> " $M/D171.0/tail/rls.log 2>/dev/null; do
  if [ $(date +%s) -gt $end ] || grep -q "tail rc" $M/D171.0/run.log 2>/dev/null; then
    log "pilot: no completed h13 outer step at M 64 within the hour or the tail ended; other lanes not started"; wait; log "all done"; exit 3
  fi
  sleep 30
done
log "pilot: $(grep "h13 outer 0: target .* -> " $M/D171.0/tail/rls.log | head -1 | cut -c1-200)"
( one 170.0; one 167.0 ) &
( one 172.0; one 176.0 ) &
wait
log "all done"
}
