set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
R="/Users/nathan/Source/venv-1326t/bin/python -u ladder_reduce.py"
C="--D=250 --ks=504 --kf=7 --tail=7 --quot=$O/fourth_q9/quot/quot_D250.json --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --threads=4"
OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 9000 $R $O/fourth_M48/D250.npz $O/fourth_M64/D250.npz --M=64 $C > $O/fourth_M64/D250.log 2>&1; echo "M64 D 250 rc $? $(date -u +%H:%M)"
