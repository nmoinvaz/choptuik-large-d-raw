#!/bin/zsh
# records each command's exit code and its decisive line
cd ~/w1128l/solver/factored_s
JAC=$HOME/out1128l/jac
PY="nice -n 10 $HOME/venv/bin/python"
run() { # name, expected-exit-description, command...
  local name=$1; shift
  "$@" > $HOME/out1128l/final_$name.log 2>&1; local rc=$?
  echo "$name | exit $rc | $(tail -n 1 $HOME/out1128l/final_$name.log | cut -c1-200)" >> $HOME/out1128l/final_checks.log
}
: > $HOME/out1128l/final_checks.log
run schur $=PY join2_power.py schur --jac=$JAC --csv=join2_power.csv
run zeros $=PY join2_power.py zeros --jac=$JAC --csv=join2_power.csv
run fit $=PY join2_power.py fit --csv=join2_power.csv
run fit_pole_shift $=PY join2_power.py fit --csv=/tmp/fcopy.csv --mutate=pole_shift
run phase $=PY join2_power.py phase --csv=join2_power.csv
run phase_kappa_sign $=PY join2_power.py phase --csv=/tmp/fcopy.csv --mutate=kappa_sign
run band $=PY join2_power.py band --jac=$JAC --csv=join2_power.csv
run band_band_vec $=PY join2_power.py band --jac=$JAC --csv=/tmp/fcopy.csv --mutate=band_vec
run band_kappa_sign $=PY join2_power.py band --jac=$JAC --csv=/tmp/fcopy.csv --mutate=kappa_sign
( ulimit -v 4500000; run sym $=PY join2_power.py sym; run sym_wrong $=PY join2_power.py sym --mutate=sym_wrong )
run selftest $=PY join2_power.py --selftest
for m in rows scale_power planted_power pole_sign kappa_sign fold; do run selftest_$m $=PY join2_power.py --selftest --mutate=$m; done
