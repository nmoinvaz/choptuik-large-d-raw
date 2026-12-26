# sigma370.sh: the smallest singular values with exact factors: solution 4's series states solved to the stage 1e-19 on 48 points, then solution 3's solved states
cd ~/Source/out-rt3start/sigma; export RAYON_NUM_THREADS=4; E=~/Source/out-rt3start/target/quick/rtshoot
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 2h ../build.log > /dev/null
one() { nice -n 10 $E newton $2 x_$1.rts $3 --noise=1 --iter=1 > $1.log 2>&1; echo "$1 $(grep -o 'weak of sigma [^ ]* up, next [^;]*' $1.log) | $(grep lowest $1.log | cut -c1-120)" >> all.log; }
for n in s4_10 s4_9.5 s4_9; do
  $E regrid ../ind/$n.rts start_$n.rts --M=48 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 > regrid_$n.log 2>&1
  t=$(date +%s); nice -n 10 $E newton start_$n.rts $n.rts --kc=160 --ks=320 --weak=130 --fast=1 --noise=1e-12,1e-19 --tau_c=1e-9 --pass=1e-6 --tol=1e-7 --iter=10 > $n.solve.log 2>&1
  echo "$n solve rc $? $(( $(date +%s) - t )) s | $(tail -1 $n.solve.log | cut -c1-260)" >> all.log
  one $n $n.rts "--kc=160 --ks=320 --weak=130"
done
for q in 8.5_48:130 7_48:130 7.9_64:160 6.7_64:160 6_64:160 5_64:160; do one s3_${q%:*} s3_${q%:*}.rts "--kc=120 --ks=240 --weak=${q#*:}"; done
echo END >> all.log
