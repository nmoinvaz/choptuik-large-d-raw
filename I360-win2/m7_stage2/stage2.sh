#!/bin/bash
# t5, 2026-12-21: #360 stage 2 at M = 7 (forecast2.md). Every job has a 12 h timeout.
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_stage2
cd C:/Users/nathan/Source/choptuik-i360 && git fetch -q origin && git checkout -q --detach 53991f84 && cd solver/proof
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
log "start, main $(git rev-parse --short=8 HEAD), $(python -c 'import flint; print(flint.__version__, flint.__FLINT_VERSION__)')"
git -C D:/choptuik-raw-i1070 show origin/main:I360-dh610/ord28/data/A_M2_6a_M7.json > $F/A_M2_6a_M7.json
log "6a input sha256 $(sha256sum < $F/A_M2_6a_M7.json | cut -c1-16)"
job() { out=$1; shift; s=$(date +%s); timeout 12h "$@" > $F/$out 2>&1; rc=$?; echo "$out rc $rc $(($(date +%s) - s)) s" >> $F/done.txt; }
job fixed_point_M_table_M7.log python fixed_point_M.py --table --Ms=7 --json=$F/fixed_point_M_table_M7.json &
job fixed_point_M_data_M7.log python fixed_point_M.py --data-table --Ms=7 --json=$F/fixed_point_M_data_M7.json &
job lemma6_sector_M7_rp0.08_1e-6.log python lemma6_sector_M.py --M=7 --rp=0.08 --k=20 --box=1e-6 --Z=0.004489 --json=$F/lemma6_sector_M7_rp0.08_1e-6.json &
job lemma6a_M7_cert.log python lemma6_jump_M.py --M=7 --box=$F/A_M2_6a_M7.json --json=$F/lemma6a_M7_cert.json &
wait
log "main exit 0"
