#!/usr/bin/env bash
# sigma at K 53, J 1250, 1280 bits at omega/omega_inf 1.18, 1.19, 1.20 at once (README.md here), below normal priority.
cd /d/choptuik-s1z/solver/inner_amp || exit 9
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RAYON_NUM_THREADS=1 PYTHONFAULTHANDLER=1
PY=/c/Users/nathan/Source/venv-t177/Scripts/python.exe
R=D:/choptuik-large-d-raw/I1326-win2-s1z
echo "start $(date -u '+%Y-%m-%d %H:%M:%S UTC') code $(git rev-parse --short=8 HEAD)" >> $R/exits.txt
for wf in ${1:-1.18 1.19 1.20}; do
  ( t=$(date +%s)
    timeout 48h nice -n 10 "$PY" -u amp_flint_par.py $wf ${K:-53} 1250 1280 --procs 3 --fit phys --mf 6:12 --fit-step 1 \
      --out $R/sigF_w${wf}_K${K:-53}_J1250_p1280.json > $R/w${wf}_K${K:-53}.log 2>&1; rc=$?
    echo "w$wf exit $rc wall $(( $(date +%s) - t ))s $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> $R/exits.txt ) &
done
wait
echo "done $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> $R/exits.txt
