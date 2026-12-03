#!/bin/bash
# check_binet_mp.py: the four parts and their must-fail mutations, from lean/scratch1135/binet/.
{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/binet || exit 1
PY=/Users/nathan/venv-314/bin/python
run() { # run <log> <args...>
  log=$1; shift
  date -u '+%Y-%m-%d %H:%M:%S start '"$log"
  nice -n 10 $PY check_binet_mp.py "$@" > "$log" 2>&1
  echo "$log exit $?"
}
$PY -c 'import mpmath, sys; print("python", sys.version.split()[0], "mpmath", mpmath.__version__)'
run mp_series.log --part=series
run mp_series_eps.log --part=series --mut=eps
run mp_series_bpos.log --part=series --mut=bpos
run mp_growth.log --part=growth
run mp_growth_eps.log --part=growth --mut=eps
run mp_rep.log --part=rep
run mp_rep_sign.log --part=rep --mut=sign
run mp_points.log --part=points
run mp_points_true.log --part=points --mutate=true
date -u '+%Y-%m-%d %H:%M:%S done'
exit
}
