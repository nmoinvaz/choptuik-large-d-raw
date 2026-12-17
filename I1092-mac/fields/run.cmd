# the test states' fields as run (2026-12-17), from hp/ of the worktree, with extract's Taylor steps of 0.02 between
# nodes (nnlo_vs_solution's; the code before commit ea232c46). extract.log: the two form-S states, after a
# first run whose form-A states overflowed in form A's u series (kept as the first two lines); extract_A.log: the
# two form-A states through form S's Moebius series; extract_S245.log: D 245.6366 again, bit for bit
R=~/Source/raw-i1092; P=~/Source/venv-md720/bin/python
nice -n 10 $P nnlo_seed.py extract $R/I1092-mac/fields $R/I1177-win2/below250_records/D245.6366177558899/record/release_ls_h23_D245.6366.npz
nice -n 10 $P nnlo_seed.py extract $R/I1092-mac/fields $R/I1087-mm5/inputs/chain_anm_pin3_D263.5987.npz $R/I603-win2/chain/anm_pin3_D245.6366.npz $R/I1087-mm5/D263/tail/release_ls_h23_D263.0000.npz 2>&1 | grep -v Warning | tee $R/I1092-mac/fields/extract.log
nice -n 10 $P nnlo_seed.py extract $R/I1092-mac/fields $R/I1087-mm5/inputs/chain_anm_pin3_D263.5987.npz $R/I603-win2/chain/anm_pin3_D245.6366.npz 2>&1 | grep -v Warning | tee $R/I1092-mac/fields/extract_A.log
