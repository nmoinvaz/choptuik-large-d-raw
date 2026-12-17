# information (i), second run: fields of the converged form-S states at D 250, 300, 1000, 2000 with the Taylor steps of the
# solver's plan (the first run, fields_info_run1/, stepped by 0.02 and diverged past D 263), then R(Omega) of the same
# refit there; the control --steps=0.02 at D 300 must exit 1; from hp/
R=~/Source/raw-i1092; L=$R/I1098-mac-a/ladder_records; O=$R/I1092-mac/fields_info; P=~/Source/venv-md720/bin/python
nice -n 10 $P nnlo_seed.py extract $O/ctl $L/D300/release_ls_h31_D300.0000.npz --steps=0.02 > $O/extract_ctl.log 2>&1; echo "extract --steps=0.02 D 300 (control, must be 1) exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py extract $O $L/D250/release_ls_h31_D250.0000.npz $L/D300/release_ls_h31_D300.0000.npz $L/D1000/release_ls_h31_D1000.0000.npz $L/D2000/release_ls_h25_D2000.0000.npz > $O/extract.log 2>&1; echo "extract exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py predict $R/I126-mac/fields/fields_D*.npz --test=$O/fields_D250.0000_S.npz,$O/fields_D300.0000_S.npz,$O/fields_D1000.0000_S.npz,$O/fields_D2000.0000_S.npz --json=$O/predict_info.json > $O/predict_info.log 2>&1; echo "predict (information; its B1/C1 verdicts are not bars here) exit $?" >> $O/exits.txt
# the same with F fitted as the intercept (information)
nice -n 10 $P nnlo_seed.py predict $R/I126-mac/fields/fields_D*.npz --free=1 --test=$O/fields_D250.0000_S.npz,$O/fields_D300.0000_S.npz,$O/fields_D1000.0000_S.npz,$O/fields_D2000.0000_S.npz --json=$O/predict_info_Ffit.json > $O/predict_info_Ffit.log 2>&1; echo "predict --free=1 (information) exit $?" >> $O/exits.txt
