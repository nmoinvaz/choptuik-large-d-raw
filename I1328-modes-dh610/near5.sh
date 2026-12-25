cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
W=$HOME/.local/bin/wait-arriba
$W log --timeout 3h --pattern 'box 0.05..2.5 .*zeros' near4.log; systemctl --user stop rtc-near4
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
P="$PY py/solver/rt/rt_shoot_modes.py"
b=s1_d3003_M48
m near/$b.rts --beyn=1.4,0.25,1.2,0.55,64,16 --out=bey/a_$b.bin
$P zeros near/$b.rts bey/a_$b.bin --im=-0.02,0.6 --out=bey/v_$b.bin
m near/$b.rts --vectors=bey/v_$b.bin --refine=2 --out=bey/q_$b.bin > bey/q_$b.log 2>&1; cat bey/q_$b.log
$P kinds 1 near/$b.rts bey/q_$b.bin bey/q_$b.log
m near/$b.rts --box=0.05,2.5,-0.02,0.52
echo "near5 done $(date -u)"
