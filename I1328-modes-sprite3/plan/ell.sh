cd ~/rtc/plan; export RAYON_NUM_THREADS=8 X=$HOME/rtc/rtshoot_two
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m ../q/e8_M64.rts --beyn=0.18,0,0.24,0.12,32,0
m ../q/e8_M64.rts --scan=0.015,0.015,1 --coarse=60,1e-38
echo "ell done"
