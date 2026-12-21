#!/bin/bash
# t5, 2026-12-21: #360 stage 3 at M = 7 (forecast.md). Every job has a 12 h timeout.
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_stage3
C=6a85d7fc
cd C:/Users/nathan/Source/choptuik-i360 && git fetch -q origin && git checkout -q --detach $C && cd solver/proof
P7=$(python -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
log "start, main $(git rev-parse --short=8 HEAD), $(python -c 'import flint; print(flint.__version__, flint.__FLINT_VERSION__)')"
cp D:/choptuik-raw-i1070/I360-win2/m7_stage2/A_M2_6a_M7.json $F/
log "6a input sha256 $(sha256sum < $F/A_M2_6a_M7.json | cut -c1-16)"
job() { out=$1; shift; s=$(date +%s); timeout 12h "$@" > $F/$out 2>&1; rc=$?; echo "$out rc $rc $(($(date +%s) - s)) s" >> $F/done.txt; }
job lemma6a_M7_cert.log python lemma6_jump_M.py --M=7 --box=$F/A_M2_6a_M7.json --x=$P7 --rp=0.075 --k=20 --xia=0.0625 --json=$F/lemma6a_M7_cert.json &
job lemma6_sector_M7_rp0.07_1e-6.log python lemma6_sector_M.py --M=7 --rp=0.07 --k=20 --box=1e-6 --x=$P7 --json=$F/lemma6_sector_M7_rp0.07_1e-6.json &
job control_rp0.13.log python lemma6_sector_M.py --M=7 --rp=0.13 --k=10 --x=$P7 &
job control_rO0.04.log python lemma6_sector_M.py --M=7 --rp=0.07 --k=20 --box=1e-6 --rO=0.04 --x=$P7 &
job control_series.log python lemma6_sector_M.py --M=7 --rp=0.07 --k=20 --mutate=series --x=$P7 &
wait
log "main exit 0"
