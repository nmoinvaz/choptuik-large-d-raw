cd ~/Source/rvdisc/solver/inner_conv; P=~/Source/venv-1326k/bin/python; export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2; S=~/Source/rvdisc-in
nice -n 10 $P conv.py zero first 46 0.05 3,7,13,17 --out=$S/inf17.npz | tail -1; for D in 100000 1000 200; do nice -n 10 $P conv.py go $S/inf17.npz 17:46:0.05:$D --out=$S/st | tail -1; done; ls $S
nice -n 10 $P mode_disc_check.py all $S/inf130.json $S/centre_36_m131.json $S --out=$HOME/Source/rvdisc-out; echo "ALL rc $?"
for f in constants test finite; do cmp data/mode_disc_$f.csv ~/Source/rvdisc-out/mode_disc_$f.csv && echo same $f; done; echo END; date -u +%H:%M
