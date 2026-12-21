#!/bin/bash
# #360 m7_cert015 step 1b (README.md): lemma 6a(7) pilots and the 6b1(7) probe, not rigorous
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_cert015/pilot6
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
mkdir -p $F
cd C:/Users/nathan/Source/choptuik-i360d/solver/proof || exit 2
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step1b.out; }
log "start, commit $(git rev-parse --short=8 HEAD), $($PY -c 'import flint; print("python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)')"
P7=$($PY -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
job() { local n=$1; shift; timeout 6h "$@" > $F/$n.log 2>&1; log "$n exit $?"; }
L="--M=7 --xia=0.0625 --rp=0.075 --k=20 --x=$P7"
job a0 $PY lemma6_jump_M.py $L --pilot=3.7e-9 --xi1=0.3 --rho=0.2 &
job a1 $PY lemma6_jump_M.py $L --pilot=1e-10 --xi1=0.15 --rho=0.15 &
job a2 $PY lemma6_jump_M.py $L --pilot=1e-12 --xi1=0.15 --rho=0.15 &
A=24:70,20:70,16:60,14:60,12:60,10:50,8:50
for g in 1,6,11,16 2,7,12,17 3,8,13,18 4,9,14,19 5,10,15; do
  job probe_${g//,/_} $PY lemma6b1_cover_M.py probe --M=7 --rows=$g --alts=$A &
done
wait
log "end"
