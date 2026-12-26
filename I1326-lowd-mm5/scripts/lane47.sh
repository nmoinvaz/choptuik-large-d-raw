# lane47.sh: solution 4 at D 9 on 48 points with the last node at 0.8, from the clean state i9.rts, stages to 1e-26; then the kick
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 2h s4d9/deep2.log > /dev/null
./rtl6L regrid s4d9/i9.rts s4d9/r8.rts --M=48 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8 --kc=160 --ks=480 > s4d9/regrid8.log 2>&1; echo "END rc $?" >> s4d9/regrid8.log
./rtl6L resid s4d9/r8.rts --kc=160 --ks=480 > s4d9/resid8.log 2>&1
./rtl6L newton s4d9/r8.rts s4d9/n8.rts --kc=160 --ks=480 --weak=130 --tau_c=1e-9 --pass=1e-6 --tol=1e-8 --noise=1e-12,1e-19,1e-26 --iter=8 > s4d9/n8.log 2>&1; echo "END rc $?" >> s4d9/n8.log
./rtl6L newton s4d9/n8.rts s4d9/k8.rts --kc=160 --ks=480 --weak=130 --tau_c=1e-9 --pass=1e-6 --tol=1e-8 --noise=1e-12,1e-19,1e-26 --iter=8 --kick=1e-5 > s4d9/k8.log 2>&1; echo "END rc $?" >> s4d9/k8.log
