#!/bin/zsh
source VENV/bin/activate
cd REVIEW_OUT/scratch
python - <<'PY'
import mpmath as mp
mp.mp.dps=60
rc=mp.mpf("1.079404393314556919795892437350991368813")
open('REVIEW_OUT/runs/r_plus.txt','w').write(mp.nstr(rc+mp.mpf(10)**-14,45))
open('REVIEW_OUT/runs/r_minus.txt','w').write(mp.nstr(rc-mp.mpf(10)**-14,45))
PY
nice -n 10 python truth_series2.py 1500 1250 $(cat REVIEW_OUT/runs/r_plus.txt) REVIEW_OUT/runs/my_series_rplus.json > REVIEW_OUT/runs/truth_series_rplus.log 2>&1
nice -n 10 python truth_series2.py 1500 1250 $(cat REVIEW_OUT/runs/r_minus.txt) REVIEW_OUT/runs/my_series_rminus.json > REVIEW_OUT/runs/truth_series_rminus.log 2>&1
