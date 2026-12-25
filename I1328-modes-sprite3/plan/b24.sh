cd ~/rtc/plan; export RAYON_NUM_THREADS=8 X=$HOME/rtc/rtshoot_fix_all
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
a=s2_d8_M24.rts
m $a --box=0.1535,0.1595,-0.003,0.003
m $a --box=0.2031,0.2091,0.497,0.503
m $a --box=0.292,0.298,-0.003,0.003
m $a --box=0.04,2.5,-0.05,0.55
a=d4_M24.rts
m $a --box=0.05,1.1,-0.05,0.55
m $a --box=1.1,2.5,-0.05,0.55
echo "b24 done"
