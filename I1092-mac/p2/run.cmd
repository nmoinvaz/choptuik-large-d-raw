# P2 as run (2026-12-17), from hp/ of the worktree
R=~/Source/raw-i1092; T=$R/I1092-mac/fields/fields_D245.6366_S.npz,$R/I1092-mac/fields/fields_D263.5987_A.npz
nice -n 10 ~/Source/venv-md720/bin/python nnlo_seed.py planted_fit $R/I126-mac/fields/fields_D*.npz --test=$T --json=$R/I1092-mac/p2/planted_fit.json > $R/I1092-mac/p2/planted_fit.log 2>&1; echo "planted_fit exit $?" | tee $R/I1092-mac/p2/exits.txt
