#!/bin/zsh
cd ~/wballrev3/solver/inner_conv
export OMP_NUM_THREADS=1
C=~/in361b/centre_36_m131.json; F=~/outballrev2/flat/flat.npz
run() { local t0=$(date +%s); out=$(nice -n 10 ~/venv/bin/python ball_ident_check.py "$@" 2>&1); rc=$?; echo "$rc | $* | $(echo "$out" | tail -1) | $(( $(date +%s) - t0 )) s"; }
run dyson; run dyson --mutate=exponent; run dyson --mutate=shrink; run dyson --mutate=energy; run dyson --mutate=nowendel
run jordan; run jordan --mutate=nu; run jordan --mutate=sign
run moments $C; run moments $C --mutate=weakA; run moments $C --mutate=noB; run moments $C --mutate=halfmoment
run weights; run weights --mutate=halfexp
run exactmodes $C; run exactmodes $C --mutate=nu
run crop $C; run crop $C --mutate=big
run flatdom $C; run flatdom $C --mutate=keepweight
run circle_pilot $C --J=80 --N=101 --K=256; run circle_pilot $C --J=80 --N=101 --K=256 --mutate=samecircle
run circle_run $C $F --J=80 --N=101 --K=400; run circle_run $C $F --J=80 --N=101 --K=400 --mutate=samecircle
echo END
