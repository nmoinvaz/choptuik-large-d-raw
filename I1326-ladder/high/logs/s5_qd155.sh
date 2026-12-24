set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 1500 /Users/nathan/Source/venv-1326t/bin/python -B -u ladder_reduce.py $O/fifth_kf9/D155.npz $O/fifth_kf11qd/D155.npz --D=155 --ks=504 --kf=11 --tail=9 --quot=$O/fifth/quot_D200.json --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --inner=qd --threads=4 > $O/fifth_kf11qd/D155.log 2>&1
echo "qd 155 rc $? $(date -u +%H:%M)"
