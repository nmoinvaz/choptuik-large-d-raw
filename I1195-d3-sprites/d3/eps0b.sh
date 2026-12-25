cd ~/w1195d3
B=solver/rt/shoot/target/quick/rtshoot; O=~/out1195d3/eps0
export RAYON_NUM_THREADS=6
for s in near_eps0 near_eps0_W0; do
  echo "== $s M128"; ( time nice -n 10 $B newton $O/$s.rts $O/${s}_out.rts --kc=240 --ks=160 --constraint=1e-6 --ends=dd ) > $O/${s}.log 2>&1
  tail -5 $O/${s}.log | cut -c1-300
done
echo done
