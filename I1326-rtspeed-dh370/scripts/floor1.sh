cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new3/checks1.txt
w() { # BINARY-FOLDER EXTRA
  echo "== walk $1 $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
  /usr/bin/time -f "%e s wall, %U s user, %M kB, rc %x" nice -n 10 $1/shoot/target/quick/rtshoot walk out/w/floor_$1 states/s2/*.rts --to=3.0375 --step=0.01 --max_step=0.01 --min_step=0.0003 --theta=0.9 --top=1 --constraint=1 --order=6 $2
}
w new --reuse=0
w new3
nice -n 10 new3/shoot/target/quick/rtshoot regrid states/s2/D3.067500000000008.rts out/s2g128.rts --M=128
for b in new new3; do
  echo "== solution 2, M 128, $b $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
  /usr/bin/time -f "%e s wall, %U s user, %M kB, rc %x" nice -n 10 $b/shoot/target/quick/rtshoot newton out/s2g128.rts out/s2s128_$b.rts --jac=f64
done
for m in 128 192; do for a in halves fft halves fft; do
  echo "== bench M $m $a $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
  nice -n 10 new3/shoot/target/quick/examples/bench out/s$m.rts --mat=$a | grep "FFT\|unknowns\|eight\|staircase\|residual"
done; done
echo done
