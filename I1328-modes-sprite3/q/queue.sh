cd ~/rtc/q; export RAYON_NUM_THREADS=5 X=$HOME/rtc/new/shoot/target/quick/rtshoot P="$HOME/ci_venv/bin/python $HOME/rtc/py/solver/rt/rt_shoot_modes.py"
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
beyn() { m "$1" --beyn=$2 --out=a_$3.bin; $P zeros "$1" a_$3.bin --im=${4:--0.02,0.6} --out=v_$3.bin; }
refine() { m "$1" --vectors=$2 --refine=${4:-3} --out=r_$3.bin > r_$3.log 2>&1; cat r_$3.log; }
export -f m beyn refine
while :; do j=$(ls jobs/*.sh 2>/dev/null | head -1); [ -z "$j" ] && break
b=$(basename $j .sh); mv $j jobs/done/$b.sh; bash jobs/done/$b.sh > jobs/$b.log 2>&1; echo "$b finished $(date -u +%H:%M:%S)"; done
echo "queue empty $(date -u)"
