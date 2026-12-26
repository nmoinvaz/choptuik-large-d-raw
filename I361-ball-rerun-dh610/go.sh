export PATH=/home/nathan/Source/venv-1326n/bin:/usr/bin:/bin HOME=/home/nathan PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
D=/home/nathan/Source/out-361ball; R=$D/I361-second-ball-dh610; cd /home/nathan/Source/rvball3/solver/inner_conv
r() { n=$1; w=$2; shift 2; nice -n 10 python3 "$@" > ~/Source/rvball3/$n.log 2>&1; echo "$n rc $? want $w | $(tail -n 1 ~/Source/rvball3/$n.log | cut -c1-220)"; }
A="mode_cut_ball.py run $D/centre2.json --J=80 --N=101 --K=256 --m=40 --prec=128 --sprec=96 --procs=2 --cache=$R/cache2_J80.npz --dir=$R/steps_J80_N101 --adopt=1"
r run_r1 0 $A --want=5 &
r run_r2 0 $A --circle=0.5 --want=4 &
r run_r2bad 1 $A --circle=0.5 --want=5 &
r count 0 ball_final_review.py count $D/centre2.json --J=56 --K=256 &
r count_nogi 1 ball_final_review.py count $D/centre2.json --J=40 --K=128 --mutate=nogi &
r plant 0 ball_final_review.py plant $D/centre2.json --circle=0.5 &
wait; echo END; date -u
