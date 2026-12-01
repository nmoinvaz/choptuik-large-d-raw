#!/bin/bash
# #1129: A_0's own loss at t_J per D (README, "A_0's own loss at t_J per D", written 09:40), with the plant10 control.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
export PYTHONPATH=$S/site1129b
ST=$S/states
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
log jobA0 start
a0() {
  local T=carry/a0loss_D$1; shift
  timeout 7200 nice -n 15 $PY a0_loss.py "$@" --json=$T.json > $T.log 2>&1; log $T "rc $?"
  timeout 7200 nice -n 15 $PY a0_loss.py "$@" --ctl=plant10 > ${T}_ctl.log 2>&1; log ${T}_ctl "rc $? (0 = control fired)"
}
a0 250 fam_D250_a2_b641.npz $ST/D250.npz carry/ser_D250_a2_b106.npz carry/ser_D250_a2_b213.npz carry/ser_D250_a2_b425.npz
a0 1000 fam_D1000_a2_b1302.npz $ST/D1000.npz carry/ser_D1000_a2_b106.npz carry/ser_D1000_a2_b213.npz \
  carry/ser_D1000_a2_b425.npz
a0 2000 fam_D2000_a2_b2601.npz $ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz \
  carry/ser_D2000_a2_b106.npz carry/ser_D2000_a2_b425.npz
log jobA0 done
exit
}
