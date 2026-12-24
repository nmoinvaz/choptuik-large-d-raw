set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
R="/Users/nathan/Source/venv-1326t/bin/python -u ladder_reduce.py"
C="--kf=9 --M=48 --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --threads=4"
run() { $R $1 $O/fourth_M48/D$2.npz --D=$2 $C --ks=$3 --tail=$4 --quot=$O/fourth_M48/quot_D$2.json > $O/fourth_M48/D$2.log 2>&1; echo "M48 D $2 rc $? $(date -u +%H:%M)"; }
run $O/fourth_kf9/D200.npz 200 504 9
run $O/fourth_kf9/D300.npz 300 504 9
run $O/fourth_q9/D425.1.npz 425.1 655 7
