# P1 and its controls as run (2026-12-17), from hp/ of the worktree; the line "D250 none exit 0" in exits.txt was
# written by hand after the D 250 run, whose log ends PASS (its exit code was not captured)
R=~/Source/raw-i1092; P=~/Source/venv-md720/bin/python
nice -n 10 $P nnlo_seed.py planted --state=$R/I1098-mac-a/ladder_records/D250/release_ls_h31_D250.0000.npz --threads=4 --json=$R/I1092-mac/p1/p1_D250.json 2>&1 | tee $R/I1092-mac/p1/p1_D250.log
for mut in phase pm; do nice -n 10 $P nnlo_seed.py planted --state=$R/I1098-mac-a/ladder_records/D250/release_ls_h31_D250.0000.npz --threads=4 --mutate=$mut --json=$R/I1092-mac/p1/p1_D250_$mut.json > $R/I1092-mac/p1/p1_D250_$mut.log 2>&1; echo "D250 $mut exit $?" | tee -a $R/I1092-mac/p1/exits.txt; done
nice -n 10 $P nnlo_seed.py planted --state=$R/I1098-mac-a/ladder_records/D1000/release_ls_h31_D1000.0000.npz --threads=4 --json=$R/I1092-mac/p1/p1_D1000.json > $R/I1092-mac/p1/p1_D1000.log 2>&1; echo "D1000 none exit $?" | tee -a $R/I1092-mac/p1/exits.txt
