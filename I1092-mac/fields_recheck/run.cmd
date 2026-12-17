# the four test states' fields again with extract's current Taylor steps (the solver's plan, commit ea232c46 on), and
# B1 from them, to check that the step change leaves B1 as quoted; from hp/
R=~/Source/raw-i1092; O=$R/I1092-mac/fields_recheck; P=~/Source/venv-md720/bin/python
nice -n 10 $P nnlo_seed.py extract $O $R/I1177-win2/below250_records/D245.6366177558899/record/release_ls_h23_D245.6366.npz $R/I1087-mm5/inputs/chain_anm_pin3_D263.5987.npz $R/I603-win2/chain/anm_pin3_D245.6366.npz $R/I1087-mm5/D263/tail/release_ls_h23_D263.0000.npz > $O/extract.log 2>&1; echo "extract exit $?" >> $O/exits.txt
T=$O/fields_D245.6366_S.npz,$O/fields_D263.5987_A.npz,$O/fields_D245.6366_A.npz,$O/fields_D263.0000_S.npz
nice -n 10 $P nnlo_seed.py predict $R/I126-mac/fields/fields_D*.npz --test=$T --json=$O/predict.json > $O/predict.log 2>&1; echo "predict exit $?" >> $O/exits.txt
