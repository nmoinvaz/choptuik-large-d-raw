cd ~/rvm3/solver/factored_s || exit 1
P=~/venv/bin/python; O=~/rv89o; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
r() { w=$1 n=$2; shift 2; t=$(date +%s); nice -n 10 $P join2_weight.py "$@" > $O/$n.out 2>&1; c=$?; [ $c = $w ] && k=ok || k=WRONG; echo "$k $n rc $c want $w ($(( $(date +%s) - t )) s) $(tail -1 $O/$n.out | cut -c1-170)" >> $O/summary.txt; }
r 0 point --point --state=$O/Z.json --ks=320 --K=620 --bits=800 --out=$O/point.npz
r 0 resp --resp --pointfile=$O/point.npz --out=$O/resp.npz
a="--pointfile=$O/point.npz --resp=$O/resp.npz"
r 0 check --check $a & r 1 m_scale --check --mutate=scale --qmax=40 & r 1 m_weight --check --mutate=weight --qmax=40 & wait
r 1 m_S --check --mutate=S --qmax=40 $a & r 0 d2check --d2check --pointfile=$O/point.npz & r 1 m_d2 --d2check --mutate=d2scale --pointfile=$O/point.npz & wait
r 1 m_arb --arbcheck --mutate=arbcol $a & r 0 grid --grid --Kc=1000 $a --d2dir=$O/d2 --s=1,6,8,9,10 --nu=0.51,0.54 --csv=$O/grid.csv & r 0 profile --profile $a --csv=$O/profile.csv & wait
echo done >> $O/summary.txt
