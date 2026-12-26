# lane23.sh: the smallest singular value of solution 4 at D 9.5 and 9: the series' states solved to the stage 1e-19 on 48 points, then one exact factorization
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 2h sigma/all.log > /dev/null
for n in s4_9.5 s4_9g; do
  ./rtl5L regrid ind/$n.rts sigma/start_$n.rts --M=48 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 > sigma/regrid_$n.log 2>&1
  t=$(date +%s); nice -n 8 ./rtl5L newton sigma/start_$n.rts sigma/$n.rts --kc=160 --ks=320 --weak=130 --fast=1 --noise=1e-12,1e-19 --tau_c=1e-9 --pass=1e-6 --tol=1e-7 --iter=10 > sigma/$n.solve.log 2>&1
  echo "$n solve rc $? $(( $(date +%s) - t )) s | $(tail -1 sigma/$n.solve.log | cut -c1-260)" >> sigma/s4.log
  nice -n 8 ./rtl5L newton sigma/$n.rts sigma/x.rts --kc=160 --ks=320 --weak=130 --noise=1 --iter=1 > sigma/$n.log 2>&1
  echo "$n $(grep -o 'weak of sigma [^ ]* up, next [^;]*' sigma/$n.log)" >> sigma/s4.log
done
echo END >> sigma/s4.log
