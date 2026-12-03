#!/bin/bash
# check_gauss_mp.py: the four parts and their must-fail mutations, from lean/scratch1135/gauss/.
{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/gauss || exit 1
PY=/Users/nathan/venv-314/bin/python
run() { # run <log> <args...>
  log=$1; shift
  date -u '+%Y-%m-%d %H:%M:%S start '"$log"
  nice -n 10 $PY check_gauss_mp.py "$@" > "$log" 2>&1
  echo "$log exit $?"
}
$PY -c 'import mpmath, sys; print("python", sys.version.split()[0], "mpmath", mpmath.__version__)'
run mp_euler.log --part=euler
run mp_euler_exp.log --part=euler --mut=exp
run mp_conn.log --part=conn
run mp_conn_sig.log --part=conn --mut=sig
run mp_gauss.log --part=gauss
run mp_gauss_ab.log --part=gauss --mut=ab
run mp_points.log --part=points
run mp_points_true.log --part=points --mutate=true
date -u '+%Y-%m-%d %H:%M:%S done'
exit
}
