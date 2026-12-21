#!/bin/bash
# t5, 2026-12-21: #360 stage 1 at M = 7 (README.md). Every job has a 3 h timeout.
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_stage1
P7=2.71923774123696315458479492729923214043838033110762482864952,1.00002556319903343256860701421799151763792804326687552211241,0.148980081765815358327394151227341286730820536176180862085238,0.0147709109019161642190167288335250214690207127597349346491947,0.00842441670924801110633731069072990920321774709493038386563448,0.00151122567855477607046108317819242122435494843159084322582947,0.000474221876922253350558772404832973443268791583346027694308490,0.000121684325435763527066046035057694935689688015609246794133906
cd C:/Users/nathan/Source/choptuik-i360/solver/proof
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
log "start, main $(git rev-parse --short=8 HEAD), $(python -c 'import flint; print(flint.__version__, flint.__FLINT_VERSION__)')"
{
  echo "usys.log python lemma6_usys_M.py"
  echo "lemmaS_scan_M7.log python lemma6_sector_M.py --M=7 --x=$P7 --scan --json=$F/lemmaS_scan_M7.json"
  for r in 0.07 0.065 0.06 0.055 0.05 0.045; do
    echo "fp_point_r$r.log python fixed_point_M.py --M=7 --x=$P7 --diag --r0=$r --arg=3pi/8"
    echo "fp_box_r$r.log python fixed_point_M.py --M=7 --x=$P7 --diag --r0=$r --arg=3pi/8 --box=1e-6"
    echo "fp_cbox_r$r.log python fixed_point_M.py --M=7 --x=$P7 --diag --r0=$r --arg=3pi/8 --cbox=1e-3"
  done
} > $F/jobs.txt
job() { out=$1; shift; s=$(date +%s); timeout 3h "$@" > $F/$out 2>&1; rc=$?; echo "$out rc $rc $(($(date +%s) - s)) s" >> $F/done.txt; }
export -f job; export F
while read out cmd; do echo "$out $cmd"; done < $F/jobs.txt | xargs -P 10 -L 1 bash -c 'job "$@"' _
log "main exit 0"
