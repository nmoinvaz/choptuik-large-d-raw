export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
R=~/Source/rawpush.1326d/I1326-dh370/scan/full; PY=~/Source/venv-1326m/bin/python; O=~/Source/out-1326s/fit; cd ~/Source/choptuik-1326s/hp
j() { n=$1; shift; $PY -u form_s.py jump $O/$n --D 24 --mob 8 --ks 504 --kc 330 --delta fit --own 1 --disc 0 --ham 0 --allow_unraw "$@" > $O/$n.log 2>&1; echo "$n rc $?" >> $O/run2.log; }
j m48_f64 --kfreeze 13 --states_s $R/m48c/x24_M48seed.npz --deg 0 --jac dd --res qd --tol 1e-26 --it_max 1 --threads 2 --fit f64 &
S=$(ls $R/rg_in/*.npz ~/Source/out-1326s/rg/*.npz 2>/dev/null | grep out-1326s | tr '\n' ',' | sed 's/,$//')
j k21 --kfreeze 21 --states_s $R/x24_M32_D24.npz --deg 0 --jac qq --res od --tol 1e-40 --it_max 10 --threads 3 &
wait; echo done >> $O/run2.log
