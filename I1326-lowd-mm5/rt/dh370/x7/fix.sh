# fix.sh IN.rts OUT.rts TAU_C [OPTIONS]: solution 4 with the period free (prior 1e-3), equations to 1e-28, double-double factors
cd ~/Source/out-rt3start/x7; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; I=$1; O=$2; T=$3; shift 3
~/Source/out-rt3start/target/quick/rtshoot newton $I $O --kc=160 --ks=320 --weak=130 --prior=1e-3 --tau_c=$T --pass=1e-4 --tol=1e-7 --noise=1e-15,1e-19,1e-23,1e-26,1e-28 --iter=14 "$@" > ${O%.rts}.log 2>&1; echo "END rc $?" >> ${O%.rts}.log
