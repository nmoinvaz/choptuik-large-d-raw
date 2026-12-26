# lane5.sh: does the solve still contract when only directions below 1e-6 or 1e-9 count as weak? D 6.4 on 48 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 1h kick2/all.log > /dev/null
for c in 1e-6 1e-9; do t=$(date +%s); nice -n 8 ./rtf2 newton rtwalk/s3/M48/pre_6.4.rts kick2/cut$c.rts --kc=120 --ks=240 --weak=130 --iter=6 --tau_c=1e-9 --pass=1e-8 --tol=1e-8 --fast=1 --cut=$c --noise=1e-12,1e-16,1e-19,1e-22 > kick2/cut$c.log 2>&1
echo "cut $c rc $? $(( $(date +%s) - t )) s $(tail -1 kick2/cut$c.log | cut -c1-260)" >> kick2/cut.log; done; echo END >> kick2/cut.log
