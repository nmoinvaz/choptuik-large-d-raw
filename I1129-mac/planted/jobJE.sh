#!/bin/bash
{
cd "$(dirname "$0")"
J() { nice -n 10 /Users/nathan/venv-314/bin/python join_err.py "$@"; }
echo "== join_err start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_w.txt
J ampl_D1000_p106.npz ampl_D1000_b641.npz --json=join_err_a1.json; r1=$?
J ampl_D1000_p106.npz ampl_D1000_b641.npz --mutate=y5 --json=join_err_a1_mut.json; r2=$?
J ampl_D1000_a8_b106.npz ampl_D1000_a8_b326.npz --K=499 --json=join_err_a8.json; r3=$?
J ampl_D1000_a63_b106.npz ampl_D1000_a63_b326.npz --json=join_err_a63.json; r4=$?
echo "== join_err rc $r1 $r2 $r3 $r4 end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_w.txt
exit
}
