#!/bin/bash
# timing_pilot.sh HPW OUTDIR LABEL=PY[:OVERLAY] ... : the kernels' Newton-step time, one after the other on an idle machine:
# hp/step_timing_check.py --driver=installed --threads $THR --reps $REPS (its stored M 80 state, its own plan) for each
# candidate, with OVERLAY first on PYTHONPATH when given. Prints each candidate's median wall time of the block Newton call (the
# step pilot.py takes) and its signed change of time against the first candidate; the full outputs go to OUTDIR/<LABEL>.out.
# step_timing_check.py's own checks 1, 2 and 4 fail on every kernel of dh610 (bars of the #1040 driver,
# I1153-dh610/nh/D3.0109375f/ab/jac); only its timings are read here. Exit 1 when a candidate gives no timing.
set -u
HPW=${1:?usage: timing_pilot.sh HPW OUTDIR LABEL=PY[:OVERLAY] ...}; OD=${2:?}; shift 2
THR=${THR:-10}; REPS=${REPS:-3}
mkdir -p "$OD"
base=""; rc=0
for spec in "$@"; do
  label=${spec%%=*}; rest=${spec#*=}; py=${rest%%:*}; ov=""; [ "$rest" != "$py" ] && ov=${rest#*:}
  ( cd "$HPW" && PYTHONPATH=$ov nice -n 10 "$py" step_timing_check.py --driver=installed --threads "$THR" --reps "$REPS" ) > "$OD/$label.out" 2>&1
  med=$(grep -E '^  rep [0-9]+ block: wall' "$OD/$label.out" | awk '{print $5}' | sort -g | awk '{a[NR]=$1} END {if (NR) print a[int((NR+1)/2)]}')
  if [ -z "$med" ]; then echo "$label: no timing ($(tail -n 1 "$OD/$label.out" | cut -c1-160))"; rc=1; continue; fi
  [ -z "$base" ] && base=$med
  echo "$label: median block Newton call $med s ($(awk -v m="$med" -v b="$base" 'BEGIN {printf "%+.1f%%", 100 * (m / b - 1)}') time against the first); $(head -n 1 "$OD/$label.out" | cut -c1-200)"
done
exit $rc
