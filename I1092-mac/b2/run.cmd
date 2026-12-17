# B2 as run (fourth run, with seed (c) added; third run: the converged state rounded to float64; second run: the F-fitted seed, (b) with Track C's Delta, and (b) at D 2000 in the state's layout, its
# last node 0.703559 from each source state's horizon series), from hp/ of the worktree
R=~/Source/raw-i1092; L=$R/I1098-mac-a/ladder_records; P=~/Source/venv-md720/bin/python; O=$R/I1092-mac/b2
B="b:$R/I1177-win2/below250_records/D*/record/release_ls_h23_D*.npz;$R/I1087-mm5/D263/tail/release_ls_h23_D263.0000.npz"
K=$R/I1092-mac/b1/K_dmax200.json; KF=$R/I1092-mac/b1/K_dmax200_Ffit.json
: > $O/exits.txt
nice -n 10 $P nnlo_seed.py seed --threads=3 --D=250.0 --layout=$L/D250/release_ls_h31_D250.0000.npz --K=$K --Kfit=$KF --alt="a:$L/D250/start.npz,$B" --json=$O/seed_D250.json > $O/seed_D250.log 2>&1; echo "D250 exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py seed --threads=3 --D=300.0 --layout=$L/D300/release_ls_h31_D300.0000.npz --K=$K --Kfit=$KF --alt="a:$L/D300/start.npz,$B" --json=$O/seed_D300.json > $O/seed_D300.log 2>&1; echo "D300 exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py seed --threads=3 --D=400 --layout=$L/D432/release_ls_h23_D432.0000.npz --K=$K --Kfit=$KF --alt="$B" --json=$O/seed_D400.json > $O/seed_D400.log 2>&1; echo "D400 exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py seed --threads=3 --D=1000.0 --layout=$L/D1000/release_ls_h31_D1000.0000.npz --K=$K --Kfit=$KF --alt="$B" --json=$O/seed_D1000.json > $O/seed_D1000.log 2>&1; echo "D1000 exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py seed --threads=3 --D=2000.0 --layout=$L/D2000/release_ls_h25_D2000.0000.npz --K=$K --Kfit=$KF --alt="a:$L/D2000/start.npz,$B" --json=$O/seed_D2000.json > $O/seed_D2000.log 2>&1; echo "D2000 exit $?" >> $O/exits.txt
