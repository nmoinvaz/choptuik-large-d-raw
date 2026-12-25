cd ~/rtc/plan; export RAYON_NUM_THREADS=6 X=$HOME/rtc/rtshoot_poly
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m s1_d3003_M32.rts --box=0.05,2.5,-0.02,0.52 --poly=40 --span=0.05,2.5
m solved_M48.rts --box=0.05,2.5,-0.02,0.52 --poly=40 --span=0.05,2.5
echo "c48 done"
