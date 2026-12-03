#!/bin/bash
# check_stepv_mp.py: the five parts and their must-fail mutations, from lean/scratch1135/stepv/, logs in mp/.
{
cd /Users/nathan/Source/choptuik-1135/lean/scratch1135/stepv || exit 1
PY=/Users/nathan/venv-314/bin/python
run() { # run <log> <args...>
  log=mp/$1; shift
  date -u '+%Y-%m-%d %H:%M:%S start '"$log"
  nice -n 10 $PY check_stepv_mp.py "$@" > "$log" 2>&1
  echo "$log exit $?"
}
$PY -c 'import mpmath, sys; print("python", sys.version.split()[0], "mpmath", mpmath.__version__)'
run mp_coef.log --part=coef
run mp_coef_k2.log --part=coef --mut=k2
run mp_coef_d.log --part=coef --mut=d
run mp_coef_alpha.log --part=coef --mut=alpha
run mp_fn.log --part=fn
run mp_fn_eps.log --part=fn --mut=eps
run mp_fn_k2.log --part=fn --mut=k2
run mp_growth.log --part=growth --out=mp/growth_B.csv
run mp_growth_alpha.log --part=growth --mut=alpha
run mp_growth_k2.log --part=growth --mut=k2
run mp_closed.log --part=closed --out=mp/closed_C.csv
run mp_closed_drop.log --part=closed --mut=drop --out=mp/closed_C_drop.csv
run mp_closed_k2.log --part=closed --mut=k2
run mp_points.log --part=points
run mp_points_true.log --part=points --mutate=true
date -u '+%Y-%m-%d %H:%M:%S done'
exit
}
