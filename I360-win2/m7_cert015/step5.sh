#!/bin/bash
# #360 m7_cert015 step 5 (README.md): the checks on X_c = the fallback box, Theorem A's sets, corner_d2's new bar
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
export CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15
M=D:/choptuik-raw-i1070/I360-win2/m7_cert015
F=$M/xc
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
B=$M/kit/data/A_M2_box_M7
CH=data/A_M2_chart_M7_r0.15_x0.15.json
mkdir -p $F
cd C:/Users/nathan/Source/choptuik-i360e/solver/proof || exit 2
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step5.out; }
h=$(git rev-parse --short=8 HEAD); [ "$h" = 0e4f1dfd ] || { log "stop: checkout at $h, not 0e4f1dfd"; exit 4; }
log "start, commit $h, $($PY -c 'import flint; print("python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)')"
job() { local n=$1; shift; local s=$(date +%s); timeout 1h "$@" > $F/$n.log 2>&1; local rc=$?; log "$n exit $rc, $(($(date +%s) - s)) s"; }
job controls_fallback $PY certify_M2.py controls --box=${B}_fallback.json
job recheck_fallback $PY certify_M_recheck.py ${B}_fallback.json
job recheck_fallback_mutate $PY certify_M_recheck.py ${B}_fallback.json --mutate
job hier_mutate_hier_fallback $PY certify_M2.py krawczyk --box=${B}_fallback.json --hier --mutate=hier
job hier_mutate_mpzero_fallback $PY certify_M2.py krawczyk --box=${B}_fallback.json --hier --mutate=mpzero
for b in main fallback w0 chart lin2; do job corner_d2_$b $PY review_360/corner_d2.py ${B}_$b.json $CH $M/kit/corner/M7_; done
job corner_d2_mutate_mid $PY review_360/corner_d2.py ${B}_main.json $CH $M/kit/corner/M7_ --mutate=mid
R="--M=7 --cert=${B}_fallback.json --ray=$M/cover/lemma6b1_runs_M7_cert015/ray.json --six_a=$M/lemma6a/A_M2_6a_M7_cert015.json"
job sets $PY theorem_A_sets_M.py $R
job sets_selftest $PY theorem_A_sets_M.py $R --selftest
log "end"
