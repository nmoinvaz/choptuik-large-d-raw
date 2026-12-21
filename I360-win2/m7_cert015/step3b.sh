#!/bin/bash
# #360 m7_cert015 step 3b (README.md): a c1check control that can fire at h = 2e-14 (--mutate=far), on step 3's ray
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_cert015/cover
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
cd C:/Users/nathan/Source/choptuik-i360e/solver/proof || exit 2
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step3b.out; }
h=$(git rev-parse --short=8 HEAD); [ "$h" = 4bfd2283 ] || { log "stop: checkout at $h, not 4bfd2283"; exit 4; }
log "start, commit $h, $($PY -c 'import flint; print("python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)')"
P7=$($PY -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
A="--M=7 --h=2e-14 --tag=_cert015 --runsdir=$F/lemma6b1_runs_M7_cert015 --x=$P7"
job() { local n=$1; shift; local s=$(date +%s); timeout 1h "$@" > $F/$n.log 2>&1; local rc=$?; log "$n exit $rc, $(($(date +%s) - s)) s"; return $rc; }
job c1check_b $PY lemma6b1_cover_M.py c1check $A
job c1check_far $PY lemma6b1_cover_M.py c1check --mutate=far $A
log "end"
