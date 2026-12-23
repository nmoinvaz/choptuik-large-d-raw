#!/bin/bash
# #1326 part A: det M of the second solution at D = 2,000 (hp/second_rates.py of wip/i1326-rates, unchanged). The control
# at D = 1,291 gates the rest. Run below normal priority, 6 rayon threads, one process.      A.sh
powershell -NoProfile -Command "(Get-Process -Id $(cat /proc/$$/winpid)).PriorityClass='BelowNormal'"
HERE=$(cd "$(dirname "$0")" && pwd -W)
export PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=6
PY=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe; H=C:/Users/nathan/Source/choptuik-1326u/hp/second_rates.py
S1=$HERE/win2_D1291_h13.npz; S2=$HERE/../second_D2000/rls13/release_ls_h13_D2000.0000.npz
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $HERE/run.log; }
say "start A"
$PY -u $H check $S1 --expect=1.99956365595177 --threads=6 > $HERE/control.log 2>&1; c=$?; say "control rc $c"
$PY -u $H check $S1 --expect=1.99956365595177 --threads=6 --mutate=slave --it_max=6 > $HERE/mutate_slave.log 2>&1; m=$?; say "mutate=slave rc $m"
[ $c = 0 ] && [ $m = 1 ] || { say "STOP: the control"; exit 2; }
$PY -u $H gauge $S1 $S2 > $HERE/gauge.log 2>&1; say "gauge rc $?"
$PY -u $H scan $HERE/dd.jsonl $S2 --lams=1.2,2.3 --threads=6 > $HERE/dd_scan.log 2>&1; say "dd scan rc $?"
$PY -u $H roots $HERE/roots.csv $S2 --scan=$HERE/dd.jsonl --threads=6 > $HERE/dd_roots.log 2>&1; say "dd root rc $?"
L=$($PY -c "
import csv, mpmath as mp
mp.mp.dps = 30
r = [x for x in csv.DictReader(open(r'$HERE/roots.csv')) if x['method'] == 'bracketed' and x['name'] == 'real rate']
assert len(r) == 1, r
l = mp.mpf(r[0]['lam'])
print(mp.nstr(l - mp.mpf('1e-4'), 17) + ',' + mp.nstr(l + mp.mpf('1e-4'), 17))") || { say "STOP: no single root"; exit 3; }
say "qd at $L"
$PY -u $H scan $HERE/qd.jsonl $S2 --lams=$L --parts=4 --threads=6 > $HERE/qd_root.log 2>&1; say "qd root rc $?"
$PY -u $H scan $HERE/qd.jsonl $S2 --lams=3.4,6.7,11.1 --parts=4 --threads=6 > $HERE/qd_above.log 2>&1; say "qd above rc $?"
say "end"
