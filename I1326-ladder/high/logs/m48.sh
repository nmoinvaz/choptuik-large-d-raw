set -u
cd /Users/nathan/Source/choptuik-1326hi/hp
O=/Users/nathan/Source/out-1326hi
m48() {  # FOLDER_IN FOLDER_OUT D KF QUOT
  OPENBLAS_NUM_THREADS=2 /opt/homebrew/bin/gtimeout 3300 /Users/nathan/Source/venv-1326t/bin/python -B -u ladder_reduce.py $O/$1/D$3.npz $O/$2/D$3.npz --M=48 --D=$3 --ks=504 --kf=$4 --tail=$4 --quot=$5 --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --threads=4 > $O/$2/D$3.log 2>&1
  echo "M48 $2 $3 rc $? $(date -u +%H:%M)"
}
m48 fifth_kf9 fifth_M48 140 9 $O/fifth/quot_D200.json
m48 fifth_kf9 fifth_M48 200 9 $O/fifth/quot_D200.json
m48 fourth_q9 fourth_M48 140 7 $O/fourth_q9/quot/quot_D140.json
