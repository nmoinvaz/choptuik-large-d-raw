# free7.sh: solution 3 at D 7 on 64 points from the starts displaced by 1e-5 in Delta, held 100 times less to the start (prior 1e-3)
cd ~/Source/out-rt3start/k7; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 2s --timeout 1h weak-.log > /dev/null 2>&1
for s in + -; do $X newton start$s.rts free$s.rts --kc=160 --ks=320 --weak=170 --tau_c=1e-9 --prior=1e-3 --pass=1e-4 --tol=1e-8 --iter=9 --noise=1e-12,1e-16,1e-19,1e-22 > free$s.log 2>&1; echo "END rc $?" >> free$s.log; done
