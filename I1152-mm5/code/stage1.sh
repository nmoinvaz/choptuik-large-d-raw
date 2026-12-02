#!/bin/bash
# #1152 stage 1 on mm5 (notes/LOW_D_BELOW.md 4.2): 14 bisections, at most 4 processes at nice 10, longest first.
# Stop rule: each job's --cap (s1_verdict.py's CAP: 9000, 2400, 900 s by dx), and a hard timeout 600 s past it.
{
set -u
PY=$HOME/venv-i1152/bin/python
M=$HOME/Source/i1152-code/solver/matter
F=$HOME/Source/raw-i1152/I1152-mm5
R=$F/runs
mkdir -p "$R" && cd "$R" || exit 1
echo "stage1 start $(date -u '+%Y-%m-%d %H:%M:%S')"
"$PY" "$F/code/s1_verdict.py" jobs > jobs.txt || exit 1
export PY M F
xargs -P 4 -L 1 bash -c '
n=$1 dx=$2 w=$3 cap=$4 p=$5
echo "$p start $(date -u +%H:%M:%S)"
/usr/bin/timeout $((cap + 600)) nice -n 10 "$PY" "$F/code/s1_evolve.py" "$M" "$n" "$p" --dx="$dx" --width="$w" \
  --tol=1e-13 --cap="$cap" > "$p.log" 2>&1
echo "$p exit $? $(date -u +%H:%M:%S)"' _ < jobs.txt
echo "stage1 jobs done $(date -u '+%Y-%m-%d %H:%M:%S')"
"$PY" "$F/code/s1_verdict.py" "$R" "$HOME/Source/i1152-code/hp/data/delta_all.csv" \
  "$HOME/Source/raw-i1152/I1152-mac/series_3p02.csv" "$F" > "$F/stage1_verdict.log" 2>&1
echo "verdict exit $? $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
