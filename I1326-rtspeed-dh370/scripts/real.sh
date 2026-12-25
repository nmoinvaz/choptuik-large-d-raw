# the walks' real cases at M 96, with and without the last point's factors: real.sh TAG "REUSE ORDER"
cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
w() { # NAME STATES TO STEP ORDER REUSE
  echo "== $1 step $4 reuse $6 $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
  /usr/bin/time -f "%e s wall, %U s user, %M kB, rc %x" nice -n 10 new/shoot/target/quick/rtshoot walk out/w/$1_h$4_r$6_$T states/$2/*.rts --to=$3 --step=$4 --max_step=$4 --min_step=0.0003 --theta=0.9 --top=1 --constraint=1 --order=$5 --reuse=$6
}
T=$1
for r in $2; do w sol1 s1 3.005 0.00125 4 $r; done
for r in $2; do w sol1 s1 3.0025 0.0025 4 $r; done
for r in $2; do w sol2 s2 3.0375 0.01 6 $r; done
