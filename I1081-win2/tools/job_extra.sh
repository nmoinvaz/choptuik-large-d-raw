#!/bin/bash
# job_extra.sh NAME: c1check on the stored rays of other runs
export PYTHONUTF8=1 OMP_NUM_THREADS=1
S=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/i1081
PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
W=$S/work/solver/proof
OUT=$S/out2; mkdir -p $OUT
cd $W || exit 1
jk() { $PY -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))['x']))" "$(cygpath -m $1)"; }
run() { n=$1; shift; t0=$(date +%s); $PY lemma6b1_cover_M.py "$@" > $OUT/$n.log 2>&1; echo "$n exit $? $(( $(date +%s)-t0 )) s" >> $OUT/_exits.txt; }
case $1 in
  m5h9_clean) run $1 c1check --M=5 --h=1e-9 --x=$(jk $S/m5h9/ray.json) --runsdir=$(cygpath -m $S/m5h9);;
  m5h9_nov)   run $1 c1check --M=5 --h=1e-9 --x=$(jk $S/m5h9/ray.json) --runsdir=$(cygpath -m $S/m5h9) --mutate=nov;;
  c1ctrl1_clean|c1ctrl2_clean) z=${1:6:1}; run $1 c1check --M=3 --h=1e-9 --x=$(jk $S/c1ctrl$z/ray.json) --runsdir=$(cygpath -m $S/c1ctrl$z);;
  c1ctrl1_nov|c1ctrl2_nov)     z=${1:6:1}; run $1 c1check --M=3 --h=1e-9 --x=$(jk $S/c1ctrl$z/ray.json) --runsdir=$(cygpath -m $S/c1ctrl$z) --mutate=nov;;
esac
