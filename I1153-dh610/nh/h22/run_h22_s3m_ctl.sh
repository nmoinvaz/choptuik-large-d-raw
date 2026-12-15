#!/bin/bash
# #1153 h22, t5's two control builds (hc 15 Dec 2026), one after the other, one thread, nice 19, beside call 2 of D3.0145f, build only, state 0's residual only:
# (i) 3.01475f copied to D 3.0145 (Delta and every unknown Z1's), (ii) the secant through 3.01475f and 3.0150f. build_ctl_b3.py wraps march_rn.py --build (rev fcf6368e) with
# the start replaced and prints the residual by block beside the plans' step counts. Bars written before the run: both |F| in 0.8e-3 to 1.3e-3: the interpolation adds nothing
# at the max|F| level; (i) above 2e-3: the cubic was helping, the hypothesis is out; else no verdict. t5's candidate, to score: the plan (valley segment 6 and last segment 20 differ
# in step count between Z1's plan and the new one): max|F| in the blocks of those segments (blocks 7 and 21) supports it, elsewhere is against it.
# systemd-run --user --unit=i1153h22v bash run_h22_s3m_ctl.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
H=${H7:-$LIVE/I1153-dh610/nh/h22}
PY=$HOME/Source/venv-1153/bin/python3
D=${D:-3.0145}
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
Z1=$H/D3.01475f/cj301475fh22_D3.014750_M384_fail.npz
Z2=$H/D3.0150/cj30150h22_D3.0150_M384_fail.npz
Z3=$H/conv/cj30155h22c_D3.0155_M384.npz
for z in $Z1 $Z2 $Z3; do [ -f $z ] || { log "ctl: no state $z"; exit 3; }; done
for pair in "copy v" "secant w"; do
  set -- $pair; ctl=$1; sfx=$2
  P=$H/D${D}$sfx; t=h${D//./}$sfx
  mkdir -p $P
  [ -e $P/README.md ] || cat > $P/README.md <<EOF2
# I1153-dh610/nh/h22/D${D}$sfx: control build at D $D, $ctl (state 0 only)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 15 Dec 2026).
$( [ $ctl = copy ] && echo "3.01475f's state copied to D $D (D replaced, every unknown and Delta Z1's)" || echo "the secant through 3.01475f and 3.0150f at D $D" ), then march_rn.py --build's own steps (hold, chart on the
predicted state's march, B1, B2) through build_ctl_b3.py, one thread, nice 19, beside call 2 of D3.0145f. Only state 0's |F| and its residual by block are read; no pilot call.
Bars: (i) and (ii) both 0.8e-3 to 1.3e-3: the interpolation adds nothing at the max|F| level; (i) above 2e-3: the cubic was helping. Script run_h22_s3m_ctl.sh. Forecast and scoring desk_h22.md.
EOF2
  log "D $D ctl $ctl build start, 1 thread nice 19"
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 nice -n 19 $PY -I -u $HOME/Source/scratch1153/build_ctl_b3.py --ctl $ctl \
    --build $P $Z1 $Z2 $Z3 $D --tag ${t}q --threads 1 --delta0 quad --hold_k 60 --refs $LIVE-push > $P/${t}q_build.out 2>&1
  rc=$?
  log "D $D ctl $ctl build rc $rc: $(grep -h 'kernel on the new chart' $P/${t}q_build.out | cut -c1-200)"
done
log "D $D ctl builds end"
