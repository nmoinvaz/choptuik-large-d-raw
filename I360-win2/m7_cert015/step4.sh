#!/bin/bash
# #360 m7_cert015 step 4 (README.md): lemma 6a(7) on the state box of the main box at xi1 = 0.15, with its controls
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
export CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15
M=D:/choptuik-raw-i1070/I360-win2/m7_cert015
F=$M/lemma6a
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
mkdir -p $F
cd C:/Users/nathan/Source/choptuik-i360d/solver/proof || exit 2
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step4.out; }
log "start, commit $(git rev-parse --short=8 HEAD), $($PY -c 'import flint; print("python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)')"
job() { local n=$1; shift; local s=$(date +%s); timeout 6h "$@" > $F/$n.log 2>&1; local rc=$?; log "$n exit $rc, $(($(date +%s) - s)) s"; return $rc; }
wait-arriba log $M/kit/summary.txt -p '^box_main ' --existing --timeout 10h >> $F/step4.out 2>&1 || { log "stop: no box_main verdict"; exit 5; }
grep -q '^box_main  *expected 0   got 0 .*OK' $M/kit/summary.txt || { log "stop: box_main did not pass"; exit 5; }
job export6a $PY certify_M2.py export6a --box=$M/kit/data/A_M2_box_M7_main.json --out=$F/A_M2_6a_M7_cert015.json || { log "stop: export failed"; exit 5; }
P7=$($PY -c "import json; print(','.join(json.load(open('$F/A_M2_6a_M7_cert015.json'))['p']))")
L="--M=7 --box=$F/A_M2_6a_M7_cert015.json --x=$P7 --rp=0.075 --k=20 --xia=0.0625"
job swap $PY lemma6_jump_M.py $L --mutate=swap --json=$F/lemma6a_M7_cert015_swap.json &
job main $PY lemma6_jump_M.py $L --save-B=$F/lemma6a_M7_cert015_B.json --json=$F/lemma6a_M7_cert015.json
job partial $PY lemma6_jump_M.py $L --load-B=$F/lemma6a_M7_cert015_B.json --mutate=partial
job Bscale $PY lemma6_jump_M.py $L --load-B=$F/lemma6a_M7_cert015_B.json --mutate=Bscale
wait
log "end"
