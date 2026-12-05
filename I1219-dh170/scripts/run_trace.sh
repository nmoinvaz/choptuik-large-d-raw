#!/bin/bash
# #1219 steps 1-2: the band file's rows at each target D (one process per mode, 4 modes at once). usage: run_trace.sh HP RAWLADDER BAND OUTDIR
HP=$1; R=$2; B=$3; O=$4
PY=${PY:-$HOME/Source/choptuik-1169-bump-venv/bin/python}
mkdir -p $O
for m in dec float up down; do
  PYTHONDONTWRITEBYTECODE=1 nice -n 10 $PY -I $(dirname $0)/band_eval.py $HP $R $B --mode=$m --out=$O/band_$m.json > $O/band_$m.log 2>&1 &
done
PYTHONDONTWRITEBYTECODE=1 nice -n 10 $PY -I $(dirname $0)/band_eval.py $HP $R $B --mode=sqrt2 --rows=2828.4271247461903,5656.854249492381 --out=$O/band_sqrt2_rows.json > $O/band_sqrt2.log 2>&1 &
wait
