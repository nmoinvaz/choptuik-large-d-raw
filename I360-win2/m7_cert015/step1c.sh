#!/bin/bash
# #360 m7_cert015 step 1c (README.md): the probe of the new M = 7 design's rows 15-21, not rigorous
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_cert015/pilot6
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
cd C:/Users/nathan/Source/choptuik-i360d/solver/proof || exit 2
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/step1c.out; }
log "start, commit $(git rev-parse --short=8 HEAD)"
$PY lemma6b1_cover_M.py design --M=7 > $F/design_M7.txt 2>&1
for a in 15:20:70 16:16:60 17:14:60 18:12:60 19:12:60 20:8:50 21:8:50; do
  IFS=: read -r j r n <<< "$a"
  ( timeout 1h $PY lemma6b1_cover_M.py probe --M=7 --rows=$j --alts=$r:$n,$((r + 2)):$n,$r:$((n + 10)) > $F/probe2_$j.log 2>&1; log "probe2_$j exit $?" ) &
done
wait
log "end"
