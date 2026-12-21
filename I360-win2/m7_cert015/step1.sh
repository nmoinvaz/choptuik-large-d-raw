#!/bin/bash
# #360 m7_cert015 step 1 (README.md): the inputs of the path rho = xi1 = 0.15, then the pilot arms
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_cert015
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
cd C:/Users/nathan/Source/choptuik-i360c/solver/proof || exit 2
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step1.out; }
log "start, commit $(git rev-parse --short=8 HEAD), $($PY -c 'import flint; print("python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)')"
mkdir -p $F/pilot
arm() {   # name, chart, then environment assignments
  local n=$1 c=$2; shift 2
  env "$@" CERTIFY_M_NTAY=28 CERTIFY_M_NJAC=16 timeout 2h $PY certify_M2.py box 7 --chart=$c --h=1e-14 \
    --w=1e-29,1e-31,1e-32 --pilot=400 --out=$F/pilot/$n.json --log=$F/pilot/$n.steps.log > $F/pilot/$n.log 2>&1
  log "$n exit $?"
}
arm p020 data/A_M2_chart_M7.json &
CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 JOBS=10 PY=$PY bash m7_c2_kit.sh $F/prep setup inputs >> $F/step1.out 2>&1
rc=$?
log "inputs exit $rc"
[ $rc = 0 ] && arm p015 data/A_M2_chart_M7_r0.15_x0.15.json CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15
wait
log "end"
