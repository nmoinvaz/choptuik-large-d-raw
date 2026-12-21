#!/bin/bash
# #360 m7_cert015 step 3 (README.md): lemma 6b1(7)'s covering on the M = 7 design of 4f5b53c6 (u_in 44)
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_cert015/cover
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
mkdir -p $F
cd C:/Users/nathan/Source/choptuik-i360d/solver/proof || exit 2
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step3.out; }
h=$(git rev-parse --short=8 HEAD); [ "$h" = 4f5b53c6 ] || { log "stop: checkout at $h, not 4f5b53c6"; exit 4; }
log "start, commit $h, $($PY -c 'import flint; print("python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)')"
P7=$($PY -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
A="--M=7 --h=2e-14 --tag=_cert015 --runsdir=$F/lemma6b1_runs_M7_cert015 --x=$P7"
job() { local n=$1; shift; local s=$(date +%s); timeout 12h "$@" > $F/$n.log 2>&1; local rc=$?; log "$n exit $rc, $(($(date +%s) - s)) s"; return $rc; }
$PY lemma6b1_cover_M.py design --M=7 > $F/design.txt 2>&1
job ray $PY lemma6b1_cover_M.py ray --c1 $A || { log "stop: ray failed"; exit 5; }
job row21 $PY lemma6b1_cover_M.py row $A --j=21 || { log "stop: pilot row 21 failed"; exit 6; }
for o in 0,15 1,14,16 2,13,17 3,12,18 4,11,19 5,10,20 6,9 7,8; do
  job rows_${o//,/_} $PY lemma6b1_cover_M.py rows $A --only=$o &
done
wait
job check $PY lemma6b1_cover_M.py check $A --json=$F/lemma6b1_check_M7_cert015.json
job check_droprow21 $PY lemma6b1_cover_M.py check $A --mutate=droprow:21
job check_g0 $PY lemma6b1_cover_M.py check $A --mutate=g0
job c1check $PY lemma6b1_cover_M.py c1check $A
job c1check_nov $PY lemma6b1_cover_M.py c1check --mutate=nov $A
log "end"
