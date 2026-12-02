#!/bin/bash
# #358 stage 2 on macbook-air-m3 (the plan of #358 comment 7359183518, approved by t5): the vacuum guards, then the
# bisections whose guards pass, longest first; at most 4 processes at nice 10. Stop rule: each guard 900 s, each
# bisection its --cap (900, 2400, 9000 s by dx) and a hard alarm 600 s past it (no timeout(1) here: perl's alarm).
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
EV=$W/probes/p358_evolve_v4.py
O=$W/stage2
mkdir -p "$O/runs" && cd "$O/runs" || exit 1
echo "stage2 start $(date -u '+%Y-%m-%d %H:%M:%S')"
shasum -a 256 "$EV" "$W/matter/ell_collapse.py" "$O/code/p358_verdict.py" "$O/code/stage2.sh"
"$PY" "$O/code/p358_verdict.py" guard_jobs > guard_jobs.txt || exit 1
export PY W EV
xargs -P 4 -L 1 bash -c '
n=$1 dx=$2 p=$3
perl -e "alarm shift; exec @ARGV or die" 900 nice -n 10 "$PY" "$EV" "$W/matter" "$n" "$p" --dx="$dx" \
  --single=1e-10 > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"' _ < guard_jobs.txt
"$PY" "$O/code/p358_verdict.py" guards "$O/runs" > guards.txt || exit 1
grep '^#' guards.txt
grep -v '^#' guards.txt > jobs.txt
echo "guards done $(date -u '+%Y-%m-%d %H:%M:%S'); bisections to run: $(wc -l < jobs.txt)"
xargs -P 4 -L 1 bash -c '
n=$1 dx=$2 w=$3 cap=$4 p=$5
echo "$p start $(date -u +%H:%M:%S)"
perl -e "alarm shift; exec @ARGV or die" $((cap + 600)) nice -n 10 "$PY" "$EV" "$W/matter" "$n" "$p" --dx="$dx" \
  --width="$w" --tol=1e-13 --cap="$cap" > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"' _ < jobs.txt
echo "stage2 jobs done $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
