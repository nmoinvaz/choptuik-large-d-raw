cd ~/Source/out-rtC; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 X=./rtshoot_ref
$HOME/.local/bin/wait-arriba log --timeout 3h --pattern "M48.rts --box=" near5.log; systemctl --user stop rtc-near5
export P="$HOME/Source/venv-1274/bin/python py/solver/rt/rt_shoot_modes.py"
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
beyn() { m "$1" --beyn=$2 --out=bey/a_$3.bin; $P zeros "$1" bey/a_$3.bin --im=${4:--0.02,0.6} --out=bey/v_$3.bin; }
refine() { m "$1" --vectors=$2 --refine=${4:-2} --out=bey/r_$3.bin > bey/r_$3.log 2>&1; cat bey/r_$3.log; }
export -f m beyn refine; mkdir -p jobs/done
while :; do j=$(ls jobs/*.sh 2>/dev/null | head -1); [ -z "$j" ] && break
b=$(basename $j .sh); mv $j jobs/done/$b.sh; bash jobs/done/$b.sh > jobs/$b.log 2>&1; echo "$b finished $(date -u +%H:%M:%S)"; done
echo "queue empty $(date -u)"
