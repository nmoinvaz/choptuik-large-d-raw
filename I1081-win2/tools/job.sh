#!/bin/bash
# job.sh NAME: one c1check experiment of #1081's item 2, from the scratch work copy (the branch's lemma6b1_cover_M.py)
export PYTHONUTF8=1 OMP_NUM_THREADS=1
S=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/i1081
PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
W=$S/work/solver/proof
OUT=$S/out2; mkdir -p $OUT
cd $W || exit 1
jk() { $PY -c "import json, sys; print(','.join(json.load(open(sys.argv[1]))['x']))" "$(cygpath -m $1)"; }
P3=$(jk $W/lemma6b1_runs_M3_cert/ray.json)
run() {   # run LOGNAME ARGS...: the command, its output to OUT/LOGNAME.log, its exit status to _exits.txt
  n=$1; shift
  t0=$(date +%s)
  $PY lemma6b1_cover_M.py "$@" > $OUT/$n.log 2>&1
  echo "$n exit $? $(( $(date +%s)-t0 )) s" >> $OUT/_exits.txt
}
case $1 in
  r1_clean) run $1 c1check --M=3 --h=1.1e-9 --x=$P3 --tag=_cert;;
  r1_nov)   run $1 c1check --M=3 --h=1.1e-9 --x=$P3 --tag=_cert --mutate=nov;;
  m5_clean) run $1 c1check --M=5 --h=1e-18 --x=$(jk $S/m5/ray.json) --runsdir=$(cygpath -m $S/m5);;
  m5_nov)   run $1 c1check --M=5 --h=1e-18 --x=$(jk $S/m5/ray.json) --runsdir=$(cygpath -m $S/m5) --mutate=nov;;
  exc1_clean|exc2_clean) z=${1:3:1}; run $1 c1check --M=3 --h=1e-11 --x=$(jk $S/exc$z/ray.json) --runsdir=$(cygpath -m $S/exc$z);;
  exc1_nov|exc2_nov)     z=${1:3:1}; run $1 c1check --M=3 --h=1e-11 --x=$(jk $S/exc$z/ray.json) --runsdir=$(cygpath -m $S/exc$z) --mutate=nov;;
  exc1_old|exc2_old)     z=${1:3:1}; run $1 c1check --M=3 --h=1e-11 --x=$(jk $S/exc$z/ray.json) --runsdir=$(cygpath -m $S/exc$z) --mutate=nov --c1tol=1e-11;;
  chain_*)  e=${1#chain_}; H=1e-$e; tag=_t$e
            run ray_$e ray --c1 --M=3 --h=$H --x=$P3 --tag=$tag
            run t${e}_clean c1check --M=3 --h=$H --x=$P3 --tag=$tag
            run t${e}_nov   c1check --M=3 --h=$H --x=$P3 --tag=$tag --mutate=nov
            run t${e}_old   c1check --M=3 --h=$H --x=$P3 --tag=$tag --mutate=nov --c1tol=1e-11
            run t${e}_oldclean c1check --M=3 --h=$H --x=$P3 --tag=$tag --c1tol=1e-11;;
esac
