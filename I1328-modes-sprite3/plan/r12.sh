cd ~/rtc/plan; export RAYON_NUM_THREADS=4 X=$HOME/rtc/rtshoot_two
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m ../q/s2_d12_M32.rts --beyn=0.7964690318650458,0,0.008,0.008,16,0
m ../q/s2_d12_M32.rts --beyn=0.7964690318650458,0,0.05,0.05,16,0
m ../q/s2_d12_M32.rts --beyn=0.7964690318650458,0,0.008,0.008,16,0 --kt=40 --plan_tol=1e-30
echo "r12 done"
