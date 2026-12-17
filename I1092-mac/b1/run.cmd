# B1 and C1 as run (2026-12-17), from hp/ of the worktree; refit.log is the refit alone, run first
R=~/Source/raw-i1092; F=$R/I1092-mac/fields; P=~/Source/venv-md720/bin/python
T=$F/fields_D245.6366_S.npz,$F/fields_D263.5987_A.npz,$F/fields_D245.6366_A.npz,$F/fields_D263.0000_S.npz
nice -n 10 $P nnlo_seed.py predict $R/I126-mac/fields/fields_D*.npz --kout=$R/I1092-mac/b1/K_dmax200.json 2>&1 | tee $R/I1092-mac/b1/refit.log
nice -n 10 $P nnlo_seed.py predict $R/I126-mac/fields/fields_D*.npz --test=$T --kout=$R/I1092-mac/b1/K_dmax200.json --json=$R/I1092-mac/b1/predict.json > $R/I1092-mac/b1/predict.log 2>&1; echo "predict exit $?" | tee $R/I1092-mac/b1/exits.txt
nice -n 10 $P nnlo_seed.py predict $R/I126-mac/fields/fields_D*.npz --test=$T --free=1 --kout=$R/I1092-mac/b1/K_dmax200_Ffit.json --json=$R/I1092-mac/b1/predict_Ffit.json > $R/I1092-mac/b1/predict_Ffit.log 2>&1; echo "predict --free=1 exit $?" | tee -a $R/I1092-mac/b1/exits.txt
