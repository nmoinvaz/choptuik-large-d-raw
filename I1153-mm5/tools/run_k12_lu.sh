#!/bin/bash
# order (k12): is the f64 LU step of (j)'s weak_dir runs accurate? J dz + F by the exact jvp, on the converged D 3.04315 tilted states
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
PY="nice -n 5 $HP_REPO/.venv/bin/python -u $R/tools/k11_lu_check.py"
s384=$RAW/I1231-mm5e/inputs/pilot_D3.043150_M384.npz; s512=$RAW/I1231-mm5e/out/pilot_D3.043150_M512.npz
W=$R/out/weak
$PY $s384 $W/t343_D3.04315_M384_X.npz $W/k12_lu_M384.json > $W/k12_lu_M384.log 2>&1; echo "$(date -u +%T) k12 M384 exit $?" >> $W/run_k12.log
$PY $s384 $W/t343_D3.04315_M384_X.npz $W/k12_lu_M384_mut.json --mutate > $W/k12_lu_M384_mut.log 2>&1; echo "$(date -u +%T) k12 M384 mutated exit $?" >> $W/run_k12.log
$PY $s512 $W/t343_D3.04315_M512_X.npz $W/k12_lu_M512.json > $W/k12_lu_M512.log 2>&1; echo "$(date -u +%T) k12 M512 exit $?" >> $W/run_k12.log
