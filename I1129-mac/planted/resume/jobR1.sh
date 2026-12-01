#!/bin/bash
# #1129: the resume test of dh370's D 2000 reference (I1129-mac README, "Resume test for dh370's D 2000 reference").
# R2 at D 2000 K 60 first (stop at 40), then R1 at D 250 K 236 (stop at 180) with the control. Two lanes, nice 15.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
U=$S/dh370pkg
ST=$S/states
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_r.txt; }
run() { local T=$1; shift; log $T start; timeout 3600 nice -n 15 "$@" > $T.log 2>&1; log $T "rc $? end"; }
cmp() { local T=$1; shift; nice -n 15 $PY rs_cmp.py "$@" --planted=.. --json=$T.json > $T.log 2>&1; log $T "rc $?"; }
log jobR1 start
R2="--hmob=2 --at=40 --pt=30 --every=10 --lsq_lo=0"
run r2_straight $PY $U/ser_clock.py run $U/D2000.npz $U/mobt 60 2601 r2_straight $R2 --limit_h=1000 &
run r2_stop $PY $U/ser_clock.py run $U/D2000.npz $U/mobt 60 2601 r2_stop $R2 --limit_h=0 &
wait
run r2_nores $PY ./ser_clock.py run $U/D2000.npz mobt_r 60 2601 r2_nores $R2 --limit_h=1000 &
run r2_resume $PY ./ser_clock.py resume $U/D2000.npz mobt_r 60 2601 r2_resume --from=r2_stop --hmob=2 --every=10 &
wait
cmp cmp_r2_nores r2_straight r2_nores --expect=identical
cmp cmp_r2_resume r2_straight r2_resume --expect=pass --k0=40
R1="--hmob=2 --at=180 --pt=170 --every=10 --lsq_lo=100"
run r1_straight $PY $U/ser_clock.py run $ST/D250.npz $U/mobt 236 2601 r1_straight $R1 --limit_h=1000 &
run r1_stop $PY $U/ser_clock.py run $ST/D250.npz $U/mobt 236 2601 r1_stop $R1 --limit_h=0 &
wait
run r1_resume $PY ./ser_clock.py resume $ST/D250.npz mobt_r 236 2601 r1_resume --from=r1_stop --hmob=2 --every=10 &
run r1_ctl $PY ./ser_clock.py resume $ST/D250.npz mobt_r 236 2601 r1_ctl --from=r1_stop --hmob=2 --every=10 \
  --mutate=U:5:0:20 &
wait
cmp cmp_r1_resume r1_straight r1_resume --expect=pass --k0=180
cmp cmp_r1_ctl r1_straight r1_ctl --expect=fire
log jobR1 done
exit
}
