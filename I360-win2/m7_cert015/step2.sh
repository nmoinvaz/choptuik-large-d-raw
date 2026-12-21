#!/bin/bash
# #360 m7_cert015 step 2 (README.md): the M = 7 C2 kit on the path rho = xi1 = 0.15, box runs at Taylor orders 28/16
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_cert015
W=C:/Users/nathan/Source/choptuik-i360c
export PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe JOBS=10 CAP_BOX=10h CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step2.out; }
log "start, commit $(git -C $W rev-parse --short=8 HEAD)"
CERTIFY_M_NTAY=28 CERTIFY_M_NJAC=16 bash $W/solver/proof/m7_c2_kit.sh $F/kit setup runs >> $F/kit.out 2>&1
log "runs exit $?"
bash $W/solver/proof/m7_c2_kit.sh $F/kit checks >> $F/kit.out 2>&1
log "checks exit $?"
