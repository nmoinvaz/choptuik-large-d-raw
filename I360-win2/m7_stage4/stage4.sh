#!/bin/bash
# t5, 2026-12-21: #360 stage 4, lemma 6b1(7)'s covering (forecast.md).
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_stage4
cd C:/Users/nathan/Source/choptuik-i360/solver/proof
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
h=$(git rev-parse --short=8 HEAD); [ "$h" = 6a85d7fc ] || { log "stop: checkout at $h, not 6a85d7fc"; exit 4; }
P7=$(python -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
A="--M=7 --h=2e-14 --tag=_cert --x=$P7"
log "start, main $h, $(python -c 'import flint; print(flint.__version__, flint.__FLINT_VERSION__)')"
job() { out=$1; shift; s=$(date +%s); timeout 24h "$@" > $F/$out 2>&1; rc=$?; echo "$out rc $rc $(($(date +%s) - s)) s" >> $F/done.txt; return $rc; }
job probe.log python lemma6b1_cover_M.py probe --M=7 &
job ray.log python lemma6b1_cover_M.py ray --c1 ${A} || { log "stop: ray failed"; wait; exit 5; }
log "ray done"
job row21.log python lemma6b1_cover_M.py row ${A} --j=21 || { log "stop: pilot row 21 failed"; wait; exit 6; }
log "pilot row 21 done"
for i in 0 1 2 3 4 5 6 7 8 9; do
  o=$i; [ $((i + 10)) -le 20 ] && o="$o,$((i + 10))"; [ $((i + 20)) -le 20 ] && o="$o,$((i + 20))"
  job rows_$i.log python lemma6b1_cover_M.py rows ${A} --only=$o &
done
wait
log "rows done: $(grep -c 'rc 0' $F/done.txt) of $(wc -l < $F/done.txt) jobs exit 0"
job check.log python lemma6b1_cover_M.py check ${A} --json=$F/lemma6b1_check_M7_cert.json
job c1check.log python lemma6b1_cover_M.py c1check ${A}
job c1check_mut_nov.log python lemma6b1_cover_M.py c1check --mutate=nov ${A}
cp -r lemma6b1_runs_M7_cert $F/
log "main exit 0"
