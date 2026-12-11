#!/bin/bash
# run_final.sh : the final verification pass, batches of 4 under nice, exit codes in ~/outac19/final/TAG.exit
cd /home/sprite/wac19/solver/harmony/magnetism
source /home/sprite/venv/bin/activate
O=/home/sprite/outac19/final
job() { local tag=$1; shift; ( nice -n 10 "$@" > $O/$tag.log 2>&1; echo $? > $O/$tag.exit ) & }
echo "start $(date -u '+%Y-%m-%d %H:%M')" > $O/_driver.log
job ym_ss_control python ym_ss.py control
job ym_ss_control_mutate python ym_ss.py control --mutate=coef
job ym_ss_roots_control python ym_ss.py roots-control
job ym_ss_polys python ym_ss.py polys 20
wait; echo "batch1 $(date -u '+%H:%M')" >> $O/_driver.log
job ym_ss_compare python ym_ss.py compare 11 13 15 17 19 21 --out=$O/compare_d11-21.jsonl
job ym_ss_compare_mutate python ym_ss.py compare 11 --mutate=coef
job ym_largeD_exact python ym_largeD.py exact 60
job radius_rho_control python ym_largeD.py radius + 0 --mutate=rho
wait; echo "batch2 $(date -u '+%H:%M')" >> $O/_driver.log
job blind_plus_noise0 python ym_largeD.py blind + 0
job blind_minus_noise0 python ym_largeD.py blind - 0
job blind_plus_noise1e-16 python ym_largeD.py blind + 1e-16
job blind_minus_noise1e-16 python ym_largeD.py blind - 1e-16
wait; echo "batch3 $(date -u '+%H:%M')" >> $O/_driver.log
job blind_coef_noise0 python ym_largeD.py blind + 0 --mutate=coef
job blind_coef_noise1e-16 python ym_largeD.py blind + 1e-16 --mutate=coef
job blind_noise_mutate python ym_largeD.py blind + 1e-16 --mutate=noise
job radius_plus_noise0 python ym_largeD.py radius + 0
wait; echo "batch4 $(date -u '+%H:%M')" >> $O/_driver.log
job radius_minus_noise0 python ym_largeD.py radius - 0
job radius_plus_noise1e-16 python ym_largeD.py radius + 1e-16
job radius_minus_noise1e-16 python ym_largeD.py radius - 1e-16
job radius_coef_mutate python ym_largeD.py radius + 0 --mutate=coef
wait; echo "batch5 $(date -u '+%H:%M')" >> $O/_driver.log
job radius_plus_wide python ym_largeD.py radius + 0 --wide
job radius_minus_wide python ym_largeD.py radius - 0 --wide
wait; echo "done $(date -u '+%H:%M')" >> $O/_driver.log
