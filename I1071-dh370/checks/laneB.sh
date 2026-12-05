source $(dirname $0)/lib.sh
t derive_factored solver/factored 0 $PY derive_factored.py
for k in 1 2 3 4 5 6 7; do t derive_factored_mut$k solver/factored 1 $PY derive_factored.py --mutate=$k; done
t ell_mc_check solver/matter 0 $PY ell_mc_check.py
t ell_formS_check solver/matter 0 $PY ell_formS_check.py
t ell_collapse_dd_selftest solver/matter 0 $PY ell_collapse_dd.py selftest
t ell_collapse_dd_selftest_prod solver/matter 1 $PY ell_collapse_dd.py selftest --mutate=prod
t ell_vac_dd_selftest solver/matter 0 $PY ell_vac_dd.py selftest
t ell_vac_dd_selftest_prod solver/matter 1 $PY ell_vac_dd.py selftest --mutate=prod
t sing_noise_planted hp 0 $PY sing_noise.py $SD/data_raw_fixed.json --planted=5e-17
t sing_noise_planted_K6H6 hp 1 $PY sing_noise.py $SD/data_raw_fixed.json --planted=5e-17 --K=6 --H=6
t lowd_segment_P1 solver/lowd_sonic 0 $PY segment.py $OUT/seg_P1.jsonl ../../hp/data/lowD_states/highm15_D3.7000_M256.npz --warp test --allow_unraw
t lowd_segment_P1_nowarp solver/lowd_sonic 1 $PY segment.py $OUT/seg_P1n.jsonl ../../hp/data/lowD_states/highm15_D3.7000_M256.npz --warp test --mutate nowarp --allow_unraw
