export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
PY=~/Source/venv-1326m/bin/python; O=~/Source/out-1326s/n262; cd ~/Source/choptuik-1326s/hp
j() { n=$1; d=$2; ks=$3; shift 3; $PY -u form_s.py jump $O/$n --D $d --states_s /tmp/g$d.npz --deg 0 --held 1 --mob 8 --ks $ks --kc 220 --delta fit --tol 1e-26 --it_max 16 --threads 2 --disc 0 --ham 0 --allow_unraw "$@" > $O/$n.log 2>&1; echo "$n rc $?" >> $O/run.log; }
j d262_o8 262 410 & j d240_o8 240 377 & wait
j d262_f64 262 410 --fit f64 & j d262_own 262 410 --own 1 & wait
echo done >> $O/run.log
