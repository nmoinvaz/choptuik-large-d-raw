#!/bin/bash
# #1152 stage 1b on mm5 (its terms posted on #1152 before the runs): 15 bisections to the floating-point limit, read
# by rule R. Phase 1: D 3.02 (the pilot), 3.03, 3.05 and 3.1 at dx 2e-4, width 0.75, four processes. If the pilot
# misses the triple term (s1b_verdict.py pilot), stop. Phase 2: the other 11 jobs, at most 4 processes, longest first.
# All at nice 10. Stop rule: each job's --cap (2400 s at dx 2e-4, 7200 s at 1e-4), and a hard timeout 600 s past it.
{
set -u
PY=$HOME/venv-i1152/bin/python
M=$HOME/Source/i1152-code/solver/matter
F=$HOME/Source/raw-i1152/I1152-mm5/stage1b
R=$F/runs
mkdir -p "$R" && cd "$R" || exit 1
echo "stage1b start $(date -u '+%Y-%m-%d %H:%M:%S')"
"$PY" "$F/code/s1b_verdict.py" jobs > jobs.txt || exit 1
export PY M F
JOB='
n=$1 dx=$2 w=$3 cap=$4 p=$5
echo "$p start $(date -u +%H:%M:%S)"
/usr/bin/timeout $((cap + 600)) nice -n 10 "$PY" "$F/code/s1b_evolve.py" "$M" "$n" "$p" --dx="$dx" --width="$w" \
  --cap="$cap" > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"'
head -4 jobs.txt | xargs -P 4 -L 1 bash -c "$JOB" _
"$PY" "$F/code/s1b_verdict.py" pilot "$R" > "$F/pilot_gate.log" 2>&1
g=$?
echo "pilot gate exit $g $(date -u '+%Y-%m-%d %H:%M:%S')"
if [ "$g" -eq 0 ]; then
  tail -n +5 jobs.txt | xargs -P 4 -L 1 bash -c "$JOB" _
  echo "stage1b jobs done $(date -u '+%Y-%m-%d %H:%M:%S')"
else
  echo "pilot misses the triple term: phase 2 not run"
fi
"$PY" "$F/code/s1b_verdict.py" "$R" "$HOME/Source/i1152-code/hp/data/delta_all.csv" \
  "$HOME/Source/raw-i1152/I1152-mac/series_3p02.csv" "$F" > "$F/stage1b_verdict.log" 2>&1
echo "verdict exit $? $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
