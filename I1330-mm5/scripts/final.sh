#!/bin/sh
# the controls on solutions 1 to 5 and every mutation, with the committed program
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes
cd /Users/nathan/Source/choptuik-1330modes/solver/inner_conv || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') mode_field.py $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -W ignore mode_field.py "$@"; echo "exit $?"; }
for b in "1 st/n1.txt 40 21 60 31" "2 st/n2.txt 50 25 60 31" "3 e25/n3.txt 60 29 70 31" "4 e25/n4.txt 70 29 80 31" "5 e25/n5.txt 80 29 90 31"; do
  set -- $b; S=$O/runs/s$1; mkdir -p "$S"
  run spectrum "$O/law/$2" --J=$3 --M=$4 --out="$S" --procs=2
  run spectrum "$O/law/$2" --J=$5 --M=$6 --out="$S" --procs=2
  for p in 48 96; do run walk "$O/law/$2" --list="$S/spectrum_J$5_M$6.json" --out="$S" --pieces=$p --procs=2; done
done
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done controls"
S=$O/pilot/s1; mkdir -p "$S"
run check "$O/law/e25/n3.txt"
run check "$O/law/e25/n3.txt" --mutate=term
run spectrum "$O/law/st/n1.txt" --J=30 --M=15 --out="$S" --procs=2
for m in q shift; do run spectrum "$O/law/st/n1.txt" --J=30 --M=15 --out="$S" --procs=2 --mutate=$m; done
run walk "$O/law/st/n1.txt" --list="$S/spectrum_J30_M15.json" --out="$S" --procs=2
for m in scale drop; do run walk "$O/law/st/n1.txt" --list="$S/spectrum_J30_M15.json" --out="$S" --procs=2 --mutate=$m; done
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done mutations"
