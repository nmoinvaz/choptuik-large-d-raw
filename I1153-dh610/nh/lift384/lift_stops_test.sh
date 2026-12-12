#!/bin/bash
# Controls for lift_stops.sh: each stop must fire on the failed D 3.0184 walk step and not on a converged one. Run from the hp folder:
#   cd ~/Source/choptuik-1153-nh/hp && source ~/Source/venv-1153/bin/activate && bash <this folder>/lift_stops_test.sh
H=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh
W=$H/cont384; S=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
source $S/lift_stops.sh
F=$W/D3.0184/run; G=$W/D3.0193/run
bad=0
t() { # name expected_rc N jsonl ckpt
  out=$(lift_stops $3 $4 $5); rc=$?
  if [ $rc -eq $2 ]; then echo "ok   $1 (rc $rc) ${out}"; else echo "FAIL $1: rc $rc, expected $2 ${out}"; bad=1; fi
}
t "cut fires: 3.0184 call 6, seed bands"      1 6 $F/nh_D3.0184_M384.jsonl $S/seed384_from320_D3.0180.npz
t "bands fire: 3.0184 iterate, call 2"        1 2 $F/nh_D3.0184_M384.jsonl $F/nh_D3.0184_M384_ckpt.npz
t "pass: seed bands, call 2"                  0 2 $F/nh_D3.0184_M384.jsonl $S/seed384_from320_D3.0180.npz
t "pass: 3.0193 call 5 (cut 4e4), its state"  0 5 $G/nh_D3.0193_M384.jsonl $G/nh_D3.0193_M384.npz
t "no checkpoint stops"                       1 2 $G/nh_D3.0193_M384.jsonl $S/missing.npz
exit $bad
