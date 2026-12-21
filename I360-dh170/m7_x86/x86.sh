#!/bin/bash
# t5, 2026-12-21: #360, Theorem A(7)'s lemmas on x86-64 Linux (README.md), after the W66 gamma job.
F=$HOME/Source/choptuik-large-d-raw/I360-dh170/m7_x86
PY=$HOME/Source/venv-1274/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
log "waiting for the W66 gamma job (rii_a256_block) to end"
wait-arriba proc --full 'rii_a25[6]_block' --timeout 6h --interval 60s > /dev/null 2>&1
rc=$?
[ $rc = 0 ] || { log "stop: wait rc $rc"; exit 3; }
log "gamma job gone"
cd $HOME/Source/choptuik-i360/solver/proof
h=$(git rev-parse --short=8 HEAD); [ "$h" = 6a85d7fc ] || { log "stop: checkout at $h"; exit 4; }
log "start, main $h, $($PY -c 'import flint; print(flint.__version__, flint.__FLINT_VERSION__)')"
git -C $HOME/Source/choptuik-large-d-raw fetch -q origin
git -C $HOME/Source/choptuik-large-d-raw show origin/main:I360-dh610/ord28/data/A_M2_6a_M7.json > $F/A_M2_6a_M7.json
log "6a input sha256 $(sha256sum < $F/A_M2_6a_M7.json | cut -c1-16)"
P7=$($PY -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
job() { out=$1; shift; s=$(date +%s); nice -n 10 timeout 12h "$@" > $F/$out 2>&1; rc=$?; echo "$out rc $rc $(($(date +%s) - s)) s" >> $F/done.txt; }
job lemma6a_M7_cert.log $PY lemma6_jump_M.py --M=7 --box=$F/A_M2_6a_M7.json --x=$P7 --rp=0.075 --k=20 --xia=0.0625 --json=$F/lemma6a_M7_cert.json &
{ job fixed_point_M_table_M7.log $PY fixed_point_M.py --table --Ms=7 --json=$F/fixed_point_M_table_M7.json
  job fixed_point_M_data_M7.log $PY fixed_point_M.py --data-table --Ms=7 --json=$F/fixed_point_M_data_M7.json
  job lemma6_sector_M7_rp0.07_1e-6.log $PY lemma6_sector_M.py --M=7 --rp=0.07 --k=20 --box=1e-6 --x=$P7 --json=$F/lemma6_sector_M7_rp0.07_1e-6.json; } &
wait
log "main exit 0"
