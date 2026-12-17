#!/bin/bash
# run_D4.sh : D4 of t5's m436 order (#1153, h22): the solve step of renew.sh on the W58 design npz of the stopped renewal, at its own D, outputs in diag_m435/D4/ only.
# renew.sh's command: NICE=10 bash pjo_d.sh LOG START OUT --tag TAG --threads 10 FLAGS, with the lanes' flags, no --D, no --Delta0 (pilot of choptuik-1153q d069412f).
set -u
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; D=$H/chart2/diag_m435; O=$D/D4
START=$H/chart2/W58/build/nh30909375h22wc2bs_D3.009094_M320.npz
FLAGS="--tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30"
mkdir -p "$O"
echo "$(date -u '+%H:%M:%S') D4 start: $START sha256 $(shasum -a 256 "$START" | cut -c1-16)" >> "$D/diag.log"
NICE=10 bash $HOME/Source/i1274-scratch/pjo_d.sh "$O/run_D4.out" "$START" "$O" --tag diagD4 --threads 10 $FLAGS
rc=$?
echo "$(date -u '+%H:%M:%S') D4 solve ended rc $rc" >> "$D/diag.log"
