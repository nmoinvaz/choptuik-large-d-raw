#!/bin/bash
# t5's 00:12 order: gamma at D 3.01090625 M 320 by rii.py on main (choptuik-1153m); waits for D3.010875h's pilot to stop, then the chart checks (stop rule), then the main run
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; F=$R/I1274-mm5/d31090625_m320
Z=$R/I1153-mm5/frontier/D3.01090625cg/nh31090625cgr_D3.010906_M320.npz
SG=8.773959193417163
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
while pgrep -f "tag nh310875h " > /dev/null; do sleep 15; done
log "h stopped, starting the chart checks"
sha=$(shasum -a 256 "$Z" | cut -d' ' -f1); log "input sha256 $sha"
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  bash $S/jobm3.sh $F/chk_$n.log i1274/rii.py $F/chk_$n "$Z" --tilt --check_only --sigma 0 --threads 10 "$@"
  rc=$?
  grep "|F|" $F/chk_$n.log | tail -n 1 >> $F/checks.log
  echo "$n exit $rc" >> $F/checks.log
}
run plain
run control --mutate=chart
run stored --plan stored
echo "checks done $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
ok=$($HOME/Source/venv-1274/bin/python -I - "$F/checks.log" <<'PY'
import re, sys
t = open(sys.argv[1]).read().split("\n")
v = {}
cur = None
for ln in t:
    m = re.match(r"(plain|control|stored) start", ln)
    if m: cur = m.group(1)
    m = re.search(r"\|F\| ([0-9.e+-]+)", ln)
    if m and cur: v[cur] = float(m.group(1))
bad = []
if not (v.get("plain", 1) <= 1e-14): bad.append("plain %s above 1e-14" % v.get("plain"))
if not (v.get("control", 0) > 1e-10): bad.append("control %s does not fire (not above 1e-10)" % v.get("control"))
print("stop: " + "; ".join(bad) if bad else "go plain %s control %s stored %s" % (v["plain"], v["control"], v.get("stored")))
PY
)
log "chart rule: $ok"
case "$ok" in
  go*) bash $S/jobm3.sh $F/rii_m320_block.log i1274/rii.py $F/rii_m320_block "$Z" --tilt --storage block --sigma $SG --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/nh31090625cgr_D3.010906_M320_newton.npz ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
